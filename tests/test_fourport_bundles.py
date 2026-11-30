import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from simulation_assistant.fourport_bundles import load_fourport_bundle, verify_fourport_model


PORTS = ["TX", "RX-left", "RX-center", "RX-right"]
LEGACY_PEAK = "FEM peak, Pavg=0.5 Re(V conj(I)); external circuit RMS"
MODEL_BYTES = b"synthetic bytes for an identity check, not a COMSOL model"


def write_bundle(folder, *, raw_edits=None, manifest_edits=None, raw_bytes=None):
    raw = {
        "schema": "wpt.fourport.v1", "frequency_Hz": 85000, "ports": PORTS,
        "phasors": LEGACY_PEAK,
        "z_real_ohm": [[r * 4 + c for c in range(4)] for r in range(4)],
        "z_imag_ohm": [[0, 0, 0, -0.00004]] * 4,
        "checks": {"matrix": False},
    }
    raw.update(raw_edits or {})
    content = json.dumps(raw).encode() if raw_bytes is None else raw_bytes
    manifest = {
        "schema": "wpt.fourport-bundle.v1", "study_id": "synthetic-study", "run_id": "case-1",
        "ports": raw["ports"], "frequency_hz": 85000, "impedance_unit": "ohm",
        "phasor_convention": "peak", "matrix_sha256": hashlib.sha256(content).hexdigest(),
        "model_sha256": hashlib.sha256(MODEL_BYTES).hexdigest(),
    }
    manifest.update(manifest_edits or {})
    (folder / "raw_fourport.json").write_bytes(content)
    (folder / "fourport_manifest.json").write_text(json.dumps(manifest), encoding="utf8")


class FourPortBundleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def test_preserves_recorded_row_column_order_and_sign(self):
        ports = list(reversed(PORTS))
        write_bundle(self.folder, raw_edits={"ports": ports})
        bundle = load_fourport_bundle(self.folder)
        self.assertEqual(bundle.ports, tuple(ports))
        self.assertEqual(bundle.frequency_hz, 85000)
        self.assertEqual(bundle.phasor_convention, "peak")
        self.assertEqual(bundle.impedance_ohm[1][3], complex(7, -0.00004))
        self.assertEqual(bundle.impedance_ohm[3][1], complex(13, 0))
        self.assertEqual(bundle.run_id, "case-1")
        self.assertEqual(bundle.study_id, "synthetic-study")
        self.assertEqual(bundle.model_sha256, hashlib.sha256(MODEL_BYTES).hexdigest())

    def test_recognizes_explicit_rms_without_rescaling_impedance(self):
        write_bundle(self.folder, raw_edits={"phasors": "rms"}, manifest_edits={"phasor_convention": "rms"})
        bundle = load_fourport_bundle(self.folder)
        self.assertEqual(bundle.phasor_convention, "rms")
        self.assertEqual(bundle.impedance_ohm[1][3], complex(7, -0.00004))

    def test_rejects_missing_tampered_and_oversized_inputs(self):
        write_bundle(self.folder)
        raw = self.folder / "raw_fourport.json"
        self.addCleanup(raw.unlink, missing_ok=True)
        raw.unlink()
        with self.assertRaisesRegex(ValueError, "raw_fourport"):
            load_fourport_bundle(self.folder)
        write_bundle(self.folder)
        raw.write_bytes(raw.read_bytes() + b" ")
        with self.assertRaisesRegex(ValueError, "checksum"):
            load_fourport_bundle(self.folder)
        write_bundle(self.folder, raw_bytes=b" " * (256 * 1024 + 1))
        with self.assertRaisesRegex(ValueError, "size limit"):
            load_fourport_bundle(self.folder)

    def test_rejects_contradictory_order_frequency_convention_and_units(self):
        for fields in ({"ports": PORTS[::-1]}, {"frequency_hz": 84000},
                       {"phasor_convention": "rms"}, {"impedance_unit": "mOhm"}):
            with self.subTest(fields=fields):
                write_bundle(self.folder, manifest_edits=fields)
                with self.assertRaises(ValueError):
                    load_fourport_bundle(self.folder)

    def test_rejects_bad_shapes_types_and_nonfinite_values(self):
        for fields in ({"ports": ["TX"] * 4}, {"z_real_ohm": [[0] * 4] * 3},
                       {"z_real_ohm": [[True] * 4] * 4}, {"frequency_Hz": False},
                       {"z_real_ohm": [[float("nan")] * 4] * 4},
                       {"z_real_ohm": [[float("inf")] * 4] * 4},
                       {"z_imag_ohm": [["1"] * 4] * 4}):
            with self.subTest(fields=fields):
                write_bundle(self.folder, raw_edits=fields)
                with self.assertRaises(ValueError):
                    load_fourport_bundle(self.folder)

    def test_rejects_ambiguous_json_and_unrecognized_manifest_fields(self):
        for raw in (b'{"schema": 1, "schema": 2}', b'\xff', b'[' * 2000 + b']' * 2000):
            with self.subTest(raw=raw[:16]):
                write_bundle(self.folder, raw_bytes=raw)
                with self.assertRaisesRegex(ValueError, "JSON"):
                    load_fourport_bundle(self.folder)
        for fields in ({"matrix_path": "../raw_fourport.json"}, {"run_id": "../case-1"},
                       {"model_sha256": ""}, {"schema": "unknown"}):
            with self.subTest(fields=fields):
                write_bundle(self.folder, manifest_edits=fields)
                with self.assertRaises(ValueError):
                    load_fourport_bundle(self.folder)

    def test_only_explicitly_selected_model_is_hashed_and_mismatch_is_rejected(self):
        write_bundle(self.folder, raw_edits={"model": "not-a-file-to-open.mph"})
        bundle = load_fourport_bundle(self.folder)
        model = self.folder / "chosen.mph"
        model.write_bytes(MODEL_BYTES)
        verify_fourport_model(bundle, model)
        self.assertEqual(model.read_bytes(), MODEL_BYTES)
        model.write_bytes(b"different bytes")
        with self.assertRaisesRegex(ValueError, "does not match"):
            verify_fourport_model(bundle, model)
