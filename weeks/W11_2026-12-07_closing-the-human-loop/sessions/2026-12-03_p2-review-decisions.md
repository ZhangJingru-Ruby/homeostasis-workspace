# Session 2026-12-03 (after the sprint) — Ruby review of P2 REPORT §6: decisions + follow-ups
**Goal:** Ruby reviews the Phase II open decisions; Work records and implements them. $0, dev seeds only.
**Discussed:**
- Consequences of excluding tidy: mean ΔE_H ≤ C_H(Never) = 3.3 s.
- Consequences of calibrated coverage: book's placement-B preference unseen from the fixed poses.
- Reaction sensitivity; the original oracle's capability gap (bowl has no acceptable robot destination).
- WHEN censoring as part of the formulation.
**Decided (Ruby; DECISIONS.md):**
- (a) Tidy not in C_H. (b) Calibrated coverage = default T1, binding-level (option 1).
- Reaction sensitivity (search vs trust). Capability-aware privileged oracle.
- Slide 9 message = "whether a correct MOVE saves effort depends on the resident's reaction to a missing object".
- Reaction model deferred to learner-study design. (c) WHEN censoring in the problem definition (formulation addendum F1).
**Produced:**
- App `w11-learner-ready`: `31d14f2` coverage default + `cleanup_reaction`; `942001c` `analyze_reaction.py`; `7f9372e` `OracleRelease-capable`; `d338d6c` figR, fig6 v2; `48d4ae0`/`d4f7574` deck. pytest 278/278 (`experiments/P2/G6/pytest_full_7f9372e.txt`).
- Evidence: `experiments/P2/G4_reaction_trust/`, `G4_oracle_capable/{search,trust}/` + `decomposition.json`; `figures/figR_reaction_sensitivity.png`, `figures/fig6_series_belief.png` (G3_v2).
- Docs: `docs/2026-12-03_formulation-addendum-F1_when-censoring.md`; `sessions/2026-12-03_research_p2-decisions-ab.md`; deck (17 slides) + storyboard.
**Results [verified at T1, 80 matched scenarios/policy]:**
- New default reproduces G3_v2/G4_v2 byte-identically; `--coverage declared` reproduces v1 (coverage key added).
- Trust: oracle ΔE_H −7.4 → +3.3 s; Immediate/WaitK ΔM_h +0.058/+0.049 → −0.029/−0.006.
- Capable oracle: ΔE_H −2.5/+3.3 s, ΔM_h +0.089 under both reactions; only eq.-1 cost = verification search (5.8 s).
- Reference p_return drops censored intervals (complete-case); documented under F1 R1, G3 unchanged.
**Mentor Lens** (no BLOCKER): 1 General case CONCERN (2 declared reactions, 4 scripted households, T1 only) · 2 Provenance PASS (explicit coverage per binding, mismatch raises) · 4 Patch vs mechanism PASS · 6 Causal validity PASS (`paired()` refuses mixed resident models) · 7 Science relevance PASS · 8 One sentence PASS.
**Failure-mode coverage:** no-acceptable-destination placement detected + excluded (capable oracle) · missing-object reaction: 2 declared variants, no human data [missing evidence] · wrong-binding calibration refused (test).
**Open / next:** Ruby — §6d PrplLab3D skill, Phase I claims review, deck freeze (Mentor Lens). Learner-study design — reaction model, exploration method, censored-data estimator (F1 R1–R3).
