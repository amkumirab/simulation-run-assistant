"""Inspect left, center, and right receivers under one recorded tuning context."""
import tkinter as tk
from tkinter import filedialog, ttk

from simulation_assistant.geometry_comparison_widgets import table
from simulation_assistant.wpt_receiver_comparison import receiver_comparisons
from simulation_assistant.wpt_receiver_replay import replay_recorded_receiver, replay_unavailable_reason
from simulation_assistant.wpt_stored_study import METRICS, RECEIVERS


_OWN = "Own tuning"
_COMMON = "Common tuning"
_MISSING = "Not recorded"
_STATUSES = {"target_met": "Target met", "derated": "Derated", "unavailable": "Unavailable"}
_LABELS = {
    "load_W": "Load power (W)",
    "AC_input_W": "AC input power (W)",
    "AC_efficiency_percent": "AC efficiency (%)",
    "FEM_loss_W": "FEM loss (W)",
    "capacitor_ESR_loss_W": "Capacitor ESR loss (W)",
    "TX_current_rms_A": "TX current (A RMS)",
    "RX_current_rms_A": "RX current (A RMS)",
    "source_rms_V": "Source voltage (V RMS)",
    "active_capacitor_max_rms_V": "Max active capacitor (V RMS)",
    "open_terminal_max_rms_V": "Max open-RX terminal (V RMS)",
}
_FIELDS = (("status", "Stored status"), ("pick", "Recorded selection"),
           ("target", "Power target met"), *(_LABELS.items()),
           ("limit", "Binding limit"), ("run", "Declared source run"))


def _label(group):
    controls = f" | Controls from {group.controls_from.title()}" if group.controls_from else ""
    return f"{group.layout.title()} | {group.pose}{controls}"


def _cells(study, row):
    if row is None:
        return {"status": "No stored row"}
    source = study.source_for(row)
    target = "Unavailable" if row.status == "unavailable" else "Yes" if row.target_met else "No"
    return {
        "status": _STATUSES[row.status],
        "pick": "Yes" if row.offline_best else "No",
        "target": target,
        "run": source.run_id if source and source.run_id else "Unavailable",
        **{name: repr(value) for name, value in zip(METRICS, row.metrics) if value is not None},
    }


class ReceiverComparisonDialog:
    def __init__(self, parent, study, *, common=False, preferred=None):
        self.study = study
        self.views = {
            _OWN: receiver_comparisons(study),
            _COMMON: receiver_comparisons(study, common=True),
        }
        self.current = None
        self.groups = ()
        self.replay_dialog = None
        self.audit_dialog = None
        win = self.window = tk.Toplevel(parent)
        win.title("Compare stored WPT receivers")
        win.geometry("990x650")
        win.minsize(800, 490)
        win.transient(parent)
        win.bind("<Escape>", lambda _event: win.destroy())
        self.mode = tk.StringVar(win, _COMMON if common else _OWN)
        self.group = tk.StringVar(win)
        self.summary = tk.StringVar(win)
        self.replay_status = tk.StringVar(win)
        self.receiver = tk.StringVar(win, RECEIVERS[0])
        body = ttk.Frame(win, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text="Compare stored WPT receivers", style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(body, text="One geometry and tuning context at a time. No reranking or FEM acceptance.",
                  style="CardText.TLabel").pack(anchor="w", pady=(4, 8))
        controls = ttk.Frame(body)
        controls.pack(fill="x")
        ttk.Label(controls, text="Tuning").pack(side="left")
        mode = ttk.Combobox(controls, textvariable=self.mode, values=(_OWN, _COMMON),
                            width=16, state="readonly")
        mode.pack(side="left", padx=(6, 14))
        mode.bind("<<ComboboxSelected>>", self.change_mode)
        ttk.Label(controls, text="Layout / pose").pack(side="left")
        self.group_box = ttk.Combobox(controls, textvariable=self.group, state="readonly")
        self.group_box.pack(side="left", fill="x", expand=True, padx=8)
        self.group_box.bind("<<ComboboxSelected>>", self.render)
        ttk.Button(controls, text="Close", command=win.destroy).pack(side="right")
        ttk.Label(body, textvariable=self.summary, style="CardText.TLabel").pack(anchor="w", pady=(8, 0))
        host = ttk.Frame(body)
        host.pack(fill="both", expand=True)
        columns = ("left", "center", "right")
        self.tree = table(host, (("quantity", 235), *((name, 166) for name in columns)), height=len(_FIELDS))
        self.tree.heading("quantity", text="Metric")
        for name, rx in zip(columns, RECEIVERS):
            self.tree.heading(name, text=rx)
        notice = ttk.Label(body, text="The tables do not include a binding limit or individual open-RX "
                           "voltages. The open-RX row shows only the stored maximum.",
                           style="CardText.TLabel", justify="left")
        notice.pack(fill="x", pady=(4, 0))
        replay_actions = ttk.Frame(body)
        replay_actions.pack(fill="x", pady=(6, 0))
        ttk.Label(replay_actions, text="Replay receiver").pack(side="left")
        self.receiver_box = ttk.Combobox(replay_actions, textvariable=self.receiver, values=RECEIVERS,
                                         state="readonly", width=12)
        self.receiver_box.pack(side="left", padx=6)
        self.receiver_box.bind("<<ComboboxSelected>>", self._refresh_replay)
        self.replay_button = ttk.Button(replay_actions, text="Replay selected", command=self.replay_selected)
        self.replay_button.pack(side="left")
        self.audit_button = ttk.Button(replay_actions, text="Audit Own tuning", command=self.open_replay_audit)
        self.audit_button.pack(side="left", padx=8)
        status = ttk.Label(body, textvariable=self.replay_status, style="CardText.TLabel", justify="left")
        status.pack(fill="x", pady=(3, 0))
        body.bind("<Configure>", lambda event: (
            notice.configure(wraplength=max(300, event.width - 36)),
            status.configure(wraplength=max(250, event.width - 36)),
        ))
        self.change_mode(preferred=preferred)
        mode.focus_set()

    def select_context(self, *, common, preferred=None):
        self.mode.set(_COMMON if common else _OWN)
        self.change_mode(preferred=preferred)
        self.window.lift()

    def change_mode(self, _event=None, *, preferred=None):
        if preferred is None and self.current is not None:
            preferred = self.current.key
        self.groups = self.views[self.mode.get()]
        self.group_box.configure(values=tuple(map(_label, self.groups)),
                                 state="readonly" if self.groups else "disabled")
        if not self.groups:
            self.group.set("")
        else:
            index = 0
            if preferred is not None:
                context = preferred if self.mode.get() == _COMMON else preferred[:2]
                index = next(
                    (i for i, group in enumerate(self.groups)
                     if all(wanted is None or actual == wanted for wanted, actual in zip(context, group.key))),
                    next((i for i, group in enumerate(self.groups) if group.key[:2] == preferred[:2]), 0),
                )
            self.group_box.current(index)
        self.render()

    def render(self, _event=None):
        index = self.group_box.current()
        self.current = self.groups[index] if 0 <= index < len(self.groups) else None
        self._refresh_replay()
        self.tree.delete(*self.tree.get_children())
        if self.current is None:
            self.summary.set(f"{self.mode.get()} unavailable: no stored rows for this mode.")
            return
        group = self.current
        count = sum(row is not None for row in group.receivers)
        self.summary.set(f"{_label(group)} | {count} of 3 receiver rows recorded")
        columns = tuple(_cells(self.study, row) for row in group.receivers)
        for key, label in _FIELDS:
            self.tree.insert("", "end", iid=key, values=(label, *(col.get(key, _MISSING) for col in columns)))

    def _selected_receiver(self):
        if self.current and self.receiver.get() in RECEIVERS:
            return self.current.receivers[RECEIVERS.index(self.receiver.get())]
        return None

    def _refresh_replay(self, _event=None):
        own = self.mode.get() == _OWN
        self.audit_button.state(["!disabled" if own and self.study.own else "disabled"])
        self.receiver_box.configure(state="readonly" if own and self.current else "disabled")
        reason = replay_unavailable_reason(self.study, self._selected_receiver())
        self.replay_button.state(["disabled" if reason else "!disabled"])
        self.replay_status.set(reason or "Select the matching raw four-port JSON to compare with the stored point.")

    def replay_selected(self) -> bool:
        group = self.current
        row = self._selected_receiver()
        reason = replay_unavailable_reason(self.study, row)
        if reason is not None:
            self.replay_status.set(reason)
            return False
        path = filedialog.askopenfilename(parent=self.window, title="Select the recorded raw four-port matrix",
                                          filetypes=[("Raw four-port JSON", "*.json")])
        if not path or not self.window.winfo_exists():
            return False
        if self.current is not group or self._selected_receiver() is not row:
            self.replay_status.set("The comparison changed. Select the input again.")
            return False
        try:
            result = replay_recorded_receiver(self.study, row, path)
        except ValueError as exc:
            self.replay_status.set(f"Replay unavailable: {exc}")
            return False
        from simulation_assistant.wpt_receiver_replay_ui import ReceiverReplayDialog

        if self.replay_dialog is not None and self.replay_dialog.window.winfo_exists():
            self.replay_dialog.window.destroy()
        self.replay_dialog = ReceiverReplayDialog(self.window, result, _LABELS, self.study.source_for(row))
        self.replay_status.set("Replay completed. See the separate comparison window.")
        return True

    def open_replay_audit(self) -> bool:
        if self.mode.get() != _OWN or not self.study.own:
            return False
        if self.audit_dialog is not None and self.audit_dialog.window.winfo_exists():
            self.audit_dialog.window.lift()
            return True
        folder = filedialog.askdirectory(parent=self.window, title="Select a local evidence archive")
        if not folder or not self.window.winfo_exists() or self.mode.get() != _OWN:
            return False
        from simulation_assistant.wpt_replay_audit_ui import ReplayAuditDialog

        self.audit_dialog = ReplayAuditDialog(self.window, self.study, folder, _LABELS)
        return True
