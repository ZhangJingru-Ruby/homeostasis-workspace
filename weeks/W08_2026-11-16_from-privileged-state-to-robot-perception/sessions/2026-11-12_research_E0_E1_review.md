# E0/E1 evidence review | W08 | 2026-11-12

Status: REVIEWED. Scope: Ruby-approved option A; execution receipt: `2026-11-12_E0_E1_execution_receipt.md`.

Question: Can the pinned local KinDER/TAMP stack run in the new venv, and can E1 capture actual RGB views without using privileged observations as estimator input?

Evidence and interpretation:
- [verified] Three editable installs, seeded reset, `float32[38]` observation-to-state conversion, and three distinct nonblank `360×640` RGB camera frames succeeded. I inspected `../experiments/E1/camera_grid_seed0.png` and the manifest; the code discards the reset observation before rendering. No camera-to-state path was executed.
- [verified] The all-camera method requires private `env.unwrapped._object_centric_env`; the proposal's direct `env.render_all_cameras()` call fails. This is a pinned-version integration hook, with no established portability.
- [verified] The base view is dominated by floor; the target is small in overview and at the far edge of wrist. Intrinsics, camera-to-world transforms, and a verified frame convention are absent. Depth is unavailable through the inspected capture helper.
- [interpretation] E0's local runtime integration is unblocked, but a fresh clone still needs manual editable installs because the three local dependencies are absent from `pyproject.toml`. E1 RGB capture is complete under the proposal's acceptance criteria; W08 plan's calibration/visibility information remains incomplete.
- [missing evidence] Whether these views permit camera-only object detection/pose estimation; visibility across matched seeds; calibration needed to express estimates in TAMP's world frame. The existing W07 planning success cannot answer those questions.

Next discriminating check: before E2, measure target visibility across a few frozen seeds/robot poses and extract camera intrinsics/extrinsics with a verified coordinate convention. Keep privileged object poses only as offline labels for evaluating estimates, not as estimator input. No change to the approved scientific formulation follows from this smoke check.
