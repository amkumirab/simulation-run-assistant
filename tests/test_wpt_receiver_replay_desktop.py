import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from native_test_support import collect_native_garbage as tearDownModule
from native_test_support import destroy_root
from test_wpt_receiver_replay import write_replay_fixture

try:
    import tkinter as tk
except ImportError:
    tk = None


@unittest.skipIf(tk is None, "Native checks require Tk")
class ReceiverReplayDesktopTests(unittest.TestCase):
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

    def open_comparison(self, **fixture_options):
        raw = write_replay_fixture(self.folder, **fixture_options)
        browser = self.app._open_fourport_results().open_stored_study()
        with patch("tkinter.filedialog.askdirectory", return_value=str(self.folder)):
            self.assertTrue(browser.open_study())
        return browser.open_receiver_comparison(), raw

    def test_explicit_replay_displays_stored_vs_calculated_without_running_solver_job(self):
        view, raw = self.open_comparison()
        self.assertIsNone(view.replay_dialog)
        self.assertFalse(view.replay_button.instate(["disabled"]))
        with patch("tkinter.filedialog.askopenfilename", return_value=str(raw)):
            view.replay_button.invoke()
        self.root.update()
        dialog = view.replay_dialog
        self.assertIn("Match", dialog.verdict.get())
        self.assertEqual(dialog.result_table.item("source_rms_V", "values")[1:3], ("4", "4"))
        self.assertIn("RX-center", dialog.open_ports.get())
        self.assertEqual(view.tree.item("status", "values")[1], "Derated")
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertIsNone(self.app.connection_report)
        self.assertFalse(self.errors)

    def test_cancel_checksum_failure_and_unsupported_mode_do_not_replace_results(self):
        view, raw = self.open_comparison()
        with patch("tkinter.filedialog.askopenfilename", return_value=""):
            self.assertFalse(view.replay_selected())
        self.assertIsNone(view.replay_dialog)
        with patch("tkinter.filedialog.askopenfilename", return_value=str(raw)):
            self.assertTrue(view.replay_selected())
        previous = view.replay_dialog
        raw.write_bytes(raw.read_bytes() + b"\n")
        with patch("tkinter.filedialog.askopenfilename", return_value=str(raw)):
            self.assertFalse(view.replay_selected())
        self.assertIs(view.replay_dialog, previous)
        self.assertIn("checksum", view.replay_status.get())
        view.mode.set("Common tuning")
        view.change_mode()
        self.assertTrue(view.replay_button.instate(["disabled"]))
        self.assertFalse(self.errors)

    def test_batch_preview_and_export_do_not_modify_the_study(self):
        view, _ = self.open_comparison()
        with patch("tkinter.filedialog.askdirectory", return_value=str(self.folder)):
            self.assertTrue(view.open_replay_audit())
        audit = view.audit_dialog
        deadline = time.monotonic() + 5
        while audit.report is None and time.monotonic() < deadline:
            self.root.update()
            time.sleep(0.01)
        self.assertIn("1 match", audit.summary.get())
        self.assertEqual(len(audit.report.selections), 1)
        report_path = self.folder / "result.csv"
        with patch("tkinter.filedialog.asksaveasfilename", return_value=str(report_path)):
            self.assertTrue(audit.save_csv())
        self.assertIn("control,x_140,RX-left,yes,derated,no", report_path.read_text(encoding="utf-8"))
        self.assertEqual(view.tree.item("status", "values")[1], "Derated")
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertFalse(self.errors)
