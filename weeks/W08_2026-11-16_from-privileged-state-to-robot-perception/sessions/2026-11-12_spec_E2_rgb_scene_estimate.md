# E2-MVP RGB to SceneEstimate | W08 | 2026-11-12

Status: APPROVED for bounded execution by Ruby's 2026-11-12 E2 request. This spec fixes the test split before estimator tuning.

## Question and scope

Can full fixed-scan base/wrist RGB, approved idealized simulated proprioception, calibrated cameras, and declared geometry yield measurable cube0 and first placement-layer metric estimates? This is an offline static-scene diagnostic. Yaw and wrist scans are separate resets, never a continuous trajectory. No E3–E5, TAMP, manipulation, human model, VLM, training, paid API, SLAM, or upstream edits.

## Inputs and boundary

- Code checkout: `code/homeostasis`, initial HEAD `ebd1cd5`; read-only KinDER `3f57bb6`, kinder-baselines `0c13d8b`.
- Development: frozen E1d-B seeds 0,1,2 in `experiments/E1dB/manifest.json`, all predefined scan frames. Their `offline_evaluator` block is evaluator-only.
- Held-out seeds, predeclared now and unopened for method tuning: **3, 4, 5**. Acquire with the same fixed E1d-B control script and pinned environment. Freeze code and parameters before evaluator labels for these seeds are loaded.
- Inference loader allowlist: phase/checkpoint/camera provenance, base or wrist RGB, whitelisted robot base x/y/yaw and seven joints, corresponding camera intrinsics/extrinsics from robot-only contract, declared cube/shelf dimensions, category/task specification. No oracle target poses, masks, IDs, best-view labels, overview RGB, or raw mixed vector.
- Any ground-plane constraint must be named as a benchmark prior. No shelf pose prior. Any additional information source or scientific assumption requires stopping for Ruby's decision.

## Execution and evidence

1. Audit schema and actual RGB; choose the smallest deterministic image segmentation/localization and calibrated geometric reconstruction. Document fixed thresholds/assumptions and non-identifiable states.
2. Implement inference-only data loading and `SceneEstimate` output in Homeostasis; load oracle labels in a separate evaluator function/module. Test real loader flow and mutation of all forbidden fields; preserve frame/robot-state alignment and distinct scan phases.
3. Run development seeds 0,1,2; diagnose failures without per-seed rules or oracle view selection. Freeze method/parameters with source hashes before held-out acquisition/evaluation.
4. Acquire seeds 3,4,5 using the same fixed controls, then evaluate once. Save per-seed estimates, presence/visibility, metric cube errors, orientation error only when identifiable, shelf/layer errors where estimable, unknowns and causes. Record RGB overlays with estimated and evaluator-only geometry distinctly labeled.
5. Independent reviewer checks code diff, data boundary, commands, hashes, images, and scientific interpretation; report GO / CONDITIONAL / NO-GO for E3. Update plan only if E2 acceptance is supported.

## Stop and rollback

Stop positive success claims on leakage, oracle view selection, unvalidated camera conventions, non-evaluable estimates, or inability to separate development from held-out evaluation. Preserve intermediate results and report negative evidence. Edit only Homeostasis application code and dated W08 evidence files; do not delete or overwrite prior artifacts. Stage/commit only reviewed intended files. No force push.
