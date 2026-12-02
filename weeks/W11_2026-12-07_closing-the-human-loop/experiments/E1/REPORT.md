# E1 REPORT — information ablation (gate G3, primary) | dev 07:43–08:02, held-out 07:59–08:36 EST, 2026-12-02 | overnight delegation, $0
Spec `sessions/2026-12-02_spec_e1-information-ablation.md` (frozen and pushed before any E1 run). Code `homeostasis w11-integration`: policies / cases / runner `a28c35e`, analysis `analyze_e1.py` pushed in `d5dd2fb` **before** the held-out launch; held-out ran on `0f018eb` (regression 30/30 = frozen E0 on that HEAD). Distribution `e1_eval_v1` (`E0/eval_distribution_proposal.md`). Runs: dev 806 + held-out 1300, 0 failures (`manifest_*.json`); raw runs archived `archives/*.tar.gz` (sha256 in `ARCHIVES.json`). Results `results_{dev,heldout}/e1_results.json`; figures `viz/V9_E1_ablation_{heldout,dev}.png`.
**Tier.** T2-embodied, decision = visibility_filtered (privileged gating, **not perception**), MOVE planning privileged, H0 (θ = L4 = WHERE: declared true-WHERE condition), Unaware scripted resident. E = privileged commitment reference, never a contender. No tuning: every grid point is reported.
## Held-out results (50 cases = seeds 10–19 × 5 families) [verified]
**Integrity.** One intention sha per case (50/50 across 26 policies); history problems 0; robot-side writes 0. Dev leakage control: Pause-away ↔ Away-Release pairs 100/100 identical actions before divergence.
**Constrained fronts** (min total Mess over a condition's grid with total AccessFailures ≤ b; Never ∈ every set):
| AF budget b | A clock | B + human now | C object history | D + human history | E privileged |
|---|---|---|---|---|---|
| 0 | 112 | 127 | 166 (= Never) | 166 | **0** |
| 2 | 112 | 127 | 166 | 164 | 0 |
| 6 | 112 | 113 | 166 | 144 | 0 |
| 7 | 112 | **65** | 166 | 92 | 0 |
| 10 | 93 | 55 | 155 | **55** | 0 |
| 15 | 58 | 55 | 111 | 55 | 0 |
| 20 | **20** | 55 | **0** (Immediate) | 55 | 0 |
**Paired contrasts at matched k** (mean per case, 95% bootstrap CI):
- **D_k − C_k (human history):** AF −0.20 / −0.26 / −0.20 / −0.18 / −0.14 for k = 1 / 2 / 3 / 4 / 6, every CI excluding 0. Searches −0.28 to −0.60. **Mess +0.18 to +1.10** (CIs exclude 0).
- **B_k − A_k (current human obs):** AF −0.08 to −0.20 (k ≤ 8); Mess +0.18 to +0.70.
**By family (D2 − C2 per case):**
| Family | AF | Mess | Reading |
|---|---|---|---|
| Pause-visible | **−1.0** | +1.0 | C2 10 AF → D2 0: every premature MOVE removed |
| Pause-away | −0.3 | +1.0 | small gain |
| Away-Release | 0 | +0.2 | negative control: no gain |
| S-Finish | 0 | +0.8 | cost only |
| Finish-linger | 0 | **+2.2** | misleading cue: visible but done |
Dev (31 cases) shows the same signs in every family.
**Execution.** 929 MOVEs: 929 plan_completed + placement; **855 full-MOVE**. All 74 non-full-MOVEs are on env seed 19 (`selective_strict`: placed correctly, post-release retreat reverted — the known G0 retreat concern). Household outcomes are unaffected.
## Hypotheses (spec)
- **H-a (human history buys fewer AF at equal Mess): supported only for visible pauses**, and not "at equal Mess": the gain is bought with Mess, mostly lost in linger, where the visible human is already done.
- **H-b (object history suffices): rejected** on this distribution for AF budgets 2–19 (D ≤ C on the front, e.g. AF ≤ 10: 55 vs 155). **Supported** at the extremes (AF 0: both = Never; AF 20: Immediate reaches Mess 0, D cannot).
- **H-c (clock ≈ dwell): confounded.** Clock-only A gives the lowest public Mess at every AF budget ≤ 6 (at b = 6: A 112, B 113, C 166, D 144; at b = 0: A 112, B 127, C = D = 166). Every scripted episode starts its activity at tick 0, so "clock" = time since the activity began. [interpretation] This does not transfer to homes with variable start times; a fair clock condition needs randomized activity onsets (not run).
- **H-d (irreducible residual): supported.** At AF 0 the best public policy leaves Mess 112 vs 0 for the privileged reference. E itself still costs 50 searches (one per MOVE: the Unaware cost from E0/E3).
## What this does and does not establish
- [verified, this benchmark] Human observation history carries decision value **only where the hidden commitment shows in visible behaviour** (Pause-visible). There it removes all premature MOVEs. Where behaviour misleads (linger) or hides the commitment (Away-Release), it costs Mess or buys nothing.
- [not established] Population rates (5 families uniform; scripted durations); WHERE ≠ L4; aware residents; sensor-grounded objects in E1 (vf tier); learned or richer policies (one threshold template per condition).
- [confounder] Matched grids are equal in size but not in meaning across A/B (clock k) and C/D (dwell k); the fronts compare achievable sets, not single tuned policies.
## Robust arm: weak / noisy human cue (400 runs, 0 failures; `results_heldout/robust_results.json`) [verified]
- **Detector generalises to unseen layouts.** On held-out env seeds 10–19 (A5 calibration used seeds 200–219), sg_human human values = vf on the same state: **10 740/10 740** zone-ticks. Every sg_human run makes the same moves as vf (200/200).
- **Occluded desk ⇒ human history is worth nothing.** D2+occluder reproduces C2 exactly (AF 20, Mess 40, searches 68); D4+occluder reproduces C4 exactly (AF 15, Mess 111, searches 45). The lost advantage sits in Pause-visible (D2: +10 AF). C policies (no human channel) are unchanged, 100/100.
- [interpretation] The value of the human channel is conditional on *seeing* the human. Because the policy reads `unobserved` as `absent`, an occluded resident silently turns a history-aware policy into an object-only one.
## E1 v1.1 onset control (`e1_eval_v2_onset`; fresh held-out seeds 20–29; spec `sessions/2026-12-02_spec_e1-onset-control.md`, pushed before running) [verified]
- 1300 runs, 0 failures, one intention sha per case, leakage 0. Results `results_heldout_onset/e1_results.json`; figure `viz/V9_E1_ablation_heldout_onset.png`.
- **Predeclared readout** (min Mess at AF ≤ b): b = 0: A = B = C = D = 157 · b = 2: A 157, **B 115**, C 157, D 157 · b = 6: A 100, **B 84**, C 157, D 123 · b = 10: A 100, B 55, C 154, D 55.
- **Clock-artefact hypothesis: partially supported.** A's advantage vanishes at b ≤ 2 (v1: 112 vs 166). At b = 6 the clock still beats C and D: bounded onsets (0–6) leave elapsed-time information. Clock + current human obs (B) becomes the best public condition at low budgets.
- **Human history replicates on fresh seeds:** D_k − C_k AF −0.08 … −0.24 (CIs exclude 0), Mess +0.06 … +1.10; Pause-visible AF −1.0 per case; linger +1.9 Mess.
- **Execution:** 1003 MOVEs; **87 not placed, all on env seed 25** (`collision_reverted`, plan executed). These are matched across conditions. A labelled post-hoc sensitivity excluding seed 25 (`posthoc_excl_seed25.json`) gives the same pattern (b = 2: A = C = D = 143; b = 6: B 76 < A 87 < D 110 < C 143).

## Mentor Lens
1 **CONCERN** (H0 only, scripted onsets drive the clock confound, one object) · 2 **PASS** (`view()` restriction + tests; E labelled; vf tier stated) · 3 **NA** (privileged planning) · 4 **PASS** (one template, equal grids, no tuning) · 5 **PASS** · **6 PASS**: matched intentions, dev → held-out replication, negative control (Away-Release) and the privileged ceiling; unfavourable results (Mess cost, clock confound) reported · 7 **PASS** (the W11 question) · 8 **PASS** ("watching the resident only helps when what they are doing shows whether they are done").
