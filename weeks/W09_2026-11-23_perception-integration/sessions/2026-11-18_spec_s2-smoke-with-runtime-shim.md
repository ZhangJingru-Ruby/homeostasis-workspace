# Spec: S2-smoke — cuTAMP G0 solve + Kinova Gen3 via runtime shim (G1) + pick-only G2-lite (2026-11-18, v1)
**Goal:** Settle gates G0 (does cuTAMP solve anything on ws-0?) and G1 (does a Kinova Gen3 cuRobo model match KinDER's `tidybot-kinova`?). If both pass, try a pick-only Kinova plan on one privileged dev scene. Edit no upstream file.
**Question served:** plan2.0 G5 — is there a credible path from our Shelf3D state to cuTAMP planning for *our* TidyBot+Kinova? The result maps to GREEN/YELLOW/RED (audit `docs/2026-11-18_S2_kinova_cutamp_feasibility.md` §6). A Franka result is diagnostic only and is never presented as Kinova.
**Mode:** IMPLEMENTATION, scratch code only.
- New worktree `code/homeostasis_s2/` on a new branch `w09-s2-cutamp`, created from the `w09-perception` HEAD at go time (record the SHA; it was `24e9e0c` at spec time). A concurrent E1 session commits to `w09-perception`: never check out, edit or commit on that branch.
- Commit locally; do not push. Read-only: `references/tiptop` (incl. `cutamp/`, `curobo/`), `code/kindergarden`, `code/kinder-baselines`.

## Inputs
- Pins (verify at start; any change → record it): tiptop `d8f5afd`, cuTAMP `e206ab8` (v0.0.6), cuRobo `b5fad1d`, kindergarden `3f57bb6`, kinder-baselines `0c13d8b`, pybullet_helpers 0.1.2.
- Envs: cuTAMP/cuRobo scripts run as `pixi run --manifest-path references/tiptop/pixi.toml python …` (py3.12, torch 2.7.1). KinDER/pybullet scripts run in `code/homeostasis/.venv` (py3.11). The two exchange data via JSON only; installing nothing in either env.
- cuRobo Kinova assets: `curobo/src/curobo/content/configs/robot/kinova_gen3.yml`, `spheres/kinova_gen3.yml`, `assets/robot/kinova/kinova_gen3_7dof.urdf` (ee_link `tool_frame`).
- KinDER robot facts: `Kinematic3DEnvConfig.initial_joints` = [0, −0.35, −π, −2.5, 0, −0.87, π/2]; arm `base_link` = base pose ∘ (0.1199, 0, 0.3948); TidyBot base collision box 0.548×0.508×0.365 at base-frame z = 0.1825.
- Dev scene: env `kinder/KinematicShelf3D-o1-v0`, seed 0. Scan replay `weeks/W09_…/experiments/P3/dev/data/seed0/scan_actions.npy`; P3 R1 patched reference `…/P3/dev/runs_patched/seed0_R1/result.json` (`plan_actions_sha256 = 8fe33a4f…3438`). Agent setup = `experiments/w09/p3_run.py` (`AGENT_KWARGS`, `p3_planner_patch.apply()`).

## Tasks
0. Record git HEAD + `git status --short` for all repos above, `nvidia-smi`, and the start time. Create the worktree. Put code in `experiments/w09/s2/`.
1. **G0 (stock, Franka, diagnostic):** `pixi run --manifest-path … cutamp-demo --env book_shelf --robot panda --disable_visualizer --motion_plan --experiment_root <OUT>/G0`. Record: solution found, cuRobo motion plan found, timings, stdout/stderr log.
2. **Shim** `s2/kinova_shim.py` (pixi env, runtime only):
   - copy `kinova_gen3.yml` into `s2/assets/` and add `extra_collision_spheres: {attached_object: <n>}`;
   - build a `RobotContainer("kinova_gen3", …)`: `joint_limits` from the cuRobo model; `gripper_spheres` = the cuRobo sphere entries of the gripper links, moved into the `tool_frame` via cuRobo FK; `tool_from_ee` = Rx(π)·T(0, 0, d), where d is the tool_frame-to-finger-pad-centre offset computed from FK (document it; [unverified] until execution); `q_home` = KinDER `initial_joints`;
   - patch 1: register the container in `cutamp.robots.robot_to_fns` (visualizer stays disabled). Patch 2: replace `validate_tamp_config` in `cutamp.algorithm` with a wrapper that also allows `"kinova_gen3"`. Patch 3: build an `IKSolver` and a `MotionGen` from the copied yml and inject both via `run_cutamp(ik_solver=…, motion_gen=…)`. No other monkeypatch is allowed.
3. **G1:**
   - (a) FK parity on 21 configs: `initial_joints` + 20 configs from `numpy` seed 0, uniform within the URDF limits for J2/4/6 and in [−π, π] for J1/3/5/7. pybullet (`create_pybullet_mobile_robot('tidybot-kinova', DIRECT)`) gives `tool_frame` in the arm `base_link` frame; first assert that the base_link pose = base ∘ (0.1199, 0, 0.3948) to 1e-6. Compare against cuRobo FK of `tool_frame`.
   - (b) IK on 20 target poses (cuRobo FK of 20 more seeded configs, no world): report success and position/rotation error. (c) cuRobo self-collision check at `initial_joints`. (d) `TAMPWorld` builds with the shim container.
4. **G2-lite** (only if G0 and G1 pass):
   - (a) In `.venv`: replay seed 0 (scan actions, privileged obs, patched KinDER agent, P3 `AGENT_KWARGS`) until the env first holds the cube. Record base SE2, arm q, cube pose, shelf pose, and the full `plan_actions_sha256` (it must equal P3's).
   - (b) Build a `TAMPEnvironment` in the arm `base_link` frame. Statics: floor, 4 boards and 2 side supports from `Shelf3DEnvConfig` (privileged dims and pose; label as privileged), plus the TidyBot base box. Movable: cube0. Quaternions convert from xyzw to cuRobo wxyz. Goal `{Holding(cube0)}`.
   - (c) `run_cutamp` with shim, `grasp_dof=4`, `curobo_plan=True`, defaults otherwise, torch/numpy/random seeds 0, 1, 2 (`max_loop_dur=120 s`). Record satisfying particle, motion plan found, times and q_grasp.
   - (d) Diagnostic, no `env.step`: in a fresh `.venv` env at the 4a state, set q_grasp. Report whether the EE marker overlaps exactly cube0 and whether robot–world collision is free.
5. Write the REPORT, a manifest (SHA256 of outputs, SHAs, commands) and a local commit.

## Constraints
$0: no paid API calls, no network beyond what pixi already caches. No data deletion; no overwriting existing experiments. No edits to tracked files in read-only repos; no `pip`/`pixi install`/upgrade. Seeds frozen as above. The P3/E1 artifacts and `w09-perception` stay untouched. Timebox 3 h wall-clock.

## Acceptance criteria
- **A0:** read-only repos show an empty `git status --short` (tracked files) before and after; the worktree is on `w09-s2-cutamp`.
- **G0 PASS:** solution found **and** cuRobo motion plan found.
- **G1 PASS:** max FK error ≤ 1 mm and ≤ 0.1° over all 21 configs; IK success ≥ 18/20 at cuRobo default thresholds; `initial_joints` self-collision-free; `TAMPWorld` and `run_cutamp` accept `"kinova_gen3"` with only the three runtime patches listed in task 2.
- **G2-lite PASS:** sha matches P3, and in ≥ 1/3 seeds both a satisfying particle and a cuRobo motion plan are found. Task 4d is reported but does not gate.
- **Verdict:** G0 + G1 + G2-lite PASS → GREEN candidate for a Friday Kinova-local pick demo (Ruby decides); G0 PASS, G1 FAIL → YELLOW; G0 FAIL → RED this week.

## Outputs
- `weeks/W09_2026-11-23_perception-integration/experiments/S2/smoke/{G0,G1,G2,logs}/`, `manifest.json`, `REPORT.md` (≤ 40 lines: commands, gate table PASS/FAIL/NOT TESTED, numbers, deviations, [verified] vs not).
- Code in `code/homeostasis_s2/experiments/w09/s2/`. Do not edit the audit memo, STATE or DECISIONS (Work does that after review).

## Stop conditions (halt, write REPORT, do not improvise)
- Any step would need an upstream file edit, a dependency change, or a 4th monkeypatch.
- A CUDA/warp kernel error, or G0 fails. Record FAIL, run G1(a–c) once with ≤ 30 min of debugging, and skip G2-lite.
- FK parity fails. The only allowed re-check is the comparison frame (base_link vs body root); no URDF or offset tuning.
- cuTAMP rejects the `Holding` goal (no alternative goal), or the replay sha mismatches (skip G2-lite). The GPU is busy with another job, or the timebox runs out.

**Amendment v1.1 (2026-11-18T06:31:04-05:00, approved by Ruby in chat before running; v1 G0 = FAIL stays on record):** G0′ replaces G0 as the gate. It consists of the two README-documented stock demos, each with `--disable_visualizer --experiment_root <OUT>/G0prime`: (i) `cutamp-demo` (default env), (ii) `cutamp-demo --env tetris_3 --num_initial_plans 1 --motion_plan`. G0′ PASS = (ii) finds a solution AND a cuRobo motion plan; (i) is reported. If G0′ passes, continue with tasks 2, 3(d) and 4 unchanged. No further G0 variants.

**Amendment v1.2 (2026-11-18T07:04:59-05:00, approved by Ruby in chat before running; v1.1 G2-lite FAIL stays on record):** single-factor change to task 4. The G2-lite goal becomes `{On(cube0, floor), HandEmpty}` (pick, then re-place on the floor within reach), instead of `{Holding(cube0)}`. Unchanged: scene, base pose, q_init, shim, config and seeds 0/1/2. The run writes to `G2/cutamp_v1.2/`. PASS = ≥ 1/3 seeds with a satisfying particle AND a motion plan.

4d: q_grasp = last config of the trajectory before the first gripper-close event. Positive control = the same check at KinDER's own grasp config (R1 step 52). No further goal variants.
