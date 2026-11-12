# W08 · 2026-11-16 (meeting date ASSUMED) · From Privileged State to Robot Perception
**Goal:** Perception-first: camera observations → estimated scene → existing KinDER/TAMP → manipulation. Option B (visible/conditional human) remains optional; no human-benefit claims.
**Active plan:** `docs/plan.md`; Architecture v0 approved by Ruby 2026-11-11 (`docs/engineering_architecture_v0.md`); homeostasis private code repo created.
**Prior evidence:** W07 `docs/2026-11-07_E0A_audit_results.md` and `experiments/E0B/` (one privileged Shelf3D-o1 planning run).
**E0 (2026-11-12):** local editable KinDER installs, seeded reset, and actual observation→state conversion succeeded; see `sessions/2026-11-12_E0_E1_execution_receipt.md`.
**E1 RGB (2026-11-12):** three distinct seed-0 views, grid, and manifest archived in `experiments/E1/`; code commit `1b8da22` uses private camera access pinned to KinDER 3f57bb6. Calibration and usable object visibility remain unverified; see `sessions/2026-11-12_research_E0_E1_review.md`.
**E1b (2026-11-12):** seeds 0–2 base/wrist RGB and marker projection checked; target absent in 2/3 and clipped in 1/3, π base control did not recover it. NO-GO for E2 with current fixed views; see `sessions/2026-11-12_E1b_execution_receipt.md`.
**E1c (2026-11-12):** actual intermediate yaw control reveals target in all 3 seeds; one wrist pitch reveals task shelf in seed 0. Base mount matches compiled MJCF; wrist XML frame mapping unresolved. E2 CONDITIONAL; app commit `bb11441`. See `sessions/2026-11-12_E1c_execution_receipt.md`.
**E1d Stage A (2026-11-12):** public KinDER vector mixes robot proprioception with cube/shelf oracle pose; no separate public odometry found. RGB-only world-frame E2 is blocked pending Ruby's pose-source/prior decision; Stage B not run. See `sessions/2026-11-12_E1d_preE2_gate_audit.md`.
**PR-F1:** PAUSED, not submitted. Patches preserved in `sessions/`; `working_diff_backup.patch` origin remains unclear. Do not delete ba37c7f.
**Next:** Ruby decision on robot-pose source and metric priors; then cross-seed shelf-view check before E2. No camera-only planning validation.
