# W11 Detailed Plan — Closing the Human Loop: From Manipulation to Assistance

Version 1.0.1 (editorial, 2026-12-01: weekday fix, H2 falsifier revised per G0 review addendum v1.1) | Written 2026-12-01 local EST (= 2026-12-02 CST) (Work) from W11 Plan v2.0 (joint Ruby + ChatGPT + Claude Code review; Ruby approved D1–D8) | Status: APPROVED PLAN, nothing implemented yet | Work period: Wed 2026-12-02 → Sun 12-06 | Meeting: Mon 2026-12-07 ~22:30 CST
Review principles: `CONTEXT/MENTOR_LENS.md` (v1.0). Checkpoint: `../sessions/2026-12-01_research_w11-plan-approval.md`. Daily checklist: `../plan.md`.
Every result-like statement below is a **plan or hypothesis** unless tagged [verified]. Planning targets are not completed runs.

## 0. Executive summary
W09 closed a perception-grounded manipulation loop in a static, single-object Shelf3D scene (held-out 10/10, two planners, GDR release fix). On 2026-11-23 Yixuan and Tom asked us to stop polishing perception and **close the loop with a human in the environment**, then revisit the core scientific question. W11 builds an interactive system: a scripted, visible resident changes the world; the robot keeps a revisable belief from permitted observations; a public-history policy chooses WAIT or MOVE without a tidying command; MOVE is executed by the W09 manipulation stack; the resident's reactions (access, search, corrective relocation, self-cleanup) make consequences measurable. The scientific deliverables are a benchmark-validity gate (E0) and an information ablation (E1: does human observation history carry decision value beyond object history?), with E2–E4 as target scope. Primary environment: Shelf3D+ (extended KinematicShelf3D); PrplLab3D gets a bounded readiness audit only. First vertical slice Thu 12-03, evidence freeze Sun 12-06.
Central question: **under what observable information conditions can an autonomous household robot decide when, where and whether to intervene in ways that actually help the resident?**

## 1. Recovered evidence and current state (2026-12-01)
| Item | State | Source |
|---|---|---|
| Workspace | `main` clean at `392687d` before this planning commit | `git status` |
| Application code (prpl-ws-0) | `code/homeostasis` `w09-final @ 55dfc58` (eval frozen `104d607`), pytest 175/175 at W09 close; `code/homeostasis_s2` `w09-s2-cutamp @ d30fa12`; all clean [verified today: SHAs and clean trees] | `git -C code/<repo>` |
| Pinned deps | `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b`, `tiptop @ d8f5afd`, `bilevel_planning==0.1.4`; all clean [verified SHAs today] | `CONTEXT/ARCHITECTURE.md` |
| W09 results | perceived = privileged 10/10 held-out; E1 one-sided ~4.5 mm place-height window; E3 1 mm depth noise → 11/20; GDR 30/70 → 65–66/70 strict; matched KinDER vs cuTAMP+GDR0 10/10 vs 9/10 (privileged), 10/10 vs 10/10 (perceived); hybrid nav, shelf n_eff = 1 | `weeks/W09_*/README.md`, `experiments/F/REPORT.md` |
| Meeting record | `weeks/W09_*/meetings/20261126_meeting.txt`: **file named 11-26, recording header 2026-11-23 23:26 CST, 30 min 57 s**; Yixuan left early, Tom continued. Only Speaker labels, no names | transcript |
| Symbolic engine (Exp W) | `code/homeostasis-at-home-backup` shallow clone, branch `experiment-w @ d751a9c` (cloned today, read-only). `configs/experiment_w/{r0,r1,r2}.toml`: `dt_minutes = 15`, `tidy_window_minutes = 60`, 14 days (7 observation), 3 objects (book, mug, spatula), zones `desk_area / kitchen / OUTSIDE`, hidden θ per household (book: bookshelf 0.6 / desk 0.4), `initial.locations = "theta"`. Reading pause steps `randint [1,12]` (R0) vs `[1,16]` (R1, R2); R2 adds per-daytype beta pause / abandon probabilities. Header: "DESIGN EXAMPLE, NOT A RELEASED OR CALIBRATED BENCHMARK; every parameter is invented". `[feedback] p_corr = 0` (corrective feedback existed as a disabled hook). Modules of interest: `benchmark/{evaluate,trace,oracle,env,config}.py`, `methods/`, `activities/`, `preferences/`, `memory/` [verified listing only; contents not read this session] | clone |
| Exp W outcome | Wait60 SR 94.1 / 84.5 / 84.0 % (R0/R1/R2) vs privileged release-aware 99.9 / 99.7 / 99.8 %; zero ordinary MISS, 270 / 743 / 773 PREEMPTED; all methods had true WHERE [verified from W06 frozen docs] | `weeks/W06_*/docs/Homeostasis_Nov2_Research_Freeze_README.md` |
| KinDER Shelf3D | `Shelf3DEnv(num_cubes=2)` default; `-o1` = 1 cube; 4 layers; `goal_reached` = all cubes above layer 1; cube textures per index [verified, `kinder/envs/kinematic3d/shelf3d.py`] | code |
| KinDER PrplLab3D | lab URDF (7 cabinets, doors, drawers, 2 countertops); cubes spawn on floor, goal = on countertop; `_get_surfaces_supporting_object` always allows release; never run by us [verified source read; execution missing] | `prpl3d.py` |
| Human proxies available | `pybullet_data/humanoid/humanoid.urdf` in the homeostasis venv; KinDER `dynamic3d/limbs.py` human limb models (different sim, PyBullet dynamics) [verified presence only] | venv, code |
| Current perception | `scene.py` binds **one** cube hypothesis (most views / points) and one shelf; `perceived_state.py` asserts object set `{robot, shelf, cube0}` [verified] | code |
| W10 | No folder, no record: week paused for PhD applications (announced at the 11-23 meeting) | transcript, `CONTEXT/TIMELINE.md` |
Access limitation: the lab server `prpl-pro6000` was not used; everything above was inspected on prpl-ws-0. The kinder-baselines operator definitions (Pick precondition, goal predicates) were **not** read this session; the limitations listed in §5 come from the approved plan v2.0 and must be confirmed in G0.

## 2. Advisor feedback and scientific reassessment
Verbatim feedback and our interpretation are in `CONTEXT/MENTOR_LENS.md` §A–B. Consequences for W11:
- The deliverable is an **interactive system that enables a scientific test**, not a larger simulation or higher manipulation success.
- Structural generalization (multi-object identity, occlusion, human-induced change) replaces parameter perturbation as the robustness story.
- Every figure shows where each world model comes from (truth / belief / prior / planning sim).
- GDR stays a scoped patch for too-high releases; local-observation refinement (A7) is stretch only.
- Robustness work on already-working parts is bounded (~20%, W11-specific).

## 3. Approved decisions (Ruby, 2026-12-01; do not reopen without a material feasibility conflict)
| ID | Decision |
|---|---|
| D1 | Primary env **Shelf3D+** (extended KinematicShelf3D); frozen W09 env + pipeline kept as regression reference; bounded PrplLab3D readiness audit + smoke attempt (1–2 h, $0) inside G0; no PrplLab3D perception migration this week; PrplLab3D is a W12 candidate, not a guaranteed config-only swap. Shared research logic env-agnostic; geometry, observation adapters, scene construction, manipulation skills isolated. |
| D2 | Minimal visible kinematic scripted resident; separate behavior/intentions, action execution, embodiment/rendering, memory/observations. Four scenario families S-Finish, S-Pause, S-Two-Object, S-Away-Release from one configurable simulator; personalization is a shared configurable dimension. |
| D3 | Turn-based scheduler (v1): resident advances → robot observes → policy decides → robot executes → outcomes recorded. Human paused during manipulation. Distinguish household ticks, sim steps, wall-clock. No claims of concurrency, human-aware collision safety or realistic interruption durations. |
| D4 | Three worlds: Execution, Robot Belief, Reconstructed Planning. Three observation modes: privileged diagnostic, visibility-filtered, sensor-grounded (RGB-D + permitted proprioception). Visibility-filtered is never presented as perception. Ordinary policies never see hidden preferences, intentions, commitments, instance ids, oracle poses, evaluator labels. |
| D5 | Common reaction interface: access, search/retrieval, corrective relocation, self-cleanup, discrete resource interruption. Reactions emerge from resident intentions, memory, permitted observations and actual outcomes, never from correct/incorrect labels of robot actions. A4 outcome vector kept; human-effort diagnostics added. |
| D6 | Primary experiments E0 (validity) and E1 (information ablation); target E2 (preference evidence), E3 (intervention consequences), E4 (embodied failure attribution). No presumption that history-aware beats simple baselines; negative results valid. |
| D7 | Permanent Mentor Lens (`CONTEXT/MENTOR_LENS.md`) wired into WORKFLOW, CLAUDE.md, `/spec`, `/end`. |
| D8 | Work packages WP-A (dynamic perception-grounded world), WP-B (interactive resident simulator), WP-C (autonomous assistance + evaluation). Vertical slice Thu 12-03; evidence freeze Sun 12-06; deck Mon 12-07. |

## 4. Research hypotheses and competing explanations
| ID | Hypothesis [hypothesis] | What would falsify it | Competing explanation to control |
|---|---|---|---|
| H1 | Object-only policies (Wait-k anchored to last observed put-down) lose mainly through premature MOVE on PARKED objects when pause durations straddle the wait, reproducing Exp W's PREEMPTED pattern in the embodied world. | Losses dominated by MISS, or no outcome difference between Wait-k values. | Scenario construction makes pauses trivially short/long; embodied MOVE failures (not decisions) drive outcomes → E4 reruns with idealized manipulation. |
| H2 | Adding **human observation history** (resident zone, holding, visible/not) reduces premature MOVEs in S-Pause when the resident stays visible, and gives in S-Away-Release at most the gain predictable from permitted public history (release itself is unobserved). | No reduction in access failures / search actions at matched Mess. A gain in S-Away-Release is **not by itself** evidence of leakage: unobservable release events may still be probabilistically predictable from permitted public history (e.g. elapsed time, past pause lengths). Leakage is tested only with a **no-information control** on cases whose permitted evidence is genuinely indistinguishable (identical public histories, different hidden outcomes): any gain there indicates leakage. | Visibility design leaks intent (e.g. AWAY zone perfectly predicts release); policy-capacity mismatch between conditions; tuning on test seeds. |
| H3 | A frequency-based preference estimator mis-estimates θ when active-use locations dominate observations; a return-event estimator does better when natural returns exist, and neither works without returns. | Frequency ≥ return-event across regimes; or both at chance. | Regimes constructed so Frequency must fail (forbidden by D6); initialization at θ disclosing the answer (E0 check). |
| H4 | Helpful (post-release) MOVEs remove resident self-cleanup actions; premature MOVEs add search/retrieval actions; the sign of "additional human actions per activity" flips with commitment state for the same physical action. | Human action counts insensitive to intervention timing. | Reactions keyed to correctness labels (forbidden by D5); search model that always finds the object in one step. |
| H5 | Multi-view instance correspondence with geometric + semantic cues is sufficient for 2 textured cubes but fails on identical-looking cubes after an unobserved exchange; the tracker should report ambiguity rather than a wrong identity. | Identity switches reported as confident. | Textures leaking identity trivially; evaluation only on easy cases. |

## 5. Environment feasibility gate G0 (Wed 12-02)
Known limitations of the native Shelf3D planning model, **as stated in the approved plan v2.0; to be confirmed against `kinder-baselines @ 0c13d8b` source in G0.1** [missing evidence until then]: Pick has an OnGround precondition; default goal = all objects OnFixture; OnFixture does not distinguish layers; no DESK fixture; finite-task termination semantics. Adding semantic labels does not create executable skills.

| G0 task | Check | Pass criterion | Fallback if fail |
|---|---|---|---|
| G0.1 | Record SHAs (app, kindergarden, kinder-baselines, bilevel_planning, tiptop); run W09 S1 regression (`run_episode.py --preset P3` + `s1_check.py`) on `w09-final`; read operator/goal definitions in kinder-baselines Shelf3D model | byte-identical action sha256; operator preconditions documented in the assumption ledger | STOP: fix env before anything else |
| G0.2 | Multi-object scene: `num_cubes = 2` (later 3) created, rendered from base + wrist RGB-D via existing adapters | both cubes visible in ≥ 1 scan view each; frames saved | if adapters break on 2 cubes, patch adapters only (no KinDER edits) |
| G0.3 | Selective manipulation: plan + execute pick of a **specified** cube with the other present; place on a specified destination | ≥ 2/3 seeds strict_clean (MC-v1) for the specified cube; other cube untouched | if goal cannot name one object, wrap the planner with a per-object goal builder; if that fails, mark WHERE-selection abstract |
| G0.4 | Destination regions: ≥ 2 distinct executable destinations (e.g. shelf layer L2 vs L3, or shelf vs floor DESK region) | each destination reached ≥ 2/3 seeds | if only one is reliable: embodied WHEN study on that one; multi-placement WHERE in a separately labeled abstract tier |
| G0.5 | Source regions: can Pick start from the shelf (resident put the cube back) or only from the floor? Document required Pick adaptation | documented; one adaptation attempted if cheap | resident puts objects down on the floor DESK region only (describe accurately) |
| G0.6 | Persistent execution: run two consecutive MOVEs in one env instance without reset; household state (poses) persists; termination semantics decoupled from `goal_reached` | second MOVE succeeds from post-first-MOVE state | if planner internals assume reset, re-instantiate planner per MOVE but keep env alive |
| G0.7 | Human proxy inserted into the **rendering** env: humanoid.urdf or capsule avatar at a zone pose, visible in robot RGB-D; kinematic teleport works; removable (off = byte-identical regression) | avatar in ≥ 1 rendered frame; S1 regression unchanged with avatar off | capsule/box proxy with distinct color, labeled as proxy |
| G0.8 | PrplLab3D: instantiate `PrplLab3D-o1`, render base/wrist cameras, attempt one privileged bilevel plan; **≤ 2 h, $0** | startup + render receipt; plan attempt result (either way) recorded | time-box; record blocker, do not continue |
| G0.9 | Freeze Shelf3D+ scope: zones, placements, object count, destination set, human proxy type, observation modes feasible this week | written scope block in the G0 REPORT and copied into the G1 spec | — |
Rules: no scripted robot teleportation presented as embodied manipulation; do not delay the human loop to perfect perception; freeze env-specific scope as early as possible.

## 6. Architecture and information boundaries (proposed; see `CONTEXT/ARCHITECTURE.md` §W11)
Logical responsibilities (not eleven new abstract classes; group where natural, keep the boundaries):
| Component | Responsibility | Provenance it may read | Must never read | Tests |
|---|---|---|---|---|
| EnvAdapter | Env execution, sensor acquisition, capability declaration (`capabilities()` → destinations, source regions, human proxy, cameras) | execution world | — | interface test; capability snapshot |
| SceneBinding | Semantic **Zones** (resident: DESK, SHELF_FRONT, AWAY…) and **Placements** (object: L1–L4, DESK_FLOOR…) ↔ env geometry; AWAY is a zone, not a placement | declared geometry priors | — | binding round-trip test |
| ResidentBehavior | Exogenous intentions (schedule, θ, pause/abandon draws) and resident-specific decisions | private resident state, resident memory, permitted human observations | robot belief, evaluator labels | determinism per seed; stream separation |
| ResidentExecutor | Feasibility and actual outcome of resident actions (access succeeds only if object physically there; search over remembered/familiar locations) | execution world (feasibility) | correct/incorrect labels of robot actions | paired WAIT/MOVE outcome tests |
| HumanEmbodiment | Visible avatar pose, holding attachment, rendering | resident executor commands | — | render presence test; off = regression byte-identical |
| Observer | Public observation from permitted inputs; modes `privileged` / `visibility_filtered` / `sensor_grounded` | RGB-D, whitelisted proprioception, declared priors (and sim truth only in the two diagnostic modes, flagged) | hidden resident state | leakage token test per mode |
| WorldTracker | Persistent instance ids, poses, timestamps, visibility, uncertainty; allows `ambiguous`/`unknown` | Observer output | sim instance ids | correspondence suite (§7) |
| HouseholdPolicy | WAIT / MOVE(o, ℓ) from public history only | PublicHistory | everything private | leakage test (history schema has no private fields) |
| PlanningSceneBuilder | Reconstructed planning world from belief + declared priors (D3a shelf dims) | WorldTracker belief, priors | truth | belief_vs_truth log (evaluator-only) |
| ManipulationExecutor | Targeted plan, execute, pre-execution verification glance, failure handling (GDR scoped), cancel/replan | planning scene, robot state | — | MC-v1 strict per MOVE; failure-mode coverage table |
| Evaluator | Private truth, A4 outcome vector, human-effort diagnostics, E4 diagnostic interventions | everything | — | metric unit tests vs symbolic engine definitions |
Event order per household tick (D3): `resident.step(t)` → `observer.observe()` → `tracker.update()` → `policy.act(history)` → if MOVE: `builder.build()` → `executor.run()` (resident paused) → `observer.observe()` (post-execution feedback) → `evaluator.record(t)`. Time: 1 household tick = 15 household-minutes (matches Exp W `dt_minutes`); sim steps and wall-clock logged separately; no physical-time claim.
Architecture figure must show: execution-world state, public observations, declared priors, reconstructed belief, planning simulation, evaluator-only information, and the feedback edge from execution into later observations. Solid / dashed / dotted per ARCHITECTURE.md figure rule.
Reuse: W09 `adapters/`, `perception/{scan,detect,scene}`, `planning/{kinder_patch,place_refinement}`, `eval/{kinder_probe,manipulation_contract}`, `pipeline/episode.py` stages; symbolic engine `benchmark/{evaluate,trace,oracle}` for metric semantics (HIT/MISS/PREEMPTED/CENSORED, SR_G, Mess, AccessFailures, Moves). No framework rewrite. Record SHAs before implementation; leakage + interface + integration + S1 regression before accepting major changes. Work on a new branch `w11-human-loop` from `w09-final`.

## 7. WP-A · Dynamic Perception-Grounded World
Question: can the robot maintain an actionable belief about a changing household?
| ID | Task | Acceptance | Tests / evidence |
|---|---|---|---|
| A1 | EnvAdapter + SceneBinding for Shelf3D+ (zones, placements, capabilities) | capability dict matches G0 freeze; binding round-trips | unit tests; env screenshot with zone overlay (V2) |
| A2 | Selective manipulation + destination control (per-object goal; ≥ 2 destinations if G0.4 passed) | strict_clean on specified object ≥ 2/3 seeds per destination | MC-v1 logs; failure-mode table |
| A3 | Persistent household execution (no reset between MOVEs; termination by tick budget) | 2+ MOVEs in one episode; state continuity asserted | integration test |
| A4 | Multi-view instance correspondence (geometric + semantic cues; `ambiguous` allowed) | structural suite: 1 object × many views; 2 same-category objects; occlusion + reappearance; identical-looking objects; unobserved exchange → reports duplicates, misses, switches, ambiguous associations | correspondence table + visualization (V3) |
| A5 | Human observation: privileged / visibility-filtered / **sensor-grounded** (detector on rendered RGB-D; proxy-specific detector acceptable with stated limits) | ≥ 1 sensor-derived human observation on real frames (zone or presence); mode label in every log | leakage test per mode; example frames (V4) |
| A6 | Temporal tracking + stale-belief verification: pre-execution glance; on contradiction → update / replan / reobserve / cancel | one stale-belief case detected and handled (cancel or replan) | before/after belief figure (V5); coverage table (implemented / detection-only / unsupported) |
| A7 | **Stretch**: adaptive local placement refinement from one close-up observation (Yixuan) | only after G3; otherwise deferred | — |
GDR remains the scoped fix for too-high releases; no general recovery claim.

## 8. WP-B · Interactive Resident Simulator
Question: can scripted resident behavior produce meaningful decision uncertainty and action-dependent consequences?
Scenario families (one simulator, config-selected): **S-Finish** (use → put down → activity completes; release at put-down), **S-Pause** (put down → leave → return to resume; PARKED), **S-Two-Object** (switch between objects with distinct commitments; identity + prioritization; do not assume scheduling pressure), **S-Away-Release** (leave observable area with commitment active; silent release later, unobservable).
Human profile parameters: hidden θ per object; usage pattern; pause/return (steps, probabilities; reuse Exp W `randint[1,12]` / `[1,16]` shapes, re-scaled if needed and versioned as `embodied-v0`); immediate vs silent release; natural return / self-cleanup habit; corrective relocation probability; awareness of robot actions; location memory ε_t(o); search order (remembered → habitual → scan layers); visibility/occlusion zones.
Comparison limits with Exp W: different object count (2–3 vs 3), zones, visibility model, embodied MOVE; only qualitative comparison of failure patterns (PREEMPTED vs MISS). Document in `docs/experiment_modes.md`.
| ID | Task | Acceptance | Evidence |
|---|---|---|---|
| B1 | ResidentBehavior: intention generator (schedule, θ, pauses, abandon) with separate RNG streams `intentions / observations / policy / outcomes` | identical intentions across policies for a seed; outcomes may diverge | determinism tests; activity state machine figure (V6) |
| B2 | HumanEmbodiment: visible avatar moves between zones, holds/puts objects (set_pose), paused during robot MOVE | visible in robot frames; off = regression byte-identical | GIF (V1 part) |
| B3 | ResidentExecutor: access attempt (fails if object absent), search over remembered/familiar locations without global knowledge, conditional retrieval | paired WAIT/MOVE traces differ in access/search outcome | trace pairs (V7) |
| B4 | Corrective relocation (probabilistic, only when resident at the shelf and object off θ) and self-cleanup (scheduled / habit) | counts logged as human actions | traces |
| B5 | Discrete resource interruption (resident waits a tick if robot occupies target zone) — only where meaningful | logged | — |
| B6 | Four scenario timelines rendered from traces | 4 figures from real traces | V8 |
Rules: scheduled intention ≠ outcome (resume triggers an actual access attempt); resident never gets global object knowledge during search; MOVE on PARKED is not automatically an access failure.

## 9. WP-C · Autonomous Assistance and Scientific Evaluation
Question: under what information conditions does autonomous intervention help the resident?
Policies / references (interpretable; no learned policy for its own sake): No-op; Random legal (diagnostic); Immediate; Wait-k (k ∈ {short, G, long}); simple history-aware (e.g. wait longer while resident observed near DESK, act when AWAY for ≥ m ticks); WHERE estimators: population convention, remember-initial-placement, frequency-based, return-event-based; privileged WHERE reference; privileged commitment-aware reference.
| ID | Task | Acceptance |
|---|---|---|
| C1 | First autonomous loop (vertical slice): resident → observer → policy → embodied MOVE → reaction → trace; demo video | one full episode with ≥ 1 real embodied MOVE and a resident reaction; GIF (V1) |
| C2 | Evaluator: A4 vector (SR_G, Mess, AccessFailures, Moves) + diagnostics (search actions, corrective relocations, self-cleanup actions, additional human actions per activity, robot execution failures/cost); tier label per run | unit tests against symbolic definitions; predeclared "additional human actions per activity" definition |
| C3 | Policy suite + PublicHistory schema + leakage tests | schema contains no private field; token test passes |
| C4 | Experiment runner with frozen configs, matched intentions, separate streams, tier labels | configs + seeds frozen before main results inspected |
**E0 benchmark validity (gate before main runs):** legal observations do not leak θ or intentions; initialization does not disclose θ deterministically (vary `initial.locations`); some histories carry legitimate preference evidence, some keep irreducible ambiguity; robot actions causally change resident outcomes (paired WAIT vs MOVE on the same intentions); helpful MOVE removes a self-cleanup action; premature MOVE adds search; fixed seeds reproduce; any capacity competition is measured. Validity does not require arbitrary baseline gaps.
**E1 information ablation (primary):** conditions A (current object obs + clock), B (A + current human obs), C (object history), D (object + human history), E (privileged diagnostic). WHERE fixed to true θ as a declared diagnostic condition to isolate WHEN. Comparable policy capacity and tuning protocol (tune on dev seeds, report on held-out). Include regimes: informative human cues (S-Pause visible), weak/noisy cues (occlusion), unresolvable (S-Away-Release). Irreducible ambiguity ≠ algorithmic failure.
**E2 preference evidence (target):** estimators above across regimes varying active-use dominance, return frequency, θ distribution, observation completeness; report estimation quality, placement outcomes, corrective human effort. Not every regime built so Frequency fails.
**E3 intervention consequences (target):** A4 vector + diagnostics across strategies; negative controls: no interrupted activities; no observable cues; shared θ across households; resident observes relocations. No scalar reward; no satisfaction claim.
**E4 embodied failure attribution (target):** controlled reruns with privileged geometry / privileged correspondence / true WHERE / true commitments / idealized manipulation; attribute outcome differences; interacting causes allowed; privileged replacements stay out of deployable methods.
Evaluation tiers (never aggregated): T0 deterministic unit/scenario sanity (8–12 cases); T1 abstract interactive simulation (30–60 matched instances for E1; 100–500 rollouts if justified); T2 visibility-filtered embodied; T3 sensor-grounded embodied (≥ 8–12 rollouts target, subject to measured runtime). Freeze sampling rules after the runtime pilot and before inspecting main results.

## 10. Dependencies, parallelization, critical path
Critical path: G0.1–G0.3, G0.7 → A1 → B1 + B2 (parallel with A2) → C1 (vertical slice, Thu) → B3/B4 + C2/C3 → E0 (Fri) → C4 + E1 runs (Sat) → review + freeze (Sun) → deck (Mon).
Parallel lanes: WP-A perception (A4–A6) runs alongside WP-B after C1; G0.8 PrplLab3D is time-boxed and off the critical path; V-figures are produced as each task lands, not at the end.
Stop rules: if G0.3 fails by Wed evening → WHERE becomes abstract, embodied WHEN only; if C1 not reached by Thu night → cut S-Two-Object and A4's hard cases, keep E0 + minimal E1; if E1 runtime pilot exceeds budget → reduce to T1 for E1 and keep T2/T3 for the demo and a small matched set.

## 11. Daily schedule and gates
| Day | Gate | Content | Exit evidence |
|---|---|---|---|
| Wed 12-02 | **G0** | §5 checks; interfaces + assumption ledger finalized; start B1 minimal resident and A2 selective MOVE in parallel | `experiments/G0/REPORT.md`, scope block, SHAs |
| Thu 12-03 | **G1** | Vertical slice: visible resident, public observation, minimal access + self-cleanup, WAIT/MOVE policy, real embodied MOVE, first paired trace + demo GIF | C1 receipt, V1 |
| Fri 12-04 | **G2** | A4 correspondence, occlusion/identity ambiguity, dynamic belief updates (A6), resident memory + expanded reactions (B3–B5), remaining scenario families, **E0**; freeze main conditions after pilot | E0 REPORT, frozen configs |
| Sat 12-05 | **G3** | E1 (priority), E2/E3 as supported, E4 representative cases; figures from real traces | E1 REPORT, V7–V9 |
| Sun 12-06 | **G4** | held-out / reproducibility checks, raw-trace inspection, failure attribution, evidence + claims + viz freeze, narrative + backups | `REPORT.md` per experiment, claims list |
| Mon 12-07 | **G5** | slides, captions, Mentor Lens review, rehearsal, limitations + next steps | deck; review verdicts |
The Monday deck must not depend on last-minute experiments.

## 12. Visualization deliverables (every figure: source artifact, method, claim, acceptance, scope caption)
| ID | Figure | Source → method | Claim | Acceptance | Caption must state |
|---|---|---|---|---|---|
| V1 | Closed-loop demo GIF/video | real episode frames (robot cam + overview) → f_viz_gif-style builder | loop closed end to end | ≥ 1 embodied MOVE + resident reaction in one episode | tier, observer mode, proxy avatar, turn-based |
| V2 | Three worlds + provenance diagram | architecture (hand-drawn SVG) + one real frame per world | where each world model comes from | matches implemented paths (solid/dashed/dotted) | SHA, scope |
| V3 | Multi-view correspondence | tracker logs → per-view association plot | identity kept / ambiguous flagged | covers 5 structural cases | counts of switches / ambiguous |
| V4 | Human observation examples | rendered RGB-D + detector output | sensor-grounded human observation exists | ≥ 3 frames incl. a failure | detector type and limits |
| V5 | Belief before/after a resident change; stale-belief case | tracker snapshots | belief is revisable; stale belief caught | 1 handled case | recovery type (cancel/replan) |
| V6 | Resident activity state machine | config → diagram | behavior is a mechanism, not a script list | matches code | which reactions implemented |
| V7 | Paired WAIT vs MOVE timelines (same intentions) | traces → 3-lane timeline (resident zone/holding; object vs θ; robot action) | same action helps or harms by commitment | ≥ 2 matched pairs | scenario family, tier |
| V8 | Four scenario timelines | traces | scenario families are distinct | 4 real traces | seeds |
| V9 | E1 ablation plot (outcome vector + human-effort diagnostics by condition) | frozen runs → small multiples | information value of human history | held-out seeds; CIs or paired differences | tier, n, WHERE fixed |
| V10 | Failure-mode coverage + E4 attribution table | logs | what breaks and why | every failure assigned | implemented / detected-only / unsupported |
Never show conceptual diagrams, placeholders or invented numbers as results.

## 13. Presentation narrative (hypothesis; merge or drop slides without evidence)
Story I · We have closed the human loop (V1, V2) → Story II · The world is no longer static (V3, V4, V5) → Story III · The same action can help or harm (V7, V8, human-effort diagnostics) → Story IV · When does human information matter? (V9, E2/E3 if done, V10).
Slide hypotheses: From Manipulation to Assistance · The First Human-in-the-Loop System · Three Worlds, One Closed Loop · A World That Changes · Beyond a Single Object · An Interactive Resident · One Action, Two Human Outcomes · Does Human Information Matter? · Learning Household Preferences · Helping Without Disrupting · What Still Breaks? · What We Learned and What Comes Next. One science-thread slide minimum; one physical sentence per mechanism; limitations slide mandatory.

## 14. Scope
**Minimum:** visible scripted resident; S-Finish + S-Pause; legitimate observations; autonomous WAIT/MOVE loop; ≥ 1 real embodied MOVE; action-dependent consequences; matched helpful-vs-disruptive comparison; E0; minimal informative E1; clear limitations.
**Target:** all four families; A4 correspondence + basic tracking; configurable personalization; all core reaction interfaces; sensor-grounded full-loop examples; E1 complete; ≥ 1 of E2/E3; representative E4; reproducible figures; deck ready.
**Stretch:** more destinations; fuller E1–E4; A7 local refinement; extra PrplLab3D evidence.
**Deferred:** high-fidelity human motion; concurrent human–robot manipulation; general human-aware collision avoidance; PrplLab3D perception redevelopment; another planner comparison; large neural policy training; scalar reward redesign; unbounded optimization.
If blocked: reduce scenario breadth, experiment scale or optional engineering before sacrificing causal validity, information boundaries or the first human loop.

## 15. Risks, blockers, stop rules
| Risk | Likelihood [interpretation] | Mitigation / stop rule |
|---|---|---|
| Planner cannot target one object or a layer (G0.3/G0.4) | medium | per-object goal wrapper; else abstract WHERE tier (declared) |
| Human proxy not detectable by Gemini/OWLv2 (A5) | medium | proxy-specific detector (color/depth) with stated limits; visibility-filtered mode for main runs, labeled |
| Paid API cost for per-tick detection | high if naive | sensor-grounded tier only for demo + small matched set; cached detections; cap to be set by Ruby (proposal $10, as W09) |
| Runtime of embodied rollouts | medium | pilot first; T1 abstract tier carries E1 volume |
| Scenario design leaks intent (AWAY ⇒ release) | medium | E0 leakage checks; S-Away-Release keeps paused-but-away cases |
| Scope creep in WP-A | high | 20% soft cap; A7 only after G3 |
| Regression of W09 reference | low | S1 byte-identity test in CI for every PR to `w11-human-loop` |

## 16. Mentor Lens review requirements (from `CONTEXT/MENTOR_LENS.md` §D)
Each spec carries an ≤ 8-line lens block (assumptions, provenance, stress tests, relevance, alternatives). Each G-gate REPORT ends with per-lens verdicts PASS / CONCERN / BLOCKER / NA for the capabilities it promotes. E0 and E1 REPORTs must address lens 6 (causal validity) explicitly. The deck review (G5) checks lenses 2, 3, 7, 8 on every result slide.

## 17. Recommended first execution spec: `2026-12-02_spec_g0-feasibility.md`
Mode: READ-ONLY audit + bounded smoke runs on `code/homeostasis` new branch `w11-human-loop` from `w09-final @ 55dfc58` (experiments/ scripts only, no `src/` changes except adapters if G0.2 requires; no KinDER/kinder-baselines edits; $0). Tasks G0.1–G0.9 as in §5, in that order, G0.8 time-boxed to 2 h. Outputs: `weeks/W11_*/experiments/G0/REPORT.md` (≤ 40 lines + capability table + scope block + lens verdicts), frames, SHAs. Stop conditions: regression not byte-identical; planner cannot execute any targeted MOVE after 3 attempts; wall-clock > 1 day.
