# E1b Camera Calibration and Target Visibility | W08 | 2026-11-12

Status: APPROVED for bounded execution by Ruby's 2026-11-12 E1b request. This spec records that request; it does not approve E2 or a scientific formulation change.

## Inputs and fixed checkouts
- Workspace `CONTEXT/STATE.md`, W08 `docs/plan.md`, and `2026-11-12_E0_E1_execution_receipt.md`.
- `code/homeostasis` at `1b8da22`; read-only `code/kindergarden` at `3f57bb6` and `code/kinder-baselines` at `0c13d8b`.
- Environment `kinder/KinematicShelf3D-o1-v0`; frozen reset seeds `0, 1, 2`.

## Question and discriminating checks
Can the robot's actual base/wrist RGB views support metric target scene estimation for downstream TAMP? Check (1) camera intrinsics/extrinsics and frame conventions against an independent geometric projection, and (2) target/shelf visibility in real rendered frames at all three seeds. A rendered frame alone does not answer the question.

## Allowed edits and evidence
1. Inspect actual KinDER camera construction, PyBullet camera helper, robot link/frame definitions, units and transform composition. Add minimal backward-compatible metadata and validation utilities only in the homeostasis application. Isolate KinDER's private `_object_centric_env` access inside its adapter. Calibration metadata must state source, derivation and validation status; unknown quantities remain unknown. Stop experiment if a required transform cannot be independently validated.
2. Capture base/wrist RGB at reset for seeds 0, 1, 2. Keep overview for offline visualization only. Save separate reproducible generated outputs and W08 portable artifacts, including raw PNGs, grids, hashes, manifests, actual commands, and pinned SHAs. Preserve E1 originals.
3. Evaluate cube0 and relevant shelf visibility using documented image evidence. Privileged object pose may be used only by a separately named offline evaluator for projection/assessment, never by a deployable estimator or its inputs. Record occlusion, approximate pixel footprint, and uncertainty in each judgment.
4. If initial views are insufficient, inspect existing robot controls for an additional viewpoint or π base rotation; run only a minimal safe real-control comparison if feasible without upstream edits. Do not teleport and call it active perception. Otherwise record the blocker.
5. Audit the interface for base/wrist-only future SceneEstimator input, evaluator-only overview/simulator state, and no oracle fallback. Implement the smallest boundary fix necessary; do not add E2/E3 modules.

## Verification and review
- Run a small independent geometric projection check, bounded capture and relevant smoke tests. Record exactly what passed/failed; source inspection alone is not calibration validation.
- Write a compact W08 evidence receipt, camera report, visibility comparison and GO/CONDITIONAL/NO-GO recommendation with limits. Update W08 checklist only where completed.
- No edits to KinDER, kinder-baselines, SESAME; no VLM, TiPToP, training, large experiments, paid APIs, E2/E3 implementation, or scientific formulation change. No push. Do not delete prior data. If validation fails, preserve failure evidence and stop dependent capture/estimation claims.
