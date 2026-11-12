# E2 held-out execution receipt | 2026-11-12

Status: **EVIDENCE READY; independent scientific review pending**. Seeds **3,4,5** were fixed in the [pre-test spec](2026-11-12_spec_E2_rgb_scene_estimate.md) and first acquired after the [method freeze](2026-11-12_E2_method_freeze_before_heldout.md). This receipt records a single held-out evaluation, not a method revision or E3 authorization.

## Exact run and integrity

- Input Homeostasis HEAD `ebd1cd5`, KinDER `3f57bb6`, kinder-baselines `0c13d8b`. No dependency repository or estimator/loader/test files were edited after freeze. To parameterize the existing fixed E1d-B capture, only `experiments/w08/run_e1db_visibility_gate.py` gained `--seeds` (default remains `0 1 2`); resulting file SHA-256 `9f39ee1504d499f717d26a5565d86b9a0bc743bb46e29068e834f57ff8d93ff5`. The fixed yaw/wrist controls and offline scoring were unchanged.
- From `code/homeostasis`, acquisition command (exit 0, **28.66 s**):

```sh
MPLCONFIGDIR=/private/tmp/e2-holdout-mpl XDG_CACHE_HOME=/private/tmp/e2-holdout-cache .venv/bin/python experiments/w08/run_e1db_visibility_gate.py --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E2_holdout/acquisition --seeds 3 4 5
```

- Frozen evaluator command, run **once** (exit 0, **1.95 s**):

```sh
MPLCONFIGDIR=/private/tmp/e2-holdout-mpl XDG_CACHE_HOME=/private/tmp/e2-holdout-cache .venv/bin/python experiments/w08/run_e2_offline_evaluation.py --manifest ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E2_holdout/acquisition/manifest.json --seeds 3 4 5 --out-dir ../../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E2_holdout/evaluation
```

- Acquisition [manifest](../experiments/E2_holdout/acquisition/manifest.json) SHA-256 `51e83ee096dae8837497ae95c0d0d7b11212125877f6436d583edbf95e9e89eb`; evaluator [JSON](../experiments/E2_holdout/evaluation/evaluation.json) SHA-256 `d0b171ed194adc82cdb4535a7c88e4003c9facbff33054ca967a5eaf42e923b6`. All **120 acquisition PNGs** match manifest SHA-256 entries. Source hashes in evaluator JSON match all four frozen source hashes; frozen test hash was checked separately. `git diff --check` passed. Yaw and wrist branches reset separately; evaluator cube/shelf poses at each branch start match exactly (0 m, 0 rad) for all three seeds. This supports a static-scene offline combination, not one uninterrupted sensing trajectory.

## Quantitative outcomes

| Seed | Oracle cube-visible frames / 36 | RGB cube candidates / 8 yaw base | Cube estimate world m | Cube error m | Oracle first-layer-visible / 10 wrist | RGB shelf candidates / 10 wrist | Layer metric estimate |
|---:|---:|---:|---|---:|---:|---:|---|
| 3 | 2 | 0 | unknown | undefined | 4 | 4 | unknown |
| 4 | 1 | 1 | (0.841754, 0.024031, 0.025) | 0.044380 | 4 | 4 | unknown |
| 5 | 16 | 1 | (0.584191, 0.591659, 0.025) | 0.035399 | 4 | 4 | unknown |

- [verified] Cube detection recall at the **scene level** is 2/3 held-out seeds with oracle-visible cube in 3/3. Mean position error among the two returned cube estimates is **0.039889 m**; missing seed 3 is excluded, not assigned zero error. Orientation is unknown and orientation error undefined for all three. `confidence=0.5` on detected cube estimates is an uncalibrated heuristic support flag.
- [verified] Seed 3 has an evaluator-visible cube in yaw 180° (edge clipped) and yaw 225° (fully framed), but its largest qualifying red component at yaw 225° has **459 px**, below frozen 500-px threshold; estimator returns `no_fully_framed_red_component`. This is an observed false negative, not a reason to adjust the threshold after the held-out test.
- [verified] Seeds 4 and 5 return metric cube estimates with **44.4 and 35.4 mm** error. Both are larger than the three development errors (17.3, 19.4, 6.6 mm). [interpretation] The red component's bottom edge is an unstable proxy for ground contact across face/view geometry; the held-out overlays support a pixel/geometry bias, not a calibrated 3D estimate.
- [verified] The dark-component detector finds the fixture appearance in four wrist frames for each seed. First placement-layer metric center/normal remain **unknown** for all 3/3; no shelf-position oracle or upright/level prior was inserted. The shared fixed shelf and identical wrist motion across seeds mean three detections are not three independent fixture-pose tests.

Real RGB overlays: [seed 3 cube unknown, post hoc oracle-visible yaw 225°](../experiments/E2_holdout/evaluation/overlay_seed3_cube_UNKNOWN_posthoc_yaw05.png), [seed 4 cube](../experiments/E2_holdout/evaluation/overlay_seed4_cube.png), [seed 5 cube](../experiments/E2_holdout/evaluation/overlay_seed5_cube.png), and the three shelf overlays in the same directory. Cyan is an RGB appearance bbox, lime an estimated metric center where available, magenta evaluator-only geometry. The seed-3 illustration's frame was selected **after evaluation by the evaluator** to show the false negative, never used for inference.

## Limits for scientific review

[missing evidence] Reliable held-out cube localization, metric placement surface, orientation, calibrated uncertainty, continuous same-episode sensing, and E3/TAMP compatibility. The evidence supports an informative **partial/negative E2 outcome**, not a full camera-grounded SceneEstimate suitable for unqualified E3 integration. Any post-test threshold or geometry change is a new method and needs a fresh test split.
