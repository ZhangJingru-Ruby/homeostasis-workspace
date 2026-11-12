# E1d Pre-E2 Observability Gate | W08 | 2026-11-12

Status: APPROVED for bounded continuation by Ruby's request to save E1c and continue until E2 can advance, stopping if decisive evidence requires a route change. This is an evidence audit and visibility diagnostic, not E2 implementation or a new scientific formulation.

## Inputs and fixed scope
- Source commits: Homeostasis `bb114415109bbd2272ffdfd9fdd14deebc3bf9ca`, KinDER `3f57bb6e07f89f8701e6b86410c773860ea9db2d`, kinder-baselines `0c13d8bb70d7edbb605db166dbfc82d1c2a432fd`.
- W08 E1b/E1c receipts, images, manifests and active checklist. Frozen environment `kinder/KinematicShelf3D-o1-v0`, seeds 0/1/2.
- Keep KinDER, kinder-baselines, SESAME unchanged. No E2/E3 estimator, TAMP call, training, VLM, paid API or large sweep. Preserve prior artifacts.

## Stage A: audit public information boundary, then report
1. Trace the actual registered wrapper's public `reset`/`step` observation, action, `render`, and metadata. Determine whether base pose, arm joint state and camera-to-world can be obtained from a public non-object-oracle channel, or only from the private simulator/object-centric state. Distinguish kinematic control commands from measured robot state and from simulator ground truth.
2. List the minimum metric priors needed for a camera-only cube/shelf scene estimate (e.g. known object dimensions, shelf geometry, camera mount, robot localization), identifying which are task-given, simulator-only, or unapproved assumptions. Do not feed oracle pose to a deployable estimator.
3. **Stop and inform main reviewer before new execution** if the existing base/wrist-only inference contract cannot support a world-frame estimate without adding a new information source or changing the approved interface. Present 2–3 options and their evidence needs; do not silently widen the contract.

## Stage B: only if Stage A finds no route-level blocker
- Use a predeclared, seed-independent control sequence: base yaw `+45°` via four `+π/16` `env.step` actions, then wrist joint index 5 via up to nine `+0.15` rad `env.step` actions. Capture actual base/wrist RGB at useful checkpoints for seeds 0/1/2; retain overview/privileged geometry only in an offline evaluator. Cross-check target/shelf visibility and approximate image footprint using frozen rules; record achieved actions, pose integrity, projection residuals and SHA-256.
- If the control is rejected, scene moves, transform check fails, or shelf identity cannot be established, stop and preserve failure evidence. Do not tune the viewpoint per seed with oracle poses.

## Deliverables
- A concise Stage A audit and, if permitted, Stage B comparison with actual grids/manifests, exact commands, commits, tests, and limitations. Main reviewer assesses whether E2 has a concrete GO contract or a decision gate. Application-code changes, if any, remain uncommitted until main review. Do not change STATE/DECISIONS/README/checklist or push; main handles indexing.
