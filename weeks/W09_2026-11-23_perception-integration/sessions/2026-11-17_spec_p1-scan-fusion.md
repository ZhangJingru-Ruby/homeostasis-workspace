# Spec P1-scan-fusion · 2026-11-17 · W09 plan §3 P1 (D6 revised, Ruby-approved)
**Goal:** One-episode active scan of Shelf3D-o1 with the idealized RGB-D sensor (P0-b), fused into a world-frame colored point cloud; per-view TiPToP-format H5; Rerun `.rrd` + static PNG/GIF visualizations.
**Scientific question served:** Does a robot-only scan (no object/fixture pose access) observe both the manipulated object and the placement fixture well enough to build a planning model? P1 measures coverage and geometric fidelity of the map; no detection, no planning claim.
**Mode:** IMPLEMENTATION in `code/homeostasis`, branch `w09-perception` (HEAD `4b4746f`), commit locally, no push. Read-only: kindergarden, kinder-baselines, references/tiptop (its pixi env may be *used* read-only).

## Inputs
- Env `kinder/KinematicShelf3D-o1-v0`; dev seeds **0, 1, 2** only (10–19 held-out: do not run).
- `src/homeostasis/adapters/kinder_rgbd.py` (`acquire_rgbd_frames`, `backproject`, `evaluator_segmentation`, `NEAR_M`); `adapters/kinder.py` (`KinderEnvironmentAdapter.step_robot`); `adapters/kinder_proprioception.py`.
- P0 evidence: `weeks/W09_2026-11-23_perception-integration/experiments/P0/REPORT.md` (depth valid; shelf only seen from wrist with joint idx 5 raised 0.9–1.35 rad; wrist has near-plane gripper pixels).
- TiPToP loader `references/tiptop/tiptop/tiptop_offline.py:165-205` (H5 fields, quat [w,x,y,z], fixed −0.015 z offset). TiPToP pixi env: `references/tiptop/.pixi/envs/default/bin/python` (rerun-sdk 0.27.3).

## Scan protocol (frozen for P1; actions only via `adapter.step_robot`, |Δ| ≤ 0.2)
- S0 reset(seed). S1 base sweep: 16 checkpoints, +π/8 each (2 env steps of π/16), capture base+wrist at each (incl. yaw 0). S2 wrist look-up: joint index 5 +0.15 rad × 8 (=1.2 rad), then 16 checkpoints +π/8, capture wrist+base. Record commanded vs achieved base yaw / joint from whitelisted proprioception.

## Tasks
1. Add `rerun-sdk==0.27.3` (match TiPToP) to homeostasis venv via `uv pip install` and to `pyproject.toml` optional deps `[viz]`.
2. `src/homeostasis/perception/scan.py`: `run_active_scan(adapter, kin, protocol) -> ScanBundle` (list of RGBDFrame + SimulatedProprioception + step index; estimator-facing, no oracle fields). Validity mask: depth > NEAR_M+1e-3 and < 6.0 m; wrist additionally depth > 0.25 m (gripper self-occlusion; declared constant).
3. `src/homeostasis/perception/fusion.py`: back-project valid pixels of all views → world points + RGB + view id; 1 cm voxel downsample (keep mean color, point count per voxel).
4. TiPToP H5 writer `src/homeostasis/adapters/tiptop_h5.py`: per view rgb, depth (float32 m), intrinsic_matrix, pos_w, quat_w_ros [w,x,y,z], q_init (7 arm joints). First READ TiPToP's loader and its depth→point-cloud path to determine its camera-axis convention; convert from ours (PyBullet −Z fwd, +Y up) accordingly. Do NOT pre-compensate the −0.015 offset; document it.
5. Cross-env check: for 1 view per seed, compute TiPToP's world point cloud from our H5 inside the pixi env (TiPToP functions, no edits) and compare to ours (median point distance; expect ≈ 15 mm from the documented offset, otherwise a convention bug).
6. Evaluator `experiments/w09/p1_scan_fusion.py` (oracle used ONLY here): per view oracle visible px for cube/shelf/robot; fused-cloud labels by oracle seg → fractions robot-self / cube / shelf / floor+background; cube & shelf point distance to GT boxes (reuse P0 `box_abs_sdf` logic).
7. Visualizations per seed: Rerun `.rrd` via `rr.save` (time axis `scan_step`; `world/robot/base` trajectory; `world/cams/{base,wrist}` Pinhole+image+depth; `world/map/fused` points; `evaluator/gt_boxes` separate subtree); BEV + side-view PNG of fused cloud with GT boxes (matplotlib); GIFs: base-cam sweep, wrist look-up sweep, overview camera of robot motion.
8. Tests `tests/test_scan_fusion.py`: ScanBundle has no oracle fields; protocol actions within limits; H5 round-trip through our own reader; fusion of synthetic plane gives planar cloud. Full pytest.
9. REPORT.md; commit code.

## Constraints
No paid API. No upstream edits. No oracle data in `scan.py`/`fusion.py`/`tiptop_h5.py` (enforced by test). Seeds fixed. Bulk data (H5, NPZ, `.rrd`) goes to `experiments/P1/data/` and that path is added to workspace `.gitignore`; commit manifest with SHA256 + sizes instead.

## Acceptance criteria (per seed 0–2)
- Coverage: cube oracle-visible ≥ 500 px in ≥ 1 S1 view; shelf first-placement layer (link 1) visible in ≥ 1 S2 view. Achieved sweep yaw = 2π ± 1° in S1 and S2.
- Map: robot-self points ≤ 1% of fused points; cube/shelf points median dist to GT ≤ 5 mm (inherits P0) after voxelization ≤ 10 mm.
- H5: our round-trip exact; TiPToP cross-env cloud matches ours up to the documented offset (report number).
- `.rrd` written and re-loadable; PNG/GIFs exist; pytest all pass.

## Outputs
Code on `w09-perception`. `weeks/W09_2026-11-23_perception-integration/experiments/P1/`: `metrics.json`, `manifest.json` (SHA256/size of every data file), `viz/` (PNG, GIF), `data/` (gitignored: H5, NPZ, `.rrd`), `REPORT.md` ≤ 40 lines (commands, coverage/map table, cross-env number, deviations, [verified] vs not, commit SHA).

## Stop conditions
Shelf invisible in all S2 views for any seed (report; do not tune pose ad hoc beyond one predeclared alternative: +1.35 rad); env rejects/clips scan actions (achieved ≠ commanded by > 1°); TiPToP convention cannot be determined from code; cross-env mismatch not explained by the offset; any step needing an upstream edit or oracle data in estimator code.
