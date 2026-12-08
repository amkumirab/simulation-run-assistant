import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wpt_stored_study import load_stored_study, read_stored_figure


OWN = "matched_physical_42_states.csv"
BEST = "matched_physical_best_14.csv"
COMMON = "matched_common_tuning_84_states.csv"
EVIDENCE = "presentation_data.json"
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


def write_evidence(folder, rows, common, figure=b""):
    case = dict(layout="control", pose="x_140", fidelity="stored mesh",
                model_sha256="a"*64, raw_sha256="b"*64,
                run=r"C:\private\control_x_140_fine\run", rows=rows,
                best=rows[0], images={"geometry_side.png": r"C:\private\control_x_140_geometry_side.png"})
    (folder / EVIDENCE).write_text(json.dumps({
        "cases": [case], "common": common, "image_provenance": {
            r"images\control_x_140_geometry_side.png": {
                "sha256": hashlib.sha256(figure).hexdigest(), "model_sha256": "a"*64}}}),
        encoding="utf-8")
    return case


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

    def test_missing_optional_tables_are_not_invented(self):
        (self.folder / COMMON).unlink()
        study = load_stored_study(self.folder)
        self.assertIsNone(study.common)
        self.assertIsNone(study.source_for(study.own[0]))
        self.assertEqual(len(study.selections), 1)

    def test_source_links_require_matching_data_and_never_follow_original_path(self):
        write_evidence(self.folder, self.rows, self.common)
        study = load_stored_study(self.folder)
        source = study.source_for(study.own[0])
        self.assertEqual(source.run_id, "control_x_140_fine")
        self.assertEqual(source.raw_sha256, "b"*64)
        self.assertNotIn("private", repr(source))
        self.assertIsNotNone(study.source_for(study.common[-1]))
        doc = json.loads((self.folder / EVIDENCE).read_bytes())
        doc["cases"][0]["rows"][1]["load_W"] = 123
        (self.folder / EVIDENCE).write_text(json.dumps(doc), encoding="utf8")
        study = load_stored_study(self.folder)
        self.assertIsNone(study.source_for(study.own[1]))
        self.assertIsNotNone(study.source_for(study.own[0]))

    def test_figure_checksum_missing_file_and_path_boundary(self):
        from dataclasses import replace
        from base64 import b64decode
        png = b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jCuoAAAAASUVORK5CYII=")
        write_evidence(self.folder, self.rows, self.common, png)
        study = load_stored_study(self.folder)
        figure = study.source_for(study.own[0]).figures[0]
        with self.assertRaisesRegex(ValueError, "image"):
            read_stored_figure(self.folder, figure)
        images = self.folder / "images"
        images.mkdir()
        (images / figure.filename).write_bytes(png)
        self.assertEqual(read_stored_figure(self.folder, figure), png)
        (images / figure.filename).write_bytes(png + b" ")
        with self.assertRaisesRegex(ValueError, "checksum"):
            read_stored_figure(self.folder, figure)
        with self.assertRaisesRegex(ValueError, "filename"):
            read_stored_figure(self.folder, replace(figure, filename="../outside.png"))
