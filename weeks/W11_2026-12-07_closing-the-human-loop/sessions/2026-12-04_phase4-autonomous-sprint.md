# Phase IV autonomous sprint — durable checkpoint (rewritten in place)
Authorization: Ruby GO 2026-12-04 (W11 Phase IV, D1–D8, WP1–WP6). Deadline 2026-12-05 08:00 CST = 00:00 UTC. $0. Started 13:16 UTC (21:16 CST).

| Field | Value |
|---|---|
| Current workstream | WP1 replay matrix + WP2 matrix running (background); next: receipts, figures, media |
| Active spec | `sessions/2026-12-04_spec_phase4-sprint.md` v1.0; plan `docs/2026-12-04_phase4_plan.md` |
| App | `homeostasis w11-p4-observation-interaction` @ 99fa3f5 (pushed); recovery tag `w11-p3-2026-12-03 = 0c0f478` |
| Workspace | main @ 4cf010c (G0) + this checkpoint |
| Completed evidence | WP1 static occlusion study + replay smoke (micro use-and-return); WP3 context search + chains + tea + examples; WP4 fb-v1 (960 eps, 0 outcome changes); WP5 dep-v1 (96 × 7+7 deployments, continuity 96/96, 0 obs-phase MOVEs, 0 guard put-downs after fixes); WP6 matrix 15,360 eps; WP2 first sensor-derived strict PRPL MOVEs |
| Regression | G4_v2 rows+summary byte-identical after WP3 edits; pytest 301 legacy pass + 20 P4 |
| Blockers | none |
| Retry counts | WP2 local-look association: repair 1 (NN + margin) succeeded; WP6 delayed trigger redefined once (v1 kept) |
| Fallbacks in use | WP1 timestamp-aware REPLAY (approved); WP6 WHERE symbolic (SIDE_COUNTER not embodied-verified) |
| Running jobs | `p4/runs/tl_{lookalike,distinct}` replay; `p4/runs/wp2/{priv,sens_distinct,sens_lookalike}` |
| Artifact paths | app `experiments/w11/p4/runs/` (gitignored); receipts to `weeks/W11_*/experiments/P4/` |
| Next action | WP1/WP2 receipts → figures → HD media V1–V9 → dossier → final report |
| Remaining time | ~10 h |
