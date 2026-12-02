# Spec · E1 Information ablation (gate G3, primary) · v1.0 · 2026-12-02 (EST) · FROZEN before any E1 run, under Ruby's overnight delegation
Parents: detailed_plan §9 (E1, approved D6), E0 frozen (`w11-e0-frozen = 14dd32f`), distribution `E0/eval_distribution_proposal.md` (`e1_eval_v1`).
**Question.** In the frozen Shelf3D+ household (H0, declared true WHERE = L4 = θ, Unaware), how does each added public information source change the set of achievable outcome vectors of WAIT/MOVE timing? Is any gain carried by legitimate public evidence?
**Why.** E0: MOVE on a PARKED object is harmful (access failure + search); MOVE after release is a trade-off (−transport, +search, −Mess). Timing information can only buy fewer premature MOVEs at a Mess cost. Hidden commitment is recoverable from history only partly (Bayes 0.61–0.97 at ticks 4–9).
## Conditions (one template, matched grid size 6 for A–D; `experiments/w11/e1/e1_policies.py`)
MOVE(cube1 → L4) at t iff cube1 detected at DESK_FLOOR now ∧ gate ∧ timer ≥ k. `not detected` includes `unobserved`.
| Cond | Information | Timer / gate | k grid |
|---|---|---|---|
| A | current object obs + clock | timer = t | 4 5 6 8 10 12 |
| B | A + current human obs | timer = t; gate: human not detected at DESK now | 4 5 6 8 10 12 |
| C | object obs history | consecutive obs with cube1 at DESK_FLOOR | 1 2 3 4 6 8 |
| D | object + human obs history | consecutive obs with cube1 at DESK_FLOOR ∧ human not at DESK | 1 2 3 4 6 8 |
| E | **privileged** (true commitment, labelled `privileged_commitment_diagnostic`) | gate: cube1 RELEASED | 1 |
Baselines: Never; Immediate ≡ C1. Restriction enforced in code (`view`) and tested (`tests/test_e1_policies.py`: perturbing forbidden fields never changes an action).
## Runs (embodied T2; vf decision tier; planning privileged; resumable runner `run_e1.py`)
- **dev**: 31 H0 E0 grid cases (env seed 0) × 26 policies = 806. Pipeline check + dev replication only. **No selection, no tuning** (see Analysis).
- **heldout** (`e1_eval_v1`): seeds 10–19 × 5 families = 50 cases × 26 policies = 1300. Run once after this spec, the analysis script and the dev check are pushed.
- **robust** (weak/noisy human cue): held-out cases × {C2, C4, D2, D4} × {sg_human, sg_human+occluder_desk} = 400 (only if A5 Stage 3 passes).
- Budget: ≤ 3000 rollouts, ≤ 2.5 h wall, 8 jobs. Runtime pilot = first dev block.
## Analysis (predeclared; `experiments/w11/e1/analyze_e1.py`, pushed before held-out)
1. **Outcome vectors** per policy: A4 at G = 4 (SR_G pooled hits/(hits+misses), Mess ticks, AccessFailures, Moves) + effort components (search inspections, transports, task trips, resumption delay, self-cleanup actions). No scalar.
2. **Constrained fronts (primary):** for each condition X and each AccessFailure budget b, M_X(b) = min total Mess over X's grid points with total AF ≤ b. Value of information = M_C(b) − M_D(b) (human history), M_A(b) − M_B(b) (current human obs), M_A(b) − M_C(b) (object history), M_D(b) − M_E (residual to privileged).
3. **Paired contrasts at matched k** (case-level differences on identical intentions): D_k − C_k (k ∈ C grid); B_k − A_k; mean difference per component with paired bootstrap 95% CI (10 000 resamples, rng seed 0) and sign counts (better / worse / equal cases).
4. **Subgroups:** per family. Pause-visible = informative human cue; linger = misleading cue (visible but released); Pause-away / Away-Release = genuinely indistinguishable before the return (negative control for the public conditions); S-Finish = no cue needed.
5. **Leakage control:** on the 4 declared Pause-away ↔ Away-Release dev pairs, every public policy acts identically before divergence.
6. **MOVE execution:** completion / placement / full-MOVE per MOVE, reported separately (env seeds 10–19 are new).
## Competing hypotheses (none presumed)
H-a human history buys fewer AF at equal Mess (Pause-visible) · H-b object history suffices (D's waiting in linger costs Mess; visible pauses a minority) · H-c clock ≈ dwell (scripted start at tick 0, bounded durations) · H-d irreducible: Pause-away/Away-Release gap to E remains for all public conditions.
## Mentor Lens (pre)
1 Assumptions: one object, H0 only, u = 2, deterministic resident, Unaware, AWAY = blind. 2 Provenance: A–D read only `view(history)`; E reads `behavior.committed` through a labelled callback; evaluator reads truth. 5 Minimal: simplest threshold template, equal grids. 6 Causal: matched intentions; Never / Immediate baselines; indistinguishable-pair control; privileged reference as ceiling, never a contender. 7 Relevance: the W11 question "does human history carry decision value". Simpler alternative: E1 offline on E0 Never histories (first-MOVE tick only); rejected as primary because later MOVEs and resident reactions need the embodied loop; used as a sanity check.
## Stop
Held-out seed touched before this spec + `analyze_e1.py` are pushed; any change to policies, grids, distribution or analysis after held-out outcomes are seen (→ new version, fresh data); leakage control fails; run failure rate > 5%.
