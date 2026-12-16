"""Display one recorded circuit replay without modifying the study."""
import tkinter as tk
from tkinter import ttk

from simulation_assistant.geometry_comparison_widgets import table
from simulation_assistant.wpt_receiver_replay import ABS_TOL, REL_TOL


def _number(value):
    return "Not recorded" if value is None else f"{value:.12g}"


class ReceiverReplayDialog:
    def __init__(self, parent, replay, labels, source):
        win = self.window = tk.Toplevel(parent)
        win.title("Recorded receiver circuit replay")
        win.geometry("990x650")
        win.minsize(800, 490)
        win.transient(parent)
        win.bind("<Escape>", lambda _event: win.destroy())
        row, c = replay.recorded, replay.controls
        result = replay.matches_recorded
        self.verdict = tk.StringVar(win, "Match within tolerance" if result is True else
                                    "Comparison differs" if result is False else "Comparison incomplete")
        self.open_ports = tk.StringVar(win, "Calculated open-terminal RMS voltage: " + " | ".join(
            f"{name} {_number(abs(value))} V" for name, value in replay.open_terminal_phasors_v
        ))
        body = ttk.Frame(win, style="Card.TFrame", padding=18)
        body.pack(fill="both", expand=True)
        ttk.Label(body, text=f"{row.layout.title()} | {row.pose} | {row.receiver} | Own tuning",
                  style="CardTitle.TLabel").pack(anchor="w")
        ttk.Label(body, text="Fixed-control AC circuit only. Stored status and FEM evidence are unchanged.",
                  style="CardText.TLabel").pack(anchor="w", pady=(4, 8))
        summary = (
            f"Run: {source.run_id or 'Not recorded'} | Stored status: {row.status}\n"
            f"Frequency: {_number(c.frequency_hz)} Hz | Load: {_number(c.load_ohm)} ohm | "
            f"Capacitor ESR: {_number(c.capacitor_esr_each_ohm)} ohm each\n"
            f"TX C: {_number(c.primary_capacitance_f)} F | {row.receiver} C: {_number(c.secondary_capacitance_f)} F\n"
            f"Replay source: {_number(c.source_rms_v)} V RMS | "
            f"Nominal source (not used): {_number(replay.nominal_source_rms_v)} V RMS"
        )
        ttk.Label(body, text=summary, justify="left", style="CardText.TLabel").pack(anchor="w")
        ttk.Label(body, textvariable=self.verdict, style="CardTitle.TLabel").pack(anchor="w", pady=(6, 0))
        host = ttk.Frame(body)
        host.pack(fill="both", expand=True)
        self.result_table = table(host, (("quantity", 235), ("recorded", 140), ("replayed", 140),
                                        ("difference", 140), ("check", 105)), height=10)
        self.result_table.heading("difference", text="Replay minus stored")
        for diff in replay.differences:
            check = "Missing" if diff.recorded is None else "Match" if diff.matches else "Different"
            self.result_table.insert("", "end", iid=diff.metric, values=(
                labels[diff.metric], _number(diff.recorded), _number(diff.replayed), _number(diff.delta), check
            ))
        ttk.Label(body, textvariable=self.open_ports, style="CardText.TLabel").pack(anchor="w")
        ttk.Label(body, text=f"Tolerance: max({ABS_TOL:g}, {REL_TOL:g} x abs(stored)) in displayed units."
                            f" | AC balance residual: {_number(replay.point.energy_balance_relative)}",
                  style="CardText.TLabel").pack(anchor="w", pady=4)
        ttk.Button(body, text="Close", command=win.destroy).pack(anchor="e")
