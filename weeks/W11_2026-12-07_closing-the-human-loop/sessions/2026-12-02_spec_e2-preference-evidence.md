# Spec · E2 preference evidence (target) · v1.0 · 2026-12-02 (EST) · overnight delegation · written before running
**Question (plan H3).** Which public evidence identifies a household's hidden placement θ, and when do the approved estimators fail?
**Estimators** (plan §9): convention (WHERE = L4) · remember-initial · frequency (most-observed placement, DESK_FLOOR included) · return-event (destination of the last observed put-back onto a shelf layer; fallback = convention). θ is used only for scoring.
**Evidence levels (never mixed).**
- **(a) Offline replay** on *embodied* E0 public histories: Never, Unaware, H0 (31), H2/H3/H4 (8 each). Window = the observation phase (ticks < 8) for H2–H4; the full Never history for H0 (no observation phase, labelled).
- **(b) Abstract T1 sweep** with a declared generator:
  - Per activity: fetch → held 2 ticks → DESK_FLOOR for `dwell` ticks → put back to θ with probability `r_return`, else left at DESK_FLOOR.
  - Each tick is observed with probability `o_obs`. θ is uniform over L2/L3/L4; init = θ with probability 0.5.
  - Grid: o ∈ {1, 0.5, 0.2} × r ∈ {0, 0.5, 1} × dwell ∈ {1, 4, 8} × activities ∈ {1, 3}; 300 households per cell; rng seed 0.
- **(c) Embodied consequence of a wrong WHERE:** E0 contender runs H2 (θ = L3, MOVE → L4) vs H4 (θ = L4), per awareness condition.
**Predictions (declared now).** Frequency is wrong when dwell is large and returns are rare (active use dominates). Return-event is near 1 when returns exist and are observed, and falls to the convention rate (≈ 1/3) when r = 0. Remember-initial ≈ 0.5 + (observed init = θ share) and is independent of returns. Convention = 1/3. In (a): return-event = 1.0 on H2/H3/H4 (put-back observed); remember-initial 0.5 on the H2/H4 pair. In (c): MOVE to L4 in H2 leaves Mess or triggers corrective relocation when the resident knows.
**Not claimed.** Embodied placement to any WHERE ≠ L4 (only L4 is verified); a learned estimator; realism of the generator.
**Mentor Lens.** 1: one object, three layers, a deterministic put-back habit. 2: estimators read only public sequences. 6: the regime grid includes cells where frequency should work (dwell 1, r 1), so it is not built to make frequency fail. 7: personalization (WHERE) without leaking θ through initialization (H4 control).
