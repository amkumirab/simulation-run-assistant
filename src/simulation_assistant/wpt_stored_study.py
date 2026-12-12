"""Read the stored three-receiver study tables without solving or ranking."""
import csv
import hashlib
import io
import math
import re
import struct
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from types import MappingProxyType
from typing import Mapping

from simulation_assistant.fourport_bundles import _json_object, _read_bundle_file

OWN_TABLE = "matched_physical_42_states.csv"
SELECTION_TABLE = "matched_physical_best_14.csv"
COMMON_TABLE = "matched_common_tuning_84_states.csv"
EVIDENCE_FILE = "presentation_data.json"
METRICS = (
    "load_W", "AC_input_W", "AC_efficiency_percent", "FEM_loss_W",
    "capacitor_ESR_loss_W", "TX_current_rms_A", "RX_current_rms_A", "source_rms_V",
    "active_capacitor_max_rms_V", "open_terminal_max_rms_V",
)
_IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,119}")
_DIGEST = re.compile(r"[0-9a-f]{64}")
_PNG_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,119}\.png")
RECEIVERS = ("RX-left", "RX-center", "RX-right")
_RX = {rx: port for port, rx in enumerate(RECEIVERS, start=1)}
_LAYOUTS = ("control", "overlap")
_GEOMETRY = ("geometry_3d.png", "geometry_side.png", "geometry_top.png", "geometry_coils_only.png")


@dataclass(frozen=True)
class StoredCase:
    layout: str
    pose: str
    receiver: str
    fidelity: str | None
    controls_from: str | None
    status: str
    target_met: bool
    offline_best: bool
    metrics: tuple[float | None, ...]

    @property
    def key(self):
        return self.layout, self.pose, self.controls_from, self.receiver


@dataclass(frozen=True)
class StoredFigure:
    label: str
    filename: str
    sha256: str


@dataclass(frozen=True)
class StoredSource:
    run_id: str | None
    raw_sha256: str
    model_sha256: str
    figures: tuple[StoredFigure, ...]


@dataclass(frozen=True)
class StoredTuningControls:
    frequency_hz: float
    capacitances_f: tuple[float, ...]
    load_ohm: float
    nominal_source_rms_v: float
    esr_ohm: float


@dataclass(frozen=True)
class StoredStudy:
    own: tuple[StoredCase, ...]
    selections: tuple[StoredCase, ...]
    common: tuple[StoredCase, ...] | None
    sources: Mapping[StoredCase, StoredSource]
    evidence_present: bool
    tuning_controls: Mapping[str, StoredTuningControls]

    def source_for(self, row: StoredCase) -> StoredSource | None:
        return self.sources.get(row)


def _valid(value, pattern):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _boolean(value):
    if type(value) is bool:
        return value
    if value in ("True", "False"):
        return value == "True"
    raise ValueError("Expected an explicit stored boolean")


def _number(value):
    if value in ("", None):
        return None
    if type(value) not in (str, int, float):
        raise ValueError("Expected a finite stored number or an empty cell")
    try:
        result = float(value)
    except (ValueError, OverflowError) as exc:
        raise ValueError("Expected a finite stored number or an empty cell") from exc
    if not math.isfinite(result):
        raise ValueError("Expected a finite stored number or an empty cell")
    return result


def _row(values, common):
    if not isinstance(values, dict):
        raise ValueError("Expected a stored case record")
    layout, pose, receiver = (values.get(k) for k in ("layout", "pose", "receiver"))
    if layout not in _LAYOUTS or not _valid(pose, _IDENT) or not isinstance(receiver, str) or receiver not in _RX:
        raise ValueError("Invalid layout, pose or receiver")
    controls = values.get("controls_from") if common else None
    fidelity = None if common else values.get("fidelity")
    if common and controls not in _LAYOUTS:
        raise ValueError("Missing or unknown control source")
    if not common and (not isinstance(fidelity, str) or not 1 <= len(fidelity) <= 160 or not fidelity.isprintable()):
        raise ValueError("Invalid stored fidelity label")
    status = values.get("status")
    reached = _boolean(values.get("target_met"))
    if status not in ("target_met", "derated", "unavailable") or reached != (status == "target_met"):
        raise ValueError("Stored status and target flag disagree")
    return StoredCase(layout, pose, receiver, fidelity, controls, status, reached,
                      _boolean(values.get("offline_best")),
                      tuple(_number(values[name]) for name in METRICS))


def _optional_exists(folder, name):
    path = folder / name
    return path.exists() or path.is_symlink()


def _table(folder, name, common=False):
    data = _read_bundle_file(folder, name, 512 * 1024)
    try:
        reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
        names = reader.fieldnames or []
        required = {"layout", "pose", "receiver", "offline_best", "target_met",
                    "status", "controls_from" if common else "fidelity", *METRICS}
        if len(set(names)) != len(names) or not required.issubset(names):
            raise ValueError("Missing or duplicate CSV columns")
        rows, keys = [], set()
        for values in reader:
            if len(rows) == 1024 or None in values or None in values.values():
                raise ValueError("Too many rows or a malformed CSV record")
            row = _row(values, common)
            if row.key in keys:
                raise ValueError("Duplicate stored case identity")
            keys.add(row.key)
            rows.append(row)
        return tuple(rows)
    except (csv.Error, ValueError) as exc:
        raise ValueError(f"{name}: {exc}") from exc


def _index(rows, key):
    unique, duplicates = {}, set()
    for row in rows:
        k = key(row)
        if k in unique:
            duplicates.add(k)
        unique[k] = row
    return {k: v for k, v in unique.items() if k not in duplicates}


def _evidence_rows(values, common=False):
    rows = []
    for value in values if isinstance(values, list) else ():
        try:
            rows.append(_row(value, common))
        except (ValueError, KeyError):
            continue
    return _index(rows, lambda row: row.key)


def _figures(case, row, image_index):
    entries = case.get("images")
    if not isinstance(entries, dict):
        return ()
    slots = _GEOMETRY
    best = case.get("best")
    if (row.controls_from is None and row.offline_best and isinstance(best, dict)
            and best.get("receiver") == row.receiver):
        port = _RX[row.receiver]
        slots += (f"operating_RX_port_{port}.png", f"air_operating_RX_port_{port}.png")
    figures = []
    for slot in slots:
        value = entries.get(slot)
        if not isinstance(value, str):
            continue
        name = PureWindowsPath(value).name
        if not _valid(name, _PNG_NAME):
            continue
        record = image_index.get("images\\" + name)
        if (isinstance(record, dict) and record.get("model_sha256") == case["model_sha256"]
                and _valid(record.get("sha256"), _DIGEST)):
            figures.append(StoredFigure(slot[:-4].replace("_", " "), name, record["sha256"]))
    return tuple(figures)


def _tuning_controls(document):
    controls = {}
    if isinstance(document, dict):
        for layout in _LAYOUTS:
            data = document.get(layout)
            if not isinstance(data, dict):
                continue
            caps = data.get("capacitances_F")
            if not isinstance(caps, list) or len(caps) != 4:
                continue
            try:
                caps = tuple(_number(value) for value in caps)
                frequency, load, nominal_source, esr = (
                    _number(data[key]) for key in ("frequency_Hz", "load_ohm", "source_rms_V", "esr_ohm")
                )
            except (KeyError, ValueError):
                continue
            if (any(value is None or value <= 0 for value in (*caps, frequency, load, nominal_source))
                    or esr is None or esr < 0):
                continue
            controls[layout] = StoredTuningControls(frequency, caps, load, nominal_source, esr)
    return MappingProxyType(controls)


def _evidence(folder, own, common):
    evidence = _json_object(_read_bundle_file(folder, EVIDENCE_FILE, 2 * 1024**2), EVIDENCE_FILE)
    cases = evidence.get("cases")
    figures = evidence.get("image_provenance", {})
    if not isinstance(cases, list) or not isinstance(figures, dict):
        raise ValueError("Invalid presentation evidence structure")
    declarations = _index(
        (case for case in cases if isinstance(case, dict)
         and isinstance(case.get("layout"), str) and _valid(case.get("pose"), _IDENT)),
        lambda case: (case["layout"], case["pose"]),
    )
    common_rows = _evidence_rows(evidence.get("common"), common=True)
    grouped = {}
    for row in (*own, *(common or ())):
        grouped.setdefault((row.layout, row.pose), []).append(row)
    links = {}
    for case_key, group in grouped.items():
        case = declarations.get(case_key, {})
        if not all(_valid(case.get(name), _DIGEST) for name in ("model_sha256", "raw_sha256")):
            continue
        rows = case.get("rows")
        matched = _evidence_rows([
            dict(row, layout=case["layout"], pose=case["pose"], fidelity=case.get("fidelity"))
            for row in rows if isinstance(row, dict)
        ] if isinstance(rows, list) else [])
        run = case.get("run")
        components = PureWindowsPath(run).parts if isinstance(run, str) else ()
        run_id = components[-2] if len(components) >= 2 and components[-1].lower() == "run" else None
        for row in group:
            candidates = matched if row.controls_from is None else common_rows
            if candidates.get(row.key) == row:
                links[row] = StoredSource(run_id if _valid(run_id, _IDENT) else None,
                                          case["raw_sha256"], case["model_sha256"],
                                          _figures(case, row, figures))
    return MappingProxyType(links), _tuning_controls(evidence.get("controls"))


def load_stored_study(folder: str | Path) -> StoredStudy:
    """Load the selected results folder; evidence links describe stored claims."""
    root = Path(folder)
    own = _table(root, OWN_TABLE)
    selected = _table(root, SELECTION_TABLE)
    common = _table(root, COMMON_TABLE, common=True) if _optional_exists(root, COMMON_TABLE) else None
    expected = tuple(row for row in own if row.offline_best)
    if (not own or set(selected) != set(expected)
            or len({(row.layout, row.pose) for row in selected}) != len(selected)):
        raise ValueError("Stored selection table disagrees with the recorded cases")
    present = _optional_exists(root, EVIDENCE_FILE)
    sources, controls = _evidence(root, own, common) if present else (MappingProxyType({}), MappingProxyType({}))
    return StoredStudy(own, selected, common, sources, present, controls)


def read_stored_figure(folder: str | Path, figure: StoredFigure) -> bytes:
    """Read only a verified local PNG copy. Never follow original evidence paths."""
    if not _valid(figure.filename, _PNG_NAME):
        raise ValueError("Invalid figure filename")
    images = Path(folder) / "images"
    if images.is_symlink() or not images.is_dir() or images.resolve().parent != Path(folder).resolve():
        raise ValueError("Local image folder is unavailable")
    raw = _read_bundle_file(images, figure.filename, 8 * 1024**2)
    if hashlib.sha256(raw).hexdigest() != figure.sha256:
        raise ValueError("Local image checksum does not match the evidence")
    if len(raw) < 33 or raw[:16] != b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR":
        raise ValueError("Expected a stored PNG image")
    width, height = struct.unpack(">II", raw[16:24])
    if not (0 < width <= 8192 and 0 < height <= 8192 and width * height <= 12_000_000):
        raise ValueError("Stored image dimensions exceed the preview limits")
    return raw
