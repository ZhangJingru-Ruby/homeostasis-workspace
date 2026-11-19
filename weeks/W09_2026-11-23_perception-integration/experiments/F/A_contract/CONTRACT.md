# Shelf3D Manipulation Contract MC-v1 · frozen 2026-11-19 · Phase A REPORT
Spec: `../../../sessions/2026-11-19_spec_final-sprint.md` (Phase A). Code: `homeostasis` `w09-final` — `src/homeostasis/eval/manipulation_contract.py` (MC-v1), hooks in `eval/kinder_probe.py` (new top-level key `contract`; E1–E3 fields unchanged), tests `tests/test_manipulation_contract.py` (15). Figure: `../viz/V9-0_contract.png` (schematic).

## Definition (evaluator-only; planner-agnostic)
Target = Shelf3D **board link 2** (links 0–3 = boards bottom-up, 4–5 = side supports). Truth = pybullet AABBs / closest points + the real `Shelf3DEnvConfig`.
| field | rule |
|---|---|
| plan_found | planner returned a complete plan (cuTAMP: every sub-problem) — from the runner |
| grasp_success | `cube0.grasp_active` 0→1 after a close |
| carry_success | grasped, not released before the first open attempt; at that attempt cube center inside the board-2 footprint (shelf frame), cube bottom ≥ board-2 top − 0.5 mm, cube top ≤ board-3 bottom |
| release_success | KinDER accepted a release (`grasp_active` 1→0) |
| on_target_layer | final cube AABB bottom − board-2 top ∈ **[−0.5, +5.0] mm** and cube center inside the board-2 footprint (**geometric support proxy**: center of mass over the support region) |
| penetration_ok | final max penetration cube ↔ any shelf link ≤ **0.5 mm** |
| floor_ok | min over executed steps of **arm/gripper** link AABB min z ≥ **−10 mm** (KinDER has no floor body; AABB = conservative proxy) |
| n_reverts_manip | collision-reverted env steps after the scan, all phases, all planners |
| **strict_clean** | release ∧ on_target_layer ∧ penetration_ok ∧ floor_ok ∧ n_reverts_manip = 0 ∧ steps ≤ budget |
| official_env_success | KinDER `goal_reached` (compatibility only) |
Exactly one `failure_category` per episode: strict_clean / no_grasp / never_attempted_release / release_refused / released_off_target / released_below_top / collision_reverted / penetration / floor_penetration_proxy / step_budget (precedence in that order after release).
Numerical noise: −0.5 mm and 0.5 mm absorb AABB/float error (E1 no-collision residual ≤ 0.012 mm); +5.0 mm = KinDER `min_placement_dist`. **Not** a physical-stability proof: KinDER has no gravity or contact dynamics. Known unchecked: tunnelling between env steps (KinDER checks endpoints only; `max_collision_check_step=None`) — identical for both planners.

## Validation [verified]
- Unit tests 15/15 (pure classification + real KinDER geometry: 2 mm gap, 3 mm penetration, front-of-board, top board).
- E1 documented cases re-run (`validation/`, 14 episodes, dev seeds 0–1): ctrl → strict_clean (gap 0.444/0.450 mm); **s−10 seed 0 → official success but `released_off_target`** (gap −6.1 mm, center 30 mm in front of the edge); **y−50 seed 0 → official, E1-clean, but off target (margin −1.33 mm)**; h−5 seed 1 → off target (gap −37 mm); z−3 → `collision_reverted` (2 reverts, official 3/3); z+5 → `release_refused`. All match E1's evaluator logs.
- **Regression 65/65 byte parity** vs S1 (`regression/`, `regression_check.json`): P3 dev + held-out × R0/R1/R2/R1u/R2f — outcome, plan sha256, steps, reverts, events, E1–E3 metrics, patch sha all identical.
- MC-v1 re-score of P3: held-out R1 10/10 and **R2 10/10 strict_clean** (dev 3/3 each); R2f 0 (no plan).

## New observation (post hoc, not used to change the contract)
- [verified, AABB proxy] Arm min AABB z: R1 +0.15…+1.0 mm, **R2 −0.67…−1.46 mm on all 13 runs** (perceived cube center z ≈ 1.8 mm low ⇒ the KinDER pick grasps lower). KinDER never checks the floor. Within the frozen −10 mm proxy tolerance, so still strict_clean. [interpretation] On hardware the R2 grasp would push the fingertips ~1–2 mm into the floor; even R1's grasp clears it by ≤ 1 mm. This belongs to the "deployment limitations" list.
