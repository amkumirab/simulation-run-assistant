import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from native_test_support import collect_native_garbage as tearDownModule
from native_test_support import destroy_root
from test_wpt_stored_study import OWN, write_evidence, write_study

try:
    import tkinter as tk
except ImportError:
    tk = None


@unittest.skipIf(tk is None, "Native checks require Tk")
class StoredStudyDesktopTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("Native checks require a display")
        self.addCleanup(destroy_root, self.root)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        from simulation_assistant.desktop import DesktopApp
        app = DesktopApp(self.root, self.folder / "jobs.db", self.folder / "artifacts",
                         self.folder / "profiles.json")
        self.app = app
        self.errors = []
        self.root.report_callback_exception = lambda *error: self.errors.append(error)
        self.dialog = app._open_fourport_results().open_stored_study()

    def load(self, folder=None):
        with patch("tkinter.filedialog.askdirectory", return_value=str(folder or self.folder)):
            return self.dialog.open_study()

    def test_tables_keep_own_selection_and_common_controls_separate(self):
        write_study(self.folder)
        self.assertTrue(self.load())
        dialog = self.dialog
        self.assertEqual(len(dialog.tree.get_children()), 3)
        dialog.mode.set("Recorded selections")
        dialog.refresh()
        iid, = dialog.tree.get_children()
        values = dialog.tree.item(iid, "values")
        self.assertIn("RX-left", values)
        self.assertIn("derated", values)
        dialog.mode.set("Common tuning")
        dialog.controls.set("overlap")
        dialog.refresh()
        self.assertEqual(len(dialog.tree.get_children()), 3)
        dialog.layout.set("overlap")
        dialog.refresh()
        self.assertFalse(dialog.tree.get_children())
        self.assertIn("0 of 6", dialog.summary.get())
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertIsNone(self.app.connection_report)
        self.assertFalse(self.errors)

    def test_failed_or_cancelled_import_preserves_table_and_evidence(self):
        rows, common = write_study(self.folder)
        write_evidence(self.folder, rows, common)
        self.assertTrue(self.load())
        dialog = self.dialog
        first = dialog.tree.get_children()[0]
        dialog.tree.selection_set(first)
        self.root.update()
        self.assertIn("control_x_140_fine", dialog.detail.get("1.0", "end"))
        self.assertNotIn("private", dialog.detail.get("1.0", "end"))
        self.assertFalse(dialog.figure_button.instate(["disabled"]))
        dialog.open_figure()
        self.assertIn("unavailable", dialog.status.get())
        active = dialog.study
        with patch("tkinter.filedialog.askdirectory", return_value=""):
            self.assertFalse(dialog.open_study())
        (self.folder / OWN).unlink()
        self.assertFalse(self.load())
        self.assertIs(dialog.study, active)
        self.assertEqual(len(dialog.tree.get_children()), 3)
        self.assertIn("Previous study retained", dialog.status.get())
        self.assertFalse(self.errors)
