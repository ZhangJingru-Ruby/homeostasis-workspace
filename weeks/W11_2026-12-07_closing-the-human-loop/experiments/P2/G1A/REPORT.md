# P2 G1-A — PrplLab3D source → destination capability audit (privileged planning diagnostic)
2026-12-03 · app `w11-learner-ready` @ `4aaad61` (run1), `4ec2fd1`-line R2 option (run2_R2; SHA in `run2_R2/CODE_SHA`) · script `experiments/w11/p2/prpl_audit.py` · env `kinder/PrplLab3D-o2-v0` · dev seeds 100–102 · $0 · wall ≈ 6 min total (time box 2 h).
Tier: planner gets the true observation vector (privileged); evaluator reads sim truth only to score. Upstream pinned code unchanged; additions are process-scoped application-side model components.

## Upstream facts read from code before running [verified, code]
- Pick operator precondition `OnGround(target)` → countertop-sourced Pick is not representable upstream.
- Place controller targets one countertop region: x = lab_x + 1.3 + U(−0.3, 0.3), y = lab_y − 0.4 + U(−0.1, 0.1), z = Countertop1 top (0.828 m).
- `OnFixture` = z > 0.5 and not grasped (region-agnostic); `_get_surfaces_supporting_object` always allows release (no placement validity) → our evaluator classifies FLOOR / COUNTER_LEFT / COUNTER_RIGHT from truth.
- Pick base pose = cube pose − d·(cos, sin)(yaw + rot), d ∈ [0.45, 0.6], rot ∈ ±π/4 → for a countertop cube at yaw 0 the base target lies inside the counter (diagnostic: 12/12 "Base motion planning failed").

## Application-side additions
Region predicates `OnCounterLeft/Right` (x vs counter centre, robot view facing +y); `PlaceLeft/Right` (upstream place controller, x-offset sampled in [−0.30, −0.10] / [0.10, 0.30]); `PickCounterLeft/Right` (upstream pick controller, precondition OnFixture + region). **R1** front-approach sampler for countertop picks (rot so the base approaches from the open floor side): 2/12 → grasps in the direct controller diagnostic. **R2** frame conditions: non-target cube's current region added to the goal.

## Capability table (strict = plan completed · target in requested region · only the target grasped · other cube moved < 5 mm · hand empty · 0 collision-reverted steps)
| Transition | Models | Plan found | Strict | Failure categories | Verdict |
|---|---|---|---|---|---|
| T1 floor → counter | upstream, targeted goal | 3/3 (1.2–1.7 s) | **3/3** | — | **supported** |
| T2L floor → counter LEFT | + region place | 3/3 | **3/3** | — | **supported** |
| T2R floor → counter RIGHT | + region place | 3/3 | **3/3** | — | **supported** (2 distinct destinations, centres ≈ 0.4 m apart) |
| T3a counter L → R (other on floor) | + R1 | 3/3 | 0/3 | planner moved the OTHER cube first (grasp seq [cube1, cube0]) 3/3; reverts 10–47 | unsupported (strict) |
| T3a + R2 | + R1 + R2 | 0/3 | 0/3 | no plan 1, AssertionError in planning 2 | unsupported |
| T3b counter L → R (other on counter R) | + R1 | 1/3 | 0/3 | non-selective (moved other cube 35.7 mm); no plan 2 | unsupported |
| T3b + R2 | + R1 + R2 | 2/3 | 0/3 | goal (incl. frame condition) satisfied **symbolically** but the other cube was grasped and moved (non-selective) 2/2; reverts 22–39 | unsupported |
| T3c counter R → L | + R1 | 3/3 | 0/3 | selective but 10–24 reverted steps 2/3; non-selective 1/3 | partial (grasp from counter works; collision-reverted motion) |
| T3c + R2 | + R1 + R2 | 1/3 | 0/3 | selective, 10 reverts | partial |
| T4 counter → floor | + region models | 0/3 | 0/3 | no floor-place operator/controller (60 s timeout) | unsupported (expected) |
Not tested: cabinet / drawer interiors (no open/close skills in the prpl3d models), second countertop `Countertop1.001` (upstream place height is hard-coded to Countertop1).

## Conclusions [verified at this scope] and decision
1. PrplLab3D supports strict **floor-sourced** selective manipulation to **two distinct countertop destinations** (9/9).
2. **Countertop-sourced** manipulation is not strictly supported: the sim can grasp a countertop cube (R1), but plans relocate other objects or produce collision-reverted steps; 2 evidence-based repairs did not reach a strict success → stopped (anti-spiral). Smallest remaining repair path (not attempted): a countertop pick skill whose base pose is sampled by the planner in a collision-checked front band + an arm retreat that avoids the counter edge; this is a new skill, not a parameter fix.
3. **Slice decision (G5.2):** the PrplLab3D vertical slice uses the SAME hh2 Interrupted Cooking program with a PrplLab3D SceneBinding: workspace = floor staging area in front of the counter (abstract set-down proxy, labelled), robot destinations = COUNTER_LEFT / COUNTER_RIGHT (verified). It is **not** a countertop-to-countertop cooking loop; that transition stays explicitly unsupported.
Mentor Lens: 1 general case CONCERN (2 cubes, 3 seeds, one counter) · 3 reconstruct-and-simulate NA (privileged) · 4 patch vs mechanism: R1 = mechanism-level fix of an approach-direction assumption; R2 = goal-level frame conditions (mechanism) that the planner cannot satisfy reliably · 6 causal: PASS (evaluator on executed truth; a goal flag never counted) · 8: "the robot can take things off the floor and put them on either end of the counter; it cannot yet move things along the counter without disturbing other objects".
