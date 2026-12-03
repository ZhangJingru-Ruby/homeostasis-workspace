# W11 · 2026-12-07 · Closing the Human Loop: From Manipulation to Assistance
**Goal:** interactive system: scripted visible resident → permitted observations → public-history WAIT/MOVE → embodied MOVE (W09 stack) → resident reactions; E0 validity + E1 information ablation (does human observation history carry decision value?). Env: Shelf3D+.
**Question:** under what observable information conditions can an autonomous household robot decide when, where and whether to intervene in ways that actually help the resident?
**Plan (APPROVED 2026-12-01, D1–D8):** `docs/detailed_plan.md`; checklist `plan.md` (35/37 with receipts; B5 deferred, G5 = Ruby). Mentor feedback (2026-11-23): close the human loop first; identity across views; reconstruct-and-simulate; patch vs mechanism → `CONTEXT/MENTOR_LENS.md`.
**Done 12-01:** G0 (`experiments/G0/REPORT.md`), G1 vertical slice (`G1/REPORT.md`, tag `w11-g1-frozen`), A5 Stages 1–2, E0 Phase 0–2.
**Done 12-02 (overnight sprint under Ruby's delegation; record `sessions/2026-12-02_overnight-sprint.md`, report `sessions/2026-12-02_overnight-final-report.md`):**
- E0 frozen: leakage 0, A4 evaluate() 1794/1794, repro 59/59, H4 init swap; **Unaware: no MOVE timing Pareto-helps**.
- E1 held-out (1300 runs): human history removes all premature MOVEs only in visible pauses, at a Mess cost; occluded desk ⇒ worth nothing; clock confound.
- E2 (put-backs reveal θ), E3 (awareness flips consequences), E4 (failures are informational).
- A5 Stage 3, A6 glance, A4 ambiguity sets, RECON (perceived-world planning; `sg_full` loop on robot sensors).
**12-03 (Work):** Ruby's realignment brief → ERL skills installed (`.claude/skills/README.md`), Notion source archived, learner-ready decision brief `docs/2026-12-03_learner-ready_decision_brief.md` (gap map, WP1–4, minimum scope, 8 open decisions) — PROPOSED, awaiting Ruby.
**Outcome:** EVIDENCE_READY, not reviewed. Ruby must review the delegated decisions (final report §Decisions) before any claim is frozen for the deck.
**Code:** `homeostasis w11-integration @ 4faa6f0` (tag `w11-overnight-2026-12-02`); `w11-e0-frozen = 14dd32f`; `w11-sg-loop @ 66d2157`; G1 `w11-g1-frozen = d6c65dd`. Symbolic engine `d751a9c` (read-only).
**Key files:** `experiments/{E0,E1,E2,E3,E4,A4,A5,A6,RECON}/REPORT.md` · figures `slides/figures/` + `experiments/*/viz/` · deck draft `slides/2026-12-02_deck_draft_walkthrough.md` · specs `sessions/2026-12-02_spec_*.md`.
