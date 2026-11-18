# Method freeze — W09 P2c perceived scene · FROZEN (Ruby OK 2026-11-17)
Source: `experiments/P2c/REPORT.md`. Spec `sessions/2026-11-17_spec_p2c-fusion.md` (`50f785b`).

| item | frozen value |
|---|---|
| Code | `homeostasis` `w09-perception` @ `2b0d8cb`: `perception/scene.py::estimate_scene`, driver `experiments/w09/p2c_run.py` |
| Upstream | scan `W09-P2-D6r2`; detector frozen per `2026-11-17_method_freeze_detector.md`; SAM-2 (TiPToP) on all valid boxes; RGB-sha256 detection cache allowed only for byte-identical images |
| Parameters | `SceneParams()` defaults: floor band 1 cm, voxel 2 cm, association 0.15 m, ≥2 views, movable ≤ 0.30 m, fixture ≤ 2.5 m, self-fraction ≤ 0.20, top band 1 cm, RANSAC 300 iterations / 5 mm, ICP 60 iterations / 1 cm voxels, seed 0, self-mask on, floor band on, filter on |
| Shelf | D3(a): `ShelfModel` built from `Shelf3DEnvConfig` dims (known furniture model); pose by 4-DOF ICP (4 yaw × 3 depth-offset initializations) |
| Cube | top-face min-area rectangle (center xy, yaw mod π, x/y half extents) plus floor-relative height; upright assumed |
| Goal | majority vote over per-view atoms (head nouns), bound to the surviving hypothesis with the most views |
| Output to P3 | `scene.json`: `cube.pose`, `cube.half_extents`, `shelf.pose`, `shelf.layers`, `goal` |
| Approach + re-scan | not used (Q3 rule: far-scan shelf already within targets on dev) |

**v1.1 (Ruby D2, 2026-11-17, before any held-out run):** `SceneParams.shelf_front_rule=True`. Of the two symmetric ICP solutions (yaw vs yaw + π), the one whose shelf-local −y (the planner's front) faces the scan's mean camera position is chosen. Code `homeostasis@e1b10db`. The dev geometry errors are unchanged, since the ICP residual is identical. v1.0 is reproduced with `shelf_front_rule=False`; P3 arm R2f uses it.
