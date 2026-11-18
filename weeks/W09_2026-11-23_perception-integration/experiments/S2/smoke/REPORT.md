# S2-smoke REPORT (2026-11-18; spec `sessions/2026-11-18_spec_s2-smoke-with-runtime-shim.md` v1 + v1.1 + v1.2)

Ran 06:25–07:07 EST, $0. RTX 5090 otherwise idle. Code: worktree `code/homeostasis_s2`, branch `w09-s2-cutamp` (base `b75267b`). Read-only repos were at the pinned SHAs, with empty tracked `git status` at t0–t3 (`logs/`). Commands are in `*/command*.txt` and `manifest.json`.

## Gates
| Gate | Result | Evidence |
|---|---|---|
| G0 (v1): `book_shelf`, panda | FAIL (kept on record) | 0/512 satisfying. Not a README demo; top-down grasp into a closed shelf [hypothesis]. |
| **G0′ (v1.1)**: README `tetris_3` | **PASS** | `--motion_plan`: solution, 7/512 satisfying, 13 motion segments in 0.94 s. Default run: 5/512. |
| **G1(a–c)** FK / IK / self-collision | **PASS** | FK max 0.00029 mm / 0.030° (float32 arccos noise; median 0°) over 21 configs. IK 20/20, error ≤ 8e-6 m. `initial_joints` d_self = 0. |
| **G1(d)** shim → registry, validate, `TAMPWorld` | **PASS** | 3 runtime patches, no upstream edits. `tool_from_ee` rpy (π, 0, π/2), d = 10.3 mm. The gripper-sphere extent matches cuTAMP's own Robotiq set. |
| **G2-lite(a)** KinDER R1 replay, seed 0 | **PASS** | sha = P3 `8fe33a4f…`, 208 steps, grasp at step 52, cube 0.43 m ahead of the arm. |
| G2-lite(c) v1.1, goal `Holding(cube0)` | FAIL (kept on record) | Satisfying 975/964/985 of 1024. Motion plans 0/3: all 2924 attempts fail at the final post-pick retract (`INVALID_START_STATE_WORLD_COLLISION`). |
| **G2-lite(c) v1.2**, goal `On(cube0, floor) ∧ HandEmpty` | **PASS 3/3** | Satisfying 388/385/450 of 1024; first solution ≤ 0.06 s; opt ~4.5 s. **Motion plan found on the 1st particle in every seed**: Pick (approach + grasp) → close → Place (3 segments) → open → GoToInitial. MotionGen 0.12–0.17 s total, ~7–8 s wall per seed. Trajectories in `cutamp_v1.2/seed*/trajectories.npz`. |
| **G2-lite(d)** grasp-zone check in KinDER pybullet (no step) | **PASS 3/3** | For every cuTAMP `q_grasp`, the EE marker overlaps exactly `cube0` (KinDER would grasp) with no robot–world collision, and EE − cube = (0, 0, +15.3 mm). Prediction: cuTAMP grasps 2 cm below the top (+5 mm) + d (10.3 mm) = 15.3 ✓. Positive control (KinDER's own grasp q): overlap, no collision, +20 mm. |

**Verdict under the spec mapping:** G0′ + G1 + G2-lite (v1.2) PASS → **GREEN candidate for a Friday Kinova-local pick(-and-place) demo**. Ruby decides.

## What this does and does not show
- [verified] cuTAMP v0.0.6 plans pick-and-place for the **same Kinova Gen3 + Robotiq kinematics as KinDER's TidyBot arm**, on the privileged dev-seed-0 scene at KinDER's own pick base pose, with collision-free cuRobo trajectories. The cuRobo → KinDER frame chain is consistent to < 0.1 mm at the grasp.
- [interpretation] The v1.1 failure came from the pick-only goal. The attached cube rests flush on the floor, and the stock final retract has no fallback for that. It was not caused by the embodiment.
- [not verified]
  - **No trajectory has been executed in KinDER (G3).** The KinDER grasp marker does not test the gripper yaw about the approach axis.
  - Perceived (R2) scenes.
  - Base motion between pick and shelf (memo F1). Shelf insertion (F2). Goal-layer semantics (F3).
  - Robustness beyond 1 scene × 3 solver seeds.
  - Whether a placed cube satisfies KinDER's 5 mm placement rule.

## Deviations
1. v1 G0 command was not a README demo (spec-author error). Replaced by v1.1 G0′, approved by Ruby before running.
2. G1(b) rejected self-colliding samples before taking FK targets (1 of 21 draws).
3. Run-1 crash (core dump). cuTAMP `get_world_cfg(include_movables=True)` extends `env.movables` in place (`utils/common.py:163-164`, upstream bug). The fix is scratch-only: copied lists in `make_motion_gen` and a fresh env per seed. Crashed runs are kept in `G2/cutamp`, `cutamp_diag1` and `cutamp_diag2`; the valid ones are `cutamp_v2` (v1.1) and `cutamp_v1.2`.
4. q_init = post-scan arm joints (public proprioception; the spec did not name it).
5. v1.2 = a single-factor goal change, pre-registered and pushed (workspace `2752232`) before running.
