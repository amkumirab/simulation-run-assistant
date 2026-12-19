"""Native, offline preview for a declared four-port study bundle."""
import tkinter as tk
from pathlib import Path
from queue import Empty, SimpleQueue
from threading import Thread
from tkinter import filedialog, ttk

from simulation_assistant.fourport_bundles import load_fourport_bundle, verify_fourport_model
from simulation_assistant.geometry_comparison_widgets import table


_UNVERIFIED = "Unverified: declared model checksum only."


def _hash_selected_model(bundle, path, results):
    try:
        verify_fourport_model(bundle, path)
    except ValueError as exc:
        results.put(str(exc))
    else:
        results.put(None)


class FourPortResultsDialog:
    def __init__(self, parent):
        self.bundle = None
        self._poll = None
        self._study_dialog = None
        self._wiroad_dialog = None
        self.window = tk.Toplevel(parent)
        self.window.title("Stored four-port results")
        self.window.geometry("1040x600")
        self.window.minsize(760, 500)
        self.window.transient(parent)
        self.window.bind("<Escape>", lambda _event: self.window.destroy())
        self.window.bind("<Destroy>", self._destroyed)

        self.details = tk.StringVar(master=self.window, value="No matrix loaded.")
        self.model_status = tk.StringVar(master=self.window, value="No model declared.")
        self.status = tk.StringVar(master=self.window, value="Select a folder containing the manifest and raw matrix.")
        body = ttk.Frame(self.window, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="Stored four-port results", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(body, text="Read-only preview | No COMSOL run, circuit replay or FEM validation",
                  style="CardText.TLabel").pack(anchor="w", pady=(4, 8))
        actions = ttk.Frame(body, style="Card.TFrame")
        actions.pack(fill="x")
        open_button = ttk.Button(actions, text="Open bundle folder", style="Primary.TButton",
                                 command=self.open_bundle)
        open_button.pack(side="left")
        self.verify_button = ttk.Button(actions, text="Verify model file", style="Secondary.TButton",
                                        command=self.verify_model, state="disabled")
        self.verify_button.pack(side="left", padx=8)
        ttk.Button(actions, text="Browse stored study", command=self.open_stored_study).pack(side="left")
        ttk.Button(actions, text="Browse WiRoad study", command=self.open_wiroad_study).pack(side="left", padx=8)
        ttk.Button(actions, text="Close", command=self.window.destroy).pack(side="right")
        details = ttk.Label(body, textvariable=self.details, style="CardText.TLabel", justify="left")
        details.pack(anchor="w", pady=(10, 4), fill="x")
        ttk.Label(body, textvariable=self.model_status, style="CardText.TLabel").pack(anchor="w")
        ttk.Label(body, text="Rows and columns use the recorded port order. Impedance in ohms.",
                  style="CardText.TLabel").pack(anchor="w", pady=(8, 2))
        notebook = ttk.Notebook(body)
        notebook.pack(fill="both", expand=True)
        tables = []
        for title in ("Real impedance", "Imaginary impedance"):
            tab = ttk.Frame(notebook, padding=8)
            notebook.add(tab, text=title)
            matrix = table(tab, (("row", 116), *((f"port{i}", 178) for i in range(4))), height=4)
            matrix.heading("row", text="Row / Column")
            for i in range(4):
                matrix.heading(f"port{i}", text="-")
            tables.append(matrix)
        self.tables = tuple(tables)
        feedback = ttk.Label(body, textvariable=self.status, style="CardText.TLabel", justify="left")
        feedback.pack(anchor="w", fill="x", pady=(8, 0))
        body.bind("<Configure>", lambda event: (
            details.configure(wraplength=max(300, event.width - 36)),
            feedback.configure(wraplength=max(300, event.width - 36)),
        ))
        open_button.focus_set()

    def open_stored_study(self):
        from simulation_assistant.wpt_stored_study_ui import StoredStudyDialog

        if self._study_dialog is None or not self._study_dialog.window.winfo_exists():
            self._study_dialog = StoredStudyDialog(self.window)
        else:
            self._study_dialog.window.lift()
        return self._study_dialog

    def open_wiroad_study(self):
        from simulation_assistant.wiroad_study_ui import WiRoadStudyDialog

        if self._wiroad_dialog is None or not self._wiroad_dialog.window.winfo_exists():
            self._wiroad_dialog = WiRoadStudyDialog(self.window)
        else:
            self._wiroad_dialog.window.lift()
        return self._wiroad_dialog

    def open_bundle(self) -> bool:
        folder = filedialog.askdirectory(parent=self.window, title="Open a stored four-port bundle")
        if not folder or not self.window.winfo_exists():
            return False
        try:
            bundle = load_fourport_bundle(Path(folder))
        except ValueError as exc:
            kept = " Previous matrix retained." if self.bundle is not None else ""
            self.status.set(f"Import rejected: {exc}.{kept}")
            return False
        self.bundle = bundle
        self.details.set(
            f"Study: {bundle.study_id}  |  Run: {bundle.run_id}\n"
            f"{bundle.frequency_hz:.15g} Hz  |  {bundle.phasor_convention.upper()} phasors\n"
            f"Matrix SHA-256: {bundle.matrix_sha256}\n"
            f"Declared model SHA-256: {bundle.model_sha256}"
        )
        self.model_status.set(_UNVERIFIED)
        self.status.set("Matrix checksum matched. Stored values displayed without recalculation.")
        for component, matrix in zip(("real", "imag"), self.tables):
            matrix.delete(*matrix.get_children())
            for i, port in enumerate(bundle.ports):
                matrix.heading(f"port{i}", text=port)
            for port, row in zip(bundle.ports, bundle.impedance_ohm):
                matrix.insert("", "end", values=(port, *(repr(getattr(x, component)) for x in row)))
        if self._poll is None:
            self.verify_button.state(["!disabled"])
        return True

    def verify_model(self) -> None:
        if self.bundle is None or self._poll is not None:
            return
        path = filedialog.askopenfilename(parent=self.window, title="Select the matching solved model",
                                          filetypes=[("COMSOL models", "*.mph")])
        if not path or not self.window.winfo_exists():
            return
        bundle, results = self.bundle, SimpleQueue()
        self.verify_button.state(["disabled"])
        self.model_status.set(_UNVERIFIED)
        self.status.set("Checking selected model bytes without opening COMSOL...")
        Thread(target=_hash_selected_model, args=(bundle, path, results), daemon=True).start()
        self._poll = self.window.after(30, self._finish_verification, bundle, results)

    def _finish_verification(self, bundle, results) -> None:
        try:
            error = results.get_nowait()
        except Empty:
            self._poll = self.window.after(30, self._finish_verification, bundle, results)
            return
        self._poll = None
        self.verify_button.state(["!disabled"])
        if self.bundle is not bundle:
            return
        if error is not None:
            self.status.set(f"Model not verified: {error}.")
        else:
            self.model_status.set("Selected MPH checksum matched the declaration.")
            self.status.set("File identity checked. This does not validate the FEM result.")

    def _destroyed(self, event) -> None:
        if event.widget is self.window and self._poll is not None:
            self.window.after_cancel(self._poll)
            self._poll = None
