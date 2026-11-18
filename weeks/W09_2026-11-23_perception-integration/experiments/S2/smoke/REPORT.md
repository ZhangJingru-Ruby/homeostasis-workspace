# S2-smoke REPORT (2026-11-18; spec `sessions/2026-11-18_spec_s2-smoke-with-runtime-shim.md` v1 + amendment v1.1)

Ran 06:25–07:01 EST, $0. RTX 5090 otherwise idle. Code: worktree `code/homeostasis_s2`, branch `w09-s2-cutamp` (base `b75267b`). Read-only repos were at the pinned SHAs, with empty tracked `git status` at t0, t1 and t2 (`logs/`). Every command is in `*/command*.txt`, `manifest.json` and the script docstrings.

## Gates
| Gate | Result | Evidence |
|---|---|---|
| G0 (v1): `book_shelf`, panda | FAIL (kept on record) | 0/512 satisfying. This env is not a README demo. Likely cause: top-down grasp into a closed shelf [hypothesis]. |
| **G0′ (v1.1)**: README demos | **PASS** | (ii) `tetris_3 --motion_plan`: solution, 7/512 satisfying, "Successful plan found!", 13 motion segments, 0.94 s. (i) default env (also tetris_3): solution, 5/512; no motion plan was requested. |
| G1(a–c) FK parity (21 configs) / IK (20 targets) / self-collision at `initial_joints` | **PASS** | FK max 0.00029 mm / 0.030° (the 0.03° is float32 arccos noise; median 0°). IK 20/20, max error 8.0e-6 m. d_self = 0; the checker fires on 2/21 other configs. |
| G1(d) shim → registry, validate, `TAMPWorld` | **PASS** | Only the 3 runtime patches; no upstream edits. Derived `tool_from_ee`: rpy (π, 0, π/2), d = 10.3 mm to the pad midpoint, pads 92 mm apart. The gripper-sphere extent in the tool frame matches cuTAMP's own Robotiq 2F-85 set (x ±0.045/0.040, y ±0.087/0.079). |
| G2-lite(a) KinDER R1 replay, seed 0 | **PASS** | sha = P3 `8fe33a4f…`, success in 208 steps, grasp at step 52. Base (−0.236, −0.267, −0.362), cube 0.43 m ahead of the arm. |
| G2-lite(c) Kinova pick-only cuTAMP, seeds 0/1/2 | **FAIL (as specified)** | Satisfying 975/964/985 of 1024; first solution ≤ 0.1 s; opt 2.6 s. **Motion plan 0/3.** All 2924 refine attempts failed at the same step: `Failed to plan for retract … INVALID_START_STATE_WORLD_COLLISION` (~400 s/seed). |
| G2-lite(d) grasp-zone check | NOT TESTED | Needs a motion plan for q_grasp; the logs do not store particle values. |

**Verdict:** the spec's mapping has no rule for "G0′ + G1 pass, G2-lite fails". It is **not** a GREEN candidate under the predeclared criteria. Ruby decides between YELLOW and a v1.2 re-test.

## Diagnosis of G2-lite
- [verified, code path + message] The failure message has no "for <op>" suffix, which only `motion_solver.py:404` produces. That is the final retract *after* the skeleton, so the Pick approach and grasp segments planned in every attempt, and zero approach/grasp failures were logged.
- [interpretation] Pick attaches the cube using surface spheres of r = 5 mm. The cube rests flush on the floor, so the attached spheres penetrate it and MotionGen rejects the start state. Upstream has a fallback for this status only in the Place/MoveHolding branch (`:273`). Pick-and-place goals end with a detached object and are not affected. So this is an artifact of the pick-only goal, not of the Kinova embodiment.
- Caveats:
  - privileged scene, one scene, n = 3 solver seeds;
  - the base pose is borrowed from KinDER;
  - "satisfying" uses cuTAMP's own sphere/IK model;
  - no trajectory was returned or executed;
  - `tool_from_ee` is still unverified against KinDER's grasp marker.

## Deviations
1. v1 G0 command was chosen by the spec author and was not a README demo. Disclosed; v1.1 G0′ was approved by Ruby before running.
2. G1(b) rejected self-colliding samples before taking FK targets (1 of 21 draws).
3. **Run-1 crash (core dump)**, disclosed. My shim called cuTAMP `get_world_cfg(env, include_movables=True)` before `run_cutamp`. That function extends `env.movables` **in place** (`utils/common.py:163-164`, an upstream bug), so the statics became "movables" and the floor had 0 spheres. Fix in scratch code only:
   - `make_motion_gen` passes list copies;
   - the env is rebuilt per seed, because upstream `algorithm.py:633` repeats the mutation when a motion_gen is injected.
   Crashed runs are kept in `G2/cutamp/`, `cutamp_diag1/` and `cutamp_diag2/`; the valid run is `cutamp_v2/`. No other change between the crashed and valid runs.
4. q_init = post-scan arm joints, which is public proprioception; the spec did not name it.

## Proposed (Ruby decides; nothing run)
- v1.2: same scene, goal `On(cube0, floor)` (relocate within reach, Kinova-local); tests motion plan + `q_grasp` + 4d. Alternatives: lift the modelled cube 1 cm (scene hack, like cuTAMP's `book_shelf` buffer), or replace `solve_curobo` (a 4th patch; the spec forbids it).
