import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from native_test_support import destroy_root
from native_test_support import collect_native_garbage as tearDownModule
from test_fourport_bundles import MODEL_BYTES, write_bundle

try:
    import tkinter as tk
    from tkinter import ttk
except ImportError:
    tk = None


def find_button(widget, text):
    if isinstance(widget, ttk.Button) and widget.cget("text") == text:
        return widget
    for child in widget.winfo_children():
        match = find_button(child, text)
        if match is not None:
            return match
    return None


@unittest.skipIf(tk is None, "Native checks require Tk")
class FourPortDesktopTests(unittest.TestCase):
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
        self.app = DesktopApp(self.root, self.folder / "jobs.db", self.folder / "artifacts",
                              self.folder / "profiles.json")
        self.errors = []
        self.root.report_callback_exception = lambda *error: self.errors.append(error)

    def open(self):
        self.dialog = self.app._open_fourport_results()
        self.root.update()
        return self.dialog

    def load(self, dialog):
        with patch("tkinter.filedialog.askdirectory", return_value=str(self.folder)):
            self.assertTrue(dialog.open_bundle())

    def wait_for_verification(self, dialog):
        deadline = time.monotonic() + 5
        while dialog.verify_button.instate(["disabled"]) and time.monotonic() < deadline:
            self.root.update()
            time.sleep(0.01)
        self.assertFalse(dialog.verify_button.instate(["disabled"]))

    def test_toolbar_opens_an_empty_read_only_window_without_queue_changes(self):
        button = find_button(self.root, "Four-port results")
        self.assertIsNotNone(button)
        button.invoke()
        self.root.update()
        window = next(w for w in self.root.winfo_children()
                      if isinstance(w, tk.Toplevel) and w.title() == "Stored four-port results")
        self.assertIsNotNone(find_button(window, "Open bundle folder"))
        self.assertTrue(find_button(window, "Verify model file").instate(["disabled"]))
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertIsNone(self.app.connection_report)
        self.assertFalse(self.errors)

    def test_matrix_preserves_port_order_and_previous_data_after_rejection_or_cancel(self):
        ports = ["RX-left", "TX", "RX-right", "RX-center"]
        write_bundle(self.folder, raw_edits={"ports": ports})
        dialog = self.open()
        self.load(dialog)
        accepted = dialog.bundle
        real = dialog.tables[0]
        imag = dialog.tables[1]
        self.assertEqual(real.heading("port2")["text"], "RX-right")
        self.assertEqual(real.item(real.get_children()[1], "values"), ("TX", "4.0", "5.0", "6.0", "7.0"))
        self.assertEqual(imag.item(imag.get_children()[1], "values")[-1], "-4e-05")
        self.assertIn("Unverified", dialog.model_status.get())
        for selected in ("", str(self.folder / "missing")):
            with patch("tkinter.filedialog.askdirectory", return_value=selected):
                self.assertFalse(dialog.open_bundle())
            self.assertIs(dialog.bundle, accepted)
            self.assertEqual(len(real.get_children()), 4)
        self.assertIn("Previous matrix retained", dialog.status.get())
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertFalse(self.errors)

    def test_model_matching_is_optional_and_does_not_follow_bundle_paths(self):
        write_bundle(self.folder)
        dialog = self.open()
        self.load(dialog)
        model = self.folder / "chosen.mph"
        model.write_bytes(MODEL_BYTES)
        for expected in ("Selected MPH checksum matched", "Unverified"):
            with patch("tkinter.filedialog.askopenfilename", return_value=str(model)):
                dialog.verify_model()
            self.wait_for_verification(dialog)
            self.assertIn(expected, dialog.model_status.get())
            model.write_bytes(b"unrelated bytes")
        self.assertIn("does not match", dialog.status.get())
        self.assertEqual(self.app.store.page_jobs().total, 0)
        self.assertFalse(self.errors)

    def test_late_model_match_does_not_apply_to_a_newly_loaded_bundle(self):
        write_bundle(self.folder)
        dialog = self.open()
        self.load(dialog)
        completed = threading.Event()
        try:
            with (patch("tkinter.filedialog.askopenfilename", return_value="selected.mph"),
                  patch("simulation_assistant.fourport_ui.verify_fourport_model",
                        side_effect=lambda *_: completed.wait(5))):
                dialog.verify_model()
                write_bundle(self.folder, manifest_edits={"run_id": "case-2"})
                self.load(dialog)
                completed.set()
                self.wait_for_verification(dialog)
        finally:
            completed.set()
        self.assertEqual(dialog.bundle.run_id, "case-2")
        self.assertIn("Unverified", dialog.model_status.get())
        self.assertFalse(self.errors)
