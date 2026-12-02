# Overnight sprint control file | W11 | 2026-12-02 (EST) | Work (Claude Code) under Ruby's overnight delegation
Authorization: Ruby's pasted "W11 Autonomous Overnight Research and Engineering Sprint" (2026-12-02). Deadline **2026-12-02 19:00 EST** (= 12-03 08:00 SGT). $0 budget. Implementation choices below are delegated, not individually approved scientific decisions.
Started 07:21 EST. Start refs: workspace `main @ b8c7b8f`; app `w11-e0 @ 36239cb`, `w11-a5 @ 6dabf70`, G1 tag `w11-g1-frozen = d6c65dd`.

## Status (update at each milestone)
- **Last verified milestones:** 07:47 E0 frozen (`w11-e0-frozen = 14dd32f`, ws `99a4843`) · 07:53 A5 Stage 3 (ws `98287a43`, app `c25d702`) · 07:58 A6 runs done (124, analysis pending E1 dev for budget comparison).
- (08:01, superseded) E1 dev block running (806, 8 jobs) → `E1/runs_dev`; A4 suite seeds 0–2 running → `A4/`. App branch `w11-integration` (worktree `code/homeostasis_int_worktree`).
- E1 budget: ≤ 3000 rollouts / 2.5 h; dev 806 started 07:43.
- E0 budget used: 700/900 rollouts (incl. 59 repro), ≈ 35 min wall. CLOSED.
- Stop status: RUNNING.

## Plan (priority order; checkbox = evidence exists)
- [x] I.1 E0 runs → repro 59/59 → A4 crosscheck 1794/1794 → analyze → viz (fixed 3 figure defects)
- [x] I.2 E0 REPORT + DESIGN addendum v1.1 + Stage G (stop condition NOT triggered: Witnessed Pause-visible c4 has helpful+harmful; Unaware 0 helpful = finding)
- [x] I.3 H4 (e0_dev_v2): H2~H4 diverge at tick 6, 8/8 as predicted; H3 ≡ H4
- [x] I.4 eval distribution `e1_eval_v1` frozen (E0/eval_distribution_proposal.md)
- [x] II A5 Stage 3 `sg_human`: nominal 54/54 identical to vf; occluder → 9/9 premature MOVEs (both tiers); regression 30/30
- [~] V E1 spec frozen; dev 806/806 (leakage pairs 100/0); held-out 1300 running (launched 07:59, app 0f018eb, regression 30/30 on that HEAD); robust 400 queued
- [x] III A6 (7/46 stale MOVEs cancelled) · A4 suite (ambiguity sets; C7 silent miss) · RECON one-MOVE slice running (seed 0 success after support-plane bug fix)
- [ ] IV remaining WP-B/C (B5, B6 timelines)
- [x] E2 (replay/abstract/embodied) · [x] E3 (217 probes) · [ ] E4 + V10 after E1 · [x] V2, V7 · [ ] deck draft, final report

## Decisions taken under delegation (need Ruby's review)
- D-a: H4 added as e0_dev_v2 (predeclared before v1 outcomes).
- D-b: E0 stop condition judged NOT triggered (strata with helpful+harmful exist under the declared Witnessed condition); Unaware has none → E1 framed as trade-off front.
- D-c: E0 frozen; E1 distribution e1_eval_v1 = dev-grid ranges, H0 only, Unaware, seeds 10–19 × 5 families.

## Concerns / retries
- **Provenance:** runner.py A6 hook edited at 07:49:55 while E1 dev + Stage 3 runs were importing it (additive; defaults identical; 0 errors). Regression rerun required after E1 held-out (compat 30 vs frozen E0).
- A4: 2 harness bugs found on seed 0 (texture tint; restore removed texture) before the spec; params P unchanged.
- Waiter loops matched their own command line via `pgrep -f` (fixed; no effect on runs).
- REPORT numbers initially wrong in 3 places (probe class totals, tick-4 Bayes, repro n); corrected after recount.

## Next action
- When held-out finishes: analyze_e1 + e1_viz + E1 REPORT; robust arm; E4/V10; tar.gz E1 runs; deck draft; final report.
