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
