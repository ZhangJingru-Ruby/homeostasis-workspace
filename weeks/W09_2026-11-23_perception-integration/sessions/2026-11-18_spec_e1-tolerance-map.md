# Spec E1 — KinDER planner tolerance map · 2026-11-18 · APPROVED by Ruby 2026-11-18 ("go"; Q1 R1, Q2 yes, Q3 yes)
Source: `docs/plan2.0.md` §3 E1 (approved 2026-11-18) + P4 draft Part A. Frozen: scan D6r2, D1 patch, P3 harness (`p3_run.py`, `p3_planner_patch.py` not modified), PRPL repos untouched. Cost $0. Time-box ~3 h including REPORT and V6b.

## Question and why it matters
- With the real env holding the **true** shelf, how large an error in the planner's belief about each shelf parameter still gives closed-loop success?
- P3 lesson: the accuracy targets must come from the planner. E1 gives (a) the accuracy spec for any shelf perception, (b) the D3(b) gate input, (c) the target E3 compares depth-noise error against.

## Facts from code [verified 2026-11-18, read this session]
1. Shelf dims enter the planner **only** through the `Shelf3DEnvConfig` of its internal sim (`create_bilevel_planning_models(config=)`): s = `shelf_spacing` 0.254, h = `shelf_height` 0.0127, w 0.602, d 0.254, support 0.0127, n 4. The obs has shelf pose only (`Kinematic3DFixtureType` = pose_x … pose_qw).
2. Shelf pose enters through **both** the obs (place skill `target_surface_pose`, base target, OnFixture abstraction) and the config (internal-sim collision geometry). Arm R2 sets both; E1 does the same.
3. Layer i center = shelf_z + i(s + h) (`pybullet_helpers.create_pybullet_shelf`). Place target z = 2(s + h) + h/2 + half_x, plus D1 (shelf_z − 0.02), i.e. the planner's own layer-2 top + const.
4. Real-env execution (`kinder/envs/kinematic3d/base_env.py` step): a motion step that collides is **reverted**; "open" releases only if the held cube is within `min_placement_dist` = **5 mm** of a surface, otherwise the fingers stay closed. `goal_reached` = fingers open ∧ cube z > shelf_z + s − 0.05.
- ⇒ [interpretation] E1 measures **planner + KinDER execution conventions jointly**. The 5 mm release rule and collision revert are simulator conventions, not physics: a real gripper releasing 8 mm high just drops the book; a real arm commanded 3 mm into a board hits it.

## Predictions (pre-registered before any run) [hypothesis]
- **H1 vertical collapse.** For z, s, h the only effect on the real env is the place-height error Δz = δz + 2δs + 2.5δh (fact 3). So success depends on Δz alone through a window [Δ−, Δ+], and tol(s) ≈ tol(z)/2, tol(h) ≈ tol(z)/2.5. plan2.0's "tol(s) < 1 mm" ⇔ tol(z) < 2 mm.
- **H2 asymmetry.** Δ+ (too high) is bounded by 5 mm − g0, where g0 is the nominal release gap at δ = 0 [missing evidence: measured here]. Δ− (too low) is governed by collision revert: the cube stops at the last collision-free step and may still be released within 5 mm, so the − side can look tolerant in KinDER while it would be a collision on a real robot.
- **H3 lateral/dims.** w, d, support, x within the tested ranges → success (they change only collision geometry or place xy by ≤ 50 mm, inside the board). Candidate exception: y −50 mm (cube 5 cm nearer the front edge).

## Design
- **Arm** = P3 R1 protocol: dev seed reset → replay cached D6r2 scan actions (`P3/dev/data/seed*/scan_actions.npy`) → privileged obs → plan → execute. D1 patch on; `AGENT_KWARGS` unchanged; agent seed = env seed; one job per process.
- **Perturbation, planner-facing only.** The real env is `Shelf3DEnvConfig()` (asserted).
  - z, x, y: obs shelf pose_{x,y,z} += δ **and** config `shelf_pose` += δ.
  - s, h, w, d, support: `dataclasses.replace(Shelf3DEnvConfig(), <field> = default + δ)`.
- **A1 single-factor grid:** z, s, h ∈ ±{1, 2, 3, 5, 10} mm; w, d, x, y ∈ ±{10, 20, 50} mm; support ±5 mm; plus δ = 0 control. 57 cells × seeds 0–2 = **171 runs**.
- **A2 compensation check** (run only if A1 shows a finite vertical window, i.e. some z cell fails): (s +5, z −10), (h +4, z −10), (s −5, z +10). Each has predicted Δz = 0 although each factor alone is predicted to fail. 3 cells × 3 seeds = **9 runs**. A2 tests H1 directly.
- **Instrumentation, evaluator-only (no behavior change):** wrap the real env's `_robot_or_held_object_collision_exists` to count True returns (= reverted steps). Log the step of the "open" action, whether release happened (`cube0.grasp_active` 1 → 0), release gap g = cube AABB bottom − true layer-2 top at release, final true cube pose, plan sha256, planning time.
- **Video:** none in the sweep. Afterwards, re-run ≤ 6 notable cells with video and check that the action sha256 equals the sweep run (determinism).
- **Code:** new `experiments/w09/e1_tolerance.py` in `homeostasis` `w09-perception`. It imports constants and helpers from `p3_run.py` and does not edit it (S1 folds E1 into `EpisodeConfig` later, with its byte-identical regression). Unit tests: the perturbation builder changes exactly one field; δ = 0 is identical to the default.
- **Outputs** → `experiments/E1/`: `runs/<cell>_seed<k>/result.json`, `results.json`, `REPORT.md`, `viz/V6b_tolerance_heatmap.png` (rows = parameter, cols = δ, cell = k/3 + failure letter), `viz/V6c_dz_collapse.png` (success vs predicted Δz for all z/s/h/A2 runs), `CODE_SHA`, `run_log.txt`, `manifest.json`.

## Metrics
- **success** = KinDER `terminated` (official). **clean** = success ∧ 0 collision reverts beyond the δ = 0 baseline count.
- Outcome category: planning (no plan) / exec-release (release refused) / exec-collision (reverts, no success) / exec-other / env_error.
- tol±(p) = largest grid |δ| of that sign such that every grid value of that sign with |δ'| ≤ |δ| is 3/3. T(p) = min(tol+, tol−). Non-monotone cells are reported, not smoothed. T is reported under both success and clean.
- **H1 verdict:** Δz window from the z cells; H1 holds if every s/h/A2 run's outcome matches the outcome its Δz predicts. Every mismatch is listed.

## Acceptance (harness validity, checked before reading results)
1. δ = 0 control reproduces P3 dev `runs_v2` R1: plan sha256 `8fe33a4f9547…` / `7e168c7f18cb…` / `05fa1589dbea…`, steps 208 / 210 / 185.
2. Each result.json records the planner-config diff (exactly the intended field) and the real-env config == default assertion.
3. pytest green (59 + new tests).
4. Crashes are handled as in P3: report, fix, re-run, disclose.

## D3(b) gate (Ruby decides Wed evening)
- As approved: **go iff T(s) ≥ 3 mm and T(h) ≥ 3 mm** (official success). T under clean is reported alongside.
- [interpretation] If H1 holds, the gate ⇔ Δz window ≥ ±6 mm (s) and ±7.5 mm (h). With the 5 mm release rule and P3's unpatched z tolerance of ~1–2 mm, [hypothesis] no-go is likely. Then the reported finding is the vertical budget and its cause (absolute layer-height place target + 5 mm release rule). W10 options: a planner-side fix (descend / release on contact) vs more accurate perception.
- If no-go, then by H1 the budget for E3 and any D3(b) is on Δz, not on each parameter separately.

## Discipline
- Dev seeds 0–2 only. No planner or perception change. The grid and the predictions are frozen at spec commit; any added cell is labelled post-hoc.
- $0, no API calls. If over time, drop A2 first.

## Questions for Ruby (recommendation first)
- **Q1 protocol:** R1 after-scan replay (**recommended**: it is the arm the gate is about) / R0 from reset (faster, but a different start pose than the closed loop).
- **Q2 A2 compensation check** (9 runs, a few minutes): **yes** (it turns the heatmap into a mechanistic model and tells D3(b)/E3 that the budget is on Δz) / no.
- **Q3 also report "clean" success:** **yes** (on the − side KinDER can succeed via collision revert, which would be a collision on a real robot) / official only.

## Amendment E1b — cube half extents · 2026-11-18 · APPROVED by Ruby (E1 REPORT question 3), pre-registered before any E1b run
Why: P3 arm R2 planned with **perceived** cube half extents (error ≤ 2.4 mm), and E1 A1/A2 perturbed only the shelf, so the real P3 margin is unknown.
- **Facts [verified from code 2026-11-18]:**
  - The pick target is cube pose × fixed `GRASP_TRANSFORM_TO_OBJECT` (no size term).
  - The place formula uses `block_half_extents[0]` (hx) only.
  - The planner sim builds the cube from `config.block_half_extents`; the obs carries `cube0.half_extent_{x,y,z}`; OnGround uses half_extent_z with atol 10 mm.
- **Perturbation** (as R2 does): obs `cube0.half_extent_{x,y,z}` += δ **and** config `block_half_extents` += δ. The cube pose is unchanged; the real env keeps the true cube.
- **Grid:** hx, hy, hz ∈ ±{1, 2, 3} mm, 18 cells. Plus one compensation cell (z −3, hx +3): predicted Δz = 0. (18 + 1) × seeds 0–2 = **57 runs**, $0.
- **Predictions [hypothesis]:**
  - **H4:** hx enters the place height with gain +1 (the book stands on its x extent), so Δz = δz + 2δs + 2.5δh + δhx.
    - +1..+3: release gap = g0 + δhx, clean success.
    - −1..−3: reverted steps (not clean); official success likely.
    - Compensation cell: clean success with gap = g0.
  - **H5:** hy and hz do not enter the place height; they change only the planner's collision model. ±3 mm gives 3/3 clean success, with gap = g0.
- Metrics, acceptance and discipline are unchanged; clean and on-top are reported. The results are appended to the E1 REPORT and V6b/V6c are regenerated with the cube rows.

## Amendment E1c — cube center belief · 2026-11-18 · APPROVED (Ruby: "1 yes"), pre-registered before any E1c run
Why: S1 found post hoc (n = 13) that R2's release-gap residual = −0.99·δcx (δcx = perceived − true cube center x; r = −1.00) and proposed a mechanism: the book is grasped lying flat and placed standing on its x extent. This amendment tests that claim prospectively.
- **Perturbation:** obs `cube0.pose_{x,y,z}` += δ. The cube pose enters the planner only through the obs; the config is unchanged and the real env keeps the true cube. Run via `run_episode`, arm R1 + D1, preset E1 cells `cx±k`, `cy±k`, `cz±k`.
- **Grid:** cx, cy, cz ∈ ±{1, 2, 3} mm (18 cells), plus compensation cell (z +3, cx +3) with predicted Δz = 0. Dev seeds 0–2 → 57 runs, $0.
- **Predictions [hypothesis]:**
  - **H7:** cx enters the release gap with gain **−1**, i.e. gap = g0 − δcx.
    - cx −1..−3: clean success, gap 1.4 / 2.4 / 3.4 mm.
    - cx +1..+3: planned cube inside the board → reverted steps (not clean); official success likely (cf. E1 z −1..−3).
    - Compensation cell (z +3, cx +3): clean, gap = g0.
  - **H8:** cy and cz do not enter the release gap. The S1 fit intercept −0.03 mm with δcz ≈ −1.8 mm implies |gain| < 0.05. ±3 mm gives gap = g0 and clean 3/3. Risk noted: cz could change the grasp height; any grasp-side failure is reported with its mechanism.
- Model under test for E2/E3: release gap = g0 + δz + 2δs + 2.5δh + δhx − δcx.
- Outputs: `experiments/E1c/` (runs, results.json, REPORT.md).
