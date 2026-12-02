# Overnight sprint control file | W11 | 2026-12-02 (EST) | Work (Claude Code) under Ruby's overnight delegation
Authorization: Ruby's pasted "W11 Autonomous Overnight Research and Engineering Sprint" (2026-12-02). Deadline **2026-12-02 19:00 EST** (= 12-03 08:00 SGT). $0. Every choice below is delegated, not an individually approved scientific decision. Final report: `sessions/2026-12-02_overnight-final-report.md`.
Started 07:21 EST from workspace `b8c7b8f`; app `w11-e0 @ 36239cb`, `w11-a5 @ 6dabf70`, `w11-g1-frozen = d6c65dd`.

## Status (08:57 EST)
- **Evidence freeze:** app `w11-integration @ 4faa6f0` = tag `w11-overnight-2026-12-02` (pytest 251/251, E0 compat 30/30). Later commits on w11-integration: `a65c7bc` (onset control), `b347ea4` (demo GIF builder).
- **Running:** E1 v1.1 onset control, 1300 runs, held-out seeds 20–29 → `E1/runs_heldout_onset` (spec `2026-12-02_spec_e1-onset-control.md`, launched 08:50 at `a65c7bc`).
- Stop status: finishing (target scope complete).

## Plan (checkbox = evidence)
- [x] I E0 Phase 3 + freeze (`w11-e0-frozen = 14dd32f`), H4 v2, addendum v1.1, eval distribution
- [x] II A5 Stage 3 (`sg_human`)
- [x] III A6 glance · A4 suite · RECON slice + in-loop + `sg_full`
- [x] IV B3/B4/C2 receipts via E0 (B5 deferred; S-Two-Object deferred)
- [x] V E1 dev/held-out/robust · E2 · E3 · E4
- [~] V E1 v1.1 onset control (running)
- [x] VI figures V1-SG, V2, V3, V5, V7, V9, V10, V-E2, V-E3, V-SG, V-A5f; deck draft; canonical updates (STATE, DECISIONS delegated line, TIMELINE, README, ARCHITECTURE, plan 35/37)
- [ ] final report §3b (onset) + final commit

## Concerns / retries (all resolved or reported)
- Runner hook edited during runs (07:49; additive; regression 30/30 after).
- Waiter self-match (`pgrep -f`) → fixed.
- RECON slice launch died in-process → one process per run.
- Report-number corrections (listed in the final report §7).

## Next action
- When `E1/runs_heldout_onset/manifest_heldout_onset.json` exists: `analyze_e1.py --runs E1/runs_heldout_onset --out E1/results_heldout_onset`; `e1_viz.py --tag heldout_onset`; tar.gz archive; E1 REPORT §onset; final report §3b; commit + push.
