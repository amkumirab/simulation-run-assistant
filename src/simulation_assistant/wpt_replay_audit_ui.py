"""Review and export an explicitly requested Own tuning replay audit."""
import tkinter as tk
from queue import Empty, SimpleQueue
from threading import Thread
from tkinter import filedialog, ttk

from simulation_assistant.geometry_comparison_widgets import table
from simulation_assistant.wpt_receiver_replay_ui import ReceiverReplayDialog
from simulation_assistant.wpt_replay_audit import audit_own_tuning, save_replay_audit


class ReplayAuditDialog:
    def __init__(self, parent, study, archive, labels):
        self.report = None
        self.study, self.labels = study, labels
        self.detail = None
        self.visible = ()
        self.pending = None
        self.results = SimpleQueue()
        win = self.window = tk.Toplevel(parent)
        win.title("Own tuning replay audit")
        win.geometry("1100x610")
        win.minsize(820, 470)
        win.transient(parent)
        win.bind("<Escape>", lambda _event: win.destroy())
        win.bind("<Destroy>", self._destroyed)
        self.summary = tk.StringVar(win, "Checking the selected local archive by matrix checksum...")
        self.status = tk.StringVar(win)
        self.only_picks = tk.BooleanVar(win, False)
        body = ttk.Frame(win, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="Own tuning replay audit", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(body, text="Recorded selections are checked, not recomputed. FEM status is unchanged.",
                  style="CardText.TLabel").pack(anchor="w", pady=5)
        ttk.Label(body, textvariable=self.summary, style="CardText.TLabel").pack(anchor="w")
        actions = ttk.Frame(body)
        actions.pack(fill="x", pady=6)
        ttk.Checkbutton(actions, text="Recorded selections only", variable=self.only_picks,
                        command=self.render).pack(side="left")
        self.save_button = ttk.Button(actions, text="Save full CSV", command=self.save_csv, state="disabled")
        self.save_button.pack(side="left", padx=8)
        self.detail_button = ttk.Button(actions, text="View comparison", command=self.open_detail, state="disabled")
        self.detail_button.pack(side="left")
        ttk.Button(actions, text="Close", command=win.destroy).pack(side="right")
        host = ttk.Frame(body)
        host.pack(fill="both", expand=True)
        self.tree = table(host, (("layout", 86), ("pose", 105), ("receiver", 105), ("pick", 85),
                                 ("outcome", 114), ("quantity", 495)), height=12)
        self.tree.heading("pick", text="Recorded pick")
        self.tree.heading("quantity", text="Reason")
        self.tree.bind("<<TreeviewSelect>>", self._selection_changed)
        ttk.Label(body, textvariable=self.status, style="CardText.TLabel").pack(anchor="w")

        def worker(results):
            try:
                results.put(audit_own_tuning(study, archive))
            except (OSError, ValueError, RuntimeError) as exc:
                results.put(exc)

        Thread(target=worker, args=(self.results,), daemon=True).start()
        self.pending = win.after(50, self._poll)

    def _poll(self):
        self.pending = None
        try:
            result = self.results.get_nowait()
        except Empty:
            self.pending = self.window.after(50, self._poll)
            return
        if isinstance(result, Exception):
            self.summary.set(f"Audit unavailable: {result}")
            return
        self.report = result
        self.save_button.state(["!disabled"])
        self.render()

    def render(self):
        if self.report is None:
            return
        rows, picks = self.report.rows, self.report.selections
        self.visible = picks if self.only_picks.get() else rows
        self.tree.delete(*self.tree.get_children())
        for i, entry in enumerate(self.visible):
            row = entry.recorded
            self.tree.insert("", "end", iid=str(i), values=(row.layout, row.pose, row.receiver,
                "Yes" if row.offline_best else "No", entry.outcome, entry.reason))
        self._selection_changed()
        cases = ", ".join(f"{sum(row.outcome == state for row in rows)} {state.lower()}"
                          for state in ("Match", "Different", "Incomplete"))
        matched_picks = sum(row.outcome == "Match" for row in picks)
        self.summary.set(f"{len(rows)} cases: {cases} | Recorded selections: {matched_picks}/{len(picks)} match")

    def _selected(self):
        selected = self.tree.selection()
        return self.visible[int(selected[0])] if selected else None

    def _selection_changed(self, _event=None):
        entry = self._selected()
        self.detail_button.state(["!disabled" if entry and entry.replay else "disabled"])

    def open_detail(self):
        entry = self._selected()
        if entry and entry.replay:
            if self.detail is not None and self.detail.window.winfo_exists():
                self.detail.window.destroy()
            self.detail = ReceiverReplayDialog(self.window, entry.replay, self.labels,
                                               self.study.source_for(entry.recorded))

    def save_csv(self) -> bool:
        if self.report is None:
            return False
        path = filedialog.asksaveasfilename(parent=self.window, title="Save a new replay audit CSV",
                                          defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if not path or not self.window.winfo_exists():
            return False
        try:
            save_replay_audit(path, self.report)
        except (OSError, ValueError) as exc:
            self.status.set(f"Report not saved: {exc}")
            return False
        self.status.set("Saved all cases and recorded selection flags.")
        return True

    def _destroyed(self, event):
        if event.widget is self.window and self.pending is not None:
            self.window.after_cancel(self.pending)
            self.pending = None
