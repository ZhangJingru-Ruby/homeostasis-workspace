# E2-MVP independent evidence review | 2026-11-12

Status: **REVIEWED; partial/negative result; NO-GO for full E3 TAMP adapter**. This review is distinct from the executor's [development freeze](../sessions/2026-11-12_E2_method_freeze_before_heldout.md) and [held-out receipt](../sessions/2026-11-12_E2_heldout_execution_receipt.md). It does not approve a new method or fixture-pose prior.

## Evidence independently checked

- [verified] Workspace/Homeostasis remote `main` matched local input HEADs `c4a5f65`/`ebd1cd5` via GitHub connector before edits; KinDER `3f57bb6`, kinder-baselines `0c13d8b` local detached HEADs were clean. Direct local pull failed under workspace `.git` write restriction and app SSH network restriction; remote SHAs matched, so no upstream change needed reconciliation.
- [verified] Read the five application source/test files and acquisition CLI diff. Inference receives a fresh `StaticSceneScan` with RGB bytes, whitelisted robot state, robot-only calibration, geometry dimensions, and distinct yaw/wrist phases. It cannot access the source record's `offline_evaluator`; the evaluator opens the manifest separately after `estimate_scene` returns. Real-file mutation tests poison oracle poses, masks, best-view and overview fields without changing the inference result; malformed calibration/path/hash and incomplete scans fail closed. I independently reran the targeted suite: **10 passed in 14.76 s**.
- [verified] Frozen source hashes in the held-out JSON equal those in the pre-held-out freeze. I independently verified hashes for **108 camera PNGs + 12 grids**, and recomputed reported position errors from the evaluator-only oracle cube positions. The acquisition CLI change only parameterizes seeds; fixed control steps were not changed. I inspected real seed-1 development cube, seed-0 development shelf, seed-3 held-out unknown cube, and seed-4 held-out cube overlays. The overlay colors and unknown labels agree with the JSON. The evaluator selected the seed-3 explanatory image post hoc; inference did not use it.
- [verified] Reviewed application commit `4b35cf353de3fef216b02b6441e637199c41e978` contains only the six E2 code/test files and was pushed to private Homeostasis `main`; GitHub branch SHA was independently checked after push. The evaluated file hashes match this commit's source content.

## Results and interpretation

| Split | Seed | Cube detected? | Cube error (m) | Shelf appearance? | First-layer metric center/normal? |
|---|---:|---|---:|---|---|
| development | 0 | yes | 0.0173 | yes | unknown |
| development | 1 | yes | 0.0194 | yes | unknown |
| development | 2 | yes | 0.0066 | yes | unknown |
| held-out | 3 | no, despite oracle-visible cube | undefined | yes | unknown |
| held-out | 4 | yes | 0.0444 | yes | unknown |
| held-out | 5 | yes | 0.0354 | yes | unknown |

- [verified] Held-out scene-level cube detection is **2/3**; mean position error among returned estimates is **0.0399 m**, with the missed case excluded. Orientation is not estimated and its error is undefined. The reported `confidence=0.5` is an uncalibrated support flag, not a probability. Seed 3's fully framed yaw 225° red component is 459 px, below the frozen 500-px threshold: an actual false negative. A second view is edge clipped.
- [interpretation] The bottom edge of the red image component is a fragile ground-contact proxy: the two held-out metric errors exceed every development error. Relative to a 0.10 × 0.05 × 0.05 m cube, ~0.04 m can matter for grasp/placement, but no manipulation tolerance has been validated. The error pattern is consistent with face/view geometry bias; this is not yet a causal identification of that bias.
- [verified] The dark RGB component marks the whole shelf in four wrist frames per held-out seed, but the estimator never identifies the first legal layer's metric center or normal. Thus `SceneEstimate` is explicitly incomplete. The identical fixed fixture and wrist motion mean the three positive appearance detections do not test fixture-pose generalization.
- [missing evidence] A continuous same-episode scan, robust cube metric pose/orientation, calibrated uncertainty, placement-layer geometry, and TAMP compatibility. The idealized noise-free `simulated_proprioception` qualification remains. This static-scene offline result cannot establish robot-deployable sensing.

## Recommendation and next discriminating test

**NO-GO for full E3**: the current estimate omits the legal placement surface and misses one of three held-out cubes. Do not mark E2 complete in the W08 checklist. An `Estimated-Cube + Known-Fixture` TAMP diagnostic is a **proposed separate assumption** for isolating the planner interface; it would not validate RGB shelf reconstruction and requires Ruby's decision before implementation.

[hypothesis] A fixed denser yaw scan plus image-derived cuboid geometry could address both the seed-3 coverage/threshold failure and the bottom-pixel metric bias. A narrow E2b test would predeclare new seeds, use the same approved robot/camera/dimension inputs, compare the frozen heuristic against a known-size RGB cuboid fit, and separately report detection and metric errors. Stop if silhouette/corners cannot be recovered without a larger perception stack. This is a proposal, not approved execution.
