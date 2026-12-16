"""Replay a recorded Own tuning receiver operating point without retuning."""
import math
from dataclasses import dataclass
from pathlib import Path

from simulation_assistant.fourport_bundles import read_recorded_fourport
from simulation_assistant.wpt_circuit import CircuitOperatingPoint, SeriesSeriesControls, TwoPortData, solve_with_controls
from simulation_assistant.wpt_stored_study import METRICS, RECEIVERS, StoredCase, StoredStudy

ABS_TOL = 1e-8
REL_TOL = 1e-8
BALANCE_TOL = 1e-8
_PORTS = ("TX", *RECEIVERS)


@dataclass(frozen=True)
class ReplayDifference:
    metric: str
    recorded: float | None
    replayed: float

    @property
    def delta(self) -> float | None:
        return None if self.recorded is None else self.replayed - self.recorded

    @property
    def matches(self) -> bool:
        return self.recorded is not None and abs(self.delta) <= max(ABS_TOL, REL_TOL * abs(self.recorded))


@dataclass(frozen=True)
class ReceiverReplay:
    recorded: StoredCase
    controls: SeriesSeriesControls
    nominal_source_rms_v: float
    point: CircuitOperatingPoint
    open_terminal_phasors_v: tuple[tuple[str, complex], ...]
    differences: tuple[ReplayDifference, ...]

    @property
    def matches_recorded(self) -> bool | None:
        if any(cell.recorded is not None and not cell.matches for cell in self.differences):
            return False
        return None if any(cell.recorded is None for cell in self.differences) else True


def replay_unavailable_reason(study: StoredStudy, row: StoredCase | None) -> str | None:
    if (row is None or row.receiver not in RECEIVERS
            or row.controls_from is not None or row not in study.own):
        return "Replay requires a recorded Own tuning receiver row."
    if row.status == "unavailable":
        return "The recorded operating point is unavailable."
    if study.source_for(row) is None:
        return "The recorded row has no matching raw matrix checksum."
    if row.layout not in study.tuning_controls:
        return "The recorded tuning controls are unavailable."
    source = row.metrics[METRICS.index("source_rms_V")]
    if source is None or source <= 0:
        return "The recorded operating source voltage is unavailable."
    return None


def replay_recorded_receiver(study: StoredStudy, row: StoredCase, raw_path: str | Path) -> ReceiverReplay:
    """Compare a source-checked local matrix with the stored operating point."""
    reason = replay_unavailable_reason(study, row)
    if reason is not None:
        raise ValueError(reason)
    tuning = study.tuning_controls[row.layout]
    matrix = read_recorded_fourport(raw_path, study.source_for(row).raw_sha256)
    if matrix.ports != _PORTS:
        raise ValueError("Matrix port order does not match the stored capacitance order")
    if matrix.frequency_hz != tuning.frequency_hz:
        raise ValueError("Matrix frequency does not match the recorded controls")

    voltage = row.metrics[METRICS.index("source_rms_V")]
    active = _PORTS.index(row.receiver)
    c_tx, c_rx = tuning.capacitances_f[0], tuning.capacitances_f[active]
    controls = SeriesSeriesControls(tuning.frequency_hz, c_tx, c_rx, tuning.load_ohm,
                                    voltage, tuning.esr_ohm)
    z = matrix.impedance_ohm
    omega = 2 * math.pi * matrix.frequency_hz
    try:
        # Impedance V/I is unchanged by a consistent peak-to-RMS conversion.
        # The existing two-port solver uses RMS source voltage and RMS currents.
        tx, rx, tx_rx, rx_tx = z[0][0], z[active][active], z[0][active], z[active][0]
        two_port = TwoPortData(matrix.frequency_hz, tx.imag / omega, rx.imag / omega,
                               tx_rx.imag / omega, rx_tx.imag / omega,
                               tx.real, rx.real, tx_rx.real, rx_tx.real)
        point = solve_with_controls(two_port, controls)
        i_tx, i_rx = complex(*point.primary_current_complex_a), complex(*point.secondary_current_complex_a)
        # Inactive terminals carry zero current; use their original full-matrix rows.
        open_voltages = tuple((_PORTS[p], z[p][0] * i_tx + z[p][active] * i_rx)
                              for p in range(1, len(_PORTS)) if p != active)
        replayed = {
            "load_W": point.load_ac_w,
            "AC_input_W": point.input_ac_w,
            "AC_efficiency_percent": 100 * point.ac_efficiency,
            "FEM_loss_W": point.modeled_fem_loss_w,
            "capacitor_ESR_loss_W": point.capacitor_esr_loss_w,
            "TX_current_rms_A": point.primary_current_rms_a,
            "RX_current_rms_A": point.secondary_current_rms_a,
            "source_rms_V": point.source_rms_v,
            "active_capacitor_max_rms_V": point.max_capacitor_voltage_rms_v,
            "open_terminal_max_rms_V": max(abs(value) for _, value in open_voltages),
        }
    except (OverflowError, ZeroDivisionError) as exc:
        raise ValueError("Recorded values are outside the replay calculation range") from exc
    if (not all(math.isfinite(value) for value in replayed.values())
            or not math.isfinite(point.energy_balance_relative) or point.energy_balance_relative > BALANCE_TOL):
        raise ValueError("Replay did not produce finite metrics and close the AC power balance")
    differences = tuple(ReplayDifference(name, recorded, replayed[name])
                        for name, recorded in zip(METRICS, row.metrics))
    return ReceiverReplay(row, controls, tuning.nominal_source_rms_v, point, open_voltages, differences)


def replay_recorded_rx_left(study: StoredStudy, row: StoredCase, raw_path: str | Path) -> ReceiverReplay:
    """Compatibility entry point for the original +140 mm RX-left pilot."""
    if row.pose != "x_140" or row.receiver != "RX-left":
        raise ValueError("This entry point is limited to +140 mm, RX-left")
    return replay_recorded_receiver(study, row, raw_path)
