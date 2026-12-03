# 2026-12-03 — Research checkpoint: P2 REPORT §6 (a) tidy ∉ C_H, (b) calibrated coverage = default T1
Status: (a), (b) **approved by Ruby** (Work chat, 2026-12-03; DECISIONS.md). Consequences below are Claude's analysis of existing outputs (no new runs). Implementation of (b) awaits go. Still open: (c) WHEN censoring, (d) PrplLab3D skill, Phase I review.

## (a) Habitual tidy-up is not in C_H
- [verified, algebra] ΔE_H(π) = C_H(Never) − C_H(π) ≤ C_H(Never). In the current 4-household design mean C_H(Never) = 3.3 s/episode (G4, 80 scenarios), so mean ΔE_H ≤ 3.3 s for **every** policy, the oracle included. In this design ΔE_H mostly measures harm (premature or wrong MOVE → find/retrieve); the benefit of a correct put-away shows up in M_h.
- [verified, code] The oracle's ΔE_H −7.4 s comes from `Resident.put_back` (`hh2/resident.py:313`): an unaware resident walks to the remembered placement, finds the object missing, then searches (walk + inspect, category *find*) until it sees the object at an acceptable place. With tidy excluded, Never pays 0 s for that cleanup; the oracle's MOVE turns it into find.
- [hypothesis] So under eq. 1 the sign of a *correct* intervention depends on this reaction assumption ("missing at the remembered place → verification search"). A plausible alternative, a "trusting" resident (missing during self-cleanup → assume it was tidied, stop, 0 s of find), has not been evaluated. There is no human data either way.
- [interpretation] Using ΔE_H alone as a learning signal would reward WAIT everywhere except where Never itself creates effort (future B clearing). Positive headroom needs households in which Never generates eq.-1 effort (non-tidying or forgetful residents, clutter left by others). Currently every household tidies by habit.
- Options for Ruby: (1) keep as is; (2) add a declared reaction variant (verify-search vs trusting) as a sensitivity row in G4 (T1, no new action); (3) add a non-tidying household dimension. Recommendation: (2) now, because it is cheap and shows whether the sign is fragile; (3) only together with the learner-study design.

## (b) Calibrated slot coverage is the default T1 tier (Shelf3D+)
- [verified, G3 vs G3_v2] Never and WaitK are identical. BeliefRef and BeliefRef-observe2 are identical for placement-A households (H_AA, H_BA) and worse for placement B:

  | Household | Policy | C_H over 6 episodes | M_h |
  |---|---|---|---|
  | H_AB | observe2 | 147.9 → 177.9 s | 0.016 → 0.045 |
  | H_BB | observe2 | unchanged | 0.118 → 0.154 |
  | H_BB | BeliefRef | unchanged | 0.089 → 0.139 |

  The G4 meter is unchanged (G4_v2 identical).
- [verified] Final WHERE counts:
  - The book's placement-B evidence (put-backs to L3:a) disappears (H_AB and H_BB: book {}).
  - The spice still separates by placement (A → L4, B → L3).
  - The bowl gains L2 counts, but L2 is its reset place, so they do not discriminate.
  - The first observation no longer contains the book (L3:a) or the mug (L4:a).
- **Headline change.** Before (declared): "WHERE evidence separates by placement preference." Now (calibrated): "it separates for the spice; the book's placement-B preference cannot be observed from the two fixed poses, and the reference accumulator pays for that."
  - [interpretation] Some preferences cannot be learned from fixed viewpoints.
  - Choosing the viewpoint (active observation) would be a new action, outside the approved action space. This is flagged only; nothing was proposed or built.
- Caveats:
  1. The 12/12 cross-tier agreement holds because T1 and the embodied observer share the same seg-px gate τ = 50. It validates T1 as a surrogate of the T2 observer, not of a real detector.
  2. L3:a = 39 px against τ = 50 is borderline, so the book result is τ-sensitive. [missing evidence: τ sweep]
  3. The calibration used seeds 100–101, privileged segmentation, and the resident proxy away (no human occlusion).
  4. It is specific to Shelf3D+. PrplLab3D has no calibrated T1 (its observer is privileged).
- Implementation options (awaiting go):
  1. **Binding-level (recommended).**
     - Add `[observation] slot_coverage = "shelf3d_plus_p2_coverage.json"` to `shelf3d_plus_p2.toml`.
     - Make `SymbolicObserver(binding)` load it by default. The current default at `hh2/episode.py:36` is declared.
     - Bindings without a calibration must state `declared` explicitly, or construction fails.
     - Scripts get `--coverage` default `calibrated`; `declared` is kept only to reproduce v1.
     - Tests: the default tier label, and that PrplLab3D does not silently inherit the Shelf3D+ calibration.
     - Acceptance: G3_v2 and G4_v2 reproduce byte-identically under the new default.
  2. Flip only the argparse defaults (`run_series.py:32`, `run_meter.py:99`). This leaves the `episode.py` default declared, so new code could silently use it.
  - After either option: regenerate fig6 and deck slides 9, 10 and 13 from G3_v2. Suggest batching this with (c) and the Phase I review so the deck is rendered once.

## Update 2026-12-03 (later): Ruby go — option 1 implemented + reaction-variant sensitivity
**Implementation [verified]** (app `w11-learner-ready` `31d14f2`, analysis `942001c`):
- Changes:
  - `[observation] slot_coverage` in the binding: Shelf3D+ points to the calibration file; PrplLab3D states `"declared"` explicitly.
  - `SymbolicObserver(binding)` reads it and raises if the binding states nothing, if the calibration does not match the binding's slots, or if the Shelf3D+ file is applied to PrplLab3D.
  - Scripts default to `--coverage calibrated`.
- Acceptance checks:
  - G3_v2 `series.json` and G4_v2 `meter_rows.jsonl` / `meter_summary.json` reproduce **byte-identically** under the new default.
  - `--coverage declared` reproduces G3/G4 v1 exactly; the only difference is the added `coverage` provenance key, which the v1 outputs predate.
  - pytest 277/277 (`experiments/P2/G6/pytest_full_31d14f2.txt`, +4 tests).

**Reaction variant.** `Resident(cleanup_reaction="search"|"trust")`. Default `search` = v1. With `trust`, when self-cleanup finds the object missing at the remembered placement, the resident believes it is at θ[0] and stops; a later acquire may still search. `paired()` refuses Never/π pairs built from different resident models.

**Result.** G4 setup: T1, calibrated coverage, 80 matched scenarios per policy. Output: `experiments/P2/G4_reaction_trust/` (`meter_summary.json` + `decomposition.json`).

| policy | ΔE_H s: search → trust | ΔM_h: search → trust |
|---|---|---|
| Never (control) | 0 → 0 (identical, C_H 3.3, M_h 0.119) | 0 → 0 |
| Immediate | −26.5 → −14.0 | +0.058 → **−0.029** |
| WaitK | −18.1 → −9.5 | +0.049 → **−0.006** |
| OracleRelease (privileged) | −7.4 → **+3.3** (= bound C_H(Never)) | +0.088 → +0.038 |

Completion is never worse than Never (0/240) and there are 0 leaks. TimeModel sensitivity: WaitK ΔE_H stays negative under trust in all 6 variants (−6.5 … −14.9 s).

**Decomposition [verified, `decomposition.json`].** Mean seconds an object is released and off-θ:
- Oracle: book 14.9, mug 12.6 and spice 23.9 are identical under both reactions. The bowl goes from 540 to 1499 s.
- All 39/39 oracle bowl placements are unacceptable, because the bowl's Θ = {L2} and the robot's destinations are {L4, L3}.
- Immediate: book 335 → 780 and spice 293 → 563. Its WHERE-blind default L4 is unacceptable for 27/57 book and 29/53 spice placements.

**Reading.**
- [verified at T1] Under eq. 1 the oracle's effort sign flips with the reaction model. "A correct intervention saves no eq.-1 seconds" is a property of the *search* resident, not of eq. 1 alone. With a trusting resident the oracle reaches the upper bound C_H(Never).
- [verified] The reaction model decides on which axis the robot's WHERE errors appear:
  - A *search* resident finds and repairs them. The cost shows in C_H (find/recover), and burden gets repaired.
  - A *trust* resident leaves them in place. The cost shows in M_h, and Immediate/WaitK then *increase* burden relative to Never.
- [interpretation] Neither ΔE_H nor M_h ranks policies independently of how the resident reacts to a missing object. That supports reporting the pair with no scalar, and it makes the reaction model an explicit human parameter (or an uncertainty) for any learner study.
- [verified confounder] The privileged oracle is WHEN-privileged but not capability-aware: it moves the bowl although no robot destination is acceptable for it. Under trust, its entire burden loss relative to search comes from the bowl.
- [missing evidence] Which reaction, or mixture of reactions, real residents show. `trust` is a declared, binary variant with no human data behind it.

**Proposals (not implemented; changes a baseline or a household dimension → Ruby):**
- (i) A capability-aware privileged reference: an oracle that moves only objects that have an acceptable robot destination.
- (ii) Make the reaction model a household dimension, or a source of uncertainty, in the learner-study design.
- (iii) Change the slide 9 message to "the sign of a correct intervention under eq. 1 depends on how the resident reacts to a missing object; the reaction decides whether robot WHERE errors cost effort or burden".

## Update 2026-12-03 (later): capability-aware oracle (Ruby go) + slide 9 message (Ruby go)
**Implementation [verified]:** `OracleRelease-capable` (app `7f9372e`). It is the same privileged release timing as `OracleRelease`, but it moves a released object only when one of the robot's destinations is acceptable for it; otherwise it leaves the object. `OracleRelease` itself is unchanged.
- `run_meter.py` and `analyze_reaction.py` take `--policies`. The default set is unchanged, and G4_v2 still reproduces byte-identically.
- The rows for the original 4 policies equal G4_v2 (search) and G4_reaction_trust (trust).
- One new test: placements are always acceptable and the bowl is never moved, whereas `OracleRelease` does move the bowl.

**Result** (`experiments/P2/G4_oracle_capable/{search,trust}` + `decomposition.json`; T1, calibrated coverage, 80 matched scenarios):

| policy | ΔE_H s: search / trust | ΔM_h: search / trust | sign pattern (ΔE / ΔM) |
|---|---|---|---|
| OracleRelease | −7.4 / +3.3 | +0.088 / +0.038 | search 9 +/+, 52 −/+, 19 0/+ · trust 12 +/+, 13 +/−, 43 0/+, 12 0/− |
| OracleRelease-capable | **−2.5 / +3.3** | **+0.089 / +0.089** | search 18 +/+, 43 −/+, 19 0/+ · trust 25 +/+, 55 0/+ |

- [verified] Once infeasible moves are removed, the burden benefit no longer depends on the reaction model (+0.089 under both). Under trust, the capable oracle never increases effort and reduces burden in all 80 scenarios.
- [verified] Under search, its whole remaining effort cost is verification search: find 5.8 s per episode, with 0 retrieve and 0 recover. In other words, the only eq.-1 cost of a correct and feasible intervention is that an unaware resident does not know the robot acted.
- Future B under search: −3.8 → +5.2 s. The original oracle's bowl moves had been hiding the saved clearing.
- [hypothesis, untested] The existing `awareness="informed"` mode would remove that search cost. INFORM as a robot action is outside the approved action space (D6 placeholder).

**Deck:** slide 9 now carries the reaction message with figR (`figures/figR_reaction_sensitivity.png`); figM moved to a backup slide. Slides 10 and 13 updated to the approved decisions: fig6 from G3_v2, and slide 13 lists what was decided and what is open. The storyboard and speaker notes are updated.

## Update 2026-12-03 (later): §6c decided, reaction model deferred
- Ruby: the reaction model (search vs trust) is decided within the learner-study design, not now.
- Ruby: WHEN censoring is part of the problem definition. Written up as formulation addendum F1 (`docs/2026-12-03_formulation-addendum-F1_when-censoring.md`):
  - MOVE right-censors τ;
  - exploration happens through WAIT/MOVE, with no new action;
  - R1: censored intervals are data;
  - R2: report censored vs resolved intervals;
  - R3: report outcomes per episode index (operationalisation proposed).
- [verified, code] The reference accumulator's `p_return` drops censored intervals (complete-case). This is now a documented limitation of the reference counts; the G3 results are unchanged.
- Deck slide 13 updated.
