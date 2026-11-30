"""Read-only preview of one stored WPT impedance matrix, not FEM validation."""
import hashlib
import json
import math
import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

from simulation_assistant.model_briefs import _object

_PORTS = frozenset(("TX", "RX-left", "RX-center", "RX-right"))
_MANIFEST = "fourport_manifest.json"
_MATRIX = "raw_fourport.json"
_FIELDS = {"schema", "study_id", "run_id", "ports", "frequency_hz",
           "impedance_unit", "phasor_convention", "matrix_sha256", "model_sha256"}
_LEGACY_PEAK = "FEM peak, Pavg=0.5 Re(V conj(I)); external circuit RMS"


@dataclass(frozen=True)
class FourPortBundle:
    """A checked matrix with declared (not independently authenticated) metadata."""

    study_id: str
    run_id: str
    ports: tuple[str, ...]
    frequency_hz: float
    phasor_convention: str
    matrix_sha256: str
    model_sha256: str
    impedance_ohm: tuple[tuple[complex, ...], ...]


def _require_regular(path: Path) -> os.stat_result:
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode):
        raise ValueError(f"{path.suffix or 'Selected'} input must be a regular file, not a link")
    return info


def _read_bundle_file(folder: Path, name: str, limit: int) -> bytes:
    path = folder / name
    try:
        before = _require_regular(path)
        with path.open("rb") as stream:
            if not os.path.samestat(before, os.fstat(stream.fileno())):
                raise ValueError("File changed before reading")
            data = stream.read(limit + 1)
    except (OSError, ValueError) as exc:
        if isinstance(exc, OSError):
            raise ValueError(f"Cannot read {name} from the selected folder") from exc
        raise ValueError(f"{name}: {exc}") from exc
    if len(data) > limit:
        raise ValueError(f"{name} exceeds the size limit")
    return data


def _reject_constant(_value: str) -> None:
    raise ValueError("Non-finite JSON constant")


def _json_object(content: bytes, name: str) -> dict:
    try:
        document = json.loads(content.decode("utf8"), object_pairs_hook=_object,
                              parse_constant=_reject_constant)
        if not isinstance(document, dict):
            raise ValueError("Object required")
    except (ValueError, RecursionError) as exc:
        raise ValueError(f"{name} must be a valid UTF-8 JSON object with unique keys") from exc
    return document


def _identifier(value: object, label: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,119}", value):
        raise ValueError(f"Invalid {label}: use a short identifier, not a path")
    return value


def _digest(value: object, label: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError(f"{label} must be a lowercase SHA-256 digest")
    return value


def _port_order(value: object) -> tuple[str, ...]:
    if (not isinstance(value, list) or len(value) != 4
            or any(not isinstance(name, str) for name in value) or set(value) != _PORTS):
        raise ValueError("Port order must name TX, RX-left, RX-center and RX-right exactly once")
    return tuple(value)


def _number(value: object, label: str) -> float:
    if type(value) in (int, float):
        try:
            number = float(value)
        except OverflowError:
            pass
        else:
            if math.isfinite(number):
                return number
    raise ValueError(f"{label} must contain finite JSON numbers")


def _matrix(value: object, label: str) -> tuple[tuple[float, ...], ...]:
    if (not isinstance(value, list) or len(value) != 4
            or any(not isinstance(row, list) or len(row) != 4 for row in value)):
        raise ValueError(f"{label} must be a 4x4 matrix")
    return tuple(tuple(_number(cell, label) for cell in row) for row in value)


def load_fourport_bundle(folder: str | Path) -> FourPortBundle:
    """Read a selected folder; reject incomplete or inconsistent bundles with ValueError."""
    directory = Path(folder)
    manifest = _json_object(_read_bundle_file(directory, _MANIFEST, 16 * 1024), _MANIFEST)
    if set(manifest) != _FIELDS or manifest["schema"] != "wpt.fourport-bundle.v1":
        raise ValueError("Expected a complete wpt.fourport-bundle.v1 manifest")
    study = _identifier(manifest["study_id"], "study ID")
    run = _identifier(manifest["run_id"], "run ID")
    ports = _port_order(manifest["ports"])
    frequency = _number(manifest["frequency_hz"], "Frequency")
    convention = manifest["phasor_convention"]
    if frequency <= 0 or manifest["impedance_unit"] != "ohm" or convention not in ("peak", "rms"):
        raise ValueError("Expected positive Hz, ohm impedance and an explicit peak or rms convention")
    matrix_sha = _digest(manifest["matrix_sha256"], "Matrix checksum")
    model_sha = _digest(manifest["model_sha256"], "Declared model checksum")
    content = _read_bundle_file(directory, _MATRIX, 256 * 1024)
    if hashlib.sha256(content).hexdigest() != matrix_sha:
        raise ValueError("Matrix checksum does not match raw_fourport.json")
    raw = _json_object(content, _MATRIX)
    if raw.get("schema") != "wpt.fourport.v1":
        raise ValueError("Unsupported raw four-port schema")
    if _port_order(raw.get("ports")) != ports:
        raise ValueError("Matrix port order disagrees with the manifest")
    if _number(raw.get("frequency_Hz"), "Matrix frequency") != frequency:
        raise ValueError("Matrix frequency disagrees with the manifest")
    raw_convention = raw.get("phasors")
    if ("peak" if raw_convention == _LEGACY_PEAK else raw_convention) != convention:
        raise ValueError("Matrix phasor convention disagrees with the manifest")
    real = _matrix(raw.get("z_real_ohm"), "Real impedance")
    imag = _matrix(raw.get("z_imag_ohm"), "Imaginary impedance")
    impedance = tuple(tuple(complex(a, b) for a, b in zip(r, i)) for r, i in zip(real, imag))
    return FourPortBundle(study, run, ports, frequency, convention, matrix_sha, model_sha, impedance)


def verify_fourport_model(bundle: FourPortBundle, path: str | Path) -> None:
    """Check an explicitly selected MPH's bytes against the declared model digest."""
    model = Path(path)
    if model.suffix.lower() != ".mph":
        raise ValueError("Select an MPH model file for the identity check")
    digest = hashlib.sha256()
    try:
        before = _require_regular(model)
        with model.open("rb") as stream:
            if not os.path.samestat(before, os.fstat(stream.fileno())):
                raise ValueError("Selected model changed before hashing")
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
            after = os.fstat(stream.fileno())
        current = model.lstat()
    except OSError as exc:
        raise ValueError("Cannot read the selected MPH model") from exc
    if (not os.path.samestat(before, current)
            or (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns)
            or (after.st_size, after.st_mtime_ns) != (current.st_size, current.st_mtime_ns)):
        raise ValueError("Selected model changed during hashing")
    if digest.hexdigest() != bundle.model_sha256:
        raise ValueError("Selected model checksum does not match the declared model")
