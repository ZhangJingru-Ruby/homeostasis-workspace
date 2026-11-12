# E0/E1 Local Integration and Camera Capture | W08 | 2026-11-12

Status: APPROVED by Ruby's 2026-11-12 request to execute option A. Scope is an engineering verification, not scientific validation.

## Inputs and fixed checkout
- E0 evidence: `2026-11-12_E0_integration_check.md`; E1 proposal: `2026-11-12_E1_camera_capture_proposal.md`; W08 `docs/plan.md`.
- Work in `code/homeostasis` at local `445ab10`; read-only dependencies: `code/kindergarden` at `3f57bb6`, `code/kinder-baselines` at `0c13d8b`. Verify clean status before edits. Network sync is unavailable; record that limitation.

## Allowed work
1. Install the three local packages editable into `code/homeostasis/.venv`, in the approved order. Do not edit dependency repositories. Record exact commands, versions, import paths, and failures.
2. E0.3: register `kinder/KinematicShelf3D-o1-v0` and perform one seeded reset (`seed=0`). E0.4: inspect the actual KinematicShelf3D TAMP observation-to-state code and report its input/output contract, distinguishing source inspection from runtime checks. E0.5: record the local setup/reproducibility state; add only a minimal local installation instruction or manifest if needed.
3. Implement a minimal `KinderEnvironmentAdapter` and `experiments/w08/run_e1_camera_capture.py` in homeostasis only. Render overview/base/wrist RGB frames at the seeded initial state. Save three PNGs, a grid, and a JSON provenance manifest. Record actual repo SHAs, environment ID, seed, camera API, shapes/dtypes, and calibration/depth availability accurately. Keep privileged reset observation out of frame acquisition and estimator inputs. Avoid claiming an unsupported coordinate convention or wall-clock timestamp.
4. Run one E1 capture at seed 0, inspect the grid and basic image data to confirm distinct nonblank views, and run a bounded smoke check. Preserve the W07 TAMP receipt; do not rerun planning.

## Artifacts and review
- Code changes only in `code/homeostasis`; small verification receipt in this W08 `sessions/` folder. Generated E1 outputs may live under `code/homeostasis/outputs/e1/` and be untracked if large; receipt must point to them and record hashes.
- Acceptance: imports resolve to the pinned local sources; seeded reset succeeds; TAMP boundary is described from evidence; three real RGB frames and a grid are saved; manifest provenance is accurate; no dependency source files changed. Any unavailable calibration/depth is explicitly `null` or unknown.
- Stop and report if installation cannot complete, environment reset fails, any camera fails, or images are blank/identical. Do not run paid APIs, modify upstream repos, push, or change scientific formulation. Do not commit unless separately asked.
