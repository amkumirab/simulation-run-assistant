# Implementation plan: Design Scenario Campaigns

Build the workflow described in `docs/DESIGN_SCENARIO_CAMPAIGNS.md` in three slices.
Reuse campaign signatures and the Series-Series solver, with a separate native
dialog to avoid expanding the main desktop module's analysis implementation.

1. Expansion, reuse and independent circuit grouping. Verify focused behavioral tests.
2. Saved configuration, evidence reports and desktop workflow. Verify restart and queue behavior.
3. Stored real-data replay, UI smoke checks, documentation and package verification.

Risks: cross-model reuse (exact identity check), false robustness claims (coverage
gate), shared nominal controls (one study per design), duplicate solves (canonical
classifier), accidental expensive solves (test only isolated databases).

No model changes, new dependencies, remote publication or actual COMSOL solves
are included. Tasks are tracked in `tasks/todo.md`.

## Next increment: operating envelopes

Implement `docs/OPERATING_ENVELOPES.md` without changing the completed campaign
workflow. First verify source-amplitude ceilings and failure isolation, then
portable evidence reports, then the native offline dialog and stored-data replay.
Retain separate scientific coverage and electrical feasibility. Rebuild identity
and acceptance from current jobs; incomplete coverage must not yield a global
power claim. No live COMSOL solves, new dependencies or remote publication.

## Scalable sweep workspace (0.31.0)

Approved scope: complete batch-scoped numeric comparison and ranking, paginated
native history and status summaries. No model mutation or new solver scheduling.
See `docs/SCALABLE_SWEEP_WORKSPACE.md` for acceptance and limits.

1. Prove full-history reads and bounded pages with isolated database tests.
2. Add a native sweep workspace and bounded analysis table navigation.
3. Verify large-history exports and stored/live COMSOL evidence separately.
4. Document, review, test and build; leave changes uncommitted for review.

## Budgeted experiment planner

Approved scope is documented in `docs/EXPERIMENT_PLANNER.md`.
Build generator and validation first; prove persistence and current-job reuse
next; integrate a separate native dialog last. Reuse existing signatures,
contract checks and sequential execution rather than introducing a scheduler.
Verify each slice with focused tests, then full regressions and a wheel build.
Risks: false sampling/optimality claims, discrete duplicate points, stale
identity and accidental solves. Mitigate with explicit shortfalls, persisted
points, current-identity checks and user-confirmed execution. Leave changes
available for review before remote publication.

## Field samples and sensor layout

Implement the approved offline scope in `docs/FIELD_SAMPLES.md`. First prove
typed phasor projection and unavailable-state handling, then bounded CSV/JSON
round trips and evidence exports, then the native editor and comparison view.
Reuse existing desktop styles and CSV escaping. Keep solver, queue and model
code unchanged. Verify native minimum/normal sizes and edit invalidation with
isolated data. Use labeled synthetic evidence; leave changes uncommitted.

## Saved-solution sensor sampling

Implement the approved first research-roadmap increment in
`docs/COMSOL_FIELD_SAMPLING.md`: catalog exact saved frequency-domain states,
evaluate fixed Cartesian sensor locations, and connect results to Field Samples.
Use the installed compiler/batch engine and a private model copy. Never solve,
save the source, substitute nearest nodes, or infer MTJ suitability. Initially
reject non-3D/multiple-geometry models with an explicit explanation.
Build catalog/extraction tests first, then source bundles, then a native
background panel with cancellation and edit invalidation. Verify real saved WPT
states and unchanged source hashes, followed by native and full regression checks.
Keep future MTJ, ground-truth-separated datasets, multi-coil selection and static
replay work in that order. No remote publication in this implementation step.

## Saved-field documentation and version preparation

Finish the fourth publication slice without adding solver behavior. Expose the
checked offline replay in README, complete setup/selection/export/troubleshooting
instructions, and align package/version metadata at 0.34.0. Keep the changelog
entry Unreleased until publication is authorized; set the actual publication
date then, rather than retaining an old implementation date.
Verify constructor examples and local documentation links with focused tests,
then run full regressions, compile and build the wheel. Inspect wheel metadata
and packaged Java resources, and exercise the documented headless replay.
No model modification, new solve, dependency installation, tag or publication
is included in this preparation step.

## Model brief: specifications and assumptions

Implement the approved first Model Brief increment in `docs/MODEL_BRIEFS.md`.
First verify a bounded, strict JSON contract and provenance/quantity rules with
failing tests; then implement persistence. Connect a focused native editor to
Runs using existing styles, with pending-edit and unsaved-document protection.
Test UI workflows in an isolated temporary app database, inspect small/normal
windows, run full regressions and build the package. No new solver work,
dependencies, database changes, result association, report generation or remote
publication. Keep data/persistence tests together and UI/integration tests
together for later focused commits; do not commit before user finalization.

Publication authorized on 2026-11-02 in four focused commits: data contract and
tests, native editor and integration tests, illustrative example/native checks
and actual capture, then guide/README/changelog and 0.35.0 metadata. Test each
exact staged snapshot separately, push without rewriting history, and check the
remote commit identities and Python 3.10/3.12 workflow results. Original models,
production data, dependencies, tags and separate package releases stay outside
this publication workflow.

## Saved geometry and layer inspection

Implement `docs/GEOMETRY_INSPECTOR.md` in four focused slices: read-only engine
and validated bounds; portable exports and proposed brief drafts; native table
and envelope workspace; real saved-model checks, replay, captures, documentation
and version metadata. First prove read-only finalized-geometry measurement against
existing three-RX models. No scientific solve or source mutation. Test data
logic before UI, preserve existing field tests at the shared transport seam,
verify isolated native interactions and source digests, then run complete tests,
build and publication checks. Publication to the existing GitHub repository is
authorized; private MPH files and production databases are not publication input.

## Geometry comparison increment

Implement `docs/GEOMETRY_COMPARISON.md`: prove explicit pair identity and
comparable-frame declarations before signed envelope metrics, then portable
CSV evidence, then the native load/map/compare/export workflow. Reuse the
snapshot loader and export primitives. Validate original/overlap/control stored
data, minimum/normal native layouts and pending/stale/discard protections.
No fresh solve, MPH change, dependency, schema or external publication. Prepare
four logical slices (math, CSV, UI, examples/docs), keeping related tests with
each implementation for final review rather than committing unfinished work.

Publication authorized on 2026-11-07 in seven independently checked commits:
comparison calculations, snapshot content identity, CSV evidence, standalone
native workspace, inspector integration, real replay/captures, and release
guides/version metadata. This replaces the preparation's four-slice grouping.
Preserve every behavior assertion when separating tests by implementation
boundary; add direct action coverage for the inspector entry point. Verify each
exact staged snapshot, then push without rewriting history and check remote CI.
Publish additive version 0.37.0; no tag, separate package release or new solve.

## Geometry comparison sessions (2026-11-08)

Implement `docs/GEOMETRY_COMPARISON_SESSIONS.md` in dependency order: reusable
snapshot document conversion preserving v1 bytes; strict portable session
persistence; native save/load lifecycle; real saved-snapshot replay and guides.
Each slice has focused tests before expansion. Validate imported JSON before
UI mutation and use atomic writes. Coordinate approval and cached results never
cross the persistence boundary. CSV does not mark session inputs saved. Verify
failure preservation, source-file overwrite protection and native layouts,
then full regressions, compilation and isolated wheel execution. No models,
production data, dependencies, version bump, commits or push in this preparation.

Completed locally: 396 regressions, compilation, wheel/source-byte comparison,
both installed native session replays and real loaded/recomputed captures.
The separate imaging interpreter required an explicit source path; no runtime
dependency was installed into the app. The session controller remains separate
from comparison arithmetic and JSON validation.

Local finalization is authorized in five dependency-ordered commits: snapshot
documents; session persistence and threshold validation; native save/load;
real replay and captures; guides and verification record. Keep related tests
with each implementation. Check each exact staged tree independently, without
borrowing future working-tree files. No push, release or tag is authorized by
this local commit request; remote publication history remains unchanged.

## Sensor placement preview (2026-11-09)

Implement `docs/SENSOR_PLACEMENT.md` in four verifiable slices: validated pure
XY/XZ projection; deterministic SVG/Canvas drawing with numeric evidence;
native load/select/declare/export and existing editor entry points; then real
stored-geometry replay, captures, guide and full regression/build verification.
Keep model geometry, sensor layouts and frame approval separate. Reuse existing
strict loaders and atomic writer, not a new persistence format. Source changes
clear approval; no field readings or scientific clearance claims. No commits
or external publication in this preparation step.

Completed with 421 passing tests, compiled/built/installed package, isolated
native Original replay, offline Overlap/Control checks, actual native captures
and independently rendered SVG review. Final visual review reduced coincident
marker/label ambiguity and made illustrative source status visible in the views
tab. Numeric review added scale-first normalization for subnormal input axes.
The native table and SVG use the same unit-axis calculation; existing field
analysis behavior is intentionally untouched. Source fixtures/models, published
version and the five existing local commits remain unchanged.

Local finalization now follows four meaningful dependency-ordered commits,
keeping related behavior assertions with each implementation and verifying the
exact index without future working-tree inputs. Recheck the final wheel and
isolated native/offline examples before the documentation commit. Preserve
source fixtures and research files; no remote publication or version bump.

## Sensor field overlay (2026-11-12)

Implement `docs/SENSOR_FIELD_OVERLAY.md` in thin verified slices: exact-byte field
parsers and compatibility; strict immutable saved-field bundle provenance;
source/state-gated numeric comparison; static SVG/native overlay integration;
then honest worked examples/captures/docs and full build/regression checks.
Reuse the existing placement window and ideal-axis semantics. Keep reference
fields separate from current geometry; no hash-only geometry-state approval.
Unknown provenance blocks merged plotting. No model changes, solves, dependency,
database migration, commits or push during preparation.

Implemented and verified: complete saved-field bundle association, immutable
axis projections, opt-in native controller, selected-sensor annotations and
traceable SVG. Matching geometry was read from both real solved source files
using private copies without changing their hashes. The final 450-test suite,
wheel byte checks and isolated native/headless replays passed. Ready for user
review; initial preparation left all changes local and uncommitted at 29bc835.

Publication is now requested. Finalize in four independently verified commits:
exact-byte parsing/source bundles with tests; pure overlay and SVG with tests;
native workspace integration with desktop tests; then real examples, captures,
guides and validation records. Verify exact index archives rather than relying
on future working-tree files, recheck the final wheel/native replay, then push
the reviewed main branch and inspect remote checks. No model operation, new
dependency, version bump, tag or separate release is part of this publication.

## Sensor profiles and declared limits (2026-11-16)

Implement `docs/SENSOR_PROFILES.md` after the approved profile proposal. User
clarified that no physical sensor/datasheet is available or necessarily planned;
keep hypothetical design profiles usable and visibly distinct from documented
device records. Unknown numeric values stay blank/null. Build profile validation
and strict portable files first, then gated frequency/signed-axis field checks,
traceable reports, native editing/evaluation, and honest saved-result examples.
Use explicit uniform DC bias and purpose/condition declarations; do not invent
zero bias, device performance, noise-based detectability or MTJ calibration.
Verify each small slice with tests before integrating. Native checks and full
regressions/build/isolated installed replay finish the work. No COMSOL model
changes, new solves, dependency, schema migration, commit or push in this stage.

Completed locally: all five slices and 482 tests pass, with real native and
isolated installed-package replay. The user can work entirely with explicitly
hypothetical profiles; a selected device/datasheet is not required. Report input
fingerprints prevent stale provenance even when only profile metadata changes.
Window wrapping and late file-dialog edits have regression guards. Source
models, run queue, package version and Git history remain unchanged. Ready for
user review and separate commit authorization; no remote publication performed.

## Sensor profile publication (2026-11-19)

Publication is authorized. Review and verify four dependency-ordered commits:
profile declarations and portable files; pure screening and traceable reports;
native profile integration; then examples, actual captures and English guides.
Test exact staged archives, build and replay the final isolated installation,
inspect staged content and complete commit metadata, then push main and check
the remote revision and CI. No model changes, new solve, dependency, version
bump, tag or separate release is included.

## Stored three-receiver WPT study roadmap (2026-11-27)

This extends the application roadmap for the stored Control/Overlap study.
The November 16 project review is planning input; its counts and expected
results below are regression targets to verify against the approved bundle,
not new experimental results. Do not modify MPH files, rerun COMSOL, write
production queue records, or publish private study material. The existing
sensor profiles remain an independent exploratory workflow; sensor screening,
vehicle detection and live coil switching are outside this study roadmap.

### WPT-R1: Open an external study bundle (first update)

Saved-field bundles and geometry sessions already support narrow offline
imports. Neither is an importer for four-port circuit and campaign results.
First inventory the existing schemas, units and source identities, then define
a versioned read-only import in an isolated workspace. Start with the raw 4x4
complex matrices and their manifest; extend the same view to the 42 recorded
circuit cases, 14 selected cases, figures and validation evidence references.
Keep unrecognized or absent evidence explicit.

Accept only bounded, complete inputs with explicit TX/left/center/right port
identities and matrix order, units, peak/RMS conventions and study/run IDs.
Check file digests and the declared source-model identity against trusted
provenance; when the original model is available and supplied for verification,
hash it read-only, otherwise do not claim a verified model match. Reject path
escapes, corrupt files and contradictory references without replacing the
accepted workspace. Label stored table preview separately from any replay.

### WPT-R2: Review three RX choices at one offset (after WPT-R1)

The Series-Series workspace computes accepted two-port cases and Operating
Envelopes already reports target/derated/unavailable outcomes. Reuse those
concepts, not the two-port UI as a substitute for a three-choice study view.
Show left/center/right alongside load power, AC efficiency, TX/RX currents,
maximum capacitor voltage, open-RX terminal voltages and the binding limit.
Keep Own tuning and Common tuning separate; preserve frequency, C, load,
ESR and source settings without hidden retuning.

First display stored values. Add a separately triggered and labeled circuit
replay only for the declared single-connected-RX topology with other terminal
currents zero. If replaying open-RX voltages, recover their phasors using the
corresponding full-matrix rows and consistent conventions; do not infer them
from the reduced two-port. Recheck all 42 cases and 14 selections at a declared
tolerance. At x = +140 mm the recorded left RX wins for both layouts but neither
meets target. A preferred option is not a switched controller or a safe state.

### WPT-R2c: Browse the WiRoad report's three-layout results

Add a separate read-only import for the report's release CSV. Keep layout,
pose, receiver, stored pick, target flag, and circuit/native statuses distinct.
Test all 63 cases and 21 picks against the local report, including combined
filters and preservation after an invalid import. Keep the legacy study,
replay, and evidence acceptance unchanged.

### WPT-R3: Trace each outcome to campaign evidence (after WPT-R1)

Scientific Validation, Reference Validation and Mesh Convergence already
handle app-managed evidence. Add the separate imported-study linkage from
each result to the exact run/model revision, stage, criterion, outcome and
reason. Show operational completion, solver acceptance, mesh/domain checks
and all-criteria outcomes separately. Check the reported 32/32 matrix, 30/32
tuned and 12/32 all-criteria counts with their own denominators, and retain
both center-RX check failures at +140 mm. Circuit agreement must not upgrade
FEM evidence. Unlinked evidence stays unknown.

### WPT-R4: Compare schematic geometry on locked axes (independent)

Geometry Comparison already maps parts and exports numeric deltas; the
Inspector independently fits its XZ sketch, and Sensor Placement equalizes
physical scale within each panel only. Put a paired XZ view in the existing
Geometry Comparison workspace using its explicit frame and part approvals.
Test identical X/Z extents and physical scales across panels in mm, including
after resize, with defined pitch and gap annotations from explicit references.
Keep unmatched parts and schematic envelope limitations visible. Field color
locking is a follow-up only for matching quantities, units and compatible
recorded states/conventions; do not substitute the one-amp test field for an
operating field or infer interpolated maps from sparse samples.

### WPT-R5: Export selected presentation evidence (after WPT-R2/R3)

Build on existing CSV and self-contained HTML exports. Select approved figures
and charts with short English captions, then export one self-contained print-
friendly HTML package; PDF can use printing, and PPTX is not a prerequisite.
Include fixed conditions, frequency, source identity, circuit settings, assumed
limits, AC efficiency boundary, and a visible record of failed/missing evidence.
Keep stored replay, one-amp characterization and operating fields distinct.
Check report traceability, offline rendering and privacy; no battery, solved
temperature or certified-safety claims. Geometry panels from WPT-R4 are optional.

At each checkpoint run focused tests, the existing regression suite, and the
affected desktop/export workflow with authorized local fixtures. Use actual
captures only if the workflow is exercised and the source is safe to share.
