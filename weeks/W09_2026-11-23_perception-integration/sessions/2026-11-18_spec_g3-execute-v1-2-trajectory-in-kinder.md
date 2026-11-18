# Spec: G3 — execute the frozen S2-smoke v1.2 cuTAMP Kinova trajectories in KinDER Shelf3D (2026-11-18, v1)

**Goal:** Replay the frozen cuTAMP trajectories (`S2/smoke/G2/cutamp_v1.2`, seeds 0/1/2) as KinDER actions, starting from KinDER's own pick base pose. Verify that the Kinova-local **pick + carry** executes under KinDER's own rules: exact pybullet collision checks, the grasp-marker rule and the placement rule. No re-planning.

**Question served:** plan2.0 G5/G3 — does a cuTAMP plan for *our* TidyBot+Kinova actually execute in our simulator, or does it break at the cuRobo-sphere ↔ pybullet-geometry boundary or the action interface? This is the evidence the Friday "Kinova-local" demo needs (S2 memo §2, G3).

**Mode:** IMPLEMENTATION, CPU only, `code/homeostasis/.venv`.
- Worktree `code/homeostasis_s2`, branch `w09-s2-cutamp` (HEAD `1828cb5` at spec time), new script `experiments/w09/s2/g3_execute.py`. Read-only: `code/kindergarden`, `code/kinder-baselines`, `references/tiptop`.
- Commit + push the spec before running and the results after (as for v1.2). Never touch `w09-perception` (a concurrent session uses it).

## Inputs
- Frozen plans: `weeks/W09_2026-11-23_perception-integration/experiments/S2/smoke/G2/cutamp_v1.2/seed{0,1,2}/trajectories.npz`.
  - npz keys are `f"{k:02d}_{label}"`.
  - Event order is in `cutamp_v1.2/g2bc.json[*].events`: Pick traj ×2 → close → Place traj ×3 → open → GoToInitial ×2.
  - Before use, verify each npz sha256 against `S2/smoke/manifest.json`.
- Joint order: cuRobo joint_1..7 = KinDER joint_1..7 [verified, S2 G1]. The plans were made in the arm base frame at the base pose stored in `G2/g2a_pick_state.json["pick"]["pre_grasp_fields"]`. The plans start at q_init = `P3/dev/data/seed0/post_scan_proprioception.json["arm_joints_rad"]`.
- Env: `kinder/KinematicShelf3D-o1-v0`, `kinder.make(..., render_mode="rgb_array")`, default config, seed 0.
- KinDER rules (read from source, `kinematic3d/base_env.py`, `shelf3d.py`):
  - action = `[Δx, Δy, Δθ, Δq1..7, g]`, clipped to `max_action_mag` = 0.2 (Shelf3D);
  - collision is checked at the step endpoint only, and a colliding step is **silently reverted**;
  - `g < −0.5` closes: the grasp succeeds iff the EE marker overlaps exactly one movable;
  - `g > 0.5` opens: the release succeeds iff the held object is within 5 mm of a **surface**, and the surfaces are **{"shelf"} only** (`shelf3d.py:220`).
- Start state: replay `P3/dev/data/seed0/scan_actions.npy`, then the D1-patched R1 agent (`p3_run.AGENT_KWARGS`, `p3_planner_patch.apply()`, as in `s2/g2a_kinder_pick_state.py`). Execute agent actions only while arm deltas and the gripper are all 0 (the navigation phase); stop **before** the first action with a nonzero arm/gripper component.

## Tasks
0. Record provenance (HEADs, tracked `git status`, start time). Verify the npz sha256 values.
1. For each seed s ∈ {0, 1, 2}, in a fresh env:
   - reach the start state (shared KinDER navigation);
   - assert that the base equals the g2a pre-grasp base (≤ 1e-6) and that the arm equals q_init and traj[0] of segment k=0 (≤ 1e-3 rad).
2. Execute the events in k order.
   - **Trajectory:** for each waypoint j ≥ 1, Δ = q_j − q_achieved. If max|Δ| > 0.2, split Δ linearly into ⌈max|Δ|/0.2⌉ substeps. Action = `[0,0,0, Δ, 0]`. After each step, read q_achieved from the obs. If |q_achieved − commanded| > 1e-5 rad for any joint, that is a **silent revert**: record it and stop this seed.
     Before each segment, check that q_achieved matches the segment's traj[0] (≤ 1e-3 rad).
   - **close:** action = zeros with g = −1. Record `robot.grasp_active` and `cube0.grasp_active`. If they are not 1, the grasp was rejected: record it and stop this seed.
   - **open:** action = zeros with g = +1. Record whether the release was accepted. **Pre-registered prediction: rejected**, because the floor is not a Shelf3D surface. Then **stop the seed** and do not execute GoToInitial: the plan assumed a detached cube.
   - Log one JSONL row per env step: event k, waypoint, |Δ|max, tracking error, revert flag, grasp flags, cube pose, EE pose.
3. Video: `p3_run.camera_strip(env)` every step. Save an MP4 master + GIF per seed.
4. Write `result.json` per seed, `REPORT.md` and a manifest. Commit + push the code (`w09-s2-cutamp`) and the workspace results (main).

## Constraints
- $0, no GPU, no paid calls.
- Trajectories are frozen: no re-planning, retiming, smoothing or editing beyond the ≤ 0.2 split.
- No env-config changes (surfaces, collision-check step, base collisions, thresholds). No data deletion or overwriting. Timebox 2 h.

## Acceptance criteria (per seed; summary k/3)
- **S0 start state:** the tolerances in task 1 hold.
- **G3-pick PASS:** both Pick segments execute with 0 reverts and tracking error ≤ 1e-5 rad, and on close KinDER reports grasp_active = 1.
- **G3-carry PASS:** all three Place segments before "open" execute with 0 reverts while holding, and cube0 follows the EE: the cube-in-EE pose stays constant to ≤ 1e-6 m. Report the max cube lift (z).
- **G3-release:** reported only. A rejection is the predicted outcome and is not a planner failure. An acceptance would contradict the source reading: report it as such.
- **Verdict:** ≥ 1/3 seeds with pick + carry PASS → "cuTAMP Kinova-local pick + carry executes in KinDER (shared KinDER navigation, privileged scene)". 0/3 → report the first failure mode (revert / grasp rejected / start mismatch).

## Outputs
- `weeks/W09_2026-11-23_perception-integration/experiments/S2/g3/seed{0,1,2}/{result.json, steps.jsonl, overview.mp4, overview.gif}`, plus `g3/manifest.json` and `g3/REPORT.md`.
- REPORT.md (≤ 40 lines): commands, per-seed table (steps, reverts, grasp, carry, release, max lift, wall time), deviations, [verified] vs not. Labels: hybrid (KinDER navigation + cuTAMP Kinova-local manipulation), privileged scene, floor release unsupported by Shelf3D.

## Stop conditions (halt and report; do not improvise)
- An npz sha256 mismatch, or a start-state assert failure.
- Any need to edit a read-only repo, change the env config, or alter or re-plan a trajectory.
- A revert, rejected grasp or exception stops **that seed** only; the other seeds still run with identical code.
- The timebox runs out. Shelf placement and base motion (memo F1–F3) are out of scope and need a separate spec.
