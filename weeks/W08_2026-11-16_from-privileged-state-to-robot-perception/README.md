# W08 · 2026-11-16 (meeting date ASSUMED) · From Privileged State to Robot Perception
**Goal:** Perception-first: camera observations → estimated scene → existing KinDER/TAMP → manipulation. Option B (visible/conditional human) remains optional; no human-benefit claims.
**Active plan:** `docs/plan.md`; Architecture v0 approved by Ruby 2026-11-11 (`docs/engineering_architecture_v0.md`); homeostasis private code repo created.
**Prior evidence:** W07 `docs/2026-11-07_E0A_audit_results.md` and `experiments/E0B/` (one privileged Shelf3D-o1 planning run).
**E0 (2026-11-12):** local editable KinDER installs, seeded reset, and actual observation→state conversion succeeded; see `sessions/2026-11-12_E0_E1_execution_receipt.md`.
**E1 RGB (2026-11-12):** three distinct seed-0 views, grid, and manifest archived in `experiments/E1/`; code commit `1b8da22` uses private camera access pinned to KinDER 3f57bb6. Calibration and usable object visibility remain unverified; see `sessions/2026-11-12_research_E0_E1_review.md`.
**PR-F1:** PAUSED, not submitted. Patches preserved in `sessions/`; `working_diff_backup.patch` origin remains unclear. Do not delete ba37c7f.
**Next:** frozen-seed visibility and camera calibration check, then E2 estimated scene. E0/E1 smoke evidence does not validate camera-only planning.
