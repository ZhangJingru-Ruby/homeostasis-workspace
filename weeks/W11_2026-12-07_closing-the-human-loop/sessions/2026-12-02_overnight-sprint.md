# Overnight sprint control file | W11 | 2026-12-02 (EST) | Work (Claude Code) under Ruby's overnight delegation
Authorization: Ruby's pasted "W11 Autonomous Overnight Research and Engineering Sprint" (2026-12-02). Deadline **2026-12-02 19:00 EST** (= 12-03 08:00 SGT). $0 budget. Implementation choices below are delegated, not individually approved scientific decisions.
Started 07:21 EST. Start refs: workspace `main @ b8c7b8f`; app `w11-e0 @ 36239cb`, `w11-a5 @ 6dabf70`, G1 tag `w11-g1-frozen = d6c65dd`.

## Status (update at each milestone)
- **Last verified milestone (07:55):** E0 Phase 3 complete + frozen. App `w11-e0 @ 14dd32f` = tag `w11-e0-frozen` (pushed). Receipt `experiments/E0/REPORT.md`.
- Current task: Phase II A5 Stage 3 on `w11-integration` (worktree `code/homeostasis_int_worktree`, = w11-e0 + merge w11-a5 `b7a1b04`, uncommitted: sg_observer, runner hooks, run blocks, E1 drafts).
- E0 budget used: 700/900 rollouts (incl. 59 repro), ≈ 35 min wall. CLOSED.
- Stop status: RUNNING.

## Plan (priority order; checkbox = evidence exists)
- [x] I.1 E0 runs → repro 59/59 → A4 crosscheck 1794/1794 → analyze → viz (fixed 3 figure defects)
- [x] I.2 E0 REPORT + DESIGN addendum v1.1 + Stage G (stop condition NOT triggered: Witnessed Pause-visible c4 has helpful+harmful; Unaware 0 helpful = finding)
- [x] I.3 H4 (e0_dev_v2): H2~H4 diverge at tick 6, 8/8 as predicted; H3 ≡ H4
- [x] I.4 eval distribution `e1_eval_v1` frozen (E0/eval_distribution_proposal.md)
- [ ] II A5 Stage 3 `sg_human` (code drafted; smoke 16/16 ticks agree, objects identical)
- [ ] V E1 spec + dev runs + selection freeze + held-out
- [ ] III A6 stale-belief + glance; A4 correspondence
- [ ] IV remaining WP-B/C (B5, B6 timelines)
- [ ] E2/E3/E4 as supported; VI figures, deck draft, final report

## Decisions taken under delegation (need Ruby's review)
- D-a: H4 added as e0_dev_v2 (predeclared before v1 outcomes).
- D-b: E0 stop condition judged NOT triggered (strata with helpful+harmful exist under the declared Witnessed condition); Unaware has none → E1 framed as trade-off front.
- D-c: E0 frozen; E1 distribution e1_eval_v1 = dev-grid ranges, H0 only, Unaware, seeds 10–19 × 5 families.

## Concerns / retries
- Waiter loops matched their own command line via `pgrep -f` (fixed; no effect on runs).
- REPORT numbers initially wrong in 3 places (probe class totals, tick-4 Bayes, repro n); corrected after recount.

## Next action
- Commit A5 Stage 3 code on w11-integration; run sg_compat / sg_subset / sg_stress; Stage 3 analysis + regression.
