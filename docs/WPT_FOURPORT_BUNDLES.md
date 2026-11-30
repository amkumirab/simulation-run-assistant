# Stored four-port WPT studies

Open **Runs > Four-port results**, then select **Open bundle folder**. The
workspace previews one impedance matrix at its recorded frequency without
starting COMSOL, creating jobs, or calculating a new circuit result. A rejected
or cancelled import leaves the previous matrix available.

## Bundle format

Use a separate folder containing these two UTF-8 JSON files:

- `raw_fourport.json` is the unmodified `wpt.fourport.v1` result. Required
  fields are `schema`, `ports`, `frequency_Hz`, `phasors`, and two 4x4
  number arrays, `z_real_ohm` and `z_imag_ohm`. Unrelated legacy evidence
  fields are not interpreted. The same declared port order indexes the rows
  and columns. No matrix entries are rescaled, reordered or averaged.
- `fourport_manifest.json` binds one matrix to its declared study, run and
  model. Use this template, replacing both digest placeholders and the study
  metadata from your evidence:

```json
{
  "schema": "wpt.fourport-bundle.v1",
  "study_id": "control-overlap",
  "run_id": "overlap_x_140_fine",
  "ports": ["TX", "RX-left", "RX-center", "RX-right"],
  "frequency_hz": 85000,
  "impedance_unit": "ohm",
  "phasor_convention": "peak",
  "matrix_sha256": "<SHA-256 of the exact raw_fourport.json bytes>",
  "model_sha256": "<model_sha256 from the matching solved run record>"
}
```

IDs are 1 to 120 ASCII letters, digits, dots, underscores, and hyphens, starting
with a letter or digit. Each named port must occur once. Both files must agree on
order, frequency, and convention. Raw convention values are `peak`, `rms`, or
the existing producer declaration `FEM peak, Pavg=0.5 Re(V conj(I)); external circuit RMS`
(which describes peak FEM phasors, not RMS). Impedance is in ohms and frequency
in Hz. Matrix and model digests must be 64 lowercase hexadecimal characters.
The manifest is limited to 16 KiB and the matrix file to 256 KiB.

For an existing run, copy only the raw JSON to the review folder. In PowerShell,
`(Get-FileHash -Algorithm SHA256 -LiteralPath .\raw_fourport.json).Hash.ToLowerInvariant()`
computes the matrix digest. Copy the `model_sha256` from the matching solve
record, not the initial source or parent model digest. The importer never
follows paths from the JSON.

## Integrity and interpretation

**Matrix checksum matched** means the file bytes match the manifest. It does
not authenticate the author or prove the matrix came from the declared model.
**Verify model file** optionally hashes a separately selected local MPH in
the background, without loading it into COMSOL. A matching hash confirms the
selected file matches the declared digest, not that the FEM result passed
validation. Without this step, the model digest stays explicitly unverified.

Preview does not check passivity, mesh or convergence, and does not infer
receiver selection or safe operation. Cases, selection, campaign evidence and
circuit replay are separate follow-up work.

For Python workflows, `load_fourport_bundle(folder)` returns an immutable
`FourPortBundle` and `verify_fourport_model(bundle, path)` checks the declared
digest against an explicitly selected file. Invalid or unreadable inputs raise
`ValueError`. Both functions are in `simulation_assistant.fourport_bundles`.
