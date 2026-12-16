"""Audit stored Own tuning rows against explicitly selected local evidence."""
import csv
import hashlib
import os
from dataclasses import dataclass
from pathlib import Path

from simulation_assistant.fourport_bundles import _read_bundle_file
from simulation_assistant.wpt_receiver_replay import ReceiverReplay, replay_recorded_receiver, replay_unavailable_reason
from simulation_assistant.wpt_stored_study import METRICS, StoredCase, StoredStudy

_RAW_NAME = "raw_fourport.json"
_MAX_DEPTH = 7
_MAX_ENTRIES = 50_000
_MAX_MATRICES = 2048


@dataclass(frozen=True)
class ReplayAuditRow:
    recorded: StoredCase
    run_id: str | None
    outcome: str
    reason: str
    replay: ReceiverReplay | None = None


@dataclass(frozen=True)
class ReplayAudit:
    rows: tuple[ReplayAuditRow, ...]

    @property
    def selections(self) -> tuple[ReplayAuditRow, ...]:
        return tuple(entry for entry in self.rows if entry.recorded.offline_best)


def _matrix_paths(folder: str | Path, wanted: set[str]) -> dict[str, Path]:
    root = Path(folder).resolve()
    if not root.is_dir():
        raise ValueError("Select an existing evidence folder")
    matches = {}
    entries = matrices = 0
    for directory, subfolders, files in os.walk(root, followlinks=False):
        current = Path(directory)
        entries += len(subfolders) + len(files)
        if entries > _MAX_ENTRIES:
            raise ValueError("Evidence search limit reached; choose a smaller archive folder")
        if len(current.relative_to(root).parts) >= _MAX_DEPTH:
            subfolders.clear()
        else:
            subfolders[:] = sorted(
                name for name in subfolders
                if not (current / name).is_symlink() and (current / name).resolve() == current / name
            )
        if _RAW_NAME not in files:
            continue
        matrices += 1
        if matrices > _MAX_MATRICES:
            raise ValueError("Too many raw matrices; choose a smaller archive folder")
        try:
            content = _read_bundle_file(current, _RAW_NAME, 256 * 1024)
        except ValueError:
            continue
        digest = hashlib.sha256(content).hexdigest()
        if digest in wanted:
            matches.setdefault(digest, current / _RAW_NAME)
        if len(matches) == len(wanted):
            break
    return matches


def audit_own_tuning(study: StoredStudy, folder: str | Path) -> ReplayAudit:
    """Compare eligible Own tuning rows; keep missing evidence visible."""
    wanted = {source.raw_sha256 for row in study.own
              if not replay_unavailable_reason(study, row) and (source := study.source_for(row))}
    paths = _matrix_paths(folder, wanted) if wanted else {}
    rows = []
    for row in study.own:
        source = study.source_for(row)
        run_id = source.run_id if source else None
        reason = replay_unavailable_reason(study, row)
        if reason is None:
            path = paths.get(source.raw_sha256)
            if path is None:
                reason = "No matching raw matrix checksum in the selected archive."
            else:
                try:
                    replay = replay_recorded_receiver(study, row, path)
                except ValueError as exc:
                    reason = str(exc)
                else:
                    outcome = "Match" if replay.matches_recorded is True else (
                        "Different" if replay.matches_recorded is False else "Incomplete"
                    )
                    reason = {"Match": "All recorded fields match the stated tolerance.",
                              "Different": "At least one recorded field differs.",
                              "Incomplete": "At least one reference field is missing."}[outcome]
                    rows.append(ReplayAuditRow(row, run_id, outcome, reason, replay))
                    continue
        rows.append(ReplayAuditRow(row, run_id, "Incomplete", reason))
    return ReplayAudit(tuple(rows))


def save_replay_audit(path: str | Path, report: ReplayAudit) -> None:
    """Write a new CSV; never overwrite existing files or retain source paths."""
    target = Path(path)
    if target.suffix.lower() != ".csv":
        raise ValueError("Choose a CSV filename for the audit")
    with target.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("layout", "pose", "receiver", "recorded_pick", "stored_status",
                         "target_met", "run_id", "outcome", "reason",
                         *(name + "_delta" for name in METRICS)))
        for entry in report.rows:
            row = entry.recorded
            deltas = [diff.delta for diff in entry.replay.differences] if entry.replay else (None,) * len(METRICS)
            writer.writerow((row.layout, row.pose, row.receiver, "yes" if row.offline_best else "no",
                             row.status, "unavailable" if row.status == "unavailable" else
                             ("yes" if row.target_met else "no"), entry.run_id, entry.outcome,
                             entry.reason, *deltas))
