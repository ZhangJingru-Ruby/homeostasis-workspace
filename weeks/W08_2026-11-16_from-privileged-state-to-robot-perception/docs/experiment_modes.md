# W08 experiment modes and comparison contract

Date: 2026-11-13 | Status: evidence index and **proposed** future gates. Source snapshot: `homeostasis@4b35cf353de3fef216b02b6441e637199c41e978`, KinDER `3f57bb6`, kinder-baselines `0c13d8b`. W08 meeting date 2026-11-16 is assumed. For current priorities see [`plan.md`](plan.md); for durable ownership see [`CONTEXT/ARCHITECTURE.md`](../../../CONTEXT/ARCHITECTURE.md).

| Mode | Allowed inputs and output | Status / evidence | Acceptance boundary |
|---|---|---|---|
| E0 privileged reference | KinDER oracle `ObjectCentricState` → existing planner/actions | [verified] W07 E0-B one Shelf3D-o1 run; W08 E0 local reset/conversion. | Reference only; cannot support perception claims. |
| E1d-B sensing | Base/wrist RGB + ten robot-only fields + FK + declared dimensions → fixed scan/visibility | [verified] Seeds 0–2; bounded leakage/camera-pose and scan checks. [`E1d-B receipt`](../sessions/2026-11-12_E1dB_simulated_proprioception_visibility_receipt.md). | Visibility and provenance gate only. Separate yaw/wrist resets; idealized localization. |
| E2 frozen RGB baseline | Complete fixed scan → cube position/unknown + shelf appearance/unknown metric surface; oracle only in evaluator | [verified] Partial/negative. Held-out seeds 3–5: cube 2/3; returned errors 44.4/35.4 mm; shelf appearance 3/3, first-layer center/normal 0/3. [`independent review`](2026-11-12_E2_independent_evidence_review.md). | E2 checkbox remains open; no full E3 GO. Confidence is uncalibrated, orientation absent. |
| E3–E5 estimated-state TAMP | Complete estimated state + fixed benchmark goal → planning, execution and matched oracle trace | [proposed] Paused after E2 review and TiPToP priority pivot. | Requires approved spec, explicit unknown handling, same-seed reference and actual actions. |
| TiPToP native / integration | Modalities, installation, Shelf3D surface and planner mapping to be established by source audit | [proposed] TiPToP-first priority approved 2026-11-13; method, costs, depth source and execution scope undecided. | Source-first compatibility audit; separately approved bounded native smoke before integration. |

## Matched comparison for any future E3–E5 attempt

- [proposed] Freeze code/dependency SHAs, env ID, config, seed list, sensor/pose sources, fixed goal and allowed priors **before** execution. Compare estimated and privileged inputs on the same scene, seed, goal, planner settings and action budget. Keep ground truth confined to evaluator/reference code. Do not silently replace an unknown surface with oracle geometry.
- [proposed] Record per seed: input completeness, cube detection/position/orientation error where defined, surface metric availability/error, planner conversion failure, planning success/time, executed steps/time, manipulation outcome and failure reason. Report denominators and missing values; do not average only successes without stating exclusions.
- [proposed] Save a machine-readable manifest with config, seed, source hashes, image hashes, provenance and commands. A small results table and evaluator trace belong in `experiments/`; preserve frozen E2 manifests and plots unchanged. Failed modes receive a receipt, not a success label.

## Advisor-facing image and trace rules

- [verified] Existing E1/E2 RGB grids and overlays are actual KinDER renders. Label each image with seed, camera, checkpoint, source SHA and whether view selection was fixed or post hoc; the seed-3 explanatory view is evaluator selected post hoc. Cite the relevant manifest/hash.
- [proposed] A future GIF must show one real continuous `env.step` episode with timestamped controls and observations, or be labeled a montage of separate resets. Never imply the current E2 yaw/wrist branches form one online rollout.
- [proposed] Plots report per-seed values and unknown/failure counts alongside aggregates. Architecture figures use solid = executed/validated at the named scope, dashed = implemented but unvalidated integration, dotted = future design. Caption the exact SHA and missing boundary.
