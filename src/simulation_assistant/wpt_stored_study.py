"""Read the stored three-receiver study tables without solving or ranking."""
import csv
import io
import math
import re
from dataclasses import dataclass
from pathlib import Path

from simulation_assistant.fourport_bundles import _read_bundle_file

OWN_TABLE = "matched_physical_42_states.csv"
SELECTION_TABLE = "matched_physical_best_14.csv"
COMMON_TABLE = "matched_common_tuning_84_states.csv"
METRICS = (
    "load_W", "AC_input_W", "AC_efficiency_percent", "FEM_loss_W",
    "capacitor_ESR_loss_W", "TX_current_rms_A", "RX_current_rms_A", "source_rms_V",
    "active_capacitor_max_rms_V", "open_terminal_max_rms_V",
)
_IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,119}")
_RX = {"RX-left": 1, "RX-center": 2, "RX-right": 3}
_LAYOUTS = ("control", "overlap")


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
class StoredStudy:
    own: tuple[StoredCase, ...]
    selections: tuple[StoredCase, ...]
    common: tuple[StoredCase, ...] | None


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


def load_stored_study(folder: str | Path) -> StoredStudy:
    """Load the stored tables from the selected results folder."""
    root = Path(folder)
    own = _table(root, OWN_TABLE)
    selected = _table(root, SELECTION_TABLE)
    common = _table(root, COMMON_TABLE, common=True) if _optional_exists(root, COMMON_TABLE) else None
    expected = tuple(row for row in own if row.offline_best)
    if (not own or set(selected) != set(expected)
            or len({(row.layout, row.pose) for row in selected}) != len(selected)):
        raise ValueError("Stored selection table disagrees with the recorded cases")
    return StoredStudy(own, selected, common)
