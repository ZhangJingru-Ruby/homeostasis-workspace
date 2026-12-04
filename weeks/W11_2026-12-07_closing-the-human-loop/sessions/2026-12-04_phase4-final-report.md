# W11 Phase IV final report — "Learning from Physically Obtainable Human Evidence" (v1.0, 2026-12-04)
Autonomous sprint under Ruby's Phase IV GO (D1–D8, WP1–WP6). Started 13:16 UTC (21:16 CST); deadline 2026-12-05 00:00 UTC (08:00 CST). $0.
Status **EVIDENCE_READY** (not REVIEWED). Plan `docs/2026-12-04_phase4_plan.md`; spec `sessions/2026-12-04_spec_phase4-sprint.md`; checkpoint `sessions/2026-12-04_phase4-autonomous-sprint.md`; dossier `docs/2026-12-04_phase4_evidence_dossier.md`; explainer `docs/2026-12-04_pipeline_explainer.md`; receipts `experiments/P4/WP1–WP6/REPORT.md`.

## 1. Stop reason and delivery status
Mandatory stop condition: **complete eligible scope executed and verified** (stopped 2026-12-04 15:55 UTC / 23:55 CST, ~8 h before the deadline). No leakage, no metric/temporal invalidity, no frozen-evidence threat, reserved partition unopened, $0, no upstream edits. Stretch items not started: concurrent observation needs a scheduler rewrite and richer event recognition needs detector development — both are listed as out-of-bounds work in GO §8, so they were left as proposals rather than started.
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
**WP1 observation** — six declared configurations replayed on 4 recorded cooking traces + a use-and-return micro-trace with actual PrplLab3D RGB-D (identity continuity v2.2). Distinct objects: the 5 s external stream identifies 7,363/7,363 object observations and recognises 48/48 non-use events with zero robot motion; 60 s configurations recognise 23–40/48; the onboard park pose behind the resident never detects them (0/55, frozen A5 at close range); the two-view routine drives 113.7 m and observes 438 s per 80 min for 23/48; every onboard configuration keeps the robot within 1 m of the resident ~13.5 min. Lookalike objects: 0 wrong reports anywhere, identity lost after handling (fail closed). A 20 s use-and-return is invisible to any 60 s configuration. Static study: external views detect the person in 9/9 present cases; resident standing position decides which slot the onboard view loses; touching objects merge. Island: visibility concept only. Three identity-tracker defects were found by the replay/controls and fixed (N1 time restriction; v2 consistency; v2.2 off-support release; one attempted rule without effect).
**WP2 sensor-derived PRPL** — shared perception core + PRPL rigs; outcomes identical across tracker versions (15/15); NaN-built planning vector with per-field ledger; truth perturbation identical; 7/7 strict with identical human outcomes to the privileged reference (distinct appearance); lookalikes → ambiguity → no action (0/7); controls P1–P3 strict, N1–N4 + T1 as expected after one continuity fix (pre-fix N1 moved the wrong object; caught by the strict contract).
**WP3 human search** — START/RESUME/CLEANUP contexts (default legacy byte-identical); memory provenance; witnessing audit (80/80 'witnessed' MOVEs happened mid-walk); 7 matched examples; two-session matrix (80 pairs/cell): acceptable non-habitual WHERE costs 0.0 s next day (memory-first, informed) vs −7.5 ± 4.1 s (context-conditioned); attr_v2 diagnostic beside frozen p2-v1; tea activity (config + one function + registry).
**WP4 feedback** — fb-v1 (W05 App. A recovered; GOOD_JOB replaced); 960 episodes, 0 outcome changes, budget enforced, leakage/consent tests.
**WP5 deployment** — dep-v1 7+7; 96 deployments / 1,344 sessions; continuity 96/96; 0 observation-phase MOVEs; 3 continuity bugs found and fixed; embodied 3-session check strict 3/3.
**WP6 metrics** — 15,360 T1 probe episodes + 12 embodied (12/12 tier-consistent); effort sees WHEN and shared-knowledge failures; burden sees WHERE; delayed MOVEs only burden; blind spots: informed walking, tidy-hidden corrections, zero burden while needed.

## 3. Observation recommendation (proposed, for Ruby / advisors)
Wall-run kitchen (prep region, resting region, side counter) + one declared elevated external RGB-D at ≥ 0.2 Hz for person / object / event evidence + the robot's wrist camera only for the pre-MOVE local look + distinguishable household objects + a robot park pose away from the standing position. Counterarguments (WP1 receipt): installation and privacy of a camera that sees the person; replay ≠ concurrent physics; 'use' and held objects still unrecognised; 12× processing at 5 s; distinguishable objects sidestep re-identification instead of solving it; an island layout might favour onboard viewing (concept only).

## 4. Media inventory
`experiments/P4/media/MEDIA_MANIFEST.json` (sha256, source, code SHA, seed, tier, claim, limits, encoding, machine QA; human visual QA NOT done). Pushed: V1 (`V1_observation_comparison.mp4`), V2 (`V2_observation_motion_missed_events.mp4`), V3 (`V3_kitchen_scope.png`), V4 (`V4_human_search_chains.png`), V5 (`V5_human_mechanism_card.png`), V6 (`V6_pipeline_card.png`, `V6_sensor_prpl_clip.mp4`, `V6_sensor_prpl_full.mp4`), V7 (`V7_sparse_feedback_trace.png`), V8 (`figures/figP4_6_deployment_days.png`), V9 (`V9_matched_pairs_grid.mp4`, `figures/figP4_5_effort_burden_probes.png`), keyframes; figures P4_1–P4_7. Local only: per-quadrant V9 renders, V06 raw render, render pickles (`code/homeostasis_p4_worktree/experiments/w11/p4/runs/media/`).
Machine QA: all MP4s 1920×1080, 30 fps constant, H.264 yuv420p CRF 18; motion segments 27–30 distinct fps; longest holds = declared cards (≤ 9 s).

## 5. Tests and regressions actually executed
- pytest **325/325** at the final tracker (301 legacy + 21 P4 symbolic + 3 simulator-backed PRPL sensor tests).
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
- App: `ZhangJingru-Ruby/homeostasis` branch **`w11-p4-observation-interaction` @ `0dca140`** (pushed, remote verified), from `w11-p3 @ 0c0f478`; recovery tag `w11-p3-2026-12-03 = 0c0f478` pushed. Phase IV commits: cd1ccec (core mechanisms), 025b99f (WP6/WP3), 99fa3f5 (PRPL sensor), d8566d1 (N1 fix), 57a9635 (media), 6239430 (tests), b6e688b (side counter / embodied WHERE), 2b1d561 (continuity v2), 416775c (v2.2), 0dca140 (final).
- Workspace: `main` @ final commit of this report (pushed).
- Heavy local artefacts (gitignored): `code/homeostasis_p4_worktree/experiments/w11/p4/runs/` — `tl_{lookalike,distinct}` (final v2.2 replay), `tl_*_cont_v1/_v2` (superseded, archived), `wp2/{priv,sens_*}` (+ `_cont_v1/_v2`), `wp2_controls*`, `wp3`, `wp45`, `wp6` (+ `wp6_v1_delayed_from_release`), `wp6_embodied`, `wp5_embodied`, `side_counter`, `static`, `media` (render pickles, per-quadrant V9, raw V06), `regress`.
- Recovery: `git -C code/homeostasis worktree add ../homeostasis_p4_worktree w11-p4-observation-interaction`; re-run any receipt with the command in each script's docstring (`experiments/w11/p4/*.py`); matrices: `experiments/w11/p4/launch_matrices.sh`; figures `figures_p4.py`; media `media_p4.py` (sensor → overview → compose), `cards_p4.py`, `v6_pipeline_card.py`, `render_v9.sh`; packaging `package_receipts.py`, `media_manifest_p4.py`.
