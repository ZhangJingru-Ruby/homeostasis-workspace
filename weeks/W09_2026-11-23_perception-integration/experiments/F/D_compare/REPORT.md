# Phase D — Same-robot planner comparison (KinDER bilevel vs hybrid cuTAMP-Kinova) · REPORT · 2026-11-19
Spec `../../../sessions/2026-11-19_spec_final-sprint.md`: amendments v1.2–v1.5, with the **FREEZE** recorded before evaluation (workspace `482d049`). Frozen code: homeostasis `w09-final` @ `104d607` (`eval/CODE_SHA`). Evaluation run once: `eval/run_eval.sh`, 02:28–02:53 EST, sequential, $0. Analysis: `experiments/w09/f_d_check.py` → `eval/results.json`. Figures: `../viz/V9-A_planner_comparison.png`, `../viz/V9-C_placement_anatomy.png`, `../viz/V9-B_paired_execution_seed10_R2.gif`.

## Setup (what is matched, what is shared)
- **Matched:**
  - same TidyBot + Kinova Gen3 + Robotiq;
  - same KinDER `KinematicShelf3D-o1-v0`;
  - same layer-2 (enclosed board) task and scenes: P3 held-out seeds 10–19, same cached scans and detections;
  - same planner input per mode (D1 privileged obs; D2 the P2c v1.1 perceived scene with the D3a known-furniture dims, declared for both planners);
  - same MC-v1 evaluator;
  - step budget 1000.
- **Shared, excluded from planner claims:**
  - navigation: nav-1 = KinDER's own actions to its pick base A; nav-2 = KinDER's base motion planner to KinDER's place base B.
  - H therefore **depends on K's plan for its base poses**. K planned 20/20 here, so no H episode was "undefined".
- **Planning budget:**
  - K: `planning_timeout` 60 s.
  - H: cuTAMP `max_loop_dur` 30 s and ≤ 25 motion-refinement attempts per sub-problem.
  - Measured wall times are below.
- **Arms:**
  - **K** = KinDER bilevel + D1, open-loop.
  - **K+GDR0** = K + the Phase B guarded-descent release.
  - **H-sym** = cuTAMP with sphere-padding compensation (cuTAMP-only release).
  - **H-nat** = cuTAMP with native margins.
  - **H-nat+GDR0** = the same frozen H-nat plans + GDR0.
  - GDR0 is identical for both planners (execution layer, robot-own state).

## Results [verified] (n = 10 scenes per cell; one shelf configuration ⇒ shelf n_eff = 1; the cube pose varies)
| arm | mode | plan found | grasp | carry to layer 2 | release | on target layer | **strict clean** | official | any revert |
|---|---|---|---|---|---|---|---|---|---|
| K | D1 privileged | 10 | 10 | 10 | 10 | 10 | **10** | 10 | 0 |
| K+GDR0 | D1 | 10 | 10 | 10 | 10 | 10 | **10** | 10 | 0 |
| H-sym | D1 | 10 | 10 | 7 | 7 | 7 | **7** | 7 | 3 |
| H-nat | D1 | 10 | 10 | 9 | 0 | 0 | **0** | 0 | 1 |
| H-nat+GDR0 | D1 | 10 | 10 | 9 | 9 | 9 | **9** | 9 | 1 |
| K | D2 perceived | 10 | 10 | 10 | 10 | 10 | **10** | 10 | 0 |
| K+GDR0 | D2 | 10 | 10 | 10 | 10 | 10 | **10** | 10 | 0 |
| H-sym | D2 | 10 | 10 | 8 | 1 | 1 | **1** | 1 | 2 |
| H-nat | D2 | 10 | 10 | 10 | 0 | 0 | **0** | 0 | 0 |
| H-nat+GDR0 | D2 | 10 | 10 | 10 | 10 | 10 | **10** | 10 | 0 |

- **Consistency:** K's plan sha256 equals P3's on 20/20. K+GDR0 never triggered (all K releases were already within 5 mm), so K+GDR0 ≡ K here.
- **Planning latency (median / max, wall):**
  - K: 0.59 / 3.68 s (D1), 0.60 / 0.84 s (D2), including its own navigation motion planning.
  - H cuTAMP: P1 5.9 / 6.0 s, P2 9.3 / 16.7 s (D1), 10.8 / 22.6 s (D2); total 15.2 / 22.7 s (D1), 16.6 / 28.5 s (D2).
  - nav-2 (KinDER, shared) 0.74 s.
  - All within the 60 s budget.
- **Execution length:** K 185 / 187 env steps (median); H 505–519 steps. cuTAMP trajectories are dense (~0.02 rad per step) and include the final GoToInitial.
- **Release gaps at the first release attempt** (V9-C):
  - K privileged 0.44 mm (= g0); K perceived 2.6–4.4 mm (margin to the 5 mm limit **0.6–2.4 mm**).
  - H-sym privileged 1.4–3.0 mm.
  - H-nat privileged 6.4–9.1 mm (5 mm sphere padding + z_offset); H-nat perceived 9.5–11.4 mm (+ perception bias).
  - H-nat+GDR0: 1 descent (D1) / 2 descents (D2); final gaps 1.1–4.5 mm.
- **Failure anatomy:**
  - H-sym D1: 3 collision reverts in the P2 transfer (zero bottom padding, box edges vs the board edge).
  - H-sym D2: 7 release refused (5.0–6.4 mm: perceived bias over the band) + 2 collisions (top margin lost).
  - H-nat: release refused 19/20 by construction, plus 1 collision (D1 seed 12: cuRobo's 200-waypoint transfer brings the cube within 0.07 mm of board 2, and the next step would penetrate; **[missing evidence]** why cuRobo's 5 mm padding did not prevent it).
- Predictions (v1.2/v1.5) all held. D1: K 10/10, H plan-found ≥ 8 (10), H strict ≥ 7 (H-sym 7, H-nat+GDR0 9). D2: K 10/10; H release-refused frequent (H-sym 7/10, H-nat 10/10); GDR0 recovers (10/10).

## Interpretation
- [interpretation] **Neither planner is "better" at the TAMP level on this task.** Both find plans 20/20. The decisive differences are in **placement semantics**: how each planner's geometric model meets KinDER's 5 mm release band.
  - KinDER's hand-written skill places to an absolute height with a 0.44 mm design gap, so it is exact when the belief is exact and has a 0.6–2.4 mm margin under the current perception biases.
  - cuTAMP's sphere model keeps a 5 mm safety margin, which by itself violates KinDER's band. Removing the margin trades release failures for collisions (H-sym).
- [interpretation] **Execution-layer contact making decouples planning margins from release tolerance:** H-nat+GDR0 is 19/20 strict across both modes with native margins. This is the same mechanism Phase B validated for KinDER under depth noise. The planner should not need millimetre-exact placement heights.
- [interpretation] **Perception enters through the planner's geometric margins.** K's perceived margin (0.6–2.4 mm) is consumed by the +3.2 mm shelf-z / cube-extent bias (E3). cuTAMP needs a collision-free initial scene (v1.2: perceived cube 4 mm into the floor ⇒ every pick failed until the planner floor margin was widened). These are planner–perception compatibility issues, not solver-quality issues.
- [interpretation] Cost: cuTAMP takes ~25× longer to plan here (15–17 s vs 0.6 s). [verified] The measured wall time of each `run_cutamp` call includes cuTAMP's default IK and MotionGen warm-up (`warmup_ik` / `warmup_motion_gen` = True). [hypothesis] A persistent, pre-warmed solver would close part of the gap. and produces ~2.7× longer executions (it returns to its start configuration after each sub-problem).

## Limitations (do not over-read)
- n = 10 scenes per cell, one shelf (n_eff = 1), idealized depth (σ = 0), cached detections, static scene, one object.
- Hybrid: cuTAMP plans only the Kinova-local manipulation. Base poses come from K's plan (H cannot run without K). cuTAMP's grasp set is our analytic standing-book family (6 grasps), and the object's resting frame was specified by us (standing), as KinDER's skill hard-codes it.
- The H executor stops at the first collision revert, while K's open-loop agent continues through reverts. Strict_clean is unaffected; H's official/release counts are lower bounds.
- Kinematic simulator, so "strict clean" is a geometric support proxy. GDR is a KinDER-convention proxy for contact-triggered release.
- Dev-validation changes before the freeze (v1.3–v1.5) are logged; no change after the freeze.

## Files
`devval/`, `devval_v13/`, `devval_v14/`, `devval_v15/` (pre-freeze, incl. `exec_gdr_bug_stepcap500/`), `kgdr_devval/`, `eval/{native,sym,kgdr}/`, `eval/results.json`, `eval/run_log.txt`, `eval/CODE_SHA`. Per episode: `ref/ref.json` (K + MC-v1), `p1/`, `p2/` (cuTAMP plans + logs), `exec*/result.json` + `steps.jsonl`, `summary.json` (commands, timings). Run-level MP4s are local only (`.gitignore`); V9-B masters are in `../viz/`.
