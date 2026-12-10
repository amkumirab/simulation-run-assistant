"""Group stored receivers by exact layout, pose, and tuning source."""
from dataclasses import dataclass

from simulation_assistant.wpt_stored_study import RECEIVERS, StoredCase, StoredStudy


@dataclass(frozen=True)
class ReceiverComparison:
    layout: str
    pose: str
    controls_from: str | None
    receivers: tuple[StoredCase | None, ...]

    @property
    def key(self) -> tuple[str, str, str | None]:
        return self.layout, self.pose, self.controls_from


def receiver_comparisons(study: StoredStudy, *, common: bool = False) -> tuple[ReceiverComparison, ...]:
    """Group one tuning view; missing receiver rows stay empty."""
    groups = {}
    rows = (study.common or ()) if common else study.own
    for row in rows:
        key = (row.layout, row.pose, row.controls_from)
        groups.setdefault(key, {})[row.receiver] = row
    return tuple(
        ReceiverComparison(layout, pose, controls, tuple(members.get(rx) for rx in RECEIVERS))
        for (layout, pose, controls), members in sorted(groups.items())
    )
