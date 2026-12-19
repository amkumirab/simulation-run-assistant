# Design Scenario Campaign tasks

- [x] Expand selected nominal designs into named scenarios and reuse eligible states.
  - Verify: focused unit tests including duplicate and identity boundaries.
- [x] Analyze each geometry with independent nominal controls and coverage gating.
  - Verify: two-design regression and stored WPT result replay.
- [x] Save/load configuration and export portable CSV/HTML evidence.
  - Verify: round trip, malformed input, escaped report text, no private paths.
- [x] Integrate native dialog with contract/Fresh pipeline checks and sequential queue.
  - Verify: isolated UI smoke tests, restart, pause/resume and model mismatch.
- [x] Document workflow and verify complete suite, package build and final diff.
  - Verify: unittest discovery, wheel build, content/secret review.

Verification on 2026-10-01: all 203 unit/integration tests passed. The isolated
native UI workflow check and 0.29.0 wheel build passed. Stored-result replay
retained 5/5 accepted states, 3 electrical passes and 2 failures. Two native
screenshots were reviewed. No live COMSOL solve, model modification, commit or
remote publication was performed.

## Operating envelope tasks

- [x] Calculate per-scenario RMS source ceilings and constrained power.
  - Verify: focused tests for every limiting component, target/derating and invalid data.
- [x] Recheck identity/acceptance and gate complete per-design summaries.
  - Verify: stale status, missing nominal, partial coverage and independent tuning tests.
- [x] Export escaped, path-free CSV/HTML with categorical power chart and evidence.
  - Verify: export parsing, formula injection, unavailable rows and suffix validation.
- [x] Add native offline dialog and isolated stored-result replay.
  - Verify: editing, invalid inputs, exports, keyboard and minimum-window layout.
- [x] Document use, capture genuine replay screenshots, run full tests and build.
  - Verify: complete unittest discovery, wheel content, diff and content review.

Verification on 2026-10-02: all 222 unit/integration tests passed, including
19 new operating-envelope tests. Both native workflow scripts passed; the
envelope check exercised editing, stale-result clearing, exports, keyboard
evidence windows and 960x700/1440x900 layouts in an isolated replay database.
Two genuine native screenshots were reviewed. Stored COMSOL replay gave three
target-met samples and two derated samples (3,222.212 W and 2,294.143 W capacity).
The final HTML report rendered five rows and twelve readable headings, with no
browser console warnings/errors; its 320-pixel layout contained horizontal table
scrolling without document overflow. The 0.30.0 wheel built successfully and
contained all six campaign/envelope modules. Compilation and diff checks passed.
No live COMSOL solve, production queue/model mutation, commit or push was performed.

## Scalable sweep workspace tasks

- [x] Add tested full-scope queries, batch summaries and paginated history.
- [x] Add native workspace and complete comparison/ranking with table paging.
- [x] Verify exports, keyboard navigation and large isolated history.
- [x] Inspect user models read-only and record honest COMSOL test evidence.
- [x] Update English documentation, review regressions and build the package.

Verification on 2026-10-08: all 237 tests passed on Python 3.12, including
15 new full-history, export and native UI checks. The native workflow passed
with five stored WPT results and separately with two new copied-model COMSOL
gap solves, each behind 10,000 newer synthetic records. Exports retained every
matching result; minimum and normal layouts and Enter-to-open details passed.
Four genuine native captures were recorded and reviewed. The 0.31.0 wheel
built and contained the new paging, sweep workspace and CSV helper modules.
Compilation, diff and changed-file language/attribution/token-pattern checks
passed. Source-model SHA-256 remained unchanged. No production queue mutation,
commit or push was performed. Tk tests skip only when no desktop is available;
the database and logic tests do not need a display or COMSOL license.

## Budgeted experiment planner tasks

- [x] Generate deterministic bounded continuous/integer experiments.
  - Verify: unique points, dimensions, counts, constraints and exhaustion tests.
- [x] Save exact points and rebuild evidence-aware campaign status.
  - Verify: JSON round trip, malformed files, accepted/active reuse and retry.
- [x] Add native preview, edit invalidation and guarded queue/resume workflow.
  - Verify: isolated desktop tests, no implicit queue changes, identity/pause gates.
- [x] Document usage, verify examples, review and build.
  - Verify: complete unittest suite, compilation, wheel, language/secret scan.

Verification on 2026-10-11: all 255 unit/integration tests passed, including
18 new planner tests. The isolated native check verified 30 unsolved samples,
five stored COMSOL records, full CSV exports, minimum/normal layouts, Enter
navigation and stale-preview clearing. Two genuine native screenshots were
captured and reviewed; stored evidence is explicitly separate from generated
unsolved samples. The 0.32.0 wheel built successfully; compilation and diff
checks passed. Publication text had no Persian, attribution or common secret
patterns. Original wireless_transfer.mph SHA-256 matched the prior recorded
hash. No new COMSOL solve, original-model/production-queue mutation, commit or
push was performed. Changes remain available for review.

## Field samples and sensor layout tasks

- [x] Validate typed datasets/layouts and project complex fields.
  - Verify: finite values, units, missing points, coordinates and phase tests.
- [x] Import bounded CSV, save/load exact workspace and export evidence.
  - Verify: round trip, malformed/oversized files, source digest and CSV escaping.
- [x] Add native metadata, layout editor and scenario comparison.
  - Verify: isolated import/edit/save/restart, keyboard and layout checks.
- [x] Add honest examples/screenshots, docs, review and full regression checks.
  - Verify: complete suite, compilation, wheel and publication checks.

Verification on 2026-10-13: all 276 tests passed, including 21 new field-sample
tests and native checks on Windows. The isolated application workflow verified
the Runs entry point, normalized complex samples, a 3x3 grid, eight available
readings plus one explicitly missing sample, full CSV export, minimum/normal
sizes, keyboard evidence and edit invalidation. Two actual native captures show
synthetic data only; no new COMSOL or real MTJ evidence is claimed. A visual
review corrected overlapping chart labels. The 0.33.0 wheel built successfully
and its four field modules matched current source bytes. Compilation and diff
checks passed. The original wireless_transfer.mph SHA-256 remained unchanged.
No production queue/model mutation, solve, dependency installation, commit or
push was performed. Direct saved-solution COMSOL extraction remains future work.

## Saved-solution sensor sampling tasks

- [x] Catalog and extract explicit saved states from a private model copy.
  - Acceptance: complex Cartesian fields, no solve/save, strict source identity.
  - Verify: unit tests, compiler check and live saved-result extraction.
- [x] Preserve a portable source evidence bundle.
  - Acceptance: CSV/workspace hashes, exact solution parameters, no local paths.
  - Verify: round trip, invalid/incomplete output and corruption tests.
- [x] Connect a native saved-field panel to Sensor layout.
  - Acceptance: responsive work, cancellation, stale-result rejection, English UI.
  - Verify: isolated desktop workflow and minimum/normal size checks.
- [x] Document and review the complete increment.
  - Acceptance: usage, limits, genuine test evidence, unchanged source models.
  - Verify: full regression suite, compilation, wheel and publication scan.

Verification on 2026-10-15: all 292 tests passed, including 16 new sampling and
native-panel tests. The existing isolated offline UI check also passed. Real
saved WPT aligned and 30 mm RX-offset models were cataloged and sampled at nine
fixed +Z sensors, preserving complex Cartesian components. Both source hashes
matched after sampling. The source bundle reloaded exact fields/layout and
exported all nine comparison rows. Native minimum/normal sizes passed; actual
simulation-result screenshots were captured and inspected. Out-of-domain and
unsupported legacy-model cases failed closed without partial imports or solves.
The final strict line protocol was also verified against the real catalog.
Compilation, 0.34.0 wheel, whitespace and publication-text checks passed. No
runtime dependency or COMSOL security setting changed. Source models and the
production queue remained unchanged. No commit or push was performed.
Live coverage is the flat inner sweep documented in the guide, not arbitrary
solution structures, sensor calibration or loaded-vehicle detection.

## Saved-field example publication slice

- [x] Prepare the existing solved-model check and genuine native captures.
- [x] Include a portable, path-free saved WPT field example without MPH files.
- [x] Add offline replay with bounded integrity checks and isolated native UI.
- [x] Test damaged/inconsistent bundles, optimized Python and headless exports.

Verification on 2026-10-29: all 309 tests passed on the isolated third-slice
snapshot, including nine new replay/example tests. Compilation and the wheel
build passed; the package version remains 0.33.0 in this slice. A fresh read of
the existing aligned and 30 mm RX-offset models using COMSOL 6.3.0.290 produced
byte-identical CSV/workspace data to the checked example. Both source model
SHA-256 hashes remained unchanged. Nine current/reference readings, source
bundle round trips, full CSV export and native minimum/normal sizes passed.
The center +Z peak projection changed from 37.5295187133 uT to 36.4984380917 uT.
Three actual native captures were inspected. Offline replay, including clean
desktop closure, required no COMSOL process or production database. Text,
common-secret-pattern and whitespace checks passed. No solve, dependency
installation, original model modification, commit or push was performed.
Global documentation and the version bump remain in the fourth publication
slice. MTJ response and hardware/vehicle detection are not implemented here.

## Saved-field documentation and version-preparation slice

- [x] Expose the checked replay and direct sampling guide in README.
- [x] Complete setup, source selection, export distinctions and troubleshooting.
- [x] Correct the SavedState constructor example and add documentation checks.
- [x] Align project/package/changelog versions and verify the 0.34.0 wheel.

Verification on 2026-10-30: all 313 tests passed, including four documentation
checks. The corrected constructor example, relative documentation/image links,
replay discoverability and version consistency passed. Compilation and the
0.34.0 wheel build passed; wheel metadata declares no third-party runtime
dependencies, and packaged sampling modules/Java resources match source bytes.
The documented headless replay exported all nine comparison readings without
COMSOL or production database activity. The native CLI help and imported package
version were checked. English text, common secret/attribution patterns and
whitespace checks passed. Runtime behavior, source models and existing datasets
were not changed. No solve, dependency installation, commit, tag or push was
performed at that preparation checkpoint. The changelog was left Unreleased
until publication authorization.

## Model brief tasks

- [x] Strict model brief contract and atomic JSON persistence.
  - Acceptance: unknown remains unknown; sourced values, dated confirmation,
    finite quantities and bounded input with no executable expressions.
  - Verify: `test_model_briefs.py` red/green and round-trip/failure tests.
- [x] Native form and Runs entry point.
  - Acceptance: add/edit/remove and save/load without silent loss of pending
    edits; no COMSOL, results or queue mutation.
  - Verify: `test_model_brief_desktop.py` and actual native size/keyboard checks.
- [x] Usage documentation and final quality checks.
  - Acceptance: English usage and limits; no new dependencies or attribution.
  - Verify: full regressions, compilation, wheel, diff and publication scan.

Verification on 2026-11-02: all 331 tests passed, including 18 new model brief
and native-editor tests. Contract tests first failed for the missing module,
then passed; native tests followed the same red/green sequence. The isolated
native check passed at 920x700 and 1160x780, including Enter/Tab focus,
pending-edit rejection, save/load round trips and empty queue/connection state.
The actual application capture uses explicitly illustrative metadata, not a
solved or inspected COMSOL model. Optional capture initially lacked Pillow in
the project venv; the already-bundled runtime supplied it without installation.
Ordinary native checks passed in the project venv without Pillow.
Compilation and the wheel build passed; packaged brief modules match source
bytes, with no new runtime dependencies. Local README/guide links and image,
English text, common secret/attribution patterns and diff whitespace passed.
Five-axis review found no blocking issue within the declared scope. Free-text
source privacy remains the user's responsibility; stored confirmation and model
hashes are declarations, not authentication or engineering certification.
No original model, production database, queue schema or existing result format
was changed. No solve, dependency installation, version bump, commit, tag or
push was performed at that preparation checkpoint. Automatic result association and revision comparison reports
remain outside this increment.

Publication verification on 2026-11-02: the separately exported staged data
snapshot passed all 324 tests; the native-editor snapshot passed all 331 tests;
the illustrative-example snapshot passed all 331 tests and its actual native
workflow check. Each snapshot imported its own source tree, not the unpublished
working tree, and passed compilation and staged publication/whitespace checks.
Those three focused commits were pushed without changing existing history.
The fourth publication slice completes the guide, README, changelog and 0.35.0
package metadata, with full snapshot regression/build verification required
before its commit and push. No model or production result is part of these files.

## Saved geometry inspector tasks

- [x] Read-only engine, geometry protocol and SI envelope validation.
  - Verify: focused field/geometry regressions and live saved-model measurement.
- [x] Portable snapshot/CSV and explicit proposed brief generation.
  - Verify: strict round trips, corrupt input, no inferred confirmation/clearance.
- [x] Native table, schematic envelopes, cancellable inspection and stale guards.
  - Verify: isolated actual UI, keyboard, minimum/normal sizes, no queue changes.
- [x] Real model/replay examples, captures and docs; staged publication gates below.
  - Verify: unchanged source hashes, all tests, package resources and remote CI.

### Geometry inspection verification record (2026-11-04)

Three existing 3RX MPH models (original, overlap, height-matched control) each
returned 13 saved domains through the packaged COMSOL 6.3.0.290 helper. Original
SHA-256 values matched before/after. Center TX/RX Z envelopes differed by about
150 mm. Side layers were 20 mm higher in overlap/control, and only overlap
reduced side-center offsets from 280 to 140 mm. These are approximate geometry
measurements, not solved performance or clearance claims.

An actual native background inspection matched the original portable fixture
exactly, with no callback errors or queued jobs. All three isolated native
replays passed keyboard and 1000x760/1240x850 bounds checks. Four unretouched
RGB window captures were visually reviewed; each is 1240x850, labels offline
replay and contains no source path or embedded personal image metadata.

The legacy wireless-transfer model was rejected for multiple geometries; it
was not rebuilt and its source hash matched. A separate disposable synthetic
2D model failed the 3D requirement. A disposable 200x100x5 mm block verified
the measurement API returns geometry-unit bounds before SI conversion. Those
diagnostic fixtures are not research results and are not published as examples.

Regression checks include malformed units/large integers, frame/source identity,
cancellation/failure, strict corrupt/oversized JSON, CSV formula protection,
explicit proposal statuses, late-worker rejection and independent draft lifetime.
Review found and fixed unsaved drafts closing with their inspector; the new
regression demonstrates drafts survive inspector close. Existing field sampling
and model brief workflows remain covered. No dependency, schema, source-model
or production database change was made.

Publication is split into engine, portable exports, native workspace and worked
examples/documentation. Each exact staged source snapshot is tested separately,
not against later unpublished code. The engine snapshot passed 337 tests and
the portable-export snapshot passed 341. The native snapshot passed 349 tests.
Combined native checks also exposed idle theme callbacks and queue-poll timers
left by older test workspaces. A shared test-only teardown now flushes idle
theme work, destroys dialogs before cancelling root jobs and destroys the
interpreter last. Module teardown collects released Tk objects on the UI thread
before subsequent worker tests can trigger garbage collection. A focused
regression asserts no pending callback remains;
no test assertion, skip policy or quality threshold was removed.
Final gates include the complete example suite, compilation, wheel resource checks, exact staged
English/private-path/credential/attribution scans and remote CI. Live COMSOL and
native-window checks run locally; headless CI does not replace them.

## Geometry comparison tasks

- [x] Explicit one-to-one pairs, frame declaration and signed mm metrics.
  - Verify: core tests, unit normalization, invalid identity, threshold edges.
- [x] Traceable CSV with snapshot fingerprints and atomic error protection.
  - Verify: exact values/coverage, formula escaping, forged result rejection.
- [x] Native comparison workflow and guarded integration with Geometry inspector.
  - Verify: isolated load/map/compare/export, edits, discard, keyboard and sizes.
- [x] Worked real snapshots, native captures, documentation and full verification.
  - Verify: known original/overlap/control differences, full suite and wheel.

### Geometry comparison preparation record (2026-11-05)

Stored Original/Overlap and Original/Control workflows each verified 12 explicit
pairs, 6 changed side-stack envelopes, air domain 1 unmapped on each side and
144 exported metric rows. Left RX midpoint shifts are about +140 mm X / +20 mm
Z for Overlap, and 0 mm X / +20 mm Z for Control. These are existing saved
geometry envelopes, not fresh solves or performance/clearance validation.

Native replays passed 1000x760 and 1240x850 checks, pair selection with Enter,
CSV export and isolated empty-queue checks. Four real window captures were
produced for the English guide. The replay originally sent a keyboard event
before its notebook page was mapped; waiting for the page update corrected
the test harness. The focused native keyboard regression independently passes.

Additional guards cover renumbered domains, unique one-to-one mapping, missing
frame declaration, finite absolute thresholds (including inclusive boundary),
unit metadata, 256 mappings, formula text, modified results, failed atomic
replacement, pending input, failed/declined loads and failed/cancelled saves.
The complete suite passed 370 tests before the final limit/documentation checks
were added. Final completed-tree verification passed all 373 tests in 48.032 s,
with no traceback, ignored exception or stale Tk callback diagnostics in the
captured run. New Python files also parsed with the Python 3.10 syntax target.

Compilation and the development wheel build passed. An isolated installation
under ignored artifacts imported its own packaged modules and passed the full
native Control replay, rather than using editable source. Runtime dependencies,
database schema, solver adapters and original MPH files are unchanged. No new
simulation, dependency installation, source save or remote write was performed.
The package version stays 0.36.0 with an Unreleased changelog until publication.
Wheel archive verification matched all current comparison, snapshot and
inspector modules byte-for-byte and confirmed no new runtime requirements.
The working publication candidates passed English text, common credential,
private local-path, attribution and whitespace checks. Five-axis review found
no blocker in this bounded scope. User label/selection privacy and coordinate
frame correctness remain explicit responsibilities; no engineering certification
or automatic whole-application session recovery is implied.

Prepared grouping for explicit finalization: comparison math + core tests;
snapshot fingerprint/CSV + persistence tests; native workspace/integration +
desktop tests; real replay/captures/guides + documentation checks. No commit,
push, release or tag is part of this preparation request.

### Geometry comparison publication (2026-11-07)

Commit and push authorized in seven meaningful slices. Existing persistence,
integration and guide assertions are separated into focused test modules so
each commit remains independently executable. Snapshot checksum and content
coverage now have separate cases; the inspector's actual Compare snapshots
button has an additional direct integration case. No behavior assertion is
removed or weakened. Version 0.37.0 aligns package metadata and the changelog
with the actual publication date. Source models and production data remain
outside the publication input. Every exact staged snapshot must pass full
regressions, compilation and English/private-path/credential/attribution checks
before finalization; native replay and the final wheel are verified locally,
while Python 3.10/3.12 headless workflows are checked remotely.

The first five staged snapshots passed 359, 361, 364, 371 and 373 local tests,
respectively, and compilation/publication scans. The native entry-point review
also reproduced incorrect title-casing of millimetre headings; explicit `mm`
headings and their regression assertions fixed it before final integration.
Original/Overlap and Original/Control native replays were repeated on 2026-11-07
and all four captures refreshed from the actual windows. Each run retained 12
explicit mappings, 6 changed envelopes and 144 metric rows, with an isolated
empty queue. These remain stored geometry evidence, not fresh COMSOL solves.

The final publication gate tests all source-independent slices, builds the
0.37.0 wheel from the exact staged tree, verifies packaged module/Java-resource
bytes and zero runtime requirements, and runs both native examples from an
isolated installation. No test skip policy, assertion or quality gate is lowered.
Pushes retain normal history; no tag or separate package-service release is
created. Remote workflow conclusions and final local/remote identity are checked
after the seventh push.

### Geometry comparison sessions (2026-11-08)

- [x] Snapshot document conversion preserves the existing format and checksum.
  Verify pure conversion and existing snapshot persistence tests.
- [x] Session codec roundtrips complete inputs and zero-pair drafts; rejects
  corruption, invalid fields and oversized data without destructive writes.
  Verify session unit/file tests and shared threshold regression tests.
- [x] Native Save/Load restores inputs, resets approval/results and preserves
  current work on failed/cancelled operations. CSV is not a session save.
  Verify native workflow, dirty-state, source protection and layout tests.
- [x] Real saved-model replay, English guide and actual native captures verified.
  Full tests, compilation and isolated wheel replay pass; ready for review.

Verification: 396 tests passed without skips or runtime diagnostics; compilation
and wheel build passed. Both Original/Overlap and Original/Control native session
roundtrips passed from an isolated wheel installation. The six changed runtime
modules match wheel bytes exactly and metadata still has no runtime dependencies.
Actual loaded/recomputed Overlap captures were visually reviewed. New content
passed English/private-path/credential/attribution scans and `git diff --check`.
Source models, existing snapshot fixtures, queue data and published version
remain unchanged. The preparation stage did not commit, push, tag or release.

### Geometry comparison session commit organization (2026-11-08)

Local finalization is authorized in exactly five meaningful commits, preserving
the implementation and related tests together:

1. Reusable snapshot documents and v1 compatibility checks.
2. Portable session persistence, shared threshold validation and corrupt-input tests.
3. Native Save/Load lifecycle, stale-result guards and desktop tests.
4. Reproducible real-snapshot roundtrip and actual native captures.
5. User guides, changelog and verification record with documentation tests.

Each exact staged tree is independently exported into ignored validation
artifacts, tested and compiled before its commit. Publication scans cover the
indexed content, not unstaged future files. No test assertion or skip policy is
weakened. The published version stays 0.37.0 with an Unreleased changelog entry;
no remote push, release or tag is part of this request.

### Sensor placement preview (2026-11-09)

- [x] Pure XY/XZ projections validate sources, explicit domains and frames;
  equal physical scale and correctly projected 3D axes pass unit tests.
- [x] Shared Canvas/SVG drawing and atomic SVG export preserve provenance,
  exact numeric sensors and warnings; escaping and failure tests pass.
- [x] Native preview loads copies, clears stale approval, synchronizes sensor
  selection and exports only accepted inputs; both editor actions are tested.
- [x] Real saved-geometry replay with illustrative sensors, actual captures,
  English guides, full tests, compilation and installed-wheel replay pass.

Verification: 421 tests passed without skips or runtime diagnostics, including
subnormal axis normalization, 256-sensor vector export, copied editor entry
points and minimum/normal native layouts. Compilation and wheel build passed;
all six affected runtime modules match packaged bytes and no runtime dependency
was added. The isolated installed package passed native Original replay and
headless Overlap/Control replays. Both actual native captures and the separately
rendered static SVG were visually reviewed; the worked SVG matches the native
export exactly. Image dimensions/metadata, English/private-path/credential/
attribution checks and `git diff --check` passed. Existing geometry/field
fixtures and all source models remain unchanged. Sensor example positions are
explicitly illustrative, not measured placements or field results. Prepared
only; no commit, push, version bump, release or tag was performed at that stage.

### Sensor placement local finalization (2026-11-09)

Finalization is authorized in four independently verified commits: projection
and SVG with unit/file tests; native review and editor integration with desktop
tests; worked replay/captures with example checks; then guides and validation
record with documentation checks. Export each exact indexed tree to ignored
validation artifacts and require full regressions and compilation before its
commit. Preserve the previous five local session commits without rewriting
history. No push, version bump, tag or separate release is authorized here.

The first three exact indexed trees passed 410, 419 and 420 tests respectively,
with clean runtime diagnostics and compilation. Native PNG metadata and the
SVG's explicit illustrative-layout/source evidence were checked again. The
final documentation tree retains the full 421-test suite; rebuild and inspect
its wheel and run isolated installed examples before recording that commit.

### Sensor field overlay (2026-11-12)

- [x] Exact-byte CSV/workspace parsers preserve the existing formats and pass
  bounded input and roundtrip compatibility checks.
- [x] Strict saved-field bundle loading validates hashes, sources, states,
  metadata, coverage and sample locations; malformed evidence tests pass.
- [x] Pure overlay analysis gates current-source geometry and explicit state/
  frame declarations; complex, zero and unavailable readings remain truthful.
- [x] Native controls/plot labels/details/SVG export retain geometry-only
  behavior, clear stale approval, preserve failed loads and pass UI checks.
- [x] Honest saved-result replay, actual captures, English guide, full tests,
  compilation and isolated installed-package verification complete.

Final verification (2026-11-12): all 450 tests passed without skips or runtime
diagnostics; compilation and the dependency-free 0.37.0 wheel build passed.
All eight affected runtime modules matched the wheel bytes and loaded from an
isolated install; headless export and the real native replay passed there too.
Native checks exercised 1000x760/1240x850, selection, unavailable rows, stale
approval, failed loads/exports and geometry-only preview. Actual captures and
the rendered SVG were inspected. Both original solved MPH hashes remained
unchanged after private-copy geometry inspection; no build/mesh/solve/save ran.
English text, credential-shaped data and diff whitespace checks passed. Model
files, production queue, version, dependencies and Git HEAD remain unchanged.
Changes were kept local and uncommitted during that initial preparation.

### Sensor field publication (2026-11-12)

- [x] Review the complete change and exclude private models, transient outputs,
  credentials and unrelated files from publication.
- [x] Verify each exact indexed tree independently, including all regressions
  and compilation, before its dependency-ordered commit.
- [x] Verify the final wheel and isolated installed native/headless examples
  before the fourth commit.

The four dependency-ordered index archives pass 432, 441, 447 and 450 tests,
respectively, with compilation and no disabled tests. The final candidate
retains the actual native captures and paired saved-field/geometry sources.
Private MPH hashes still match the checked source evidence. The publication
targets origin/main; pushing and inspecting the resulting remote CI run follow
the fourth commit and are reported in the handoff. No version bump or tag.

### Sensor profiles and declared limits (2026-11-16)

- [x] Frozen hypothetical/documented profiles and bounded checksummed JSON;
  unknowns, units, sources, conditions and invalid inputs covered by tests.
- [x] Pure screening preserves unavailable data and explicit context; peak/RMS,
  signed uniform bias, inclusive bounds and conservative rollup tested.
- [x] Reports retain complete profile, assumptions, source/state/digest evidence
  and reject stale/tampered results; atomic-write/error checks pass.
- [x] Native profile editor/evaluation integrates with accepted overlay, clears
  stale input and protects drafts; real Tk and existing UI regressions pass.
- [x] Clearly hypothetical saved-result replay, actual captures, English guide,
  full tests, compilation, wheel and isolated installed replay verified.

Verification (2026-11-16): all 482 tests passed without skips or runtime
diagnostics. The profile roundtrip test covers 120 seeded combinations of
units/optional values without a new test dependency. Native checks include
1040x780/1240x900, both tabs, horizontal text wrapping, dirty parent close,
unknown/partial bias, cancelled/failed I/O and edits during file dialogs.
Compilation and the 0.37.0 wheel build passed. All eleven affected runtime
modules match wheel bytes and load from the isolated install; wide/narrow/
unknown headless replays and the actual native replay passed there. Captures
were taken from that installed native window and visually reviewed. No MPH
was opened/modified, no new solve or production-queue action occurred, and no
dependency addition, existing-schema migration or version change was made. English/credential-shape/whitespace
checks passed. Changes remain local and uncommitted at unchanged HEAD 93d3af9.

### Sensor profile publication checks (2026-11-19)

- [x] Review declarations, strict files, screening, report provenance, native
  invalidation/draft protection and the English examples and actual captures.
- [x] Verify isolated index archives for the first three slices: 459, 471 and
  479 tests respectively, with compilation and no skipped or disabled tests.
- [x] Build the dependency-free wheel and check all eleven affected runtime
  modules against both source and a fresh isolated installation.
- [x] Replay wide/narrow/unknown cases and the actual native window from that
  installation; confirm the disposable queue remains empty and disconnected.
- [x] Inspect changed text, branch, author/committer and full commit messages;
  retain existing tests and source models without new solves or dependencies.

The final example/documentation index is tested before its commit. Push targets
origin/main; the final remote revision and CI result are checked after pushing
and reported in the handoff. This is a source publication, not a version bump,
tag or separate release.

### Stored three-receiver WPT study backlog (2026-11-27)

- [x] WPT-R1a: Open a manifest and four-port matrix in a read-only workspace.
  Test exact ordering, conventions, hashes, model identity and failed-load
  preservation; verify no COMSOL or queue action in the desktop workflow.
- [x] WPT-R1b: Preview stored cases, selections, figures and evidence references.
  Test complete links and report absent/invalid evidence without fabricating data;
  check the approved study's 42 cases and 14 selections.
- [x] WPT-R2a: Compare the three stored RX choices at each offset and separate
  tuning modes. Verify the +140 mm left-RX selection without target achievement.
- [x] WPT-R2b: Run an explicitly requested offline circuit replay with fixed
  controls. Verify reduced-port assumptions, open-terminal voltages and
  agreement with retained cases; leave FEM validation unchanged.
  - [x] Pilot: replay the recorded Own tuning RX-left point at +140 mm in
    both layouts with the exact source matrix and operating voltage.
  - [x] Extend the replay to all recorded Own tuning receiver cases and verify
    the recorded selections without recomputing them.
- [x] WPT-R2c: Browse the separate three-layout WiRoad release CSV. Match all
  63 rows and 21 recorded selections in the installed desktop, check filters
  and rejected imports, and confirm legacy study loading remains available.
- [ ] WPT-R3: Link stored results to exact campaign evidence. Test separate stage
  counts, preserved center-RX failures and unknown evidence states.
- [ ] Checkpoint: Review the imported study end to end with the approved local
  bundle, including an incomplete bundle and both tuning modes; run regressions.
- [ ] WPT-R4a: Preview mapped Control/Overlap bounds side by side on common X/Z
  axes. Verify dimensions, resize, and explicit pitch/gap annotations.
- [ ] WPT-R4b: Review whether compatible saved field comparisons support a
  shared color scale without inventing missing operating-field evidence.
- [ ] WPT-R5: Export an offline, print-friendly HTML selection of traceable
  evidence. Verify captions, source distinctions, failed/missing evidence and
  absence of private paths before any sharing.
- [ ] Checkpoint: Run focused and full regressions and review the actual desktop
  views and exported document. Keep packaging and publication separate.

See the stored three-receiver WPT study roadmap in [plan.md](plan.md).

WPT-R1a verification (2026-11-29): all 493 Windows tests passed, including the
native empty/load/error paths and stale verification protection. The wheel
built and both real +140 mm matrices replayed in the installed native preview
at two window sizes. Each matrix retained all 16 complex entries at 85 kHz;
both selected solved model digests matched the declarations independently.
Private evidence copies remain in ignored local artifacts. No COMSOL process,
circuit calculation, model modification or production queue change was needed.

WPT-R1b verification (2026-12-08): all 501 Windows tests passed. The isolated
wheel installation displayed the original 42 own-tuning cases, 14 recorded
selections and 84 common-tuning cases. All 126 case rows matched the declared
source records and all 84 distinct local figure checksums matched. Native
checks exercised filters, a real PNG preview, and preservation after a failed
load. The two +140 mm picks remained recorded as RX-left and derated. No
results were ranked or recomputed, and no private source files were added.

WPT-R2a verification (2026-12-10): all 509 Windows tests passed. The isolated
wheel displayed 14 own-tuning and 28 common-tuning comparison contexts from
the relocated study tables at both tested window sizes. For both layouts at
+140 mm, RX-left remained the recorded pick, derated and below target. The
common control source remained explicit. Missing receiver rows and unrecorded
limits were not inferred. All four source file digests remained unchanged.

WPT-R2b pilot verification (2026-12-12): all 516 Windows tests passed. The
isolated wheel replayed both stored +140 mm RX-left cases and all ten
comparison fields matched the stated tolerance. Both AC power balances
closed within 1e-8. The desktop rejected the other layout's raw matrix and
preserved the accepted results. The source digests, stored outcomes, FEM
acceptance and job queue remained unchanged.

WPT-R2b extension verification (2026-12-16): all 521 Windows tests passed.
The installed desktop replayed RX-center at +140 mm and audited all 42
Own tuning cases across Control and Overlap. All 42 cases, including all
14 recorded picks, matched. The offset-only archive correctly yielded 36
matches and six incomplete cases across the two nominal groups. The full
CSV retained all 42 rows even with the recorded-pick filter active. No
source file digests, FEM acceptance decisions, or job records changed.

WPT-R2c verification: all 528 Windows tests passed. The installed desktop
matched every displayed row and recorded selection against the real report
table (21 rows and seven picks per layout). Combined filters, row details,
resize, and retention after an invalid import were verified. The release
table matched its manifest checksum, and all seven evidence file digests
remained unchanged.
