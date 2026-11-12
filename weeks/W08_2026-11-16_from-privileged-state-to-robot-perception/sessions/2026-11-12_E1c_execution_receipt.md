# E1c execution receipt | W08 | 2026-11-12

Status: REVIEWED for this bounded diagnosis. Input SHAs: Homeostasis `1b8da226e51b0477e4c926dd8aed21a5a0d16182` (E1b/E1c app code uncommitted during capture), KinDER `3f57bb6e07f89f8701e6b86410c773860ea9db2d`, kinder-baselines `0c13d8bb70d7edbb605db166dbfc82d1c2a432fd`. Reviewed application output commit: `bb114415109bbd2272ffdfd9fdd14deebc3bf9ca` (local `main`, not pushed). E1b diff was preserved before E1c edits as [`2026-11-12_E1b_application_uncommitted_backup.patch`](2026-11-12_E1b_application_uncommitted_backup.patch), SHA-256 `1ca170cb6668bb56c14d8d3abb6bb4f46f63cbdfa87f67c1bb949a8bc1cd3089` (rechecked). No upstream code edits, E2/E3, training, paid APIs or push.

## Exact commands and checks

From `code/homeostasis` (with the pinned editable dependencies in its existing venv):

```sh
MPLCONFIGDIR=/private/tmp/homeostasis-mpl XDG_CACHE_HOME=/private/tmp/homeostasis-xdg .venv/bin/python experiments/w08/run_e1c_active_viewpoint.py --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E1c
MPLCONFIGDIR=/private/tmp/homeostasis-mpl XDG_CACHE_HOME=/private/tmp/homeostasis-xdg .venv/bin/python experiments/w08/run_e1c_wrist_reposition.py --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E1c
.venv/bin/python -m pytest tests/test_smoke.py -q
MPLCONFIGDIR=/private/tmp/homeostasis-mpl XDG_CACHE_HOME=/private/tmp/homeostasis-xdg .venv/bin/python experiments/w08/run_e1_camera_capture.py --seed 0 --out-dir /private/tmp/homeostasis-e1c-e1-backcompat
.venv/bin/python -m py_compile src/homeostasis/adapters/kinder.py experiments/w08/run_e1b_offline_evaluator.py experiments/w08/run_e1c_active_viewpoint.py experiments/w08/run_e1c_wrist_reposition.py
git diff --check
```

- [verified] Both E1c scripts exited 0. Yaw sweep: seeds 0/1/2, eight 45° checkpoints, 32 actual base actions per seed (96 total), achieved yaw/zero translation and unchanged cube/shelf **positions** checked. Wrist feasibility: seed 0, four base yaw actions and nine achieved arm joint-5 actions; that script also checked cube/shelf orientations. No teleport. See [diagnosis](../docs/2026-11-12_E1c_orientation_active_viewpoint_diagnosis.md).
- [verified] The [sweep manifest](../experiments/E1c/manifest.json) and [wrist manifest](../experiments/E1c/wrist_reposition_manifest.json) store per-frame control, camera/target evaluator data, marker residuals, per-PNG SHA-256 and SHA-256 of the four application source files used. All **67 PNG hashes** and all source hashes were independently checked. Seed-0 yaw-0 base/wrist PNGs match E1b exactly. Generated outputs total 69 files (67 PNG + 2 JSON) in W08 `experiments/E1c/`; source code remains separate.
- [verified] Local MuJoCo 3.3.7 compiled `code/kindergarden/src/kinder/envs/dynamic3d/models/stanford_tidybot/tidybot.xml`; base `cam_quat` wxyz `(0.65328148,0.27059805,-0.27059805,-0.65328148)` matches KinDER executed mount rotation to about `3.3e−10°`. SciPy 1.14.0 `as_quat()` uses xyzw. Wrist XML mount differs, but its parent frame was not matched to PyBullet EE.
- [verified] Projection marker errors were at most 3.70 px across yaw checkpoints and 4.27 px during wrist probe, below the E1b 8 px check threshold. This is a local internal consistency check, not an intended-mount or physical calibration test.
- [verified] `pytest tests/test_smoke.py -q`: 4 passed; E1 legacy capture command produced three views/grid/manifest in a separate temp directory; `py_compile` and `git diff --check` passed. These do not test metric scene estimation.

## Outcome and limits

- [verified] Target is fully visible at selected yaw in a base frame for **all three seeds** (best 315°/90°/225°). Wrist sees it at selected yaw in seeds 0/2. A separate seed-0 wrist pitch probe reveals the task shelf; an evaluator-only marker anchored to the shelf verifies identity. No camera-only view-selection policy or scene estimator was run.
- [interpretation] E1b endpoint sampling missed target-observing viewpoints. Current fixed reset views remain unusable, while active observation is promising. E2 is **CONDITIONAL** on an approved active-view and metric-prior contract, with cross-seed shelf-view validation still needed.
- [missing evidence] Wrist XML-to-PyBullet parent frame transform, whole-image/physical calibration, metric depth from RGB, active view selection without oracle, matched-seed shelf visibility, estimated-scene accuracy, downstream TAMP outcome.

Application code committed after review: existing E1b changes in `src/homeostasis/adapters/kinder.py`, `experiments/w08/run_e1_camera_capture.py`, `experiments/w08/run_e1b_offline_evaluator.py`, plus E1c `experiments/w08/run_e1c_active_viewpoint.py` and `experiments/w08/run_e1c_wrist_reposition.py`. The private `_object_centric_env` access remains inside the adapter; only base/wrist RGB are ordinary observations, all privileged values stay in named offline evaluator methods/scripts.

Main review: all 67 PNG and recorded application-source hashes verified; all six yaw grids, wrist grid, and shelf identity images inspected. The preserved E1b patch applies cleanly to the original Homeostasis HEAD in an isolated temporary directory: the current E1 runner and E1b evaluator match it byte-for-byte; adapter differences are limited to the backward-compatible offline marker extension and new offline arm-joint control. Main re-ran `pytest tests/test_smoke.py -q` (4 passed) and `git diff --check` (passed). The yaw sweep checked object positions, so no orientation-invariance claim is made for that run.

Sync closure on 2026-11-12: Homeostasis `bb114415109bbd2272ffdfd9fdd14deebc3bf9ca` and workspace E1c archive `b31578c92b69635513495402ffc067b5fa985a3e` were pushed to their respective `main` branches and verified through the GitHub connector. Both local trees were clean after push. The preceding E1c experiment still ran from the uncommitted application files whose hashes are recorded in its manifests.
