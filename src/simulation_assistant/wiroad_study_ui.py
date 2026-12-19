"""Desktop browser for the WiRoad report table; no solver actions."""
import tkinter as tk
from tkinter import filedialog, ttk

from simulation_assistant.geometry_comparison_widgets import table
from simulation_assistant.sensor_field_ui import set_text
from simulation_assistant.sensor_field_widgets import text_panel
from simulation_assistant.wiroad_study import LAYOUTS, load_wiroad_study
from simulation_assistant.wpt_stored_study import RECEIVERS

_ALL = "All"


def _yes_no(value):
    return "Yes" if value else "No"


def _measurement(value, unit):
    return "Not recorded" if value is None else f"{value!r} {unit}"


class WiRoadStudyDialog:
    def __init__(self, parent):
        self.study = None
        self.visible = ()
        win = self.window = tk.Toplevel(parent)
        win.title("WiRoad study")
        win.geometry("1100x660")
        win.minsize(760, 500)
        win.transient(parent)
        win.bind("<Escape>", lambda _event: win.destroy())
        self.layout, self.pose, self.receiver = (tk.StringVar(win, _ALL) for _ in range(3))
        self.only_picks = tk.BooleanVar(win, False)
        self.summary = tk.StringVar(win, "No WiRoad table loaded.")
        self.status = tk.StringVar(win, "Choose the three-layout results CSV from the report evidence folder.")

        body = ttk.Frame(win, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="WiRoad study", style="CardTitle.TLabel").pack(anchor="w")
        note = ttk.Label(body, text="Read-only report results. Native status is shown as recorded, not independently verified.",
                         style="CardText.TLabel", justify="left")
        note.pack(fill="x", pady=(4, 8))
        actions = ttk.Frame(body)
        actions.pack(fill="x")
        opener = ttk.Button(actions, text="Open WiRoad CSV", style="Primary.TButton", command=self.open_table)
        opener.pack(side="left")
        ttk.Button(actions, text="Close", command=win.destroy).pack(side="right")

        controls = ttk.Frame(body)
        controls.pack(fill="x", pady=8)
        self.layout_box = self._filter(controls, "Layout", self.layout, 18)
        self.pose_box = self._filter(controls, "Pose", self.pose, 12)
        self.receiver_box = self._filter(controls, "Receiver", self.receiver, 10)
        self.picks_checkbox = ttk.Checkbutton(controls, text="Recorded selections only", variable=self.only_picks,
                                              command=self.refresh, state="disabled")
        self.picks_checkbox.pack(side="left")
        ttk.Label(body, textvariable=self.summary, style="CardText.TLabel").pack(anchor="w")
        host = ttk.Frame(body)
        host.pack(fill="both", expand=True)
        self.tree = table(host, (("layout", 148), ("pose", 92), ("receiver", 90), ("selection", 99),
                                 ("target", 90), ("status", 100), ("native", 206), ("load", 108)), height=8)
        for key, title in (("selection", "Recorded pick"), ("target", "Target met"), ("status", "Circuit status"),
                           ("native", "Native status"), ("load", "Load (W)")):
            self.tree.heading(key, text=title)
        self.tree.column("load", anchor="e")
        self.tree.bind("<<TreeviewSelect>>", self.show_detail)
        detail_frame, self.detail = text_panel(body, 5)
        detail_frame.pack(fill="x")
        self.show_detail()
        feedback = ttk.Label(body, textvariable=self.status, style="CardText.TLabel", justify="left")
        feedback.pack(fill="x", pady=(6, 0))
        body.bind("<Configure>", lambda event: (
            note.configure(wraplength=max(300, event.width - 36)),
            feedback.configure(wraplength=max(300, event.width - 36)),
        ))
        opener.focus_set()

    def _filter(self, parent, label, variable, width):
        ttk.Label(parent, text=label).pack(side="left", padx=(0, 4))
        box = ttk.Combobox(parent, textvariable=variable, values=(_ALL,), state="disabled", width=width)
        box.pack(side="left", padx=(0, 9))
        box.bind("<<ComboboxSelected>>", self.refresh)
        return box

    def open_table(self) -> bool:
        selected = filedialog.askopenfilename(parent=self.window, title="Open the WiRoad release table",
                                              filetypes=[("CSV tables", "*.csv")])
        if not selected or not self.window.winfo_exists():
            return False
        try:
            study = load_wiroad_study(selected)
        except ValueError as exc:
            kept = " Previous table retained." if self.study is not None else ""
            self.status.set(f"Import rejected: {exc}.{kept}")
            return False
        self.study = study
        for field in (self.layout, self.pose, self.receiver):
            field.set(_ALL)
        self.only_picks.set(False)
        poses = tuple(dict.fromkeys(row.pose for row in study.cases))
        self.layout_box.configure(values=(_ALL, *LAYOUTS), state="readonly")
        self.pose_box.configure(values=(_ALL, *poses), state="readonly")
        self.receiver_box.configure(values=(_ALL, *RECEIVERS), state="readonly")
        self.picks_checkbox.state(["!disabled"])
        self.refresh()
        return True

    def refresh(self, _event=None):
        if self.study is None:
            return
        cases, picks = self.study.cases, self.study.selections
        layout, pose, receiver = self.layout.get(), self.pose.get(), self.receiver.get()
        data = picks if self.only_picks.get() else cases
        self.visible = tuple(row for row in data if layout in (_ALL, row.layout)
                             and pose in (_ALL, row.pose) and receiver in (_ALL, row.receiver))
        self.tree.delete(*self.tree.get_children())
        for index, row in enumerate(self.visible):
            load = "Not recorded" if row.load_w is None else f"{row.load_w:.6g}"
            self.tree.insert("", "end", iid=str(index), values=(
                row.layout, row.pose, row.receiver, _yes_no(row.offline_best), _yes_no(row.target_met),
                row.status, row.native_status, load,
            ))
        self.summary.set(f"{len(self.visible)} of {len(data)} shown  |  {len(cases)} cases  |  "
                         f"{len(picks)} recorded selections")
        self.status.set("Select a row to inspect recorded values." if self.visible
                        else "No rows match the current filters.")
        self.show_detail()

    def show_detail(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            set_text(self.detail, "No case selected.")
            return
        row = self.visible[int(selected[0])]
        set_text(self.detail, "\n".join((
            f"{row.layout} / {row.pose} / {row.receiver}",
            f"Recorded pick: {_yes_no(row.offline_best)}  |  Target met: {_yes_no(row.target_met)}",
            f"Circuit status: {row.status}  |  Native status: {row.native_status}",
            f"Load: {_measurement(row.load_w, 'W')}  |  AC efficiency: {_measurement(row.ac_efficiency_pct, '%')}",
            f"Frequency: {_measurement(row.frequency_hz, 'Hz')}",
        )))
