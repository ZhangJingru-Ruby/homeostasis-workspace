# E1c Camera Orientation and Active Viewpoint Diagnosis | W08 | 2026-11-12

Status: APPROVED for bounded diagnostic execution by Ruby's E1c request. Stop after review; no E2/E3 implementation or scientific formulation change.

## Fixed inputs and preservation
- Local Homeostasis HEAD `1b8da22`, with the uncommitted E1b diff preserved before any edit as `2026-11-12_E1b_application_uncommitted_backup.patch` (SHA-256 `1ca170cb6668bb56c14d8d3abb6bb4f46f63cbdfa87f67c1bb949a8bc1cd3089`). Do not overwrite that diff or E1/E1b artifacts.
- Read-only dependencies: KinDER `3f57bb6`, kinder-baselines `0c13d8b`. Environment `kinder/KinematicShelf3D-o1-v0`, frozen seeds 0/1/2.
- Review E1b receipt/report, code diff, camera source, SciPy/PyBullet convention and intended robot mounting specification. Distinguish source intent from executable transform.

## Competing hypotheses and measurements
1. Camera convention: KinDER's Euler-to-quaternion permutation points the executed optical axes differently from the intended mounting specification. Compare exact quaternions/axes and source provenance; do not patch KinDER.
2. Initial FOV: cube/shelf lie outside base/wrist images at yaw 0. Verify from actual RGB and evaluator-only geometry.
3. Sparse active observation: E1b sampled only 0 and π. Capture intermediate actual-control yaw views at fixed checkpoints for each seed. Prefer a bounded full yaw sweep at 45° intervals if safe under existing action limits; record commanded and achieved pose, actions and any scene disturbance. Do not teleport or use privileged geometry to choose the deployable view.
4. Rotation-only viewpoint may be insufficient. If no usable target plus relevant shelf view is found, inspect one feasible wrist or base repositioning control strategy, and run only a minimal safe comparison if supported without upstream edits.

## Execution boundary and stop conditions
- Use Homeostasis application code only; isolate all private KinDER and privileged geometry access in the adapter and offline evaluator. Ordinary acquisition exposes base/wrist RGB only. Overview, cube/shelf poses and projections remain evaluator-only. No silent oracle fallback.
- Save actual base/wrist images at checkpoints, compact grids, reproducible manifest with source SHA/config/seeds/commands/hashes, and an offline visibility table with pixel footprint method and limits. Do not treat projected boxes as visible masks.
- Stop a control sweep on collision, loss of scene integrity, action limit violation, unavailable camera transform, or inability to verify achieved robot pose. Preserve failed-run evidence.
- Run bounded relevant smoke/consistency checks; report only tests actually run. No VLM, training, paid API, SESAME/KinDER/kinder-baselines edits, E2/E3, or large experiment.

## Deliverables and commit gate
- Concise W08 source audit, competing-cause diagnosis, intermediate-view grids, exact command/evidence receipt, and E2 GO/CONDITIONAL/NO-GO recommendation with confounders.
- The executor leaves all application edits uncommitted. Main reviewer inspects the E1b preservation diff, E1c code, manifest and images, then creates one clean application-code commit only if the review passes. No push. Workspace artifact commit is outside this request.
