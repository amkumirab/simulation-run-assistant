import csv
import json
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wpt_replay_audit import audit_own_tuning, save_replay_audit
from simulation_assistant.wpt_stored_study import load_stored_study
from test_wpt_receiver_replay import write_replay_fixture
from test_wpt_stored_study import BEST, EVIDENCE, OWN, write_csv


class ReplayAuditTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.tables = self.root / "tables"
        self.tables.mkdir()
        raw = write_replay_fixture(self.tables)
        self.archive = self.root / "archive"
        matrix = self.archive / "archived-run" / "run" / raw.name
        matrix.parent.mkdir(parents=True)
        raw.rename(matrix)
        self.matrix = matrix

    def test_batch_keeps_match_difference_and_missing_rows_in_the_report(self):
        manifest = self.tables / EVIDENCE
        doc = json.loads(manifest.read_bytes())
        baseline = doc["cases"][0]
        row = baseline["rows"][0]
        different = dict(row, pose="nominal", load_W=2.5, offline_best=False)
        missing = dict(row, pose="y_60")
        write_csv(self.tables / OWN, [row, different, missing])
        write_csv(self.tables / BEST, [row, missing])
        doc["cases"].extend((dict(baseline, pose="nominal", rows=[different]),
                             dict(baseline, pose="y_60", rows=[missing], raw_sha256="b"*64)))
        manifest.write_text(json.dumps(doc), encoding="utf-8")
        study = load_stored_study(self.tables)
        report = audit_own_tuning(study, self.archive)
        self.assertEqual([entry.outcome for entry in report.rows], ["Match", "Different", "Incomplete"])
        self.assertEqual([entry.outcome for entry in report.selections], ["Match", "Incomplete"])
        self.assertIn("matrix", report.rows[2].reason.lower())
        report_path = self.root / "report.csv"
        save_replay_audit(report_path, report)
        with report_path.open(encoding="utf-8", newline="") as stream:
            exported = list(csv.DictReader(stream))
        self.assertEqual(len(exported), 3)
        self.assertEqual(exported[0]["recorded_pick"], "yes")
        self.assertEqual(exported[1]["load_W_delta"], "-0.5")
        self.assertEqual(exported[2]["load_W_delta"], "")
        self.assertNotIn(str(self.root), report_path.read_text(encoding="utf-8"))

    def test_changed_matrix_never_substitutes_for_the_recorded_digest(self):
        self.matrix.write_bytes(self.matrix.read_bytes() + b"\n")
        report = audit_own_tuning(load_stored_study(self.tables), self.archive)
        self.assertEqual(report.rows[0].outcome, "Incomplete")
        self.assertIsNone(report.rows[0].replay)

    def test_report_never_overwrites_a_file(self):
        path = self.root / "existing.csv"
        path.write_text("existing", encoding="utf-8")
        report = audit_own_tuning(load_stored_study(self.tables), self.archive)
        with self.assertRaises(FileExistsError):
            save_replay_audit(path, report)
        self.assertEqual(path.read_text(encoding="utf-8"), "existing")
