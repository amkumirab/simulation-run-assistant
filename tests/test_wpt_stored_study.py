import csv
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wpt_stored_study import load_stored_study


OWN = "matched_physical_42_states.csv"
BEST = "matched_physical_best_14.csv"
COMMON = "matched_common_tuning_84_states.csv"
METRICS = (
    "load_W", "AC_input_W", "AC_efficiency_percent", "FEM_loss_W",
    "capacitor_ESR_loss_W", "TX_current_rms_A", "RX_current_rms_A", "source_rms_V",
    "active_capacitor_max_rms_V", "open_terminal_max_rms_V",
)


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def write_study(folder):
    rows = []
    for receiver, selected, status in (
        ("RX-left", True, "derated"),
        ("RX-center", False, "target_met"),
        ("RX-right", False, "unavailable"),
    ):
        row = dict(layout="control", pose="x_140", fidelity="stored mesh", receiver=receiver,
                   offline_best=selected, target_met=status == "target_met", status=status)
        row.update({name: (1.25 if status != "unavailable" else None) for name in METRICS})
        rows.append(row)
    write_csv(folder / OWN, rows)
    write_csv(folder / BEST, rows[:1])
    common = [dict({key: value for key, value in row.items() if key != "fidelity"},
                   controls_from=controls) for controls in ("control", "overlap") for row in rows]
    write_csv(folder / COMMON, common)
    return rows, common


class StoredStudyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.rows, self.common = write_study(self.folder)

    def test_keeps_recorded_selection_when_another_receiver_met_target(self):
        study = load_stored_study(self.folder)
        self.assertEqual(len(study.own), 3)
        self.assertEqual(len(study.selections), 1)
        self.assertEqual(len(study.common), 6)
        self.assertEqual(study.selections[0].receiver, "RX-left")
        self.assertFalse(study.selections[0].target_met)
        self.assertTrue(study.own[1].target_met)
        self.assertIsNone(study.own[2].metrics[0])
        self.assertEqual(study.own[2].status, "unavailable")

    def test_tampered_selection_or_duplicate_case_is_rejected(self):
        broken = dict(self.rows[0], load_W=2.5)
        write_csv(self.folder / BEST, [broken])
        with self.assertRaisesRegex(ValueError, "selection"):
            load_stored_study(self.folder)
        write_csv(self.folder / BEST, self.rows[:1])
        write_csv(self.folder / OWN, [*self.rows, self.rows[0]])
        with self.assertRaisesRegex(ValueError, "uplicate"):
            load_stored_study(self.folder)

    def test_rejects_nonfinite_values_and_missing_required_tables(self):
        write_csv(self.folder / OWN, [dict(self.rows[0], load_W=float("nan")), *self.rows[1:]])
        with self.assertRaisesRegex(ValueError, "finite"):
            load_stored_study(self.folder)
        (self.folder / OWN).unlink()
        with self.assertRaisesRegex(ValueError, OWN):
            load_stored_study(self.folder)

    def test_missing_optional_common_table_is_not_invented(self):
        (self.folder / COMMON).unlink()
        study = load_stored_study(self.folder)
        self.assertIsNone(study.common)
        self.assertEqual(len(study.selections), 1)
