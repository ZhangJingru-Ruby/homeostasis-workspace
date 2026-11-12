# E2 method freeze before held-out acquisition | 2026-11-12

Status: **DEVELOPMENT EVIDENCE READY; METHOD FROZEN**. Held-out seeds **3,4,5** were predeclared in `2026-11-12_spec_E2_rgb_scene_estimate.md` before estimator tuning and have not been acquired, opened, or scored at this checkpoint. This is not a scientific success claim.

## Input and exact method

- Input Homeostasis HEAD `ebd1cd5`; KinDER `3f57bb6`; kinder-baselines `0c13d8b`. Frozen E1d-B manifest SHA-256 `467b47861cdc79f9e152cec3aefbafcca8d24e89bbf91ad296a1e5e11888c5dd`. Development seeds `0,1,2`; 18 checkpoints and 36 base/wrist PNGs per seed. Eight yaw checkpoints and ten wrist-pitch checkpoints are **separate resets of the same static scene**, not an uninterrupted trajectory.
- Loader (`src/homeostasis/perception/e1db_scan.py`) copies only approved robot state, declared geometry, base/wrist RGB, and robot-only recomputed calibration into immutable scan values. It checks all 36 PNG hashes per seed, exact frame naming/checkpoint alignment, and manifest versus independent FK calibration. It does not return `offline_evaluator`, masks, IDs, target poses, overview imagery, or a raw mixed observation vector.
- Cube (`src/homeostasis/perception/e2_rgb.py`): inspect **all eight predefined base yaw RGB frames**; red component criterion `R>130`, `R>1.4G`, `R>1.4B`; largest connected component area `>=500 px`, with 4-px image edge margin. Select largest surviving component by RGB area, never evaluator visibility. Intersect ray through its red-box bottom center with named benchmark prior `world z=0 m`; set cube center `z=declared half extent 0.025 m`. Camera convention OpenGL local `-Z` forward, `+Y` up. Orientation is unknown. `confidence=0.5` is an **uncalibrated heuristic support flag**, not a probability.
- Shelf: inspect **all ten wrist-pitch RGB frames** for largest 3×3-opened dark-brown component (`R<65`, `G<42.25`, `B<29.25`, `R>1.1G`, area `>=4000 px`, width `>=60 px`, height `>=50 px`, no side-edge contact). This detects whole-fixture appearance, not first-layer identity or metric pose. First placement surface is explicitly unknown; no upright/level or shelf-pose prior was introduced.
- The E1d-B source was already heavily inspected. On dev seeds, red-centroid ray at cube top-plane gave 2.5/47.8/4.6 mm error (seed 1 exposes a red side face); centroid ray at cube-center plane gave 24.2/5.6/28.4 mm. The globally chosen bottom-of-red-box ground-ray gave 17.3/19.4/6.6 mm. These are development diagnostics, not unseen test results. No per-seed rule or oracle-selected frame was coded.

## Exact development run

From `code/homeostasis`:

```sh
MPLCONFIGDIR=/private/tmp/e2-mpl XDG_CACHE_HOME=/private/tmp/e2-cache .venv/bin/python -m pytest -q tests/test_e2_rgb_boundary.py tests/test_kinder_proprioception.py tests/test_smoke.py
MPLCONFIGDIR=/private/tmp/e2-mpl XDG_CACHE_HOME=/private/tmp/e2-cache .venv/bin/python experiments/w08/run_e2_offline_evaluation.py --manifest ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E1dB/manifest.json --seeds 0 1 2 --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E2_dev
git diff --check
```

Results: **10 passed in 6.21 s**; evaluation exited 0; `git diff --check` passed. Evaluator-only oracle labels are loaded after `estimate_scene` returns. [`E2_dev/evaluation.json`](../experiments/E2_dev/evaluation.json) records per-seed estimates, errors, candidate/visibility counts, source hashes, and assumptions. Six real-RGB overlays distinguish RGB detections (cyan), metric estimates where available (lime), and evaluator-only oracle geometry (magenta). At shelf, no lime estimate exists.

| Seed | RGB cube candidate frames / 8 | Oracle cube-visible frames / 36 | Cube error (m) | RGB shelf candidate frames / 10 | Oracle first-layer-visible frames / 10 | Shelf metric |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 1 | 5 | 0.017323 | 4 | 4 | unknown |
| 1 | 1 | 1 | 0.019380 | 4 | 4 | unknown |
| 2 | 1 | 4 | 0.006572 | 4 | 4 | unknown |

## Freeze identifiers and unresolved evidence

SHA-256: `core/types.py` `8a084d7dd29885ab16c217e54395c3d464c694482f4c0cc11e10f4f42544ce0f`; `perception/e1db_scan.py` `8f0ffcdbfcbb9bc84109a862f2385429fe4063e1ea149d7e6ffcd04d587778b3`; `perception/e2_rgb.py` `68e84869b3aa4e949ff1e213d93059cbb9bde1e3fa1662de76de2ba7eb2c567e`; `experiments/w08/run_e2_offline_evaluation.py` `8b3199db6f8e978c455c6aa628b2856c7bc75818aafbf87d922d32ca430fc0bd`; `tests/test_e2_rgb_boundary.py` `c6991396febda6276997c20e3fa6d055fae4d178386463db1845cfb8bf202d91`.

[missing evidence] Held-out performance, shelf first-layer metric reconstruction, orientation, confidence calibration, continuous same-episode acquisition, and estimated-scene TAMP behavior. A held-out test must use these frozen files/parameters or document a post-test revision as a new method.
