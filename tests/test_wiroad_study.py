import csv
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wiroad_study import load_wiroad_study


FIELDS = ("layout", "pose", "receiver", "offline_best", "target_met", "status", "native_status",
          "load_W", "AC_efficiency_percent", "frequency_Hz")
PICK = ("Circular Overlap", "x_140", "RX-left", "True", "False", "derated",
        "screening_passed_basic_QA", "120.125", "12.5", "85000")
OTHER = ("Circular Overlap", "x_140", "RX-center", "False", "True", "target_met",
         "solved", "200", "25", "85000")


def write_wiroad_table(path, rows=(PICK, OTHER), fields=FIELDS):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(fields)
        writer.writerows(rows)
    return path


class WiRoadStudyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "three_layout_states.csv"

    def test_import_preserves_report_order_and_recorded_flags(self):
        write_wiroad_table(self.path)
        before = self.path.read_bytes()
        study = load_wiroad_study(self.path)
        self.assertEqual(tuple(row.receiver for row in study.cases), ("RX-left", "RX-center"))
        pick, other = study.cases
        self.assertEqual(study.selections, (pick,))
        self.assertFalse(pick.target_met)
        self.assertTrue(other.target_met)
        self.assertEqual(pick.native_status, "screening_passed_basic_QA")
        self.assertEqual(pick.status, "derated")
        self.assertEqual(pick.load_w, 120.125)
        self.assertEqual(pick.ac_efficiency_pct, 12.5)
        self.assertEqual(pick.frequency_hz, 85000)
        self.assertEqual(self.path.read_bytes(), before)

    def test_incomplete_group_and_blank_metrics_do_not_infer_values_or_choices(self):
        row = (*OTHER[:7], "", "", "")
        study = load_wiroad_study(write_wiroad_table(self.path, (row,)))
        self.assertEqual(study.selections, ())
        self.assertIsNone(study.cases[0].load_w)
        self.assertIsNone(study.cases[0].ac_efficiency_pct)
        self.assertIsNone(study.cases[0].frequency_hz)

    def test_rejects_duplicate_case_and_contradictory_recorded_picks(self):
        for rows, reason in (((PICK, PICK), "duplicate receiver"),
                             ((PICK, (*OTHER[:3], "True", *OTHER[4:])), "multiple recorded selections")):
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                load_wiroad_study(write_wiroad_table(self.path, rows))

    def test_rejects_unknown_labels_invalid_flags_and_nonfinite_metrics(self):
        for index, value, reason in ((0, "Other layout", "layout"), (2, "TX", "receiver"),
                                     (3, "Maybe", "offline_best"), (4, "", "target_met"),
                                     (6, "", "native_status"), (7, "nan", "load_W")):
            with self.subTest(field=FIELDS[index]), self.assertRaisesRegex(ValueError, reason):
                row = (*PICK[:index], value, *PICK[index + 1:])
                load_wiroad_study(write_wiroad_table(self.path, (row,)))

    def test_rejects_unrelated_or_malformed_csv_and_limits_input_size(self):
        for fields, rows in ((FIELDS[:-2], (PICK[:-2],)), ((*FIELDS, FIELDS[2]), ((*PICK, PICK[2]),)),
                             (FIELDS, ()), (FIELDS, (PICK[:-1],))):
            with self.subTest(fields=fields, rows=rows), self.assertRaises(ValueError):
                load_wiroad_study(write_wiroad_table(self.path, rows, fields))
        self.path.write_bytes(b"x" * (1024 * 1024 + 1))
        with self.assertRaisesRegex(ValueError, "size limit"):
            load_wiroad_study(self.path)
