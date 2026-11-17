# P1-scan-fusion REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p1-scan-fusion.md` (D6 revised, Ruby-approved). Code: `code/homeostasis` branch `w09-perception` @ `9f42ada` (runs used this exact tree before commit; local, not pushed). KinDER 3f57bb6; TiPToP d8f5afd (pixi env, read-only). Dev seeds 0–2 only. No paid API.

## Commands
1. `cd experiments/w09 && ../../.venv/bin/python p1_scan_fusion.py --out <P1>` (~37 s/seed)
2. pixi python `p1_tiptop_crosscheck.py --data <P1>/data --out <P1>/crosscheck.json`
3. pixi python `p1_rerun_viz.py --data <P1>/data`; `rerun rrd verify` on each `.rrd`
4. `.venv/bin/python -m pytest -q` → **22/22 pass** (8 new)

## Results (acceptance per seed: all PASS)
| seed | S1 / S2 achieved yaw (cmd 2π) | wrist raise (cmd 1.2) | S1 views cube ≥500 px | S2 views shelf layer-1 | robot pts raw / voxel | cube voxel dist med / p95 | shelf voxel dist med / p95 |
|---|---|---|---|---|---|---|---|
| 0 | 6.283185 / 6.283185 | 1.2000 | 10 | 3 (max 1,439 px) | 0.0% / 0.0% | 0.48 / 0.66 mm | 2.54 / 2.88 mm |
| 1 | 6.283185 / 6.283185 | 1.2000 | 3 | 3 | 0.0% / 0.0% | 0.59 / 1.06 mm | 2.54 / 2.88 mm |
| 2 | 6.283185 / 6.283185 | 1.2000 | 8 | 3 | 0.0% / 0.0% | 0.28 / 0.74 mm | 2.54 / 2.88 mm |
- Map: 32 views × 2 cams/seed, ~14.4 M raw points → ~941 k 1-cm voxels; shelf never seen from base camera (S1 0/16, as P0).
- H5: our round-trip max abs 1.1e-5 (float32 storage). **Cross-env** [verified]: TiPToP `load_h5_observation`+`depth_to_xyz` vs ours on 221,874 px/seed: median diff (0.00, 0.00, **+0.0150**) m = loader's hard-coded offset; residual after offset median 8e-8 m, max 3e-7 m → convention correct.
- `.rrd` (37 MB/seed) written + `rerun rrd verify` OK ×3. Viz: `viz/seed*_{S1_base_sweep,S2_wrist_lookup,overview_scan}.gif`, `seed*_fused_map.png`, `seed*_best_cube_and_shelf_views.png`. Bulk data `data/` gitignored; `manifest.json` = 222 files, 208 MB, SHA256.

## Deviations
1. **Robot self-filter added** (not in spec): first seed-0 run had robot points 5.7% raw / 1.4% voxel (FAIL ≤1%), almost all from the wrist camera (S1 26.7% of wrist px). Added `kinder_rgbd.robot_self_mask`: renders the robot-only `PinnedRobotKinematics` URDF from the FK camera pose (whitelisted proprioception only; finger joints at URDF default; 3 cm tol, 2 px dilation). Oracle audit: 0 robot px missed; 35k scene px removed (<0.5% of valid). Acceptance re-run on all seeds after the fix.
2. **rerun-sdk not in homeostasis venv**: 0.27.3 needs numpy≥2, conflicting with pybullet-helpers (<2) and scipy (<2.3); install was reverted (numpy back to 1.26.4, `uv pip check` clean, 22/22 tests). [interpretation] original numpy was 1.26.4 (uv highest <2; not recorded before). Rerun logging runs in the TiPToP pixi env reading our files; pyproject unchanged.
3. Evaluator imports P0 helpers (`box_abs_sdf`, `link_boxes`) from `p0_render_check.py`.

## Findings / caveats
- [verified] Shelf statistics identical across seeds: Shelf3D-o1 seeds vary only the cube; robot start (0,0,0) and shelf (2.0, 2.4) are fixed ⇒ shelf estimation has **n_eff = 1**; held-out seeds test cube, not shelf, generalization.
- [verified, visual] Best wrist look-up view frames the shelf at the image edge (clipped, ≤1,439 layer-1 px at ~3 m) ⇒ approach + re-scan (D6 iii, P2) is needed for layer geometry.
- [verified] Object is a book-textured box, not a red cube (P2 prompt).
- Not verified: any detection/segmentation on these views; online sensing beyond this static scene; Rerun visual inspection (headless — Ruby to open `.rrd`).
