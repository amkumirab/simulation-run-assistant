# Simulation Run Assistant

[![Tests](https://github.com/amkumirab/simulation-run-assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/amkumirab/simulation-run-assistant/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A lightweight, zero-runtime-dependency control plane for reproducible simulation
sweeps. It queues parameter sets in SQLite, runs them through pluggable solver
adapters, stores result artifacts, exposes a live local dashboard, and can send
Telegram notifications.

> **Project status:** MVP / portfolio project. The included electromagnetic
> adapter is a deterministic demo model, not an engineering solver. The COMSOL
> adapter requires a local installation and compatible licenses.

## See a real WPT example

The native circuit workspace below is running on five stored results from a
3D COMSOL wireless-power-transfer study. It identifies three electrically
acceptable scenarios and two that exceed current and capacitor-voltage limits.

![Native WPT circuit analysis using stored COMSOL results](docs/images/wpt-circuit-study.png)

Follow the [worked example](docs/WPT_WORKED_EXAMPLE.md) for screenshots,
expected results, and a replay command that works without a COMSOL license.
The shared dataset contains completed simulation outputs, not hardware measurements.

The [Design Scenario Campaign guide](docs/DESIGN_SCENARIO_CAMPAIGNS.md) shows
how to compare several geometries with named gap, offset and tilt cases. Each
geometry uses its own nominal circuit controls, and missing coverage cannot pass.

![Native multi-scenario campaign using stored WPT results](docs/images/wpt-design-results.png)

The [operating-envelope guide](docs/OPERATING_ENVELOPES.md) shows how to calculate
source-amplitude setpoints, constrained power capacity and derating at those
samples. It includes a local replay, screenshots and portable CSV/HTML evidence.

![Native WPT source-amplitude envelope](docs/images/wpt-envelope-results.png)

The [scalable sweep workspace guide](docs/SCALABLE_SWEEP_WORKSPACE.md) shows
complete batch history, status counts and paginated native tables. Numeric
comparison, ranking and CSV export no longer stop at the latest 500 results.
The checks include two new copied-model COMSOL solves and a separate 10,000-job
synthetic history test; synthetic records are never presented as physics data.

![Native sweep workspace with two new COMSOL gap solves](docs/images/sweep-workspace-live/sweep-workspace.png)

### Compare saved fields at fixed sensors

Try the included aligned/30 mm RX-offset WPT example without COMSOL or private
model files. After the development setup below, run from the repository root:

```powershell
.\.venv\Scripts\python.exe examples/replay_saved_comsol_fields.py --desktop --output-dir artifacts
```

The window is explicitly labeled **STORED COMSOL RESULT REPLAY**. It compares
nine fixed +Z sensors and exports the comparison into a new artifact directory.
These are saved simulation fields, not measured hardware or calibrated sensor
voltages. The [saved-field example](examples/saved_field_wpt/README.md) explains
the expected numbers and a headless check. To sample your own solved 3D models,
follow the [COMSOL field sampling guide](docs/COMSOL_FIELD_SAMPLING.md).

## Why this project exists

Long simulation sweeps are easy to lose track of: inputs live in separate files,
failed runs are hard to retry, and progress is only visible on the machine doing
the work. Simulation Run Assistant puts a small, inspectable orchestration layer
around that workflow without requiring Redis, Docker, or a cloud account.

### Current features

- JSON manifests with explicit jobs or Cartesian parameter sweeps
- Persistent SQLite queue with atomic claiming, pause/resume controls, and recovery
- Failure isolation, reversible cancellation, active-run stopping, and retries
- Pluggable simulation adapter interface and official COMSOL batch bridge
- Deterministic electromagnetic mock adapter for demos and CI
- Per-job JSON results and dependency-free SVG response plots
- Guided local web assistant for COMSOL connection checks, run setup, queueing,
  targeted execution, monitoring, details, and retries
- Native desktop assistant with no browser or local web server requirement
- Native WPT model briefs with sourced assumptions, explicit unknowns and
  user-declared confirmation dates, saved separately from simulation models
- Fixed sensor layouts and complex magnetic-field scenario comparison
- Read-only sampling of explicit saved Cartesian 3D COMSOL states, with
  cancellation, stale-result rejection and portable source evidence
- Live COMSOL stage, percentage, elapsed time, activity warning, and log monitoring
- Local workspace profiles for recent models, COMSOL targets, formulas, and sweep presets
- COMSOL Plot Group discovery, viewing, sweep comparison, and portable reports
- Native parameter-sweep builder with Cartesian preview, sequential execution,
  and runtime estimates based on recent COMSOL runs
- Duplicate-run preflight with reusable-result detection and new-job-only estimates
- Safe custom output formulas and comparison across successful simulation states
- Batch-filtered comparison charts, highest-value highlighting, and CSV export
- Complete searchable sweep history with grouped status counts, paginated tables
  and full-batch numeric comparison/ranking exports
- Constrained sweep ranking with maximize/minimize objectives and CSV export
- Unit-aware parameter comparison with SI normalization and dimension checks
- Versioned COMSOL model contracts with pre-run compatibility and limit checks
- COMSOL result-pipeline inspection with freshness states and corrective guidance
- Scientific result validation for bounds, reciprocity, solver diagnostics, and freshness
- Dry-run artifact retention with pinning, protected reference runs, and cleanup history
- Resumable 36-state WPT baseline campaigns with readiness and capacity estimates
- Series-Series WPT operating-point analysis with fixed-control stress screening
- Resumable multi-design scenario campaigns with independent nominal controls,
  saved configurations, coverage gates, and CSV/HTML engineering evidence
- Offline source-amplitude envelopes with explicit RMS source/current/capacitor
  limits, derating, sampled power charts, and incomplete-evidence gates
- Multi-objective Pareto fronts with weighted trade-off scoring and portable reports
- Robust misalignment grouping with coverage gates, worst-case ranking, and heatmaps
- Reference-model validation with unit-aware pairing and explicit error tolerances
- Resumable reference campaigns generated from selected primary design states
- Automated mesh convergence studies with cost comparison and portable reports
- Authorized Telegram command bot and success/failure notifications
- Unit tests on Python 3.10 and 3.12 through GitHub Actions
- No third-party runtime dependencies

## Architecture

```mermaid
flowchart LR
    A["JSON batch manifest"] --> B["SQLite job queue"]
    B --> C["Simulation runner"]
    C --> D{"Adapter"}
    D --> E["Mock EM model"]
    D --> F["COMSOL batch"]
    C --> G["JSON + SVG artifacts"]
    C --> H["Telegram bot and notifications"]
    B --> I["Local dashboard"]
```

The adapter boundary keeps solver-specific behavior out of the orchestration
code. Adding another solver does not require changes to queueing, retries,
reporting, or the dashboard.

## Quick start

Requirements: Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
sim-assistant init
sim-assistant enqueue examples/em_sweep.json
sim-assistant run
sim-assistant list
```

On Windows PowerShell, replace the `source` line with:

```powershell
.venv\Scripts\Activate.ps1
```

Each successful job creates:

```text
artifacts/
`-- job-000001/
    |-- result.json
    `-- response.svg
```

Open the live dashboard in a second terminal:

```bash
sim-assistant serve
```

Then visit [http://127.0.0.1:8080](http://127.0.0.1:8080). The guided workflow
detects the COMSOL executable, checks an MPH model and its licenses, imports
model parameters, and lets you queue or start a run. Model paths remain in the
current browser session and are not saved by the dashboard.

### Native desktop mode

On a workstation with Tkinter available (included with standard Windows Python),
start the native application instead of the web dashboard:

```powershell
sim-assistant desktop
```

The desktop workspace provides native file pickers, COMSOL validation, editable
model inputs, computed-output formulas, Run now and Queue only actions, run
details, local artifact access, and visual comparison for repeated simulation
states. It does not start an HTTP server or require a browser.

After **Check connection**, the workspace reports whether the selected target's
result pipeline is **Fresh**, **Stale**, **Incomplete**, or **Unknown**. Choose
**View pipeline** to inspect the exact Study, Dataset, Derived Values, and Table
links, along with the expressions, units, Job Sequence steps, and recommended
corrections. See [`docs/RESULT_PIPELINE.md`](docs/RESULT_PIPELINE.md).

The **Runs** tab also provides persistent **Pause queue**, **Cancel selected**,
**Stop selected**, and **Recover interrupted** controls. Pausing prevents the next
job from starting, while Stop selected targets the active solver process and keeps
the cancelled run in history. Recovery is always explicit so an active worker in
another terminal is not mistaken for an interrupted run.
See [`docs/QUEUE_CONTROL.md`](docs/QUEUE_CONTROL.md) for the safe workflow.

While a COMSOL job is running, the queue displays the latest percentage and
solver stage parsed from `comsol.log`. Double-click the row to open **Live
monitor**, which refreshes the elapsed time, last activity, recent log output,
and stop control without blocking the desktop interface. A warning appears after
five minutes without new log output; this is a diagnostic signal, not an
automatic failure. See [`docs/LIVE_RUN_MONITOR.md`](docs/LIVE_RUN_MONITOR.md).

Choose **Review plan** before starting or queueing a sweep to detect states that
already succeeded, are already scheduled, or repeat inside the current request.
The same preflight runs automatically during submission. You can skip duplicates
and reuse existing results, run every state again, or return to the workspace.
See [`docs/RUN_PREFLIGHT.md`](docs/RUN_PREFLIGHT.md) for identity and privacy
details.

Use the **Workspace profile** controls to save a repeatable local setup. A profile
remembers the COMSOL executable, MPH model, Study or Job Sequence, timeout, core
count, run label, raw parameter values, Fixed/Sweep modes, and computed-output
formulas. Profiles are ordered by recent use and the last saved profile is
restored when the desktop app starts. Select **Duplicate** to create a variant or
**Delete** to remove only the local profile without affecting simulation results.
After a connection check, the workspace also lists the model's saved 1D, 2D,
and 3D Plot Groups. Select up to 12 plot tags to preserve the intended visual
outputs in the profile. Each selected plot is exported as a PNG after a
successful solve and stored in that job's `plots` artifact directory. Export
status and individual plot errors appear in the native job-details window.
Double-click a completed queue row and open **Results** to browse the images,
move between Plot Groups, inspect dimensions and file sizes, or open the original
PNG in the system image viewer. No browser or local server is involved.
Use **Compare runs** for any preview to place the same Plot Group from successful
jobs in that batch side by side. Each comparison card shows its job number,
parameter state, image size, and original PNG action, while the selected job is
clearly marked.
Choose **Export report** from the comparison gallery to create one portable HTML
file containing every displayed PNG and its full parameter table. The report is
responsive, printable, and can be opened or shared without the database,
artifact folders, a local server, or an internet connection.

Profiles are stored in `.sim-assistant/profiles.json`, which is excluded by the
repository's `.gitignore`. **Export template** creates a shareable JSON template
that deliberately excludes both the COMSOL executable path and MPH model path.
Review parameter and formula names before publishing an exported template if the
model contract itself is confidential.

For a parameter sweep, change one or more input rows from **Fixed** to **Sweep**.
Enter either an explicit comma-separated list or an inclusive numeric range:

```text
70[kHz], 80[kHz], 90[kHz]
70:100:10[kHz]
```

The workspace previews the Cartesian job count and estimates the sequential
runtime from recent successful COMSOL runs. Sweep jobs run one at a time to
respect the default local license-seat workflow. The **Compare runs** tab can
filter one batch, plot a numeric input against an output metric, identify the
highest result, and export the visible rows as CSV.

Use **Rank results** after a sweep to select a numeric output or computed formula
as the objective, choose **Maximize** or **Minimize**, and add optional limits on
model inputs or result outputs. Runs with missing values are reported separately
from runs rejected by a constraint. The best feasible run is highlighted;
double-click any ranked row to open its complete job details. Ranking CSV files
contain the objective, evaluated constraint values, and input state without local
artifact paths. See [`docs/RESULT_RANKING.md`](docs/RESULT_RANKING.md).

Choose **Pareto analysis** from **Rank results** when a design must balance two or
more outputs. Each objective can be maximized or minimized and assigned a positive
weight. Pareto front membership is determined only by dominance; weights order
the trade-off candidates using a normalized compromise score without changing
which runs are non-dominated. The analysis can reuse the unit-aware feasibility
constraints configured in the ranking workspace, excludes scientifically rejected
results, explains which jobs dominate each design, and exports CSV or portable
HTML reports. Selected designs can be pinned directly from the results. See
[`docs/PARETO_ANALYSIS.md`](docs/PARETO_ANALYSIS.md).

Choose **Robust analysis** from **Rank results** to compare fixed designs over a
complete set of `xoff`, `yoff`, and `tilt` conditions. The workspace reports
coverage, worst-case and average performance, change from the aligned state, and
an offset/tilt heatmap. Incomplete, unvalidated, or scientifically rejected design
groups remain visible for diagnosis but cannot receive a rank. See
[`docs/ROBUST_MISALIGNMENT.md`](docs/ROBUST_MISALIGNMENT.md).

Choose **Reference validation** from **Rank results** after running selected designs
with a higher-fidelity model in a separate batch. Map equivalent inputs and outputs,
set relative or absolute error tolerances, and inspect Passed, Warning, Failed, or
ineligible pairs. Validation links can be saved locally, and CSV or self-contained
HTML reports contain no local model paths. See
[`docs/REFERENCE_MODEL_VALIDATION.md`](docs/REFERENCE_MODEL_VALIDATION.md).

Use **Build campaign** inside Reference validation to generate only the
higher-fidelity states required by the selected primary Jobs. The builder checks
the connected reference-model contract and result pipeline, previews mapped inputs,
estimates time and storage, avoids accepted or active duplicates, and resumes
failed or rejected states. See
[`docs/REFERENCE_VALIDATION_CAMPAIGNS.md`](docs/REFERENCE_VALIDATION_CAMPAIGNS.md).

Every completed run also receives a separate scientific-validation state:
**Valid**, **Warning**, or **Rejected**. Validation can enforce required outputs,
physical ranges, reciprocal quantities, fresh result pipelines, solver warnings,
convergence, and mesh-quality limits. A rejected solve remains available for
diagnosis but is automatically excluded from result ranking. Open a run's
**Validation** tab for its findings and corrective actions. See
[`docs/SCIENTIFIC_VALIDATION.md`](docs/SCIENTIFIC_VALIDATION.md).

Open **Storage manager** from the **Runs** tab before or after a large sweep to
inspect disk usage without changing any files. Retention rules can target old
runs, keep a chosen number of recent runs per batch, enforce a total-size limit,
or remove only copied `output.mph` files. The manager always produces a preview
and requires confirmation. Active jobs, pinned runs, the current ranked best
result, and the latest accepted result in each batch are protected automatically.
Cleanup preserves database history and normalized result metrics. See
[`docs/ARTIFACT_RETENTION.md`](docs/ARTIFACT_RETENTION.md).

Choose **WPT campaign** from the **Runs** tab to prepare the standard 36-state
alignment sweep over gap, lateral offset, and tilt. The campaign opens only after
the selected model contract is accepted and the Job Sequence result pipeline is
Fresh. It reuses accepted results, recognizes queued and running states, and can
submit only missing, failed, rejected, or unvalidated states after an interrupted
session. The workspace also estimates sequential runtime and output-model storage
from recent COMSOL jobs and exports portable CSV or HTML status reports. See
[`docs/WPT_BASELINE_CAMPAIGN.md`](docs/WPT_BASELINE_CAMPAIGN.md).

Choose **Circuit study** from **Runs** after a batch has produced the complete
two-port impedance metrics. Select one nominal job, review the automatic result
mapping, and set target power plus current, capacitor-voltage, power-retention,
and energy-balance limits. The workspace tunes a Series-Series equivalent at the
nominal point, then keeps compensation, load, frequency, and source voltage fixed
while evaluating every scenario in the batch. This reveals electrical stress that
would be hidden by retuning each offset or gap state. CSV and portable HTML exports
preserve the results without model paths. See
[`docs/WPT_CIRCUIT_STUDY.md`](docs/WPT_CIRCUIT_STUDY.md).

Dimensional parameter values are normalized before charting or constraint
evaluation, so `0.15[m]`, `15[cm]`, and `150[mm]` compare as the same length.
Unknown units, non-finite values, and incompatible physical dimensions are not
silently reduced to their leading number. See
[`docs/QUANTITIES.md`](docs/QUANTITIES.md) for supported units and safety rules.

Computed outputs are safe arithmetic expressions over normalized numeric result
metrics. For example:

```text
solve_time_ratio = comsol_duration_seconds / comsol_reported_total_seconds
coupling = mutual_inductance / sqrt(primary_inductance * secondary_inductance)
```

Physical output symbols from COMSOL tables are fresh only when a COMSOL job
sequence reevaluates Derived Values after solving. Study-only runs deliberately
exclude saved tables from fresh metrics.

## Batch manifests

A compact sweep creates one job for every combination:

```json
{
  "name": "rectangular-waveguide-demo",
  "adapter": "mock-em",
  "fixed": {
    "width_mm": 20.0,
    "length_mm": 50.0,
    "relative_permittivity": 1.0
  },
  "sweep": {
    "frequency_ghz": [6.0, 8.0, 10.0, 12.0]
  }
}
```

For unrelated parameter sets, use an explicit `jobs` list instead. See
[`examples/explicit_jobs.json`](examples/explicit_jobs.json).

## CLI reference

```text
sim-assistant init                     Initialize the database
sim-assistant enqueue MANIFEST         Add a batch to the queue
sim-assistant run [--limit N]          Process queued jobs
sim-assistant list [--status STATUS]   List recent jobs
sim-assistant show JOB_ID              Print one complete job as JSON
sim-assistant retry JOB_ID             Requeue a failed or cancelled job
sim-assistant cancel JOB_ID            Cancel one queued job
sim-assistant stop JOB_ID              Request a stop for one running job
sim-assistant pause                    Pause new queue claims
sim-assistant resume                   Resume queue processing
sim-assistant recover [--fail]         Resolve interrupted running jobs
sim-assistant serve [--port 8080]      Start the local dashboard
sim-assistant desktop                  Start the native desktop assistant
sim-assistant telegram-id              Discover recent Telegram chat IDs
sim-assistant bot                      Run the authorized Telegram command bot
sim-assistant comsol-check             Inspect COMSOL and MPH license requirements
```

Use `--database` and `--artifacts` before the subcommand to override runtime
locations:

```bash
sim-assistant --database data/runs.db --artifacts output run
```

## Telegram bot and notifications

Notifications are disabled by default. Set both environment variables before
running the worker:

```text
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

Copy `.env.example` as a reference, but do not commit credentials. Notification
errors are logged and never change a completed simulation into a failed job.

After configuring the authorized chat ID, start the interactive long-polling
bot with:

```bash
sim-assistant bot
```

It supports `/status`, `/jobs`, `/job`, `/run`, `/retry`, `/cancel`, `/stop`,
`/pause`, `/resume`, and `/help`. Commands
from chats other than `TELEGRAM_CHAT_ID` are ignored. See the complete
[Telegram setup guide](docs/TELEGRAM_BOT.md).

## Testing

The test suite only uses Python's standard library:

```bash
python -m unittest discover -s tests -v
```

## Adding another solver

Implement the small `SimulationAdapter` interface:

```python
from simulation_assistant.adapters.base import SimulationAdapter, SimulationCancelled
from simulation_assistant.types import SimulationResult


class MySolverAdapter(SimulationAdapter):
    name = "my-solver"

    def run(
        self,
        parameters: dict,
        *,
        work_dir=None,
        cancel_requested=None,
    ) -> SimulationResult:
        if cancel_requested and cancel_requested():
            raise SimulationCancelled("Stop requested by user")
        # Call the solver and normalize its output.
        return SimulationResult(metrics={}, series=[], metadata={})
```

Register the adapter in `SimulationRunner`, then use its name in a manifest.

## COMSOL batch integration

The `comsol` adapter copies the configured MPH model into a job-specific
artifact directory, applies manifest parameters through COMSOL's `-pname` and
`-plist` batch options, runs one study or job sequence, stores `output.mph` and
`comsol.log`, and extracts saved numerical tables into `result.json`.

Configure `COMSOL_EXECUTABLE`, `COMSOL_MODEL_PATH`, and optionally
`COMSOL_STUDY_TAG` and `COMSOL_CONTRACT_PATH`, then validate the setup:

```bash
sim-assistant comsol-check
```

See [`docs/COMSOL_INTEGRATION.md`](docs/COMSOL_INTEGRATION.md) for the full
configuration. See [`docs/MODEL_CONTRACT.md`](docs/MODEL_CONTRACT.md) for the
versioned contract schema, desktop preflight states, and WPT example.
See [`docs/MESH_CONVERGENCE.md`](docs/MESH_CONVERGENCE.md) for model preparation,
ordered mesh levels, convergence rules, and report interpretation.

## Scientific roadmap

Open **Runs > Four-port results** to review a stored WPT impedance matrix
offline. The workspace checks the bundle's checksum and declared port order,
frequency and phasor convention before rendering the real and imaginary parts.
Optional MPH checksum verification checks file identity only. See the
[four-port bundle guide](docs/WPT_FOURPORT_BUNDLES.md) for the format and
boundaries; preview does not run COMSOL or validate the FEM result.
Choose **Browse stored study** from that workspace to filter recorded circuit
cases and receiver picks, inspect declared run references and preview matching
local figures without replaying or reranking the results.
Use **Compare receivers** to put the three recorded receiver states side by
side for one layout, pose and tuning context.
In **Own tuning**, **Replay selected** checks a recorded operating point for
the chosen receiver against its source matrix. **Audit Own tuning** checks the
study in batch, flags missing evidence, and can save a CSV without invoking
COMSOL. See the [replay and audit guide](docs/WPT_FOURPORT_BUNDLES.md#replay-recorded-own-tuning-operating-points).

Use **Four-port results > Browse WiRoad study** to open the report's
three-layout CSV. Filter by layout, pose, or receiver, or show only recorded
selections. This is a separate read-only view, not an extension of the legacy
study's circuit replay. See the [WiRoad import guide](docs/WPT_FOURPORT_BUNDLES.md#browse-the-three-layout-wiroad-study).

For spatial-field review, open **Runs > Field samples**. Import explicitly
declared complex-field CSV data, define fixed sensor locations/directions and
compare named scenarios with an exact saved workspace. These are ideal-axis
field projections, not calibrated MTJ voltages or a moving-vehicle controller.
See the [field samples guide](docs/FIELD_SAMPLES.md) for the format, metadata,
missing-evidence rules and an isolated synthetic desktop example.

To read real saved solutions, define a sensor layout and choose **Sample saved
COMSOL fields**. Select exact states from solved Cartesian 3D models, name the
scenarios and compare complex Bx/By/Bz at fixed locations. No new solve or source
save is performed. The [saved-solution sampling guide](docs/COMSOL_FIELD_SAMPLING.md)
explains explicit excitation/phase declarations and portable source bundles.

For the sensor-alignment track, the next steps are a datasheet-backed MTJ
response model, position datasets with ground truth kept separate from model
inputs, baseline coil-selection comparison with an agreed multi-coil model,
then clearly labeled static-scenario replay. Confirm the intended field with
the research team first: the charging-coil AC field is not automatically the
vehicle's magnetic signature. No calibrated sensor response or vehicle-position
estimator is included in the current field workspace.

Open **Runs > Model brief** to record the specifications and assumptions behind
one revision of a model. Keep proposed dimensions, unknown layer arrangements
and confirmed specifications distinct, with units and sources. This offline
editor saves a separate JSON file; it does not change an MPH model or certify
results. See the [model brief guide](docs/MODEL_BRIEFS.md) for the native workflow
and an explicitly illustrative example.

Open **Runs > Geometry inspector** to read saved 3D COMSOL domain bounds from
a private copy, select layers and inspect an explicitly schematic XZ envelope
view. Export portable JSON/CSV or create a separate proposed Model Brief.
No geometry build or solve starts here, and envelope separation is not certified
clearance. The [geometry inspector guide](docs/GEOMETRY_INSPECTOR.md) includes
real original/overlap/control snapshots, actual native captures and license-free
offline replay; no private MPH files are published.

From the inspector, select **Compare snapshots** to map corresponding parts in
two stored models explicitly, compare signed global-envelope changes in mm and
export a traceable CSV. No identity is inferred from domain IDs. See the
[geometry comparison guide](docs/GEOMETRY_COMPARISON.md) for frame declarations,
comparison thresholds and worked Original/Overlap/Control examples.
Use **Save session / Load session** to retain both snapshots, part mappings and
threshold in one portable JSON. Reopened sessions require fresh coordinate-frame
confirmation and comparison; CSV remains a separate report. See the
[comparison session guide](docs/GEOMETRY_COMPARISON_SESSIONS.md).

Choose **Sensor placement** in Geometry inspector or Field samples to preview
copied sensor positions/directions alongside explicitly selected geometry
envelopes in XY and XZ. Confirm comparable global frames before drawing or
exporting a traceable SVG. This is not CAD, clearance or a field/MTJ response.
See the [placement guide and real-geometry example](docs/SENSOR_PLACEMENT.md).

The opt-in **Field overlay** tab binds complete saved-field evidence bundles to
matching current-model geometry after separate frame and solution-state
declarations. Compare ideal-axis amplitudes/phase, inspect complex Bx/By/Bz and
export a traceable SVG; missing samples are unavailable, never zero-filled.
See the [field overlay guide and actual saved-result replay](docs/SENSOR_FIELD_OVERLAY.md).
No new solve, interpolation, calibrated MTJ output or vehicle detection is implied.

From Field overlay, open **Sensor profiles** to save hypothetical design limits
or user-documented device declarations, then screen accepted fields against
frequency and signed sensitivity-axis B ranges. A datasheet is optional for
hypothetical exploration; unknown limits/bias stay unavailable, not zero.
Sensitivity/noise are recorded only. See the [sensor profile guide and worked
assumption-based replay](docs/SENSOR_PROFILES.md); no hardware detectability or
calibration is claimed.

For bounded input exploration, open **Runs > Experiment planner** in the native
app. Configure continuous quantities and integer counts, choose a state budget
and seed, inspect the exact points, then save or explicitly queue/run them.
Accepted and active matching jobs are reused. See the
[experiment planner guide](docs/EXPERIMENT_PLANNER.md) for setup, resume rules,
limits and separate stored-result/unsolved examples.

Versioned WPT model contracts now define visible design inputs, protected
internal parameters, required outputs, units, table bindings, and safe limits.
COMSOL result-pipeline inspection now verifies the links between Study, Dataset,
Derived Values, Table, and Job Sequence steps before treating outputs as fresh.
Post-run scientific validation now separates solver completion from result
acceptance and prevents rejected states from entering design ranking.
The current WPT workflow now includes baseline campaigns, design comparison,
reference validation, mesh convergence, fixed-control circuit screening, and
resumable named scenario campaigns for multiple candidate geometries.
Source-amplitude envelopes now calculate constrained modeled power and derating
at accepted named scenarios; they do not infer a continuous safe operating range.
The next increments extend that evidence into a reproducible controller and
optimization workflow:

1. Extend sampled source-amplitude envelopes to validated frequency/load control
   strategies when the model contract and frequency-dependent evidence support them.
2. Extend the budgeted mixed continuous/integer experiment planner toward
   evidence-driven refinement, without treating sampled designs as global optima.
3. Rank candidates by robust multi-scenario objectives and constraints rather
   than nominal performance alone.
4. Generate a traceable design-decision report from accepted simulation,
   convergence, circuit, robustness, and reference evidence.

Production and reference MPH files remain local and are never committed to this
repository.

## Project structure

```text
src/simulation_assistant/
|-- adapters/       # Solver boundary, mock model, COMSOL batch adapter
|-- campaigns.py    # Resumable WPT campaign planning and portable reports
|-- design_campaigns.py # Multi-geometry scenario planning and independent circuit analysis
|-- design_campaign_reports.py # Saved campaign configurations and evidence reports
|-- design_campaign_ui.py # Native design/scenario editor and sequential execution
|-- operating_envelopes.py # Sampled source-amplitude capacity and derating calculations
|-- envelope_reports.py # Portable, path-free envelope evidence and HTML power charts
|-- envelope_ui.py # Native offline envelope settings, charts and evidence viewer
|-- cli.py          # Command-line interface
|-- desktop.py      # Native Tkinter assistant
|-- field_samples.py # Complex fields, fixed sensors and axis projections
|-- field_sample_files.py # Bounded CSV/JSON workspaces and comparison exports
|-- field_sample_ui.py # Native field import, layout and scenario comparison
|-- comsol_field_sampling.py # Read-only saved-state extraction and source evidence
|-- comsol_field_ui.py # Explicit saved-state selection and background sampling
|-- SavedFieldSampler.java # Packaged COMSOL saved-solution evaluation helper
|-- formulas.py     # Safe computed-output expression engine
|-- model_contract.py # Versioned model interface and compatibility checks
|-- manifest.py     # JSON validation and sweep expansion
|-- mesh_convergence.py # Resumable mesh studies, convergence, and reports
|-- notifications.py
|-- pareto.py       # Multi-objective dominance, trade-off scores, and reports
|-- plot_artifacts.py # Safe plot lookup and native preview helpers
|-- profiles.py     # Local workspace profiles and sanitized template export
|-- quantities.py   # Unit parsing, dimensions, and SI normalization
|-- ranking.py      # Constrained objective ranking and CSV export
|-- reference_campaigns.py # Resumable higher-fidelity validation campaigns
|-- reference_validation.py # Cross-model pairing, tolerances, and reports
|-- retention.py    # Safe artifact inventory, retention plans, and cleanup
|-- robustness.py   # Grouped misalignment metrics, coverage, fronts, and reports
|-- result_pipeline.py # COMSOL output lineage and freshness inspection
|-- telegram_api.py # Minimal Telegram Bot API client
|-- telegram_bot.py # Authorized long-polling command bot
|-- reporting.py    # JSON and SVG artifacts
|-- runner.py       # Failure-isolated worker loop
|-- storage.py      # SQLite queue and state transitions
|-- sweeps.py       # Native sweep parsing, estimates, and CSV comparison export
|-- validation.py   # Scientific result acceptance rules and findings
|-- wpt_circuit.py  # Series-Series tuning and fixed-control scenario screening
`-- web.py          # Dependency-free dashboard and JSON API
```

## Limitations

- The worker is foreground-only and processes one job at a time.
- The native interface runs COMSOL work in background threads but processes
  queue jobs sequentially to respect local license-seat constraints.
- The interactive dashboard only binds to a loopback address. Its write API is
  protected by a random in-memory token generated for each server session.
- Secrets are read from the process environment; `.env` files are not loaded
  automatically.
- Native workspace profiles are local to the current project directory and are
  not synchronized between machines automatically.
- The Telegram command bot is a foreground long-polling process.
- COMSOL requires a local installation, compatible licenses, and a known model
  contract; arbitrary MPH files cannot be interpreted automatically.
- Mesh convergence requires the connected model and Job Sequence to expose and
  apply a contract-declared mesh-control input.

## License

[MIT](LICENSE)

## Contributing and security

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before
opening a pull request. Please report security issues according to
[SECURITY.md](SECURITY.md), not in a public issue.
