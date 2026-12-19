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
receiver selection or safe operation. To review saved circuit tables without
replay, use **Browse stored study** as described below.

For Python workflows, `load_fourport_bundle(folder)` returns an immutable
`FourPortBundle` and `verify_fourport_model(bundle, path)` checks the declared
digest against an explicitly selected file. Invalid or unreadable inputs raise
`ValueError`. Both functions are in `simulation_assistant.fourport_bundles`.

## Review stored cases and receiver selections

From **Runs > Four-port results > Browse stored study**, choose **Open results
folder** and select the study's results-table folder (for example
`03_RESULTS_TABLES`). The browser never opens a model or modifies source files.
It reads these local exports directly:

| File | Use |
|---|---|
| `matched_physical_42_states.csv` | Own-tuning cases, required |
| `matched_physical_best_14.csv` | Recorded picks, required; must agree with the stored cases and their flags |
| `matched_common_tuning_84_states.csv` | Common-tuning cases, optional; includes the recorded control source |
| `presentation_data.json` | Optional declared source and image evidence; rows link only when their displayed values and case identity agree |
| `images/` | Optional local PNG copies referenced by the evidence |

Use **View** to switch between Own tuning, Recorded selections and Common
tuning. Layout and pose filters apply to all views; **Controls from** applies
only to Common tuning. The counts describe loaded rows, not generated cases.
The common table contains both control-source settings; its 84 rows are a
separate view, not 84 additional own-tuning cases. A recorded pick and an
achieved power target are separate facts. Blank numeric values are unavailable,
not zero. An invalid import keeps the previous study.

Select a row to see its stored AC/RMS metrics and matching declared run and
checksums. Missing or unmatched sources remain unavailable. Absolute paths
from the original evidence are never opened. Figure preview uses only a local
PNG copy with matching figure and model declarations and a matching file
checksum. Operating figures are shown only for the matching own-tuning pick;
they are not reused as results for other receivers or common tuning. The
preview does not establish FEM acceptance or independently validate a run.

The browser does not reinterpret or rerank picks, choose a coil, or launch
COMSOL. The fixed-control replay below is a separate, explicit action.

### Compare the three recorded receiver choices

After loading the study, choose **Compare receivers**. If a browser row is
selected, the comparison opens at that layout, pose and tuning context. The
comparison shows one context at a time; **Common tuning** labels the control
source in each group and never uses Own tuning as a fallback.

Each column is a fixed receiver position. Compare load/input power, AC
efficiency, RMS currents and voltages, losses, and the declared source run.
**Recorded selection**, **Power target met**, and **Stored status** are separate
rows. A missing receiver has no stored row; blank metrics stay **Not recorded**.
The current table format records the maximum open-receiver terminal voltage,
not the voltage of each inactive terminal or the binding limit. The comparison
does not infer either value or report FEM acceptance.

### Replay recorded Own tuning operating points

1. Load the results tables with their matching `presentation_data.json`.
   Open **Compare receivers**, choose **Own tuning**, and select a layout,
   pose, and **Replay receiver**.
2. Select **Replay selected**, then explicitly pick the `raw_fourport.json` for
   that layout and pose from its stored run. The file checksum must match the
   selected row's declared source; the port order and frequency must match the
   recorded controls. No path from the presentation JSON is opened.
3. Review the stored values, replayed values, signed differences and checks
   in the separate result window. Missing stored values or replay inputs
   prevent a full match.

The replay uses the archived layout's frequency, series capacitances, load
and capacitor ESR. It uses the **recorded operating source voltage** from the
selected row, not the nominal source voltage. It does not retune, calculate a
new source limit, rank receivers or modify any stored row. Common tuning is
separate and is not replayed by this workflow.

Only TX and the chosen receiver carry current. The other receiver terminals
are open; their individual RMS voltage phasors come from the corresponding
full impedance rows, using the active RMS currents. The stored maximum
open-terminal voltage is included in the comparison. The check is an offline
AC-source-to-AC-load circuit calculation, not a new FEM solve or acceptance.
The absolute AC power-balance residual divided by input power must be at most
`1e-8`. Each difference must be at most
`max(1e-8, 1e-8 * abs(stored))` in the displayed unit, with the absolute floor
covering values near zero.

### Audit all recorded Own tuning cases

1. In **Compare receivers > Own tuning**, select **Audit Own tuning** and
   choose a local archive folder containing the source matrices. If nominal
   and offset runs are in separate subfolders, select their shared parent.
   The scan considers files named `raw_fourport.json` up to seven directory
   levels below the chosen folder, subject to file and scan limits. It uses
   checksums, not folder names, to pair matrices with rows.
2. Review **Match**, **Different**, and **Incomplete**. A match passes all
   recorded-value and balance checks. A difference means a calculated value
   disagrees with a stored value. An incomplete row lacks usable evidence,
   replay inputs, reference values, or a valid circuit result.
   Recorded picks are counted separately and can be filtered without
   recalculating receiver selection. On the full reference study, expect 42
   case rows and 14 recorded picks.
3. Use **Save full CSV** to write the full audit, even when the on-screen view
   is filtered. The export preserves recorded target and selection flags and
   includes signed differences where available. It omits archive paths and
   will not overwrite an existing file.

The audit reads the archive and does not change models, recorded results, or
the run queue. Treat the exported numerical data as study results when
deciding whether to share it.

### Browse the three-layout WiRoad study

1. In the desktop app, open **Runs > Four-port results > Browse WiRoad study**.
2. Choose **Open WiRoad CSV** and select `three_layout_states.csv` from the
   report's evidence folder. The browser reads only the selected CSV, not
   sibling files or referenced models.
3. Filter by **Layout**, **Pose**, or **Receiver**. Enable **Recorded
   selections only** to show the rows marked by the report. Select a row to
   see the recorded load, AC efficiency, and frequency. The full report has
   63 rows and 21 selections across Circular Baseline, Circular Overlap, and
   Square; the summary always shows the counts in the loaded table.

**Recorded pick**, **Target met**, **Circuit status**, and **Native status**
are separate. The browser does not rank receivers, interpret native status as
FEM acceptance, or launch COMSOL. A compatible subset shows only its own rows
and picks. Blank numeric values display as **Not recorded**. Invalid imports
leave the last accepted table visible. The legacy **Browse stored study**
workflow remains separate.

The WiRoad release CSV must be UTF-8 (a BOM is accepted). Required columns
are `layout`, `pose`, `receiver`, `offline_best`, `target_met`, `status`,
`native_status`, `load_W`, and `AC_efficiency_percent`. If present,
`frequency_Hz` is displayed in the detail view. Duplicate receiver rows or
multiple picks for a layout and pose are rejected.
