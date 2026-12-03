# STATE as of 2026-12-03 (end of Phase III sprint) — W11 Phase III EVIDENCE_READY; Ruby review + Phase I review + deck freeze pending
## Canonical formulation (W07 + addendum F1, 2026-12-03)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only.
- Outcomes are a pair, no scalar: **ΔE_H** (W07 eq. 1–2; find/retrieve/clear/recover; tidy **not** counted) and **M_h** (eq. 3–5). F1: robot MOVEs right-censor WHEN evidence → exploration via WAIT/MOVE.
- PROPOSED (not approved): F1 clarification C1–C4 (`docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md`).
**Objective of record (Tom, W07):** a real robot that puts objects away when and where the resident wants, learned from limited observation; the system is the engineering contribution.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Phase II deck `slides/phase2_deck/` (17 slides) not yet updated with Phase III.
## Where we are ($0; dev seeds 100–199 only; 1000–1099 reserved, unopened)
- **App:** `homeostasis w11-p3` @ `e499270` (from `w11-learner-ready d4f7574`); pytest 301/301. hh2 p2-v1 defaults reproduce G3_v2/G4_v2.
- **Phase III results** (`sessions/2026-12-03_phase3-final-report.md`, `docs/2026-12-03_phase3_evidence_package.md`, `experiments/P3/`):
  - WP1 CounterPick (application-side): PrplLab3D counter↔counter **30/30 strict** + 9/9 refusals; hh2 cooking on the real countertop **28/28 strict**; same MOVE −7.0 s (future A) / +2.0 s (B). Privileged planning.
  - WP3 tier **T3-sg** (Shelf3D+): A5 human + A4 objects, S0 identity seed, ambiguity sets; planning input built from NaN + local look; **6/6 strict**; **0 wrong identities / 642 reports**; ambiguity → later or no MOVE. RECON's truth-copy superseded.
  - WP4 **IntervalLedger v1**; reference accumulator L1–L5 documented (frozen); pmo opt-in; horizon 0/400.
  - WP2 HD videos V01–V08 (1080p30 H.264) + GIF06 v2; machine QA only (no human visual QA yet).
  - WP5 candidate Reading→Cooking scenario: C_H(Never) 3.3 → 5.3 s; privileged reference +5.3 s (trust); headroom only when the household skips its own cleanup.
- **Decided 12-03 earlier (Ruby):** tidy not in C_H; calibrated coverage default T1; capable oracle; F1; reaction model → learner-study design; Phase III GO (§6d → WP1).
## Next steps (in order)
1. Ruby: review Phase III (evidence package §5): ledger + F1 clarification? sequential scenario as an extension? T3-sg default embodied tier? pmo?
2. Ruby: review the Phase I delegated claims.
3. Update and freeze the deck with Phase III assets (`experiments/P3/media`, `figures/`) under the Mentor Lens; human visual QA of the videos.
4. After the meeting: learner-study design on the reserved partition (reaction-model dimension, exploration method, censored-data estimator on IntervalLedger records).
## Known confounders / limits
- Seconds simulated (declared TimeModel); scripted resident and futures; reaction variants declared, no human data; cube proxies (lookalikes); resident proxy non-colliding (no safety claim).
- PrplLab3D: observation + planning privileged. T3-sg only on Shelf3D+, 2 fixed poses + 1 local look, empty-scene calibration privileged, S0 identity seeded, held objects not inferred.
- L3 strict 0/4 (retreat reverts) persists in Shelf3D+. Counter→floor, cabinets, drawers unsupported.
- Reference p_return biased (L1–L5); G3 WHEN-count figure needs this note.
## Code / env (prpl-ws-0)
- Worktrees: `code/homeostasis_p3_worktree` (w11-p3), `homeostasis_p2_worktree` (w11-learner-ready), `homeostasis_int_worktree` (w11-integration), `homeostasis_dev_worktree` (w11-sg-loop). Heavy media/traces: `code/homeostasis_p3_worktree/experiments/w11/p3/runs/` (gitignored).
- Frozen tags unchanged: `w11-p2-2026-12-03 = 3adbec2`, `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`. Pinned `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`. Python `code/homeostasis/.venv/bin/python` with `PYTHONPATH=src`.
## Pointers
W11 README · Phase III final report + evidence package · `experiments/P3/WP*/REPORT.md` · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md` (Phase III section).
