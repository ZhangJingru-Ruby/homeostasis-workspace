# Phase IV autonomous sprint — durable checkpoint (rewritten in place)
Authorization: Ruby GO 2026-12-04 (W11 Phase IV, D1–D8, WP1–WP6). Deadline 2026-12-05 08:00 CST = 00:00 UTC. $0. Started 13:16 UTC (21:16 CST).

| Field | Value |
|---|---|
| Current workstream | WP1/WP2 matrices re-running with identity continuity v2.2 (final); then WP1 receipt, manifest, final report, STATE |
| Active spec | `sessions/2026-12-04_spec_phase4-sprint.md` v1.0; plan `docs/2026-12-04_phase4_plan.md` |
| App | `homeostasis w11-p4-observation-interaction` @ 416775c (pushed); recovery tag `w11-p3-2026-12-03 = 0c0f478` |
| Workspace | main @ 4cf010c (G0) + this checkpoint |
| Completed evidence | WP2 (sensor 7/7 strict distinct, 0/7 lookalike, controls incl. N1 fix), WP3, WP4, WP5 (+ embodied 3-session), WP6 (+ embodied WHERE 12 eps; side counter strict 5/7); media V1–V7, V9; figures P4_1/4/5/6/7 |
| Regression | G4_v2 byte-identical; G3_v2 series byte-identical (336/384, as P3); pytest 325/325 (v2.2); frozen code/tags unchanged |
| Blockers | none |
| Retry counts | identity component: N1 fix (ok); v2 consistency (ok for distinct); v2.1 rest rule (failed, attempt 1 for hand-swap cause); v2.2 off-support release (ok, attempt 2) → bound reached, no further identity repairs; local-look repair 1 (ok); WP6 delayed redefined once; WP5 3 continuity bugs fixed |
| Fallbacks in use | WP1 timestamp-aware REPLAY (approved); WP6 WHERE symbolic (SIDE_COUNTER not embodied-verified) |
| Running jobs | `launch_matrices.sh` (tl_lookalike, tl_distinct, wp2/sens_*, wp2_controls) under v2.2 |
| Artifact paths | app `experiments/w11/p4/runs/` (gitignored); receipts to `weeks/W11_*/experiments/P4/` |
| Next action | WP1/WP2 receipts → figures → HD media V1–V9 → dossier → final report |
| Remaining time | ~8.5 h |
