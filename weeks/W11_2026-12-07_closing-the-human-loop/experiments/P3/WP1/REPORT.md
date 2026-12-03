# P3 WP1 — Countertop manipulation in PrplLab3D (receipt)
2026-12-03 · app `w11-p3` · skill `experiments/w11/p3/counter_skill.py` (from `7d3a85e`, unchanged since). Diagnostics: `counter_diag.py` (direct, stages A–C) and `counter_matrix.py` (planner, C–E + controls). Loop: `PrplCounterWorld` in `hh2/prpl_env.py` + `configs/prpl_lab3d_p3_counter.toml` (`d129820`).
- $0, dev seeds 100–102 (the same seeds as G1-A/G5_prpl, so reused).
- Tier: privileged planning (true observation vector). The evaluator reads simulator truth only to score.
- Upstream pinned repos untouched. The skill subclasses the upstream pick controller at runtime.

## 1. Root-cause decomposition of the Phase II failures (G1-A traces + upstream code read) [verified]
| Stage | Finding | Kind |
|---|---|---|
| 1 Operator representability | `Pick` precondition `OnGround`. G1-A's application-side `PickCounter{L,R}` operator is representable. | fixed in P2 (symbolic) |
| 2 Target selection | T3a/T3b: grasp sequence `[cube1, cube0]`. The planner moved the other object first: a longer skeleton refined after the direct one failed. | planning symptom of 4–5 |
| 3 Base-pose sampling | Upstream base = cube − d(cos,sin)(yaw+rot), d 0.45–0.6, so for a counter cube the base sits inside the counter. R1 fixed the direction only. | planning failure |
| 4–5 Grasp approach + arm IK | Pre-grasp/descent planned with `collision_ids=set()`, i.e. no arm-vs-counter check, top-down. Reachability scan: top-down is IK + collision feasible only for d ≤ 0.65 m. The horizontal (place-style) approach is IK-feasible, but its fingers straddle the 10 cm side and touch the target, so the env reverts. | execution failure (reverts) |
| 6 Counter edge clearance | Reverted steps = arm links 10/19 vs counter (−1.2/−4.2 mm) during approach. | execution failure |
| 7 Lift / retreat | Held cube vs counter −7.1 mm during the retract to HOME. | execution failure |
| 8–9 Transfer, place, post-release retreat | Upstream place (front approach, collision-checked) was already strict 9/9 from the floor. | — |
| 10 Non-target integrity | G1-A scored the final pose. P3 scores the maximum over the whole trajectory. | contract tightened |
Hidden mechanism behind the reverts: the motion planner validates edges at its own interpolation, while the env checks every executed step at `max_collision_check_step`. Paths "collision-free" to the planner collide by a few mm in execution. Incorrect symbolic success in G1-A (T3b + R2): the goal and frame condition were satisfied symbolically while the other cube had been grasped and moved.

## 2. Mechanism (new application-side skill, not R1/R2 repeated)
`CounterPick` has 6 phases: navigate · approach · close · lift · retreat · retract. One-sentence statement: *stand in a collision-free band in front of the counter, approach from above along a collision-checked path, lift straight up, back away, fold the arm — and only accept arm paths that survive the env's own per-step collision check.*
- **(a) Geometry-derived approach region.** (d, lateral) is rejection-sampled against base + arm(current) collision in the planning sim. Declared range d 0.53–0.62, lateral ±0.10, from the IK/collision reachability scan.
- **(b) Top-down approach.** Collision-checked plan to a pre-grasp 4 cm above, then a collision-checked straight descent with the target excluded.
- **(c) Lift and retreat.** Straight lift of 6 cm, retreat of 15 cm in −y, then collision-checked retract to HOME with the held object. If no straight retreat is execution-valid, the validated retract alone is used (logged).
- **(d) Execution-consistent validation.** Every remapped joint plan is replayed in the planning sim exactly as the env steps it; any collision means a re-plan with the next seed (≤ 5).

Declared priors: counter top height and the counter's open side (the fixture constants upstream place uses). No per-object coordinates.

Repairs during the investigation (evidence-driven, counted against the anti-spiral limit):
1. Stage A: the horizontal approach left the arm 7.6 cm short (finger-target contact) → top-down orientation from the reachability scan.
2. Stage B, 1 revert/attempt → execution-consistent validation (it rejects exactly the plans that reverted: same phase, step ± 4).
3. Seed-101 base failure → base-collision term in the approach-region sampler.

## 3. Results
**Direct skill (no task planner), seeds 100–102 × L→R / R→L** (`stageAB/`, `stageC_direct/`):
- Stage B (grasp + lift + retreat + retract): 5/6 strict, 0 reverts, only the target grasped, 0 mm non-target. The 1 failure was base planning (since fixed).
- Stage C (+ upstream region place): 4/6 strict. Failures: an upstream place-planning failure and a retreat path, with no resampling in direct chaining.

**Planner-integrated** (`matrix_CDE/attempts.jsonl`, bilevel planner with CounterPick-backed `PickCounter{L,R}`):
| Case (target cube0; other cube1) | Strict |
|---|---|
| C L→R, R→L (other on floor) | **6/6** |
| D other on the destination side (L→R, R→L) | **6/6** |
| D other adjacent on the source side (5 cm gap) | **6/6** |
| E source x offset 0.12 / 0.28 m from the counter centre, both directions | **12/12** |
| N goal already true | 3/3 no motion (the upstream planner raises "Abstract plans cannot be empty") |
| N target 0.45 m deep (beyond reach) | 3/3 refused (no plan), no motion |
| N counter → floor | 3/3 refused (no operator), no motion |
Across all 30 positive attempts: planning 2.5–17.2 s, 0 reverted steps, grasp sequence = target only, 0.0 mm maximum non-target displacement over the trajectory, hand empty.

**Stage F — hh2 Interrupted Cooking on the real countertop** (`stageF/`; binding `prpl_lab3d_p3_counter`):
- Setup: prep counter = COUNTER_LEFT (workspace), side counter = COUNTER_RIGHT (storage). Spice + bowl. H_AA/H_AB × futures A/B × Never/WaitK/ProbeMove × seeds 100–102. Observation and planning privileged.
- 36/36 runs completed, every cooking activity completed. 30 MOVE attempts: **28/28 executed MOVEs strict** under the trajectory-max criterion; 2 refused by the planner (`planning_failed`, H_AB s100 WaitK spice, no motion).
- Same physical MOVE (ProbeMove: spice prep → side counter):
  - future A: ΔE_H = −7.0 s (resident retrieves it);
  - future B: ΔE_H = **+2.0 s** (clearing avoided), ΔM_h +0.021.
- WaitK mean ΔE_H −4.2 / −3.2 s (A / B).

## 4. Capability matrix (privileged planning, PrplLab3D-o2, cube proxies)
| Source → destination | Status |
|---|---|
| floor → counter L/R | supported (G1-A 9/9) |
| counter L ↔ counter R, incl. another object on the destination side or adjacent | **supported** (30/30 planner; 28/28 in the hh2 loop) |
| counter → counter beyond reach depth | refused (correct) |
| counter → floor, cabinet/drawer interiors, second countertop | unsupported (no operator / no open–close skill / upstream place height fixed) |

## 5. Limitations
- Privileged planning: the true observation vector feeds the planner (WP3 covers reconstruction on Shelf3D+, not PrplLab3D).
- Cube proxies; one counter; 3 seeds per cell.
- Observation in the stage-F loop is privileged (no calibrated PrplLab3D observation poses).
- The resident proxy is visual-only, so robot and resident can overlap at COUNTER_FRONT. No safety claim.
- "Goal already true" is handled by an upstream exception, not a no-op.
- The storage spot is on the same counter: a weak household semantic, chosen because cabinets are unsupported.

## Mentor Lens (after implementation)
- 1 General case — **CONCERN**: 2 objects, 1 counter, 4 source offsets, 3 seeds.
- 2 Provenance — **PASS**: planning privileged, labelled everywhere.
- 3 Reconstruct-and-simulate — **CONCERN**: plans are verified in the planning sim with the env's own step check, which closes the planner/env resolution gap, but the planning world is truth.
- 4 Patch vs mechanism — **PASS**: approach region and execution-consistent validation are general mechanisms. Pose ranges are declared from a scan.
- 6 Causal validity — **PASS**: strict contract tightened to the trajectory maximum; matched intentions in stage F.
- 8 One sentence — "the robot can now pick a spice jar up from the counter and set it down elsewhere on the counter without touching anything else, and in the cooking loop that same move saves clearing in one future and costs a retrieval in the other."
