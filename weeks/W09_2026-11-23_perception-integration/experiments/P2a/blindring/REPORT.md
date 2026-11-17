# P2a-A blind-ring scan fix · REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../../sessions/2026-11-17_spec_p2a-blindring-owlv2.md` (Part A). Code: `code/homeostasis` branch `w09-perception` (uncommitted at run time; HEAD 19dd01e + working tree). KinDER 3f57bb6. Dev seed 0–2 only (validation and acceptance); seeds 3–19 untouched. No paid API.
How it was done: a subagent built the view library, metrics and a v1 selection, then was stopped before writing up. The main thread reviewed its work, found that the v1 choice was wrong, re-checked independently (e2e) and re-selected (v2). All numbers below come from the final run.

## Commands (from `code/homeostasis/experiments/w09`, venv python)
`p2a_blindring.py {library|select|validate|viz|finalize} --out <P2a/blindring>` · `p1_scan_fusion.py --protocol W09-P2-D6r2 --out <P2a/blindring>/acceptance_D6r2` · `p2a_e2e_check.py <out.json>` (main-thread independent check) · `pytest -q` → **33/33** (22 old + 11 new).

## A1 Diagnosis: the "blind ring" was mostly mis-stated
- [verified] **The "80% of spawn square" figure is not reproduced.** The P1 seed-0 fused map observes 94.4 / 94.9 / 97.0% of the spawn-square floor at 2 / 5 / 10 cm cells. The ring numbers do roughly reproduce (14–37% at r 1.4–1.6 m, 46–67% at r 1.6–1.8 m). However, the spawn square [-1,1]² reaches only r ≤ 1.414 m, so most of that ring lies outside where the cube can spawn.
- [verified] What matters for detection is the cube-visibility metric. Under P1, 64 of 6108 feasible (cell, yaw) pairs are seen at < 200 px (16 of 1538 at yaw 0), and 16 pairs at 0 px. **Every failure is at the spawn-square corners, r 1.34–1.41 m.**
- [verified] Cause: in S1 the base camera sees almost every cell (6012 of 6108 best views), but its floor footprint stops short of the corners. The S1 wrist view (level 0) looks near the robot, and the S2 wrist view (level 8) looks over the corners.
- [verified] Two facts about KinDER (`utils.py` `sample_collision_free_object_poses`):
  - Shelf3D spawns the cube at **yaw 0 only** ("orientations not currently sampled"), so the 4-yaw evaluation is a robustness margin, not the actual spawn distribution.
  - The spawn check collides against the robot base only. Feasible cells start at r = 0.30 m.

## A2 Metric validation
- [verified] The library raycaster agrees with the oracle segmentation render. Over 2112 sampled (view, pose) checks: median relative error 0.3%, p95 13.5%, and the two agree on the ≥200 px decision in 99.76% of cases.
- [verified] Real runs on seeds 0–2 (P1 and D6r2): for the true cube, analytic and oracle choose the same best view, and best-view px differ by ≤ 34. On P1's 64 failing pairs, the oracle maximum over all views is 122 px (the library said 139).
- [verified, main-thread e2e, seed 0] I placed the cube in the scene and ran each protocol through real `env.step` (`e2e_check.json`). Results agree with the library. Every base rotation reached the full 2π and the cube never moved, even with the cube touching the base at r = 0.30 m.
  - [hypothesis] KinDER may not collision-check base rotation against objects. If so, this is a sim-to-real risk.

## A3 Selection, and the v1 → v2 rule change (deviation, decided after seeing the scores)
| candidate | env steps | views | pairs <200 px (all / yaw 0) | min px (all / yaw 0) | pairs with <2 views ≥200 | min 2nd-best px | spawn-square floor |
|---|---|---|---|---|---|---|---|
| P1 `W09-P1-D6r` | 72 | 32 | 64 / 16 | 0 / 0 | 64 | 0 | 94.4% |
| v1 choice `b_pre3_k16` | 72 | 32 | 20 / 10 | **0 / 0** | 20 | 0 | **89.8%** |
| `b_pre0_k32` | 72 | 48 | 12 / 0 | 108 / 223 | 52 | 33 | 94.8% |
| `c_mid4_k8` | 104 | 40 | 0 / 0 | 722 / 1036 | 64 | 0 | 94.7% |
| **v2 choice `c_mid3_k16` = `W09-P2-D6r2`** | 104 | 48 | **0 / 0** | **1082 / 1458** | **0** | **1042** | 94.7% |

- **Rule v1** (spec: aggregate ≥ 99% of pairs at ≥ 200 px, then fewest env steps) picked `b_pre3_k16`. That protocol raises the wrist *before* S1, which **replaces** the S1 level-0 wrist view. The result is a contiguous 0-px patch next to the robot: r 0.30–0.32 m at (x, ±0.3), including 10 cells at yaw 0.
  - [verified, e2e] With the cube at (0, 0.30), (0.05, −0.30) and (0.10, 0.30), the best view sees 0 / 0 / 173 px.
  - An aggregate threshold cannot catch a spatially concentrated blind spot.
- **Rule v2** (worst case + redundancy):
  - Every feasible (cell, yaw) pair must be seen at ≥ 200 px in **≥ 2 views**, and S2 shelf coverage must be no worse than P1.
  - Among passing candidates: fewest views, then fewest env steps, then highest minimum 2nd-best px.
  - Result: `c_mid{3,4,5,6}_k16` tie at 48 views / 104 steps; mid3 has the highest min 2nd-best px (1042).
- [interpretation] `c_mid3_k16` = P1 plus one extra 2π sweep with the wrist raised 0.45 rad. Its capture poses are a **strict superset** of P1's (unit-tested), so nothing P1 saw is lost. The v1 insight was right (level 3 covers the corners); the mistake was replacing a view rather than adding one.

## A4 Implementation and acceptance (seeds 0–2, `acceptance_D6r2/metrics.json`)
- `scan.py`:
  - Sweeps are now an explicit `SweepSpec` tuple. `ScanProtocol()` still produces P1's action sequence bit-for-bit: an action-hash unit test passes, and a full P1 re-run is identical on all 3 seeds in controls, coverage, view_stats and map.
  - `W09_P2_D6R2` = S1 (wrist level 0, k16) → S1b_wrist_mid (+3 × 0.15 rad, k16) → S2 (+5 × 0.15 rad, k16).
- Per-seed results:

| seed | yaw S1/S1b/S2 | robot pts raw/voxel | cube voxel med/p95 | shelf voxel med/p95 | S2 layer-1 views / max px |
|---|---|---|---|---|---|
| 0 | 2π ×3 | 0.0 / 0.0% | 0.46 / 0.66 mm | 2.54 / 2.88 mm | 3 / 1439 |
| 1 | 2π ×3 | 0.0 / 0.0% | 0.58 / 1.12 mm | 2.54 / 2.88 mm | 3 / 1439 |
| 2 | 2π ×3 | 0.0 / 0.0% | 0.32 / 0.73 mm | 2.54 / 2.88 mm | 3 / 1439 |

- Viz: `viz/` holds the before/after coverage maps, radial floor coverage, the best-view cube-px heatmap, and the seed-0 scan GIF. The superseded v1 outputs were moved, not deleted, to `superseded_b_pre3_k16/`. Bulk data is gitignored, with SHA256 in `manifest.json`.

## A5 Leakage and caveats
- [verified] The estimator-side protocol uses only the robot model, the camera config and the fixed start; `coverage.py` passes the no-oracle-token test.
- Protocol *selection* did use the Shelf3D spawn bounds and cube size, which are task-level priors. **PrplLab3D will not have these**; it needs coverage-driven (frontier) scanning.
- [verified, seed 0] The S1b and S2 base-camera images duplicate S1's: 0.004–0.02% of pixels differ, and pose differences are about 1e-7. [interpretation] In a static scene the P2 detector can skip them, cutting 96 → 64 images per episode.
- **Cost**: +32 env steps (+44%) and +16 views compared with P1. No episode step limit is registered for Shelf3D (no `max_episode_steps` anywhere in `kinder`).
- Still PROPOSED and to be frozen before held-out: the 200 px threshold, the 2-view rule, and the protocol itself. [missing evidence] whether a ~1000 px cube at r 1.4 m is actually detectable. The P2 bake-off answers this.
