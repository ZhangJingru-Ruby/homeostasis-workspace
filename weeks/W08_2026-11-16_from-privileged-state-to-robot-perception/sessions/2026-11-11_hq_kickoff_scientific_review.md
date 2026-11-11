# W08 HQ Kickoff | Embodied Human Intervention | 2026-11-11

Status: PROPOSED. Ruby requested a new W08 folder and a reporting-oriented weekly roadmap. No scientific direction, metric revision, implementation, or paid run is approved by this document.
Meeting cadence: Nov 16, 2026 ASSUMED from prior Monday cadence; W07 actual recording says Nov 9 at 23:25 CST, despite filename 20261110.

## Primary evidence reviewed
- `CONTEXT/STATE.md` (as of Nov 8) and `CONTEXT/WORKFLOW.md` (SOP v2.0).
- W07 `README.md`; `meeting/20261110_meeting.txt` original transcript; `meeting/Discussions_this_week_in_Slack.md`.
- W07 `docs/2026-11-06_MEDOC.md`, `docs/plan.md`, `sessions/2026-11-07_research_D1_human_centered_evaluation.md`.
- W07 E0-B receipt summarized in STATE/README: one local KinematicShelf3D-o1 run, outcome A, 41.6s planning, 210 steps, 10 frames.
- W07 slide file `slides/20261109 - Homeostasis 7.0- ZJR.pptx` identified in GitHub, but binary content not inspected here. Do not claim to have reviewed slide visuals.
- Original Nov 9 talk includes one advisor present as Speaker 2 (apparently Tom); Yixuan not present in this transcript. Do not attribute remarks from this recording to Yixuan.

## Advisor statements, carefully distinguished
[verified, primary transcript] Tom welcomed the kitchen example and agreed human effort and preference are useful separate outcomes for this project. He asked whether minimizing human action is inherently desirable, then explicitly characterized his own counterexample as possibly off-topic and said current metrics were good for the project.
[verified, primary transcript] Tom said cooking can require the robot to reason about the recipe and whether a spice will be needed later; his suggestion is about ROBOT reasoning about human activity, not making the human behavior model artificially complex.
[verified, primary transcript] Tom described two objectives, useful engineered real robot and scientific theory, and prioritized more systems work now. He urged simulation to model what a real robot can actually observe.
[verified, primary transcript] Tom pointed to existing PyBullet human meshes/limb motion, not yet realistic animation; suggested checking with another student if assets cannot be found.
[verified, Slack] Yixuan proposed Shelf3D in PrplLab3D, camera-based partial-view observation and TiPToP, with TAMP solver replacement conditional on a demonstrated solver bottleneck.
[verified, previous engineering receipt] E0-B shows only one existing KinematicShelf3D-o1 task can run on Mac. It does not demonstrate PrplLab3D, resident embodiment, real camera perception, preference learning or human benefit.

## Scientific reassessment
1. Keep the existing WHERE/WHEN homeostasis problem as canonical. W07's human effort / personalized burden are research proposals, not yet approved replacement metrics. Existing canonical vector remains SR_G, Mess, AccessFailures, Moves.
2. The new kitchen case may require reasoning about future HUMAN task requirements, but explicit activity labels/recipes may not be necessary. Competing hypotheses:
   H-A: simple object-use history and release-risk estimates suffice for the proposed minimal case.
   H-B: an explicit structured activity/recipe-progress representation improves decision consequences on matched public-history cases.
   H-C: no learnable public signal exists in the current scenario; failure stems from information non-identifiability rather than algorithm weakness.
3. Separate two validations: V1 causal consequences (different robot actions change the resident's actual subsequent action episodes); V2 informational value (legal public cues make better-than-fixed-WAIT decisions possible). V1 must precede V2.
4. An embodied human mesh alone only validates presence/visualization (H0). To make a human-effort claim, the simulated human must conditionally perform retrieval, clearance, search or recovery based on executed robot actions (H1), with transparent operational definitions and null controls.
5. Differing futures with identical public histories cannot be perfectly classified; the initial experiment should include both indistinguishable and partially informative context pairs.
6. No claim of real-user satisfaction from synthetic time costs; compare multiple time-cost settings, keep preference burden separate.

## Competing W08 directions and decision gate
Option A: Perception-first, camera->TAMP mapping (aligns Yixuan; risks becoming a generic mapping project disconnected from user consequences).
Option B: Human-consequence-first, scripted conditional actor + matched interventions in a minimal 3D scene (best causal demo; risks hand-crafted human response rules).
Option C: Full integration of camera perception, active human, preference learning and TAMP in one week (great vision but high failure/ambiguity risk).
Recommendation PROPOSED: B as critical path, with a small isolated A feasibility spike in parallel. Do not implement until Ruby approves a bounded spec. If resident conditional response cannot be made valid, show H0 as an engineering demo ONLY, and an explicitly proposed D2 protocol, never generated causal improvements.

## Proposed minimum W08 vertical slice
Use one spice container, counter, rack/cabinet, one resident, two publicly plausible futures, scripted physical human actor (if feasible), and condition-dependent retrieval/clearance events. Two contrasting actions WAIT vs MOVE, plus optional alternate destination. Keep the same exogenous task program across action comparisons; robot move changes shared object state and resulting human action, not exogenous intentions. Observe human/object via camera to the extent actually supported; if using privileged object state for the planner, label as such. Preserve safety/latency logs; do not identify a successful TAMP execution as end-to-end Homeostasis.

## Discriminating experiments and acceptance
E1 Causal playback: shared initial state, identical human intentions, different robot action, resident makes different *executed* retrieve/clear actions when warranted; neutral case also tested. Record action/event timings and matched costs. Fail if human response hardcodes policy outcome or worlds are overwritten by replay snapshots.
E2 Minimal public-information test (conditional): compare fixed timeout, object-event history, explicit activity model, and privileged information reference under matched cases. Do not leak private recipe/progress into deployable method inputs. Fail if public histories give no distinguishing evidence but claims say inference succeeded.
E3 Engineering realism: existing KinDER baseline -> PrplLab3D feasibility -> camera/scene adapter feasibility; run tiny supported execution only after approval. Log source SHAs, camera provenance, full/partial state distinction, planner latency and failures. Treat 41.6s one-object planning as an alert for scene scaling, not representative throughput.

## Proposed schedule (Nov 11–16; meeting date to confirm)
Wed: verify exact W07 E0B outputs, kitchen scene constraints, PyBullet human asset availability; design storyboard; start slide skeleton.
Thu: independent H0 human object-use / scene-binding prototype only after approved spec; show real rendered actor interaction if feasible.
Fri: H1 conditional resident interactions, matched WAIT/MOVE scripted experiment, event trace and causal unit tests.
Sat: validate trace/evaluator, null scenario and timing sensitivity; optional public-information contrast or partial-view spike, not both if time limited.
Sun: figure and GIF export, final claim audit, report deck and appendix.
Mon: freeze results before meeting, 5–6 slides, discussion prompts and honest limitations; no last-minute unvalidated claims.

## Slide storyboard planned from outset
1. One real-world question: should the robot move the spice? (kitchen visual; motivation, not empirical result)
2. What the advisor changed: helpfulness = human consequences and household arrangement preference, two separate lenses
3. The smallest real 3D pipeline: public sensors -> activity/use belief -> WAIT/MOVE -> KinDER TAMP -> conditional human response; explicitly mark implemented vs proposed modules
4. Matched future consequences: same starting point, WAIT vs MOVE; before/after visuals + activity timeline
5. Quantitative outcome and failure/no-effect controls, ONLY if E1 valid; alternatively honest engineering evidence and missing scientific gap
6. What we know vs do not know; A/B/C hypotheses and advisor discussion
Backup: W07 prior baseline metrics, E0B full logs, experimental definitions, leakage tests, perception feasibility, mapping coverage.

## Visualization specification (proposal)
- Two-column, synchronized 3D camera frames for SAME household/seed under WAIT/MOVE; overlay object location, resident actions, timestamps; label all replays sourced from actual simulator output.
- A trace-to-figure deterministic generator for two-lane timeline (robot actions above; resident retrieve/clear/use below). Distinct colors for observable events and hidden truth. Hidden private states never exported in public-mode trace.
- A compact outcome matrix showing human action time (simulated), personal burden, robot execution time, failure and null outcome, with costs/units/provenance. Never fabricate figures.
- Slide visual acceptance: 16:9, readable labels, 1 conclusion/slide, PNG/GIF sources linked to manifest, captions disclose scripted resident vs real person and privileged vs camera observation.

## Required execution evidence
Commit SHA + environment version + exact commands; scenario config and seed; public/private trace separation; tests and failures; real KinDER/PyBullet frames; input provenance; execution and planning wall time; quantitative results with matched reference and unit definitions; explicit known limitations.

## Open dependencies and blockers
- Princeton server inaccessible in last verified STATE; confirm status, do not assume fixed.
- PrplLab3D and human asset import/renders not yet proven in current checkout.
- W07 source `slides/20261109 - Homeostasis 7.0- ZJR.pptx` not parsed, so slide-by-slide visual critique pending.
- Determine whether a human activity state is policy-observable, inferred from visual cues, or evaluator-private; avoid semantic leakage.
- Main W08 direction, metric semantics, engineering implementation and cost require Ruby's explicit approval.
- W08 README, STATE, TIMELINE, DECISIONS are Work-owned per SOP; Work must align canonical context after approval. This checkpoint intentionally does not modify those files.

## Status / handoff
PROPOSED HQ review only. No code changes and no paid runs authorized. This file establishes the requested new-week folder through a new session note, while respecting the Work-only canonical index ownership.
