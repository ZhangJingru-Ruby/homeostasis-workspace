# STATE as of 2026-12-03 (end of session) — W11 Phase II EVIDENCE_READY; Ruby decided §6a/b/c + follow-ups; §6d, Phase I review and deck freeze pending
## Canonical formulation (W07 + addendum F1, 2026-12-03)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only.
- **Outcomes** are reported as a pair, no scalar:
  - **ΔE_H** (W07 eq. 1–2): seconds of find/retrieve/clear/recover saved vs a passive robot. Tidy-up is **not** counted.
  - **M_h** (eq. 3–5): time-averaged preference burden, set-valued Θ_h.
  - The A4 vector is kept (frozen evaluator).
- **F1:** robot MOVEs right-censor WHEN evidence, so WHEN learning includes exploration through WAIT/MOVE (no new action).
  - R1: censored intervals are data.
  - R2: report censored vs resolved intervals.
  - R3: report outcomes per episode index.
  - Source: `weeks/W11_*/docs/2026-12-03_formulation-addendum-F1_when-censoring.md`.

**Objective of record (Tom, W07):** a real robot that puts objects away when and where the resident wants, learned from limited observation; the system is the engineering contribution.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Deck: `weeks/W11_*/slides/phase2_deck/` (17 slides, app `d4f7574`) + `slides/2026-12-07_phase2_storyboard.md`.

## Where we are ($0; dev seeds 100–199; 1000–1099 reserved, unopened)
- **System.** App `homeostasis w11-learner-ready` @ `d4f7574` (sprint tag `w11-p2-2026-12-03 = 3adbec2`), package `experiments/w11/p2/hh2`.
  - Activity-grounded resident (Reading, Interrupted Cooking) and 4 households.
  - EpisodeSeries with per-household memory and a reference accumulator; the W07 meter.
  - Symbolic / Shelf3D+ / PrplLab3D worlds behind one WorldPort. pytest 278/278.
- **Decided 12-03 (Ruby).**
  - Tidy is not in C_H.
  - Calibrated slot coverage is the default T1 tier, set through the binding's `[observation] slot_coverage`; G3_v2/G4_v2 are the headline outputs, G3/G4 are superseded.
  - `OracleRelease-capable` is the privileged reference.
  - Slide 9 carries the reaction message.
  - The reaction model is deferred to the learner-study design.
  - F1 (above).
- **Key results** (`weeks/W11_*/experiments/P2/REPORT.md`):
  - Same MOVE: +15.8 s search/retrieval in future A vs clearing removed in future B.
  - Mean ΔE_H ≤ C_H(Never) = 3.3 s. The resident's reaction to a missing object decides whether robot WHERE errors cost effort (search) or burden (trust).
  - Capable oracle: ΔM_h +0.089 under both reactions; its only eq.-1 cost is verification search, 5.8 s (`G4_oracle_capable/`).
  - WHERE evidence is viewpoint-limited: the book's L3:a placement is unseen, and calibrated T1 matches embodied runs 12/12.
- **PrplLab3D:**
  - Floor → counter LEFT/RIGHT: strict 9/9.
  - Counter-sourced picks: strict 0/18 after 2 repairs, so stopped.
  - The slice with a floor staging proxy: 36/36 runs, 29/29 strict MOVEs.
- **Phase I** (12-02 overnight, delegated): E0–E4, A4–A6 and RECON are still unreviewed (`sessions/2026-12-02_overnight-final-report.md`).

## Next steps (in order)
1. Ruby: §6d — invest in a PrplLab3D countertop pick skill, or keep the floor proxy?
2. Ruby: review the Phase I delegated claims.
3. Freeze the deck (Mentor Lens).
4. After the meeting, design the learner study on the reserved partition: reaction-model dimension, exploration method, censored-data estimator (F1 R1–R3), sensor-grounded objects inside hh2.

## Known confounders / limits
- Seconds are simulated (TimeModel declared, uncalibrated). The resident is scripted and its futures are designed. Reaction variants are declared, with no human data. Objects are cube proxies, and the resident proxy is non-colliding (no safety claim).
- hh2 planning is privileged; PrplLab3D observation is privileged; Shelf3D+ decisions use the vf tier with simulator identity. WORKTOP/STAGING are floor preparation proxies. Coverage τ = 50 is borderline for L3:a (39 px; no τ sweep yet).
- The reference accumulator's p_return drops robot-censored intervals (complete-case; F1 R1 limitation). L3 strict full-MOVE is 0/4 (retreat reverts). Shelf- and counter-sourced robot picks are unsupported.

## Code / env (prpl-ws-0)
- Worktrees:
  - `code/homeostasis_p2_worktree` (w11-learner-ready)
  - `homeostasis_int_worktree` (w11-integration f0974f1)
  - `homeostasis_dev_worktree` (w11-sg-loop 66d2157)
- Frozen tags unchanged: `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`.
- Pinned `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`. Use `code/homeostasis/.venv/bin/python`.

## Pointers
W11 README · `sessions/2026-12-03_p2-review-decisions.md` · `sessions/2026-12-03_research_p2-decisions-ab.md` · `experiments/P2/REPORT.md` · `docs/2026-12-03_formulation-addendum-F1_when-censoring.md` · `docs/2026-12-03_phase2_evidence_dossier.md` · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md`.
