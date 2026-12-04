# W11 Phase IV final report — "Learning from Physically Obtainable Human Evidence" (v1.0, 2026-12-04)
Autonomous sprint under Ruby's Phase IV GO (D1–D8, WP1–WP6). Started 13:16 UTC (21:16 CST); deadline 2026-12-05 00:00 UTC (08:00 CST). $0.
Status **EVIDENCE_READY** (not REVIEWED). Plan `docs/2026-12-04_phase4_plan.md`; spec `sessions/2026-12-04_spec_phase4-sprint.md`; checkpoint `sessions/2026-12-04_phase4-autonomous-sprint.md`; dossier `docs/2026-12-04_phase4_evidence_dossier.md`; explainer `docs/2026-12-04_pipeline_explainer.md`; receipts `experiments/P4/WP1–WP6/REPORT.md`.

## 1. Stop reason and delivery status
STOP_REASON_PLACEHOLDER
| level | item | status |
|---|---|---|
| Minimum | kitchen observation feasibility · occlusion + missed-event examples · cost comparison · fixed/active/external investigation | done (WP1; replay fallback) |
| Minimum | context-conditioned search + attribution audit · sparse public feedback · persistent deployment protocol · metric-validation results · HD media + dossier | done |
| Target | actual bounded adaptive observation (O2, public triggers) | done (replay) |
| Target | alternative layout study | island: visibility only (declared fallback) |
| Target | sensor-derived PRPL CounterPick loop | done: 7/7 strict (distinguishable objects); 0/7 acted with lookalikes |
| Target | conservative unknown occupancy | done (refusal mode + control) |
| Target | one additional kitchen activity | done (tea) |
| Target | complete symbolic 7+7 | done (96 deployments) |
| Target | short embodied multi-session continuity | done (3 sessions, privileged tier) |
| Target | multiple verified destinations | partial: SIDE_COUNTER placed 7/7, strict 5/7 |
| Target | matched embodied metric study | done at n = 1 per cell (12 eps) + same-MOVE-two-futures (WP2) |
| Stretch | concurrent timestamp-aware observation · richer event recognition | not attempted (not started per GO §9) |

## 2. Results by workstream (details and Mentor Lens verdicts in each receipt)
**WP1 observation** — WP1_PLACEHOLDER
**WP2 sensor-derived PRPL** — shared perception core + PRPL rigs; NaN-built planning vector with per-field ledger; truth perturbation identical; 7/7 strict with identical human outcomes to the privileged reference (distinct appearance); lookalikes → ambiguity → no action (0/7); controls P1–P3 strict, N1–N4 + T1 as expected after one continuity fix (pre-fix N1 moved the wrong object; caught by the strict contract).
**WP3 human search** — START/RESUME/CLEANUP contexts (default legacy byte-identical); memory provenance; witnessing audit (zone updates at walk end); 7 matched examples; two-session: acceptable non-habitual WHERE costs 0.0 s (memory-first) vs −8.8 s (context) next day; attr_v2 diagnostic beside frozen p2-v1; tea activity (config + one function + registry).
**WP4 feedback** — fb-v1 (W05 App. A recovered; GOOD_JOB replaced); 960 episodes, 0 outcome changes, budget enforced, leakage/consent tests.
**WP5 deployment** — dep-v1 7+7; 96 deployments / 1,344 sessions; continuity 96/96; 0 observation-phase MOVEs; 3 continuity bugs found and fixed; embodied 3-session check strict 3/3.
**WP6 metrics** — 15,360 T1 probe episodes + 12 embodied (12/12 tier-consistent); effort sees WHEN and shared-knowledge failures; burden sees WHERE; delayed MOVEs only burden; blind spots: informed walking, tidy-hidden corrections, zero burden while needed.

## 3. Observation recommendation (proposed, for Ruby / advisors)
RECOMMENDATION_PLACEHOLDER

## 4. Media inventory
`experiments/P4/media/MEDIA_MANIFEST.json` (sha256, source, code SHA, seed, tier, claim, limits, encoding, machine QA; human visual QA NOT done). Pushed: V1 (`V1_observation_comparison.mp4`), V2 (`V2_observation_motion_missed_events.mp4`), V3 (`V3_kitchen_scope.png`), V4 (`V4_human_search_chains.png`), V5 (`V5_human_mechanism_card.png`), V6 (`V6_pipeline_card.png`, `V6_sensor_prpl_clip.mp4`, `V6_sensor_prpl_full.mp4`), V7 (`V7_sparse_feedback_trace.png`), V8 (`figures/figP4_6_deployment_days.png`), V9 (`V9_matched_pairs_grid.mp4`, `figures/figP4_5_effort_burden_probes.png`), keyframes; figures P4_1–P4_7. Local only: per-quadrant V9 renders, V06 raw render, render pickles (`code/homeostasis_p4_worktree/experiments/w11/p4/runs/media/`).
Machine QA: all MP4s 1920×1080, 30 fps constant, H.264 yuv420p CRF 18; motion segments 27–30 distinct fps; longest holds = declared cards (≤ 9 s).

## 5. Tests and regressions actually executed
- pytest **321/321** (301 legacy + 20 P4 symbolic) + **3/3** simulator-backed PRPL sensor tests.
- Frozen code identity: `git diff 0c0f478 HEAD -- src experiments/w11/{g0,g1,e0,a4,a5,a6,e1,e2,e3,e4,recon,p3}` empty; hh2 changes additive with defaults preserved.
- G4_v2 `meter_rows.jsonl` + `meter_summary.json` **byte-identical**; G3_v2 `series.json` **byte-identical**, 336/384 episode files identical (the other 48 differ only in `wall_s` / `cleanup_reaction`, as in P3).
- P3 stage-F privileged loop re-run: 7/7 strict, C_H/M_h as P3.
- Frozen tags unchanged (`w11-p2-2026-12-03 = 3adbec2`, `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`); new recovery tag `w11-p3-2026-12-03 = 0c0f478`.
- Reserved seeds 1000–1099 unopened (`check_seed` raises; day streams guarded). Dev seeds used: 100–104, 140–179, 160–163.
- Not re-run: E0 T-compat and W09 S1 (code identity verified instead, as in P2/P3).

## 6. Mentor Lens (sprint level)
1 General case CONCERN (one kitchen, two cube proxies, authored households) · 2 Provenance PASS (ledgers, tiers labelled, replay labelled) · 3 Reconstruct-and-simulate PASS at scope (NaN-built planning vector; open-loop execution) · 4 Patch vs mechanism PASS (contexts, feedback, deployment, perception core, occupancy are mechanisms; two scoped repairs) · 5 Minimal information PASS (the question itself; one local look) · 6 Causal validity PASS (matched intentions; probes declared; all attempts reported; one trigger redefinition disclosed) · 7 Relevance PASS · 8 Physical explanation PASS. No BLOCKER.

## 7. Autonomous decisions and deviations (in scope; for Ruby's review)
Branch `w11-p4-observation-interaction`; declared camera mounts / robot observation poses / observe arm configurations (FK grid); TinyRenderer for robot-side images (A5 calibration), EGL for evaluator views; time-based identity continuity (90 s) + the N1 fix; local-look NN-margin association; conservative occupancy as opt-in mode; kitchen binding + households v1.1 (capacity fix); context_v1 search not default; fb-v1 probabilities declared (0.2–0.5); dep-v1 schedule (tea + cooking_seq, 4 h); WP6 probe definitions (delayed redefined once, v1 kept); side-counter region added over unchanged upstream Place; distinct object appearance as a declared variant beside the KinDER lookalike default.

## 8. Remaining scientific decisions (Ruby → advisors)
(a) initial physical scope (wall kitchen vs island); (b) external RGB-D as a deployment assumption (privacy, installation); (c) minimum human–object evidence for WHEN/WHERE learning; (d) identity: distinguishable objects vs re-identification as part of the problem; (e) human model for the learner study (search hypothesis, reaction) — fixed or inferred; (f) dep-v1 + fb-v1 as the learning protocol; (g) adopt attr_v2 / an access-time diagnostic beside eq. 1? (h) still open from Phase III: IntervalLedger + F1 clarification C1–C4, T3-sg default tier, pmo.

## 9. Branches, SHAs, pushes, recovery
APP_SHA_PLACEHOLDER
