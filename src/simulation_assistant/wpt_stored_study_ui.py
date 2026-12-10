"""Read-only desktop browser for recorded WPT study tables."""
import tkinter as tk
from base64 import b64encode
from pathlib import Path
from tkinter import filedialog, ttk

from simulation_assistant.geometry_comparison_widgets import table
from simulation_assistant.sensor_field_ui import set_text
from simulation_assistant.sensor_field_widgets import text_panel
from simulation_assistant.wpt_stored_study import METRICS, load_stored_study, read_stored_figure


_MODES = ("Own tuning", "Recorded selections", "Common tuning")
_ALL = "All"


def _number(value):
    return "Not recorded" if value is None else repr(value)


class StoredStudyDialog:
    def __init__(self, parent):
        self.study, self.folder = None, None
        self.visible = ()
        self.figures = ()
        self.figure_window = None
        self.comparison = None
        win = self.window = tk.Toplevel(parent)
        win.title("Stored WPT study")
        win.geometry("1100x720")
        win.minsize(800, 570)
        win.transient(parent)
        win.bind("<Escape>", lambda _event: win.destroy())
        self.mode = tk.StringVar(win, _MODES[0])
        self.layout, self.pose, self.controls = (tk.StringVar(win, _ALL) for _ in range(3))
        self.figure = tk.StringVar(win)
        self.summary = tk.StringVar(win, "No study loaded.")
        self.status = tk.StringVar(win, "Choose the folder containing the stored results tables.")

        body = ttk.Frame(win, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="Stored WPT study", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(body, text="Recorded results only | No solve, reranking or FEM acceptance",
                  style="CardText.TLabel").pack(anchor="w", pady=(4, 8))
        actions = ttk.Frame(body)
        actions.pack(fill="x")
        opener = ttk.Button(actions, text="Open results folder", style="Primary.TButton", command=self.open_study)
        opener.pack(side="left")
        self.compare_button = ttk.Button(actions, text="Compare receivers", command=self.open_receiver_comparison,
                                         state="disabled")
        self.compare_button.pack(side="left", padx=8)
        ttk.Button(actions, text="Close", command=win.destroy).pack(side="right")
        filters = ttk.Frame(body)
        filters.pack(fill="x", pady=8)
        self._filter(filters, "View", self.mode, _MODES, 20)
        self._filter(filters, "Layout", self.layout, (_ALL, "control", "overlap"), 9)
        self.pose_box = self._filter(filters, "Pose", self.pose, (_ALL,), 13)
        self.controls_box = self._filter(filters, "Controls from", self.controls, (_ALL, "control", "overlap"), 9)
        self.controls_box.configure(state="disabled")
        ttk.Label(body, textvariable=self.summary, style="CardText.TLabel").pack(anchor="w")
        host = ttk.Frame(body)
        host.pack(fill="both", expand=True)
        self.tree = table(host, (("layout", 86), ("pose", 120), ("rx", 94),
                                  ("controls", 114), ("status", 108), ("power", 125),
                                  ("efficiency", 118), ("selection", 99)), height=6)
        for key, title in (("controls", "Controls from"), ("power", "Load (W)"),
                           ("efficiency", "AC efficiency (%)"), ("selection", "Recorded pick")):
            self.tree.heading(key, text=title)
        self.tree.bind("<<TreeviewSelect>>", self.show_detail)
        detail_frame, self.detail = text_panel(body, 6)
        detail_frame.pack(fill="x")
        set_text(self.detail, "Choose a stored result to inspect values and source references.")
        figures = ttk.Frame(body)
        figures.pack(fill="x", pady=(8, 0))
        ttk.Label(figures, text="Stored figure").pack(side="left")
        self.figure_box = ttk.Combobox(figures, textvariable=self.figure, state="disabled", width=33)
        self.figure_box.pack(side="left", padx=8)
        self.figure_button = ttk.Button(figures, text="Preview figure", command=self.open_figure, state="disabled")
        self.figure_button.pack(side="left")
        feedback = ttk.Label(body, textvariable=self.status, style="CardText.TLabel", justify="left")
        feedback.pack(fill="x", pady=(8, 0))
        body.bind("<Configure>", lambda event: feedback.configure(wraplength=max(300, event.width - 36)))
        opener.focus_set()

    def _filter(self, parent, label, variable, values, width):
        ttk.Label(parent, text=label).pack(side="left", padx=(0, 4))
        box = ttk.Combobox(parent, textvariable=variable, values=values, width=width, state="readonly")
        box.pack(side="left", padx=(0, 10))
        box.bind("<<ComboboxSelected>>", self.refresh)
        return box

    def open_study(self) -> bool:
        folder = filedialog.askdirectory(parent=self.window, title="Open a stored results folder")
        if not folder or not self.window.winfo_exists():
            return False
        path = Path(folder)
        try:
            study = load_stored_study(path)
        except ValueError as exc:
            kept = " Previous study retained." if self.study is not None else ""
            self.status.set(f"Import rejected: {exc}.{kept}")
            return False
        if self.comparison is not None and self.comparison.window.winfo_exists():
            self.comparison.window.destroy()
        self.comparison = None
        self.study, self.folder = study, path
        self.compare_button.state(["!disabled"])
        self.mode.set(_MODES[0])
        for option in (self.layout, self.pose, self.controls):
            option.set(_ALL)
        poses = sorted({row.pose for row in (*study.own, *(study.common or ()))})
        self.pose_box.configure(values=(_ALL, *poses))
        self.refresh()
        return True

    def open_receiver_comparison(self):
        if self.study is None:
            return None
        from simulation_assistant.wpt_receiver_comparison_ui import ReceiverComparisonDialog

        selected = self.tree.selection()
        common = self.mode.get() == _MODES[2]
        if selected:
            preferred = self.visible[int(selected[0])].key[:3]
        else:
            filters = (self.layout.get(), self.pose.get(), self.controls.get())
            preferred = tuple(None if value == _ALL else value for value in filters)
        if self.comparison is None or not self.comparison.window.winfo_exists():
            self.comparison = ReceiverComparisonDialog(self.window, self.study, common=common, preferred=preferred)
        else:
            self.comparison.select_context(common=common, preferred=preferred)
        return self.comparison

    def refresh(self, _event=None):
        if self.study is None:
            return
        study = self.study
        common = self.mode.get() == _MODES[2]
        self.controls_box.configure(state="readonly" if common else "disabled")
        data = {_MODES[0]: study.own, _MODES[1]: study.selections, _MODES[2]: study.common}[self.mode.get()]
        self.visible = tuple(row for row in (data or ()) if
                             self.layout.get() in (_ALL, row.layout)
                             and self.pose.get() in (_ALL, row.pose)
                             and (not common or self.controls.get() in (_ALL, row.controls_from)))
        self.tree.delete(*self.tree.get_children())
        for i, row in enumerate(self.visible):
            self.tree.insert("", "end", iid=str(i),
                             values=(row.layout, row.pose, row.receiver, row.controls_from or row.layout,
                                     row.status, _number(row.metrics[0]), _number(row.metrics[2]),
                                     "Yes" if row.offline_best else "No"))
        optional = f"{len(study.common)} common-tuning cases" if study.common is not None else "Common tuning unavailable"
        self.summary.set(f"{len(self.visible)} of {len(data or ())} shown  |  {len(study.own)} own cases"
                         f"  |  {len(study.selections)} selections  |  {optional}")
        self.status.set("Review stored values; selection is not recomputed." if data is not None
                        else "No common-tuning table in this folder.")
        self.show_detail()

    def show_detail(self, _event=None):
        selected = self.tree.selection()
        text = "Choose a stored result to inspect values and source references."
        self.figures = ()
        if selected and self.study is not None:
            row = self.visible[int(selected[0])]
            source = self.study.source_for(row)
            lines = [f"{row.layout} / {row.pose} / {row.receiver} | {row.status}",
                     f"Control source: {row.controls_from or row.layout}; stored mesh: {row.fidelity or 'see own case'}",
                     f"Recorded selection: {'yes' if row.offline_best else 'no'}; "
                     f"target met: {'yes' if row.target_met else 'no'}"]
            if source is None:
                lines += ["Source evidence unavailable: no matching declaration for this row."]
            else:
                lines += [f"Declared run: {source.run_id or 'unavailable'}",
                          f"Raw matrix SHA-256: {source.raw_sha256}",
                          f"Declared model SHA-256: {source.model_sha256}",
                          "Source references are recorded declarations, not FEM validation."]
                self.figures = source.figures
            if not self.figures:
                lines += ["No matching figure references for this row and tuning mode."]
            lines.extend(f"{metric}: {_number(value)}" for metric, value in zip(METRICS, row.metrics))
            text = "\n".join(lines)
        labels = tuple(f.label for f in self.figures)
        self.figure_box.configure(values=labels, state="readonly" if labels else "disabled")
        self.figure.set(labels[0] if labels else "")
        self.figure_button.state(["!disabled" if labels else "disabled"])
        set_text(self.detail, text)

    def open_figure(self):
        figure = next((f for f in self.figures if f.label == self.figure.get()), None)
        if figure is None:
            return
        try:
            raw = read_stored_figure(self.folder, figure)
            photo = tk.PhotoImage(master=self.window, data=b64encode(raw).decode("ascii"), format="png")
        except (ValueError, OSError, tk.TclError) as exc:
            reason = str(exc) if isinstance(exc, ValueError) else "Cannot read the local PNG"
            self.status.set(f"Figure unavailable: {reason}.")
            return
        factor = max(1, (photo.width() + 899) // 900, (photo.height() + 599) // 600)
        if factor > 1:
            photo = photo.subsample(factor)
        if self.figure_window is not None and self.figure_window.winfo_exists():
            self.figure_window.destroy()
        win = self.figure_window = tk.Toplevel(self.window)
        win.title(f"Stored figure: {figure.filename}")
        win.transient(self.window)
        win.bind("<Escape>", lambda _event: win.destroy())
        label = ttk.Label(win, image=photo)
        label.image = photo
        label.pack()
        self.status.set("Local figure checksum matched its stored declaration.")
