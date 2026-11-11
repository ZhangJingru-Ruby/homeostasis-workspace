# W08 Working Plan v2 — From Privileged State to Robot Perception

Date: 2026-11-11
Status: APPROVED AS WEEKLY WORKING PRIORITY by Ruby in W08 HQ chat: Option A (perception-first) preferred; Option B (conditional human consequences) optional. This does NOT approve code changes, external API cost, metric change, or scientific conclusions.
Target meeting: Monday Nov 16 ASSUMED from cadence, not independently confirmed.
Canonical folder: presently `weeks/W08_2026-11-16_embodied-human-intervention/`; request Work rename to `weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/` at next canonical maintenance. Do not rename in Chat and risk collisions.

## Scientific motivation and source
- W07 primary meeting `meeting/20261110_meeting.txt`: Tom prioritizes a useful real-robot system and reducing sim-to-real gap. He likes interrupted cooking but says it may demand explicit reasoning about future human activity; this is a suggestion, not an approved new method.
- W07 primary Slack `meeting/Discussions_this_week_in_Slack.md`: Yixuan suggests simple Shelf3D first in PrplLab3D; move from privileged object-centric inputs to wrist/base camera partial observations; initial base rotation pi and TiPToP scene model; replace solver only after measuring a solver limitation.
- Current evidence: W07 E0-A shows SESAME receives privileged ObjectCentricState; no camera-to-planning interface. E0-B demonstrates only one local KinematicShelf3D-o1 successful outcome A (41.6s planning, 210 execution steps, 10 frames).
- What is NOT yet verified: camera-based scene reconstruction, PrplLab3D execution, new-scene model construction, hidden human intent inference, deployment readiness.

## Central W08 question
Can an existing KinDER/TAMP system execute a simple manipulation task from a scene representation built using only allowed robot camera observations, rather than privileged simulator object state? How much does partial observation impair geometric state reconstruction and downstream planning/execution?

## Keep distinct
- Problem setting (long-term): learn WHEN and WHERE from limited human observation and interaction; no new canonical formulation approved.
- Engineering bridge (this week): robot-view camera -> estimated object/surface/pose representation -> TAMP interface -> physical action/outcome.
- Scientific uncertainty: does a reconstructed object-centric scene suffice for existing TAMP, and which errors dominate? Removing privileged INPUT does not require removing internal object-centric REPRESENTATION.
- Option B is OPTIONAL after A evidence: minimal visible human or conditional action consequence demonstration, not a blocker or source of claimed human benefits.

## Competing hypotheses / falsifiers
H1: With bounded active observation (including a pi base rotation if supported), camera-derived scene estimates suffice for one Shelf3D object goal. Falsify via reconstruction/plan/execution failures on preselected scenes.
H2: Failures are predominantly perception/incomplete-map issues rather than the TAMP solver. Test with same task/seed comparing privileged-state reference, camera-derived map, and optionally oracle geometry with deliberately limited FOV; measure failure attribution, not guess.
H3: PrplLab3D is an attainable near-term realism step with reusable scene/robot APIs. Falsify via hard dependency/camera/scene mismatch; stop expansion and report obstacle.
Alternative: A minimal hand-authored observation-based detector may be a better first integration baseline than full TiPToP; TiPToP remains a candidate tool, not mandatory proof of progress.

## Scope and critical path
A0 Evidence/config audit (read-only): verify HEADs, environment versions, exact camera sensors, TAMP input (state, goal, map), local model assets, prior Shelf3D receipt, PrplLab3D runnable status and working-tree cleanliness. Output an input/output data-flow map and public/privileged boundary. No code modifications.
A1 Baseline: reproduce the fixed single-object privileged-state Shelf3D-o1 run (or cite verified receipt if unable), capture actual images, planner/execution logs, goal and exact scene config. Important: not a Homeostasis success result.
A2 Observation feasibility: camera image capture from wrist/base, coverage before/after optional pi rotation, mapping of objects/fixture/support surfaces; define ground-truth evaluation available only for offline diagnostics. If camera model is absent, create explicit engineering readiness blockers rather than claiming perception done.
A3 Minimal scene-estimation bridge: implement behind an approved spec ONLY, with camera inputs and explicit estimated object-centric state (or map) plus confidence and failure modes. Start with a bounded supported scene and simple algorithm; inspect TiPToP compatibility before integrating it.
A4 Paired TAMP evaluation: same scenes/seeds/tasks, compare privileged-state reference vs camera-estimated-state TAMP; report detection/pose/region errors, planning success, actual execution outcome, planning time/latency, failures. Separate system improvements from perception hypothesis findings.
A5 Conditional PrplLab3D: only once A0 verifies feasible entrypoint and A2/A3 data contract; attempt simplest transfer and capture real environment frames. Do not spend whole week debugging missing assets or reimplementing a solver.
B0 Optional: smoke-test a visible scripted resident and object use or one matched WAIT/MOVE consequential timeline IF A2/A3 stable. No claimed human benefit from actor rendering alone.

## Proposed day-by-day
Wed Nov 11: A0 read-only capability check, storyboard and target task freeze; identify camera provenance and TAMP goal/state contract. Draft slides 1–3 now.
Thu Nov 12: A1 actual baseline replay and A2 camera capture/visibility diagnostic; collect before/after pi rotation images if real motion feasible.
Fri Nov 13: A3 minimal visual-to-TAMP adapter with scope-approved code and tests; focus on 1 object and one reachable placement.
Sat Nov 14: A4 matched privileged vs observed-state trials (small predeclared seeds) with failure table; A5 PrplLab3D only if feasible.
Sun Nov 15: export exact-source scene images, paired rollout GIF, perception coverage overlay, small performance chart; freeze claims and slides.
Mon Nov 16: final 5–6 slide advisor deck + evidence appendix; avoid unverified overnight extensions; record Tom/Yixuan questions and responses.
If A3 blocked, focus on a rigorous camera + state-mapping gap audit, one honest runnable reference rollout and concrete next implementation contract.

## Essential experiments and controls
E1 Camera observability: same scene, limited robot camera(s) and optional active base rotation; evaluate visible objects/surfaces and pose coverage; quantify camera field-of-view, not subjective image attractiveness.
E2 Full-state vs estimated-state controlled comparison: match task/seed/environment across input modes; distinguish detection/association, pose, spatial relation, planner, collision, IK and execution errors.
E3 PrplLab3D portability: current environment supports same object task? show true success/failure log plus render; portability is not implied by KinematicShelf3D result.
No comparison with a nonexistent camera pipeline until it actually runs. Do not use a privileged 3D state hidden inside a wrapper and call it camera-derived.

## Presentation storyboard (source-backed and visually designed)
S1 Motivation: From an Oracle Scene to What the Robot Actually Sees. Visual: real privileged-state reference and camera frame.
S2 Technical Gap: privilege boundary, camera -> estimated scene/model -> existing TAMP -> action, vs present shortcut.
S3 Observation & Active Perception: base and wrist camera frames, FOV overlay; rotation-pi contrast if captured.
S4 Matched Pipeline Comparison: same task, privileged vs estimated state, actual planner/execution outcomes with frame strip.
S5 Evidence Matrix: numbers only where measured; perception success, planner outcome, latency, failure categories and unanswered questions.
S6 Next Integration: PrplLab3D readiness, Homeostasis WHEN/WHERE insertion point, optional human behavior and a question for advisors.
Backups: baseline config/seed/commit, full task snapshots, raw timings and errors, controlled detector output, TiPToP feasibility notes.
Slide rule: one main message per slide; 16:9; real frames and machine-generated plots only for results. Annotate all 'proposed', 'privileged', 'camera-derived', 'scripted'.

## Reusable visualization artifacts
- `camera_view_grid`: wrist/base, before/after rotation, one actual timestamp, camera intrinsics/pose annotated.
- `scene_estimation_overlay`: actual camera image + detected objects/fixtures/regions; optional evaluator-only ground truth overlay labeled privileged.
- `paired_tamp_rollout`: same seed, left privileged-state control, right estimated-state method; per-run status and steps.
- `failure_taxonomy`: stacked counts by sensing/model-building/planning/execution; include missing data.
- `pipeline_diagram`: installed functionality solid lines, future Homeostasis/human components dashed, with exact state-access boundary.

## Go/stop gates and acceptance
G0: exact software versions and real camera state/action API verified. If missing, no patch rush.
G1: actual camera frames produced and sensor source identified; no hidden state in estimator input. If not, presentation uses capability audit only.
G2: one end-to-end camera-estimated scene -> TAMP attempt with executable log, regardless of success. Report failure truthfully; if not achievable, show validated intermediate contract and realistic blockers.
G3: paired comparable experiment results and source-linked visualization. A single successful demo does not justify reliability/generalization claims.
Do not touch or modify previous frozen reference; new config/seeds, public vs private diagnostic trace separation, test against editable-install path mismatches.
Each evidence artifact: checkout SHA, command, seed/config, public inputs, reference labels only for evaluation, results/logs, failed cases, caveats.

## Workstreams
Track E (Work/Claude, after scoped approval): local engineering audit, sensor capture, adapter and controlled execution.
Track R (Chat + Ruby): independent scientific error analysis, benchmark validity and WHERE/WHEN interface review.
Track V (parallel from day one): storyboard, consistent figure scripts, visual QA; never manually invent quantitative success.
Option B human actor is P2 conditional; feedback model, full recipe reasoning, large household generator, solver replacement, full TiPToP pipeline and expensive API use are outside W08 must-have scope.

## Week target / explicit approval boundary
Minimum: accurate interface audit and one verified baseline rollout + actual sensor evidence or clear blockers; a readable 5–6 slide report.
Good: one camera-derived object/region estimate is consumed by the unmodified existing TAMP method (real run or honest failure).
Strong: reproducible paired reference vs camera-state comparison with visuals and failure explanations.
Stretch: PrplLab3D camera-to-TAMP vertical slice; small resident visual demo only as optional.
Science direction and weekly priority A-first reflect Ruby's request; implementation requires separate bounded spec and 'go'. Work owns canonical README/STATE/TIMELINE/DECISIONS and directory rename.
