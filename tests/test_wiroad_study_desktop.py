import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from native_test_support import collect_native_garbage as tearDownModule
from native_test_support import destroy_root
from test_fourport_desktop import find_button
from test_wiroad_study import OTHER, PICK, write_wiroad_table
from test_wpt_stored_study import write_study

try:
    import tkinter as tk
except ImportError:
    tk = None


@unittest.skipIf(tk is None, "Native checks require Tk")
class WiRoadStudyDesktopTests(unittest.TestCase):
    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("Native checks require a display")
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(destroy_root, self.root)
        self.folder = Path(temp.name)
        from simulation_assistant.desktop import DesktopApp

        self.app = DesktopApp(self.root, self.folder / "jobs.db", self.folder / "artifacts",
                              self.folder / "profiles.json")
        self.errors = []
        self.root.report_callback_exception = lambda *error: self.errors.append(error)
        self.fourport = self.app._open_fourport_results()
        button = find_button(self.fourport.window, "Browse WiRoad study")
        self.assertIsNotNone(button)
        button.invoke()
        self.dialog = self.fourport.open_wiroad_study()
        self.file = self.folder / "three_layout_states.csv"

    def load(self, selected):
        with patch("tkinter.filedialog.askopenfilename", return_value=str(selected)):
            return self.dialog.open_table()

    def test_view_and_filters_preserve_the_recorded_pick_and_status(self):
        extra = ("Square", "nominal", "RX-right", *OTHER[3:])
        self.assertTrue(self.load(write_wiroad_table(self.file, (PICK, OTHER, extra))))
        dialog = self.dialog
        self.assertEqual(len(dialog.tree.get_children()), 3)
        dialog.only_picks.set(True)
        dialog.refresh()
        first, = dialog.tree.get_children()
        self.assertEqual(dialog.tree.set(first, "receiver"), "RX-left")
        self.assertEqual(dialog.tree.set(first, "target"), "No")
        self.assertEqual(dialog.tree.set(first, "native"), "screening_passed_basic_QA")
        self.assertEqual(dialog.tree.set(first, "status"), "derated")
        dialog.tree.selection_set(first)
        self.root.update()
        self.assertIn("120.125 W", dialog.detail.get("1.0", "end"))

        dialog.only_picks.set(False)
        dialog.layout.set("Square")
        dialog.pose.set("nominal")
        dialog.receiver.set("RX-right")
        dialog.refresh()
        second, = dialog.tree.get_children()
        self.assertEqual(dialog.tree.set(second, "native"), "solved")
        self.assertEqual(dialog.tree.set(second, "target"), "Yes")
        dialog.receiver.set("RX-left")
        dialog.refresh()
        self.assertIn("No rows match", dialog.status.get())
        self.assertFalse(self.errors)

    def test_cancel_or_rejected_import_keeps_current_view_and_legacy_browser(self):
        self.assertTrue(self.load(write_wiroad_table(self.file)))
        accepted = self.dialog.study
        self.assertFalse(self.load(""))
        malformed = self.folder / "invalid.csv"
        malformed.write_text("invalid,header\n", encoding="utf-8")
        self.assertFalse(self.load(malformed))
        self.assertIs(self.dialog.study, accepted)
        self.assertEqual(len(self.dialog.tree.get_children()), 2)
        self.assertIn("Previous table retained", self.dialog.status.get())

        write_study(self.folder)
        legacy = self.fourport.open_stored_study()
        with patch("tkinter.filedialog.askdirectory", return_value=str(self.folder)):
            self.assertTrue(legacy.open_study())
        self.assertEqual(len(legacy.tree.get_children()), 3)
        self.assertIs(self.dialog.study, accepted)
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertIsNone(self.app.connection_report)
        self.assertFalse(self.errors)
