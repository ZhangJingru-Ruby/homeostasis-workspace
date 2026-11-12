# E1b execution receipt | W08 | 2026-11-12

Status: REVIEWED for this bounded diagnostic. Input commits: `homeostasis 1b8da226e51b0477e4c926dd8aed21a5a0d16182`, `kindergarden 3f57bb6e07f89f8701e6b86410c773860ea9db2d`, `kinder-baselines 0c13d8bb70d7edbb605db166dbfc82d1c2a432fd`. E1b application edits are **local and uncommitted**; the manifest's Homeostasis SHA identifies the input HEAD, not a commit containing E1b. No upstream source was edited and no push was attempted.

## Commands and evidence

From `code/homeostasis`:

```sh
MPLCONFIGDIR=/private/tmp/homeostasis-mpl XDG_CACHE_HOME=/private/tmp/homeostasis-xdg .venv/bin/python experiments/w08/run_e1b_offline_evaluator.py --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E1b
.venv/bin/python -m pytest tests/test_smoke.py -q
MPLCONFIGDIR=/private/tmp/homeostasis-mpl XDG_CACHE_HOME=/private/tmp/homeostasis-xdg .venv/bin/python experiments/w08/run_e1_camera_capture.py --seed 0 --out-dir /private/tmp/homeostasis-e1-backcompat
git diff --check
```

- [verified] Final evaluator command exited 0. For each of frozen seeds `0,1,2`, saved real 640×360 RGB `base`, `wrist`, offline `overview`, and a 1920×360 grid. Also saved the seed-0 post-control views. Output manifest holds SHA-256 per PNG, source commits, calibration values, offline target geometry, projection checks and control trace. Portable artifact directory: [`experiments/E1b/`](../experiments/E1b/); 17 files, about 2.9 MB. Original [`experiments/E1/`](../experiments/E1/) was preserved.
- [verified] One off-axis temporary marker per camera/seed independently checked projection: base 1.33 px and wrist 0.76 px residual at all three resets, below the declared 8 px threshold. Post-rotation seed 0 residuals 3.63/2.21 px. The marker was removed after each capture; it is absent from the saved scene frames.
- [verified] Actual `env.step` commands performed a seed-0 π base rotation in 16 increments. Wrapped achieved yaw was `-3.141592566` rad from zero; post-rotation views did not show cube0. This was a bounded control comparison, not an active-perception success.
- [verified] `pytest tests/test_smoke.py -q`: **4 passed**. `git diff --check`: passed. These smoke tests do not test metric scene estimation. The evaluator itself fails closed if a marker is invisible or error exceeds 8 px, or if the ordinary adapter returns overview/depth.
- [verified] The adjusted E1 entrypoint still captured three cameras, grid and manifest in a separate temporary directory; the archived E1 data was not overwritten. Both dependency repository status checks were clean.
- [verified, review] Seed-0 E1b base/wrist/overview PNG SHA-256 values match the original E1 PNGs exactly. Independent visual review of all four grids agrees with the visibility table. An independent RGB threshold check (`R > 130`, `R > 1.5G`, `R > 1.5B`) found 632 candidate pixels in seed-0 wrist at x 624–639, y 225–278, and zero at seeds 1/2. This threshold is only a footprint aid, not a validated target detector.

## Result and limitations

- [verified] Only seed-0 wrist has a clipped cube sliver (~16×54 px red candidate bbox); target absent from base on all three seeds and wrist on seeds 1/2. Shelf anchor is outside base/wrist views. See [calibration/visibility report](../docs/2026-11-12_E1b_camera_calibration_visibility.md) and the actual PNGs.
- [interpretation] **NO-GO** for E2 metric scene estimation from the current fixed views. Additional viewpoint and explicit metric geometry/localization assumptions require a new bounded test. One rendered marker validates local simulator projection, not the full sensor model or monocular 3D recovery.
- [missing evidence] Full-image calibration residuals, physical camera calibration, target segmentation robustness, depth, feasible useful active viewpoint, metric estimator accuracy, and TAMP behavior with estimated state.

Source changes: `code/homeostasis/src/homeostasis/adapters/kinder.py`, `code/homeostasis/experiments/w08/run_e1_camera_capture.py`, and new `code/homeostasis/experiments/w08/run_e1b_offline_evaluator.py`. The E1 runner's offline overview call was adjusted to preserve its historical capture behavior while ordinary camera acquisition remains base/wrist-only. No E2/E3 or architecture module was added.

Workspace sync limit: local workspace HEAD is `12f830581722ba2368bc283465e8dea67c95d1e9`; GitHub connector showed remote `09036d243d13aa7aab22baaddba45d55770c9525` adding only W08 plan R1–R3. Those lines were reconciled into the local checklist before E1b updates. SSH `git ls-remote` failed with `ssh.github.com port 443: Operation not permitted`, so this local work is not reported as remote-synced.
