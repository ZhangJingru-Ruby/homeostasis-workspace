# Session 2026-12-03 (after the sprint) — Ruby review of P2 REPORT §6: decisions + follow-ups
**Goal:** Ruby reviews the Phase II open decisions; Work records and implements them. $0, dev seeds only.

**Discussed:**
- What follows from excluding tidy: mean ΔE_H ≤ C_H(Never) = 3.3 s.
- What follows from calibrated coverage: the book's placement-B preference cannot be seen from the fixed poses.
- The reaction sensitivity.
- The original oracle's capability gap: the bowl has no acceptable robot destination.
- WHEN censoring as part of the formulation.

**Decided (Ruby; DECISIONS.md):**
- (a) tidy is not in C_H.
- (b) calibrated slot coverage is the default T1 tier, implemented at the binding level (option 1).
- A reaction-variant sensitivity (search vs trust).
- A capability-aware privileged oracle.
- Slide 9 message: "whether a correct MOVE saves effort depends on the resident's reaction to a missing object".
- The reaction model is deferred to the learner-study design.
- (c) WHEN censoring goes into the problem definition (formulation addendum F1).

**Produced:**
- App `w11-learner-ready`:
  - `31d14f2`: coverage default + `cleanup_reaction`.
  - `942001c`: `analyze_reaction.py`.
  - `7f9372e`: `OracleRelease-capable`.
  - `d338d6c`: figR, fig6 v2.
  - `48d4ae0` and `d4f7574`: deck.
  - pytest 278/278 (`experiments/P2/G6/pytest_full_7f9372e.txt`).
- Evidence: `experiments/P2/G4_reaction_trust/`, `experiments/P2/G4_oracle_capable/{search,trust}/` + `decomposition.json`, `figures/figR_reaction_sensitivity.png`, `figures/fig6_series_belief.png` (G3_v2).
- Docs: `docs/2026-12-03_formulation-addendum-F1_when-censoring.md`, `sessions/2026-12-03_research_p2-decisions-ab.md` (analysis plus 3 updates), deck re-rendered (17 slides) + storyboard.

**Results [verified at T1, 80 matched scenarios/policy]:**
- Under the new default, G3_v2 and G4_v2 reproduce byte-identically; `--coverage declared` reproduces v1 (only the coverage key is added).
- Trust reaction: oracle ΔE_H −7.4 → +3.3 s; Immediate/WaitK ΔM_h +0.058/+0.049 → −0.029/−0.006.
- Capable oracle: ΔE_H −2.5/+3.3 s and ΔM_h +0.089 under both reactions; its only eq.-1 cost is verification search (find 5.8 s).
- The reference accumulator's p_return drops robot-censored intervals (complete-case) — documented under F1 R1; G3 unchanged.

**Mentor Lens:**
- 1 General case **CONCERN**: two declared reactions, 4 scripted households, T1 only for the new results.
- 2 Provenance **PASS**: binding states its coverage explicitly; mismatches raise.
- 4 Patch vs mechanism **PASS**: binding-level default, not a script flag.
- 6 Causal validity **PASS**: matched shas; `paired()` refuses mixed resident models.
- 7 Science relevance **PASS**: reaction, capability and censoring are all learner-facing.
- 8 One sentence **PASS**: see the F1 note.
- No BLOCKER.

**Failure-mode coverage:**
- Placement with no acceptable destination: detected (decomposition) and excluded by the capable oracle.
- Resident reaction to a missing object: 2 declared variants; no human data [missing evidence].
- Coverage calibration applied to the wrong binding: refused (test).

**Open / next:**
- Ruby: §6d PrplLab3D countertop pick skill; review of Phase I delegated claims; deck freeze (Mentor Lens).
- Learner-study design: reaction model, exploration method, censored-data estimator (F1 R1–R3).
