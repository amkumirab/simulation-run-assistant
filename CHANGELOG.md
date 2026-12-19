# Changelog

All notable changes to this project are documented in this file.

## Unreleased

### Added

- Read-only WiRoad report browser for three layouts, with filters and separate
  recorded selection, target, circuit status, and native simulation status

- Fixed-control replay for any recorded Own tuning receiver, with separate
  recorded/replayed results and calculated open-terminal voltages
- Batch Own tuning replay audit with source checksum matching, recorded-pick
  filtering, and CSV export
- Side-by-side comparison of three stored WPT receiver states, with separate
  tuning contexts and explicit missing data
- Read-only WPT study tables with layout, pose and control-source filters,
  recorded receiver picks and linked local figure previews
- Read-only four-port WPT result preview with explicit port order, checksum
  and metadata checks, and optional model-file identity verification
- Portable hypothetical/documented sensor profiles and explicit frequency/axis-B
  limit screening, with unknown bias preserved and no inferred calibration/SNR
- Native profile editing, draft protection, traceable assessment JSON and actual
  saved-field replay using clearly labelled design assumptions
- Opt-in native Sensor Field Overlay with strict saved-source/state consistency
  checks, separate geometry-state/frame declarations, complex component detail,
  selected-sensor XY/XZ readings and traceable vector export
- Matching actual saved COMSOL field/geometry replay, native captures and a
  step-by-step guide; no new solve or calibrated sensor-response claim
- Native Sensor Placement Preview with explicit coordinate-frame declaration,
  equal-scale XY/XZ envelopes, sensor-axis projections and independent editor inputs
- Traceable SVG placement images and real saved-geometry replay with clearly
  illustrative sensor positions, actual native captures and a workflow guide
- Manual Save/Load for portable geometry comparison sessions with embedded
  snapshots, explicit part mappings, threshold and nested integrity checks
- Real saved-snapshot session replay, native captures and workflow guide

### Changed

- Reopened sessions require fresh coordinate-frame confirmation and recomputation
- CSV reports no longer clear the unsaved-session indicator; save session JSON
  to retain reloadable inputs, including drafts with no pairs yet

## [0.37.0] - 2026-11-07

### Added

- Native geometry comparison with explicit one-to-one part mappings and a
  required comparable-global-frame declaration
- Signed mm differences for global bounds, envelope midpoints and spans with
  an absolute comparison threshold and explicit unmapped-domain coverage
- Atomic, spreadsheet-safe comparison CSV retaining source and snapshot hashes
- Original/Overlap/Control replay with actual native captures and workflow checks

## [0.36.0] - 2026-11-04

### Added

- Native Geometry & Layer Inspector for saved finalized 3D COMSOL domain bounds
- Explicit domain selection, approximate XZ envelope schematics and declared
  parallel-stack Z-envelope separation, without implying certified clearance
- Bounded portable JSON snapshots, selected-domain CSV and separate unsaved
  proposed Model Brief drafts retaining source identity
- Real original/overlap/control geometry snapshots, license-free replay,
  actual native captures and a read-only saved-model inspection example

### Changed

- Shared private-copy compiler/batch transport with existing field sampling
- Preserved undecodable Windows compiler diagnostics rather than losing stderr
- Cleaned up isolated native test windows and timers before later GUI checks

## [0.35.0] - 2026-11-02

### Added

- Native WPT model brief editor for sourced specifications and assumptions,
  explicit unknown values and dated user-declared confirmations
- Bounded, versioned JSON save/load with atomic writes and pending-edit protection
- Illustrative model brief and isolated native workflow checks without COMSOL

## [0.34.0] - 2026-10-30

### Added

- Native saved-solution COMSOL connection from the Field Samples workspace
- Explicit dataset, solver and outer/inner state selection with saved parameters
- Fixed-location complex Cartesian field extraction across named source models
- Cancellable background sampling with source-hash and stale-input rejection
- Portable CSV/workspace/source-evidence bundles with completion and hash records
- Reproducible saved-WPT checks without solving or changing original models
- License-free replay of included saved WPT fields with integrity checks,
  isolated native comparison and CSV exports
- Worked saved-field example with actual application captures and source records
- Documentation checks for example arguments, local links and version consistency

### Changed

- Package version increased to 0.34.0 without new runtime dependencies
- Initial direct sampling supports single-geometry Cartesian 3D frequency-domain
  solutions only; no automatic 2D/axisymmetric mapping or MTJ suitability claim

## [0.33.0] - 2026-10-13

### Added

- Offline native Field Samples workspace with explicit units and phasor metadata
- Bounded complex-field CSV import and exact portable JSON workspace round trips
- Fixed-location sensor editing, centered grid templates and ideal-axis projections
- Named scenario/reference comparison with amplitude and wrapped phase changes
- Explicit missing-point and position-mismatch states without interpolation
- Sampled XY plots, full CSV evidence and sensor-location export
- Labeled synthetic example, isolated native checks and genuine app screenshots

### Changed

- Package version increased to 0.33.0; no new runtime dependencies
- Spatial-field preparation remains separate from COMSOL solving, calibrated MTJ
  response, dynamic tracking, DOA inference and hardware control

## [0.32.0] - 2026-10-11

### Added

- Native budgeted experiment planner with continuous quantities and integer counts
- Reproducible bounded stratified sampling, unique states and explicit budget shortfalls
- Contract-aware range validation and optional inner/outer radius constraint
- Exact-point JSON plans with offline review and current-evidence status rebuilding
- Identity/Fresh pipeline gates, queue-only and sequential matching-job resume
- Complete CSV evidence, isolated stored COMSOL replay and native workflow checks

### Changed

- Package version increased to 0.32.0; no new runtime dependencies
- WPT roadmap now includes mixed-input experiment planning; adaptive control and
  joined design-decision evidence remain separate future increments

## [0.31.0] - 2026-10-08

### Added

- Native Sweep workspace with searchable batch summaries and paginated run history
- All-status job counts and direct access to existing run details and controls
- Complete batch-scoped numeric comparison/ranking independent of visible pages
- Bounded chart overview markers with explicit sampling labels and preserved extrema
- Isolated 10,000-record stress check, stored WPT replay and genuine native screenshots
- Two copied-model live COMSOL gap tests with source-hash preservation evidence

### Fixed

- Old sweeps and best results disappearing behind the latest 500 successful jobs
- Pending-only batch selections falling back to unrelated successful results
- Batch names colliding with the aggregate comparison selector
- Unreadable selected-table text and stale ranking rows after invalid constraints
- Spreadsheet formula execution from textual comparison/ranking cells and headers
- Comparison input names overwriting reserved CSV result columns

### Changed

- Package version increased to 0.31.0; no new runtime dependencies
- Table pagination affects rendering only; numeric exports retain all matching rows
- Existing solver submission limits, global queue controls and specialized scientific
  analysis windows are unchanged

## [0.30.0] - 2026-10-02

### Added

- Native offline WPT operating envelopes opened from Design Scenario Campaigns
- Source-amplitude recommendations with fixed per-geometry frequency, compensation and load
- Independent source, primary/secondary coil-current and capacitor-voltage RMS ceilings
- Explicit target-met, derated and unavailable results with minimum target-retention checks
- Current-evidence identity checks, nominal failure isolation and incomplete-coverage summaries
- Sampled power-capacity charts and portable CSV/HTML evidence with every binding constraint
- Stored COMSOL replay, genuine native screenshots and a complete operating-envelope guide
- Numerical, eligibility, export and native workflow regression tests

### Changed

- Package version increased to 0.30.0
- The WPT roadmap distinguishes sampled envelopes from future adaptive control strategies

## [0.29.0] - 2026-10-01

### Added

- Native Design Scenario Campaign workspace for multiple accepted WPT geometries
- Named gap, offset and tilt rows with per-design nominal input inheritance
- Reusable accepted states, retryable failures and resumable queued execution
- Independent nominal circuit tuning and explicit scenario coverage for each design
- Saved campaign configurations with model/contract/formula identity checks
- Portable CSV and self-contained HTML evidence with controls, inputs and checks
- Stored real-result replay, native screenshots and a step-by-step campaign guide
- Isolated native UI checks for editing, restart, readiness, deduplication and pause/resume

### Changed

- The Runs workspace provides a dedicated Design scenarios action
- The WPT roadmap advances to controller envelopes and multi-scenario objectives
- Package version increased to 0.29.0

## [0.28.0] - 2026-09-29

### Added

- Native Series-Series WPT circuit workspace for accepted two-port results
- Automatic mapping for frequency, inductance, mutual-inductance, and resistance metrics
- Nominal load optimization and source scaling for a requested AC load power
- Fixed-control screening across gap, offset, tilt, and design scenarios
- Current, capacitor-voltage, power-retention, and energy-balance limit checks
- Portable CSV and self-contained HTML circuit-study reports
- Circuit solver, passivity, validation, stress-screening, and export tests
- Real COMSOL result dataset with an isolated, repeatable desktop replay example
- Native screenshots, a worked-example guide, and downloadable circuit reports

### Changed

- WPT roadmap now prioritizes controller envelopes and multi-scenario optimization
- Package version increased to 0.28.0

## [0.27.0] - 2026-09-25

### Added

- Native automated mesh convergence workspace for accepted COMSOL designs
- Ordered, model-defined mesh levels with resumable execution and duplicate reuse
- Per-output relative-change tolerances across adjacent mesh refinements
- Conservative lightest-mesh recommendation that checks every remaining refinement
- Accuracy-versus-cost chart using degrees of freedom and solver duration evidence
- Portable CSV and self-contained HTML mesh convergence reports

### Changed

- The Runs workspace now provides direct access to mesh convergence studies
- Package version increased to 0.27.0

## [0.26.0] - 2026-09-23

### Added

- Reference validation campaign builder for selected or pinned primary Jobs
- Configurable primary-to-reference input mapping with preserved model defaults
- Reference-model contract and Fresh Job Sequence readiness gates
- Campaign preview with runtime and output-model storage estimates
- Queue-only and immediate sequential execution from the validation workspace
- Resumable missing, failed, rejected, and unvalidated reference states
- Persistent primary/reference links from the moment a reference Job is queued
- Portable CSV and HTML campaign-plan reports

### Changed

- Reference validation now opens with one existing primary batch so a new reference
  campaign can be created directly
- Completed immediate campaigns automatically refresh and persist validation results
- Package version increased to 0.26.0

## [0.25.0] - 2026-09-14

### Added

- Reference-model validation between independently completed simulation batches
- Configurable input and output mappings for models with different parameter names
- Unit-aware state pairing with latest-attempt selection and unmatched-run reporting
- Relative and absolute metric tolerances with Passed, Warning, and Failed states
- Scientific-quality gates for primary and reference results
- Native agreement chart, paired Job access, CSV export, and portable HTML reports
- Persistent local links between primary and reference Job records

### Changed

- Reference validation can be limited to pinned primary design candidates
- Package version increased to 0.25.0

## [0.24.0] - 2026-09-13

### Added

- Robust design grouping across configurable lateral-offset and tilt conditions
- Worst-case, average, and balanced ranking modes for misalignment performance
- Coverage gates that keep incomplete and scientifically rejected groups out of ranking
- Aligned-reference change, group-level Pareto fronts, and normalized robust scores
- Native offset/tilt heatmap with group job inspection and group pinning
- CSV and self-contained HTML reports for robust design comparison

### Changed

- Unit-equivalent condition values now resolve to the same robust-analysis state
- The latest run supersedes older attempts for the same design and condition
- Package version increased to 0.24.0

## [0.23.0] - 2026-09-12

### Added

- Native multi-objective Pareto analysis for completed simulation batches
- Two to six simultaneous maximize or minimize objectives
- Non-dominated front assignment and per-run dominance explanations
- Weighted normalized compromise scores for ordering trade-off candidates
- Two-objective trade-off chart with highlighted Pareto-optimal runs
- Reuse of unit-aware feasibility constraints from the ranking workspace
- CSV and self-contained HTML Pareto reports
- Pin and unpin controls for preserving selected design artifacts

### Changed

- Scientifically rejected or incomplete results are excluded from Pareto fronts
- Package version increased to 0.23.0

## [0.22.0] - 2026-09-11

### Added

- Native 36-state WPT baseline campaign workspace
- Fixed gap, lateral-offset, and tilt preset with preserved model inputs
- Campaign readiness gate for model contracts and fresh Job Sequence pipelines
- Resumable submission of missing, failed, rejected, and unvalidated states
- Per-state status table with runtime and output-model storage estimates
- Portable CSV and self-contained HTML campaign reports

### Changed

- Accepted or currently scheduled campaign states are never duplicated on resume
- Package version increased to 0.22.0

## [0.21.0] - 2026-09-10

### Added

- Native artifact storage manager with dry-run cleanup previews
- Retention policies for artifact age, latest runs per batch, and total size
- Optional removal of copied output models and unreferenced job directories
- Persistent pinning for important runs and a local cleanup history
- Automatic protection for active, pinned, selected-best, and reference runs

### Changed

- Cleanup revalidates artifact paths, state, and size immediately before removal
- Package version increased to 0.21.0

## [0.20.0] - 2026-09-07

### Added

- Post-run scientific validation with Valid, Warning, and Rejected states
- Contract rules for required metrics, physical bounds, and reciprocity tolerance
- Configurable handling of solver warnings and convergence issues
- COMSOL solver-diagnostic extraction and minimum mesh-quality metrics
- Validation reports in JSON artifacts, native run details, and the local dashboard
- WPT validation examples for power, efficiency, and mesh-quality limits

### Changed

- Scientifically rejected runs remain in history but are excluded from ranking
- Result tables are treated as fresh only when the inspected pipeline is Fresh
- Ranking summaries distinguish constraint and scientific-validation rejection
- Package version increased to 0.20.0

## [0.19.0] - 2026-09-05

### Added

- COMSOL result-pipeline inspection from Study through Dataset, Derived Values,
  and Table features
- Fresh, Stale, Incomplete, and Unknown pipeline states with corrective actions
- Job Sequence step inspection for solve and Derived Values evaluation coverage
- Native result-pipeline viewer with expression, unit, table-column, and job-step details
- Pipeline summaries in COMSOL checks, run metadata, and the local dashboard
- Detection of mismatched Study links, incomplete chains, and orphan saved tables
- Realistic synthetic MPH coverage and dedicated result-pipeline tests

### Changed

- Model-contract outputs now require a verifiable fresh Job Sequence pipeline
- Native Job Sequence selection lists tags discovered from the selected MPH model
- Dashboard discovery no longer returns the complete local contract path
- Package version increased to 0.19.0

## [0.18.0] - 2026-09-04

### Added

- Versioned JSON model contracts for COMSOL workflows
- Ready, Warning, and Blocked compatibility reports in the native workspace
- Design-input, internal-parameter, physics, target, dataset, table, and unit checks
- Inclusive input limits with SI-normalized validation before queueing and execution
- Stable contract output names bound to exact COMSOL table columns
- CLI and environment configuration for model-contract validation
- A documented WPT contract example and schema reference

### Changed

- Contracted desktop workspaces expose only declared design inputs
- Workspace profiles can retain an optional local model-contract path
- COMSOL inspection now catalogs available job sequences and datasets
- Package version increased to 0.18.0

## [0.17.0] - 2026-09-03

### Added

- Unit-aware scalar parsing with normalization to SI reference units
- Supported WPT quantities for geometry, frequency, angle, time, electrical values,
  magnetic flux density, and conductivity
- Explicit physical-dimension checks for constrained result ranking
- SI unit labels for normalized comparison axes and ranking constraint values
- Tests for equivalent units, invalid expressions, non-finite values, and mixed dimensions

### Changed

- Numeric parameter comparison no longer uses an unvalidated leading-number prefix
- Dimensional ranking thresholds now require a compatible explicit unit
- Unsupported or dimensionally inconsistent values are excluded from numeric analysis
- Ranking CSV constraint columns identify their normalized SI unit
- Package version increased to 0.17.0

## [0.16.0] - 2026-09-02

### Added

- Constrained ranking for successful runs within a completed batch
- Maximize and minimize objectives over stored numeric outputs and formulas
- Optional feasibility limits over both model inputs and result outputs
- Native Rank results workspace with best-run highlighting and job details access
- Privacy-safe CSV export with ranks, objective values, constraints, and inputs
- Deterministic tie handling and explicit missing-value and rejection totals
- Tests for ranking directions, mixed constraints, filtering, validation, and CSV output

### Changed

- Native result analysis now separates visual comparison from design selection
- Package version increased to 0.16.0

## [0.15.0] - 2026-08-31

### Added

- Live COMSOL stage and percentage monitoring from bounded solver-log tails
- Elapsed-time, last-activity, and stale-run indicators for active jobs
- Native job monitor with an updating log view, direct log access, and stop control
- Live progress columns in both native and local web run queues
- Auto-refreshing dashboard job details with the latest COMSOL log output
- Tests for real progress formats, stale activity, log safety, API output, and retries

### Changed

- Active artifact directories are recorded before adapter execution begins
- Failed attempts retain their work directory and diagnostic log location
- Desktop queue polling avoids rebuilding completed-run comparisons
- Package version increased to 0.15.0

## [0.14.0] - 2026-08-28

### Added

- Persistent stop requests for running jobs across desktop, CLI, dashboard, and Telegram
- Cancellable child-process supervision for COMSOL batch solves and plot exports
- Live `stopping` state in native and web queue views
- Dedicated stopped-run totals in worker summaries
- CLI `stop JOB_ID`, dashboard action, and authorized Telegram `/stop ID` command
- Responsive Telegram polling while its bounded queue worker is active
- Tests for process termination, timeout handling, storage, runner, API, and bot controls

### Changed

- Running jobs now transition cleanly to `cancelled` after an acknowledged stop
- Retry and interrupted-run recovery clear previous stop requests
- Existing databases gain a nullable stop-request timestamp automatically
- Profile recency ordering remains deterministic when timestamps are identical
- Package version increased to 0.14.0

## [0.13.0] - 2026-08-26

### Added

- Privacy-safe run signatures for COMSOL model, target, outputs, formulas, and inputs
- Native Review plan action with new, reusable, scheduled, and repeated-state totals
- Automatic duplicate preflight before desktop Run now and Queue only actions
- Skip-and-reuse or run-again choices when duplicate states are detected
- New-job-only runtime estimates and links to reusable or scheduled job IDs
- Safe run identity in job details and generated result JSON artifacts
- Indexed SQLite lookup for matching run signatures
- Tests for signature stability, model changes, path privacy, persistence, and planning

### Changed

- Desktop sweeps can continue with only states that are not already covered
- Local dashboard submissions now record compatible run signatures
- Existing databases gain nullable run identity fields without rewriting old jobs
- Package version increased to 0.13.0

## [0.12.0] - 2026-08-25

### Added

- Persistent pause and resume controls for the local run queue
- Reversible cancellation for queued jobs with a dedicated cancelled status
- Explicit recovery workflow for jobs left running after an interrupted worker
- Native queue controls with live queued, running, and cancelled counts
- CLI commands for pause, resume, cancel, and interrupted-run recovery
- Run-status details with errors and lifecycle timestamps in the desktop app
- Backward-compatible SQLite status-constraint migration
- Tests for pause persistence, cancellation, requeueing, and both recovery paths

### Changed

- Queue claims now verify the persistent pause state inside their transaction
- Cancelled jobs can be returned to the queue from desktop, web, or CLI workflows
- Dashboard and Telegram status views include cancelled-job counts
- Package version increased to 0.12.0

## [0.11.0] - 2026-08-22

### Added

- Self-contained HTML export for native Plot Group comparison galleries
- Embedded PNG data URIs with complete parameter tables for every job state
- Responsive screen layout and print-friendly two-column report styling
- Export report action with save-location selection and optional immediate open
- Tests for portable image embedding, HTML escaping, path privacy, and validation

### Changed

- Comparison reports identify the selected job without requiring runtime files
- Report writes use an atomic temporary-file replacement
- Package version increased to 0.11.0

## [0.10.0] - 2026-08-21

### Added

- Side-by-side Plot Group comparison across successful jobs in the same batch
- Horizontally scrollable comparison cards with job parameters and file sizes
- Current-job highlighting and direct access to each original PNG artifact
- Matching by stable COMSOL Plot Group tag across parameter-sweep states
- Tests for batch filtering, success filtering, missing files, ordering, and limits

### Changed

- Native Results previews now provide a Compare runs action
- Comparisons retain the selected job while limiting image memory to 12 states
- Package version increased to 0.10.0

## [0.9.0] - 2026-08-15

### Added

- Native Results tab for previewing exported COMSOL PNG artifacts
- Plot list with Previous and Next navigation and original-file access
- Automatic preview scaling using built-in Tk image support
- Relocation-aware artifact lookup using stable exported filenames
- Tests for artifact confinement, missing files, preview scaling, and size labels

### Changed

- Job details now open in a larger resizable window for simulation images
- Plot previews are restricted to PNG files inside the selected job directory
- Package version increased to 0.9.0

## [0.8.0] - 2026-08-14

### Added

- Automatic PNG export for selected COMSOL Plot Groups after a successful solve
- One-pass COMSOL image exporter for multiple selected 1D, 2D, and 3D plots
- Stable plot filenames and per-image artifact metadata with file size and path
- Plot export status and errors in the native job-details window
- Unit coverage for successful, skipped, and isolated plot-export failures

### Changed

- Optional plot failures no longer discard a successfully solved COMSOL model
- COMSOL plot rendering uses software graphics for unattended desktop runs
- Package version increased to 0.8.0

## [0.7.0] - 2026-08-13

### Added

- MPH Plot Group discovery with tags, labels, plot types, and dimensions
- Native multi-select Plot Outputs control with Select all and Clear actions
- Validated Plot Group selection with duplicate, syntax, model-contract, and
  12-plot limit checks
- Plot selections in local workspace profiles and sanitized profile templates
- Selected Plot Group metadata in COMSOL connection and simulation results
- Plot discovery, ordering, validation, and profile-persistence tests

### Changed

- Native connection summaries now show the number of detected Plot Groups
- Package version increased to 0.7.0

## [0.6.0] - 2026-08-08

### Added

- Local native workspace profiles for COMSOL paths, targets, run settings,
  parameter presets, Fixed/Sweep modes, and computed-output formulas
- Recent-profile ordering and automatic restoration of the last saved workspace
- Profile creation, update, duplication, deletion, and missing-path warnings
- Sanitized JSON template export that excludes executable and MPH model paths
- Atomic profile-file updates and validation for profile names, targets, sweep
  definitions, core counts, timeouts, and formulas
- Profile storage, lifecycle, validation, path-warning, and privacy tests

### Changed

- Native model inputs and formulas are reapplied after a saved model is inspected
- Package version increased to 0.6.0

## [0.5.0] - 2026-08-06

### Added

- Native Fixed/Sweep mode for COMSOL model parameters
- Comma-separated and inclusive `start:stop:step` sweep input syntax with units
- Cartesian job-count preview, 500-job safety limit, and sequential runtime estimates
- Targeted sequential execution for every job created by a desktop sweep
- Batch and X-axis filters, dependency-free comparison charts, highest-value
  highlighting, and UTF-8 CSV export
- Unit coverage for sweep parsing, expansion limits, runtime estimates,
  numeric values with units, comparison filtering, and CSV output

### Changed

- Native comparison history now loads up to 500 successful jobs
- Package version increased to 0.5.0

## [0.4.0] - 2026-08-05

### Added

- Native Tkinter desktop assistant started with `sim-assistant desktop`
- COMSOL model browsing, connection checks, parameter editing, queue actions,
  run details, artifact access, and cross-run comparison without a web server
- Safe computed-output formulas with arithmetic, engineering functions,
  formula dependencies, validation limits, and per-formula error reporting
- COMSOL saved-table output-symbol catalog for formula authoring
- Backward-compatible SQLite migration for stored output formulas
- Formula, migration, runner integration, and output-symbol tests

### Changed

- Result artifacts now record the formulas associated with each simulation
- Package version increased to 0.4.0

## [0.3.0] - 2026-08-04

### Added

- Clean, responsive assistant workspace for connecting COMSOL and configuring runs
- Local COMSOL discovery, model inspection, license checks, and parameter import
- Dashboard actions for targeted runs, queue-only submissions, next-job processing,
  job details, filtering, and failed-job retries
- Per-session write token, request limits, security headers, and loopback-only binding
- Dashboard API and selected-job runner tests

### Changed

- The dashboard is now an interactive workflow instead of a read-only status table
- Package version increased to 0.3.0

## [0.2.0] - 2026-08-03

### Added

- Official COMSOL batch adapter with automatic Windows executable discovery
- `sim-assistant comsol-check` for installation, model, study, and license validation
- Job-specific MPH copies, output models, batch logs, timeouts, and core limits
- COMSOL model inspection for parameters, physics, studies, and numerical features
- Saved table extraction and solver-log metrics
- Tests with a fake COMSOL process and synthetic MPH models

### Changed

- Solver adapters now receive an optional job-specific working directory
- COMSOL study-only runs exclude potentially stale saved tables from metrics and plots
- Package version increased to 0.2.0

## [0.1.0] - 2026-08-01

### Added

- SQLite simulation queue, retry workflow, local dashboard, and JSON/SVG artifacts
- Deterministic electromagnetic mock adapter
- Authorized Telegram command bot and run notifications
