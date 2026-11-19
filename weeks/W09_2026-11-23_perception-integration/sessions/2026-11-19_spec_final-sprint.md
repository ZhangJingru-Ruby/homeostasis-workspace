# Spec: W09 final engineering sprint — strict placement contract, robust release, same-robot cuTAMP shelf placement, matched comparison
Version: v1 (2026-11-19 01:45 EST) · Status: APPROVED (Ruby's sprint message 2026-11-19 = explicit go for this bounded scope) → IN_EXECUTION
Executor: Work (Claude Code), autonomous. Execution log (append-only): `experiments/F/EXEC_LOG.md`.

## Inputs (verified at t0)
- Workspace `bafa581` (clean, = origin/main). Code `code/homeostasis`: new integration branch **`w09-final`** = `w09-perception@31edf5a` + no-ff merge of `w09-s2-cutamp@d30fa12` → `5c01ed0` (clean merge, S2 files only); pytest 160/160 on `5c01ed0`. S2 worktree `code/homeostasis_s2` untouched.
- Pinned, read-only, clean: kindergarden `3f57bb6`, kinder-baselines `0c13d8b`, tiptop `d8f5afd` (cuTAMP `e206ab8` v0.0.6, cuRobo `b5fad1d`).
- Budget: W09 ledgers sum to **$5.672** (P2b Gemini 0.520 + OpenAI 1.992, P2c 0.136, P3 held-out 1.259, E2 1.765). STATE's "$1.765" covered only the 11-18 delegated run. Conservative allowance for unlogged calls $0.50 ⇒ **remaining ≤ $3.83**. This sprint plans **$0** (cached detections only); any paid call needs a precomputed batch maximum below that remainder.

## Allowed / prohibited
- Allowed: new code in `code/homeostasis` (branch `w09-final`): evaluator, runtime shims, configs, experiment scripts, tests; new artifacts under `experiments/F/`.
- Prohibited: edits to kindergarden / kinder-baselines / tiptop / cuTAMP / cuRobo; changing KinDER's 5 mm release rule, collision checking or `goal_reached`; privileged state in a run labelled perceived; tuning on held-out seeds 10–19 or E2 seeds 30–43; force push; dependency changes; paid calls.
- Default-off rule: every new hook defaults to off and keeps the P3/S1 regression byte-identical (action sha256).

## Phase A — Manipulation contract MC-v1 (evaluator-only)
Target: Shelf3D board **link 2** (the layer KinDER's place skill targets), true geometry from pybullet AABBs. Metrics per episode, each a separate field (never collapsed):
| field | definition |
|---|---|
| plan_found | the planner returned a complete plan (cuTAMP: every sub-problem) |
| grasp_success | KinDER grasp acquired (`cube0.grasp_active` 0→1 after a close) |
| carry_success | grasp_success, no release before the first open attempt, and at that attempt the cube center lies inside board-2's xy footprint and between the board-2 top and the board-3 bottom |
| release_success | KinDER accepted a release (`grasp_active` 1→0) |
| on_target_layer | final cube AABB bottom − board-2 top ∈ [−0.5, +5.0] mm **and** cube center inside the board-2 footprint (shelf frame) — geometric support proxy (center of mass over the support region), not a stability proof |
| penetration_ok | max penetration between the cube and any shelf link at the end ≤ 0.5 mm (pybullet closest points) |
| floor_ok | min over executed steps of robot-link AABB min z ≥ −10 mm (KinDER has no floor body; AABB = conservative proxy, reported as such) |
| n_reverts_manip | collision-reverted env steps after the scan (any planner, any phase), via the existing probe wrapper |
| **strict_clean** | release_success ∧ on_target_layer ∧ penetration_ok ∧ floor_ok ∧ n_reverts_manip = 0 ∧ within the step budget |
| official_env_success | `goal_reached` at termination (KinDER's own rule; kept for compatibility) |
Numerical noise: the −0.5 mm lower gap bound and 0.5 mm penetration tolerance absorb AABB/float error (E1 no-collision residuals ≤ 0.012 mm). Tolerances are frozen here, before any comparison. Reuses `eval/kinder_probe.py` (existing E1–E3 fields unchanged; MC-v1 added as `contract`).
Deliverables: `experiments/F/A_contract/CONTRACT.md`, `eval/manipulation_contract.py` + tests, diagram `viz/V9-0_contract.png` (schematic, labelled).
Validation: MC-v1 recomputed on known E1 cases must reproduce the documented ones (ctrl strict; s−10 seed 0 front-face release = official success but not on_target).

## Phase B — Guarded-descent release (GDR), pre-registered
Mechanism (E1): open-loop place height; release refused if gap > 5 mm, collision if the path enters the board. **GDR** (controller-level, closed loop on public proprioception): execute the plan unchanged; if a planned open leaves the robot still grasping (robot's own `finger_state`/`grasp_active`), stop following the plan and repeat {descend the EE by Δ in world −z (IK on the planner's own robot model), open} until the release is accepted or the cumulative descent reaches D. Labelled **"geometric approximation of contact-triggered release"**: KinDER's support predicate (≤ 5 mm) acts as the contact proxy; on hardware this maps to F/T/tactile contact, not to gripper state.
- Arms: **BASE** (P3 pipeline), **GDR0** (plan unchanged + GDR), **GDR5** (place target raised +5 mm via a runtime place-height patch + GDR).
- Frozen parameters (set from the 5 mm rule, not from data): Δ = 4 mm, D = 40 mm, raise r = 5 mm.
- Prediction (E1 gap model, gap₀ = g0 + Δz + r): clean iff −r − g0 ≤ Δz ≤ 5 + D − r − g0; released gap ∈ (1, 5] mm when GDR acts. BASE window [−g0, 5 − g0).
- Dev (seeds 0–2 only): R1 privileged with belief deltas {ctrl, z+3, z+6, z+10, z+20, z−2, z−4, hx+3, hx−2}; R2 perceived (P3 dev caches) iid σ ∈ {0, 1, 2} mm × noise seed 0.
- Held-out (after the freeze, run once): the E3 configs at iid σ ∈ {0, 1, 2, 5} mm (70 episodes) × {BASE, GDR0, GDR5}.
- Acceptance: BASE reproduces P3/E3 plan sha; GDR0 plan sha = BASE plan sha on every episode; GDR strictly improves strict_clean on the + side without new reverts on ctrl; S1 regression passes with GDR off.
- Stop: if GDR needs anything beyond the robot's own state, or produces penetration/front-face releases, stop and report.

## Phase C — cuTAMP Kinova shelf placement (bounded gates, privileged dev seed 0 first)
Labels: **Hybrid cuTAMP-Kinova manipulation + shared KinDER navigation**; privileged unless stated.
- **C1 (F6):** log cuTAMP's planned placement z, sphere-model bottom and executed KinDER gap. Fix by config only: per-surface `StablePlacement` support tolerance for the board-2 surface (start 3 mm). No sampler patch unless C1 fails twice.
- **C2 (F2/F3):** goal `On(cube0, shelf_board_2) ∧ HandEmpty` (board 2 only; open top board excluded). Hypothesis H-C2a: stock top-down grasps cannot insert into board 2 (clearance ~191 mm above the book). Candidate: grasp candidates passed through cuTAMP's official provided-grasp (M2T2) interface — parallel-jaw grasps with pads on the cube's ±y faces, approach pitched θ ∈ {0, 15, …, 90}° in the object x–z plane, tool origin 2 cm inside the surface. Planning-only diagnostic first.
- **C3 (F1):** two cuTAMP sub-problems at KinDER base poses: P1 pick at A (goal `Holding(cube0)`; P1 world floor lowered by 8 mm so the attached cube's 5 mm surface spheres do not start in collision — a planner world margin, checked by MC-v1 `floor_ok`) → shared KinDER base navigation holding the cube (KinDER's own place-controller navigation) → P2 place at B from a held start. P2 needs a runtime "held-start" shim (initial `Holding`/`HoldingWithGrasp`, pre-bound grasp particle, attach at motion-solver start); no upstream edits. A = KinDER's pick base pose, B = KinDER's place-navigation target, both from the KinDER bilevel plan of the same seed (fallback: centre of KinDER's parameter ranges).
- **C4:** execute the frozen trajectories in KinDER with the G3 executor (per-step logs, revert detection, real video); pass = MC-v1 strict_clean.
- Stop rules: two materially different evidence-based fixes for the same gate with no new information → BLOCKED; any upstream edit needed → BLOCKED; >~90 min on one blocker without a new finding → stop that gate.

## Phase D — matched comparison (only after C4 passes)
- D1 privileged: KinDER bilevel (R1+D1) vs Hybrid cuTAMP on the same seeds; pre-register a dev set (seeds 0–2), freeze, then untouched seeds (new, ≥ 50, never used in W09) — several distinct cube placements. Equal 60 s planning budget per episode (cuTAMP: P1 + P2 total). Report every metric in the MC-v1 table + planning latency, execution steps, failure categories; per-seed table; shared segments = navigation.
- D2 perceived: same P2c scene (cached detections) → both adapters; only public fields (D3a known furniture dims declared for both).
- No scalar score; no superiority claim beyond the data.

## Visualizations
V9-0 contract diagram; V9-B1 GDR vs BASE (dev + held-out); V9-A comparison chart (only if D runs; else V9-G integration-gates figure); V9-B paired execution GIF (real executions only); V9-C placement failure anatomy. Existing V1–V8 and S2 artifacts are not overwritten. Index: `experiments/F/viz/INDEX.md`.

## Artifacts / rollback
`experiments/F/{A_contract,B_place,C_cutamp,D_compare,viz}`, one REPORT per phase + `experiments/F/REPORT.md` (summary). Rollback: everything lives on branch `w09-final` and under `experiments/F/`; `w09-perception` and `w09-s2-cutamp` are untouched.

## Amendment v1.1 (2026-11-19 03:10 EST, before any Phase B evaluation run; smoke/diagnostic only)
- Finding (`experiments/F/B_place/diag_raise/`, ctrl seed 0): raise 3 mm → plan, gap 3.435 mm; 4 mm → 4.432 mm; **4.6 mm and 5 mm → "No plan found"**. The KinDER bilevel planner simulates the release with the same 5 mm rule, so its own place step fails when g0 + r > 5 mm. A planner-side raise is therefore capped at 5 − g0 ≈ 4.55 mm.
- Change: arm GDR5 → **GDR3** (raise r = 3 mm; planner-sim gap 3.44 mm). Δ = 4 mm and D = 40 mm unchanged.
- Updated predictions (gap₀ = g0 + Δz + r): BASE clean iff 0 ≤ Δz < 4.55; GDR0 iff −0.45 ≤ Δz ≤ 44.55; **GDR3 iff −3.45 ≤ Δz ≤ 41.55**. Dev cells: ctrl, z+3, hx+3 clean in all arms; z+6, z+10, z+20 clean in GDR0/GDR3 only; z−2, hx−2 clean in GDR3 only; z−4 clean in none (GDR3 gap₀ −0.55 mm).

## Amendment v1.2 (2026-11-19 05:35 EST) — Phase D protocol, registered before any D run
Phase C reached Level 2 on dev seed 0 (privileged): hybrid strict_clean (gap 3.30 mm). Method changes found in C (logged in EXEC_LOG): standing object frame "S", sphere-padding compensation 5.0 mm, `placement_check="obb"`, standing top-down grasp set (6), P1 floor −8 mm. Frozen as `f_c_run.py::METHOD` at the commit that registers this amendment.
- **Arms (primary):** K = KinDER bilevel (R1 privileged / R2 perceived, D1, P3 pipeline, open-loop), executed by `f_c_kinder.py ref` (its K plan sha must equal P3's for the seed); H = HYBRID cuTAMP-Kinova + shared KinDER navigation (`f_c_run.py`).
- **Arms (secondary, execution layer only, same plans):** K+GDR0 (`run_episode`, place_refinement GDR0) and H+GDR0 (`f_c_kinder exec --gdr`). GDR0 is planner-agnostic (no planner change).
- **Shared segments (excluded from planner claims):** nav-1 = K's own navigation actions to its pick base A; nav-2 = KinDER's base motion planner to K's place base B. H needs K's plan for A/B: if K finds no plan, H is "undefined" (reported separately, neither success nor failure).
- **Budgets:** K planning_timeout 60 s; H cuTAMP max_loop 30 s per sub-problem (≤ 60 s), nav-2 KinDER planning reported separately; step budget 1000 env steps after the scan for both.
- **Dev validation (before freeze):** R1 dev seeds 1, 2; R2 dev seeds 0, 1, 2. A method change after dev validation requires amendment v1.3 and a dev re-run; none after the freeze.
- **Evaluation (run once after freeze):** P3 held-out seeds 10–19, D1 = R1 privileged, D2 = R2 perceived (cached scans + detections, $0). Same 10 scenes in both (cube pose varies; one shelf, shelf n_eff = 1).
- **Metrics:** plan_found, grasp, carry (layer-2 arrival), release, on_target_layer, strict_clean, official, planning latency, execution steps, reverts, failure category, per seed.
- **Predictions [hypothesis]:** D1: K strict 10/10 (P3 re-score), H plan-found ≥ 8/10 and strict ≥ 7/10. D2: K strict 10/10 (P3 re-score); H release_refused frequent, because H's planned gap (sphere gap 0–3 mm + kinematic tol) adds to the perceived Δz (+3.3–3.8 mm) ⇒ true gap ≈ 3–7 mm; H+GDR0 recovers most of these.

## Amendment v1.3 (2026-11-19 06:00 EST) — dev-validation finding, before the freeze
- Dev validation v1.2 (`experiments/F/D_compare/devval/`): R1 seeds 1, 2 → H strict_clean (gaps 1.99 / 1.86 mm). **R2 seed 0 → P1 no plan after 466 s**: all 985 satisfying particles failed the final retract with INVALID_START_STATE_WORLD_COLLISION. The perceived cube (z −1.8 mm, half-z +2.1 mm) has its believed bottom 4.1 mm below the floor; with cuTAMP's 5 mm sphere padding it starts 1.1 mm inside the 8 mm-lowered planner floor. R2 seeds 1, 2 were aborted (same mechanism expected; logged, not hidden).
- Changes: (i) P1 planner-floor margin 8 → 15 mm (covers believed cube-bottom errors ≤ 10 mm; the real floor is still checked by MC-v1 floor_ok); (ii) cuTAMP `max_motion_refine_attempts` = 25 per sub-problem, so the registered ≤ 60 s budget is enforced (v1.2 had no cap: 985 × 0.47 s).
- Dev validation is re-run in full (R1 seeds 0–2, R2 seeds 0–2) with v1.3 before the freeze.

## Correction (timestamps)
The times written in the headers above were estimates and are wrong. The actual EST commit times are v1 01:14 (`46eeda1`), v1.1 01:25 (`53b4001`), v1.2 02:00 (`fd9c853`) and v1.3 02:11 (`d3b71f5`). The order and content are unchanged.

## Amendment v1.4 (02:17 EST) — dev-validation finding, before the freeze
- Dev validation v1.3 (`experiments/F/D_compare/devval_v13/`): R1 seeds 0–2 → H strict 3/3 (gaps 1.83 / 2.09 / 0.90 mm). R2: plan 3/3; seeds 0 and 2 release refused (6.31 / 7.85 mm, as predicted in v1.2); **seed 1 silent revert in the P2 approach**: cube top 7.7 mm above board 3's underside, 14.6 mm in front of its edge.
- Cause: the v1.0 compensation shrank the planner cube symmetrically, which also removed cuTAMP's 5 mm sphere margin at the cube TOP. The perceived shelf-z bias (+3.1 mm) then let the plan pass through the real board 3. A positive `world_activation_distance` is not an option: the placement sampler adds it to the placement height (F6 again).
- Change: `comp_mode="bottom"`: shrink 5 mm at the support face only (model centre +2.5 mm; grasps and the held transform are re-expressed in the model frame). The sphere bottom still equals the true bottom, and the 5 mm margin is kept on every other face. Dev validation is re-run in full before the freeze.

## Amendment v1.5 (02:23 EST) — anti-loop stop of the compensation line; final pre-freeze arm set
- Dev validation v1.4 (`devval_v14/`): R1 seeds 0 and 2 → silent revert mid-approach (cube bottom −7.0 / −2.1 mm below the board-2 top at the stop) although the planned final gaps are fine (+1.12 / +1.96 mm; `p2/diag_place_gap.json`). [interpretation] With zero bottom padding, the true box's bottom edges and corners lie outside cuTAMP's sphere approximation and graze board 2's front edge. R2: seed 2 strict; seeds 0 and 1 release refused (6.15 / 6.51 mm).
- **Anti-loop rule triggered.** Two materially different compensation variants (symmetric v1.3, bottom-only v1.4) each trade release failures for collision failures. The compensation line is stopped. Finding: removing cuTAMP's collision margin to fit KinDER's 5 mm release band makes transport fragile.
- **Arms for the evaluation (pre-registered; all reported):**
  - **K**, **K+GDR0** (KinDER bilevel, open-loop / + execution-layer GDR0).
  - **H-sym** = v1.3 method (symmetric 5 mm compensation; cuTAMP-only release; the Level-2 method).
  - **H-nat** = v1.5 method: native cuTAMP margins (no compensation).
  - **H-nat+GDR0** = the same frozen H-nat plans, with KinDER's release band met by the shared GDR0 controller.
  - The matched execution-layer comparison is **K+GDR0 vs H-nat+GDR0**. The cuTAMP-only comparison is **K vs H-sym**.
- **Predictions [hypothesis]:**
  - H-nat release_refused ≈ always (planned true gap = 5 mm padding + 0–3 mm sphere gap [+ perceived bias]).
  - H-nat+GDR0 releases after 1–3 descents with no new collisions.
  - H-sym: privileged mostly clean, perceived fragile (v1.3 dev R2: 0/3).
- Dev validation v1.5 (H-nat + GDR0, R1/R2 seeds 0–2) runs before the freeze. H-sym dev evidence = `devval_v13/`.

## FREEZE (02:29 EST) — Phase D evaluation, run once
- Code frozen at homeostasis `w09-final` @ `104d6077999edb5125b8232920f8b41d1bbc1200` (includes fix `104d607`: the GDR step cap used run_episode's 500 instead of the episode budget. Implementation bug; the affected dev GDR runs were re-executed from the same frozen plans, and the buggy runs are kept as `exec_gdr_bug_stepcap500/`).
- Dev validation summary (`devval_v13/` H-sym, `devval_v15/` H-nat ± GDR0 and K, `kgdr_devval/`):

  | arm | R1 privileged (dev 0–2) | R2 perceived (dev 0–2) |
  |---|---|---|
  | K | 3/3 | 3/3 |
  | K+GDR0 | 3/3 | 3/3 |
  | H-sym | 3/3 | 0/3 (2 release refused, 1 revert) |
  | H-nat | 0/3 (release refused) | 0/3 (release refused) |
  | H-nat+GDR0 | 3/3 | 3/3 |

- Evaluation: held-out seeds 10–19 × {R1, R2} × {K, K+GDR0, H-sym, H-nat, H-nat+GDR0}. Commands in `experiments/F/D_compare/eval/run_eval.sh`. No method change after this line.
