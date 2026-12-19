"""Read-only import of the WiRoad report's three-layout release CSV."""
import csv
import io
import math
import re
from dataclasses import dataclass
from pathlib import Path

from simulation_assistant.fourport_bundles import _read_bundle_file
from simulation_assistant.wpt_stored_study import RECEIVERS

LAYOUTS = ("Circular Baseline", "Circular Overlap", "Square")
_MAX_BYTES = 1024 * 1024
_MAX_CASES = 2_048
_CODE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}")
_REQUIRED = {"layout", "pose", "receiver", "offline_best", "target_met", "status", "native_status",
             "load_W", "AC_efficiency_percent"}


@dataclass(frozen=True)
class WiRoadCase:
    layout: str
    pose: str
    receiver: str
    offline_best: bool
    target_met: bool
    status: str
    native_status: str
    load_w: float | None
    ac_efficiency_pct: float | None
    frequency_hz: float | None


@dataclass(frozen=True)
class WiRoadStudy:
    cases: tuple[WiRoadCase, ...]

    @property
    def selections(self) -> tuple[WiRoadCase, ...]:
        return tuple(case for case in self.cases if case.offline_best)


def _code(row, key):
    value = row[key]
    if _CODE.fullmatch(value) is None:
        raise ValueError(f"{key} must be a non-empty label")
    return value


def _flag(row, key):
    value = row[key].lower()
    if value not in ("true", "false"):
        raise ValueError(f"{key} must be True or False")
    return value == "true"


def _number(row, key):
    value = row.get(key, "")
    if not value:
        return None
    try:
        number = float(value)
    except ValueError:
        raise ValueError(f"{key} must be numeric or blank") from None
    if not math.isfinite(number):
        raise ValueError(f"{key} must be finite")
    return number


def _read_case(row):
    if row["layout"] not in LAYOUTS:
        raise ValueError("unsupported WiRoad layout")
    if row["receiver"] not in RECEIVERS:
        raise ValueError("unsupported receiver")
    return WiRoadCase(row["layout"], _code(row, "pose"), row["receiver"], _flag(row, "offline_best"),
                      _flag(row, "target_met"), _code(row, "status"), _code(row, "native_status"),
                      _number(row, "load_W"), _number(row, "AC_efficiency_percent"), _number(row, "frequency_Hz"))


def load_wiroad_study(path: str | Path) -> WiRoadStudy:
    """Keep report rows and picks as written; do not infer missing cases or acceptance."""
    file = Path(path)
    if file.suffix.lower() != ".csv":
        raise ValueError("Choose a WiRoad CSV file")
    content = _read_bundle_file(file.parent, file.name, _MAX_BYTES)
    try:
        reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig"), newline=""), strict=True)
        fields = reader.fieldnames or ()
        if not _REQUIRED.issubset(fields) or len(fields) != len(set(fields)) or "" in fields:
            raise ValueError("Expected unique WiRoad release CSV columns")
        cases, seen, picks = [], set(), set()
        for row in reader:
            if len(cases) >= _MAX_CASES:
                raise ValueError("WiRoad CSV exceeds the case limit")
            try:
                if None in row or None in row.values():
                    raise ValueError("column count does not match the header")
                case = _read_case(row)
                group = (case.layout, case.pose)
                key = (*group, case.receiver)
                if key in seen:
                    raise ValueError("duplicate receiver in the same layout and pose")
                if case.offline_best:
                    if group in picks:
                        raise ValueError("multiple recorded selections for the same layout and pose")
                    picks.add(group)
                seen.add(key)
                cases.append(case)
            except ValueError as exc:
                raise ValueError(f"CSV line {reader.line_num}: {exc}") from exc
    except (UnicodeDecodeError, csv.Error) as exc:
        raise ValueError("Expected a valid UTF-8 WiRoad release CSV") from exc
    if not cases:
        raise ValueError("The WiRoad CSV contains no cases")
    return WiRoadStudy(tuple(cases))
