import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from native_test_support import collect_native_garbage as tearDownModule
from native_test_support import destroy_root
from test_wpt_stored_study import BEST, COMMON, OWN, write_csv, write_evidence, write_study

try:
    import tkinter as tk
except ImportError:
    tk = None


@unittest.skipIf(tk is None, "Native checks require Tk")
class ReceiverComparisonDesktopTests(unittest.TestCase):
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
        self.browser = self.app._open_fourport_results().open_stored_study()

    def load(self, folder=None):
        with patch("tkinter.filedialog.askdirectory", return_value=str(folder or self.folder)):
            return self.browser.open_study()

    def test_compare_shows_three_columns_and_separate_pick_target_and_evidence(self):
        rows, common = write_study(self.folder)
        write_evidence(self.folder, rows, common)
        self.assertTrue(self.load())
        view = self.browser.open_receiver_comparison()
        self.root.update()
        self.assertEqual([view.tree.heading(name, "text") for name in ("left", "center", "right")],
                         ["RX-left", "RX-center", "RX-right"])
        self.assertEqual(view.tree.item("pick", "values")[1:], ("Yes", "No", "No"))
        self.assertEqual(view.tree.item("target", "values")[1:], ("No", "Yes", "Unavailable"))
        self.assertEqual(view.tree.item("status", "values")[1:], ("Derated", "Target met", "Unavailable"))
        self.assertEqual(view.tree.item("limit", "values")[1:], ("Not recorded",) * 3)
        self.assertEqual(view.tree.item("run", "values")[1], "control_x_140_fine")
        self.assertFalse(self.errors)
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertIsNone(self.app.connection_report)

    def test_selected_common_control_source_seeds_the_matching_comparison(self):
        rows, common = write_study(self.folder)
        common[0]["load_W"] = 25.0
        common[3]["load_W"] = 40.0
        write_csv(self.folder / COMMON, common)
        self.assertTrue(self.load())
        self.browser.mode.set("Common tuning")
        self.browser.controls.set("overlap")
        self.browser.refresh()
        self.browser.tree.selection_set(self.browser.tree.get_children()[0])
        view = self.browser.open_receiver_comparison()
        self.assertEqual(view.mode.get(), "Common tuning")
        self.assertEqual(view.current.controls_from, "overlap")
        self.assertEqual(view.tree.item("load_W", "values")[1], "40.0")
        view.mode.set("Own tuning")
        view.change_mode()
        self.assertIsNone(view.current.controls_from)
        self.assertEqual(view.tree.item("load_W", "values")[1], "1.25")
        self.assertFalse(self.errors)

    def test_missing_data_and_failed_reload_do_not_substitute_other_results(self):
        self.assertIsNone(self.browser.open_receiver_comparison())
        rows, _ = write_study(self.folder)
        write_csv(self.folder / OWN, rows[:2])
        (self.folder / COMMON).unlink()
        self.assertTrue(self.load())
        view = self.browser.open_receiver_comparison()
        self.assertEqual(view.tree.item("status", "values")[-1], "No stored row")
        self.assertEqual(view.tree.item("load_W", "values")[-1], "Not recorded")
        view.mode.set("Common tuning")
        view.change_mode()
        self.assertIsNone(view.current)
        self.assertIn("unavailable", view.summary.get().lower())
        self.assertFalse(view.tree.get_children())
        self.assertFalse(self.load(self.folder / "not-a-study"))
        self.assertTrue(view.window.winfo_exists())
        write_study(self.folder)
        self.assertTrue(self.load())
        self.assertFalse(view.window.winfo_exists())
        self.assertFalse(self.errors)

    def test_comparison_honors_a_browser_pose_filter_without_a_selected_row(self):
        rows, _ = write_study(self.folder)
        other_pose = [dict(row, pose="nominal") for row in rows]
        write_csv(self.folder / OWN, other_pose + rows)
        write_csv(self.folder / BEST, [other_pose[0], rows[0]])
        self.assertTrue(self.load())
        self.browser.pose.set("x_140")
        self.browser.refresh()
        view = self.browser.open_receiver_comparison()
        self.assertEqual(view.current.pose, "x_140")
        self.assertFalse(self.errors)
