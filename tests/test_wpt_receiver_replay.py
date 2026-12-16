import hashlib
import json
import math
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.wpt_receiver_replay import replay_recorded_receiver
from simulation_assistant.wpt_stored_study import load_stored_study
from test_wpt_stored_study import BEST, EVIDENCE, METRICS, OWN, write_csv


def write_replay_fixture(folder, *, load_w=2.0, controls_frequency=1000, ports=None, with_controls=True):
    raw = folder / "raw_fourport.json"
    real = [[int(i == j) for j in range(4)] for i in range(4)]
    imag = [[10, 1, 2, 0], [1, 10, 0, 3], [2, 0, 10, 0], [0, 3, 0, 10]]
    raw.write_text(json.dumps(dict(schema="wpt.fourport.v1", frequency_Hz=1000,
        ports=ports or ["TX", "RX-left", "RX-center", "RX-right"], phasors="peak",
        z_real_ohm=real, z_imag_ohm=imag)), encoding="utf-8")
    row = dict(layout="control", pose="x_140", receiver="RX-left", fidelity="test mesh",
               offline_best=True, status="derated", target_met=False)
    row.update(zip(METRICS, (load_w, 12.0, 100 / 6, 10.0, 0.0, 3.0, 1.0, 4.0, 30.0, 6.0)))
    write_csv(folder / OWN, [row])
    write_csv(folder / BEST, [row])
    controls = dict(frequency_Hz=controls_frequency, load_ohm=2.0, source_rms_V=20.0,
                    esr_ohm=0.0, capacitances_F=[1 / (2 * math.pi * 1000 * 10)] * 4)
    evidence = dict(controls={"control": controls} if with_controls else {}, cases=[
        dict(layout="control", pose="x_140", fidelity="test mesh", rows=[row],
             model_sha256="a"*64, raw_sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),
             run="control_x_140_fine/run")])
    (folder / EVIDENCE).write_text(json.dumps(evidence), encoding="utf-8")
    return raw


class ReceiverReplayTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def replay(self, raw):
        study = load_stored_study(self.folder)
        return replay_recorded_receiver(study, study.own[0], raw)

    def test_uses_recorded_operating_source_and_full_matrix_for_open_rx(self):
        replay = self.replay(write_replay_fixture(self.folder))
        self.assertTrue(replay.matches_recorded)
        self.assertEqual(replay.point.source_rms_v, 4.0)
        self.assertEqual(replay.nominal_source_rms_v, 20.0)
        self.assertAlmostEqual(replay.point.load_ac_w, 2.0)
        self.assertAlmostEqual(replay.point.input_ac_w, 12.0)
        self.assertAlmostEqual(replay.point.ac_efficiency, 1 / 6)
        volts = dict(replay.open_terminal_phasors_v)
        self.assertAlmostEqual(volts["RX-center"], 6j)
        self.assertAlmostEqual(volts["RX-right"], 3)
        self.assertEqual(replay.recorded.status, "derated")

    def test_mismatch_is_reported_without_replacing_recorded_data(self):
        replay = self.replay(write_replay_fixture(self.folder, load_w=2.5))
        self.assertFalse(replay.matches_recorded)
        difference = next(item for item in replay.differences if item.metric == "load_W")
        self.assertFalse(difference.matches)
        self.assertAlmostEqual(difference.delta, -0.5)
        self.assertEqual(replay.recorded.metrics[0], 2.5)

    def test_missing_reference_value_is_inconclusive_not_a_zero_match(self):
        replay = self.replay(write_replay_fixture(self.folder, load_w=None))
        self.assertIsNone(replay.matches_recorded)
        load = next(item for item in replay.differences if item.metric == "load_W")
        self.assertIsNone(load.delta)
        self.assertAlmostEqual(load.replayed, 2.0)

    def test_center_receiver_at_another_pose_uses_its_own_matrix_column(self):
        raw = write_replay_fixture(self.folder)
        from csv import DictReader
        with (self.folder / OWN).open(encoding="utf-8", newline="") as stream:
            row = next(DictReader(stream))
        row.update(pose="nominal", receiver="RX-center")
        for field in METRICS:
            if field != "source_rms_V":
                row[field] = ""
        write_csv(self.folder / OWN, [row])
        write_csv(self.folder / BEST, [row])
        evidence = json.loads((self.folder / EVIDENCE).read_bytes())
        evidence["cases"][0].update(pose="nominal", rows=[row])
        (self.folder / EVIDENCE).write_text(json.dumps(evidence), encoding="utf-8")
        replay = self.replay(raw)
        self.assertAlmostEqual(replay.point.load_ac_w, 128 / 49)
        self.assertAlmostEqual(replay.point.secondary_current_rms_a, 8 / 7)
        self.assertAlmostEqual(dict(replay.open_terminal_phasors_v)["RX-left"], 12j / 7)
        self.assertEqual(dict(replay.open_terminal_phasors_v)["RX-right"], 0j)

    def test_rejects_tampered_matrix_even_if_still_valid_json(self):
        raw = write_replay_fixture(self.folder)
        raw.write_bytes(raw.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.replay(raw)

    def test_rejects_missing_controls_wrong_frequency_and_port_order(self):
        for changes, reason in (
            ({"with_controls": False}, "controls"),
            ({"controls_frequency": 1001}, "frequency"),
            ({"ports": ["TX", "RX-right", "RX-center", "RX-left"]}, "order"),
        ):
            with self.subTest(changes=changes):
                with self.assertRaisesRegex(ValueError, reason):
                    self.replay(write_replay_fixture(self.folder, **changes))
