# Formulation addendum F1 (2026-12-03): the robot's own actions censor WHEN evidence
**Status:** approved by Ruby (Work chat, 2026-12-03; P2 REPORT §6c).
- **Extends:** the canonical formulation, i.e. W07 `weeks/W07_*/docs/2026-11-06_MEDOC.md` §2C, eq. 6–7, and the STATE.md Q.
- **Does not change:** W07 eq. 1–7, the action space (WAIT / MOVE(o, ℓ)), the public/private boundary, or the no-scalar rule.
- **Source of the finding:** `experiments/P2/REPORT.md` (G3), `experiments/P2/G3_v2`.

## 1. Statement
**Setting.**
- One household h, repeated episodes e = 1, 2, … .
- The robot's memory persists across episodes and is isolated per household.
- The robot decides from public history H_t only.

**A parked interval** i opens when object o is seen resting on the workspace while the resident is not detected there. Its start time is s_i, and it is visible in public history.
- **τ_i** (private) is the elapsed time until the resident next interacts with o (return to use it, or put it back), *under the continuation in which the robot does not touch o*. τ_i = ∞ if there is no interaction before T.
- **The household's WHEN model** is the distribution of τ (with its outcome type: return vs put-back), possibly conditioned on context visible in H_t.

**Censoring.** If the robot executes MOVE(o, ℓ) at elapsed time m_i, τ_i under the no-touch continuation can no longer be observed.
- At best the robot observes the right-censored pair (min(τ_i, m_i), 1[τ_i ≤ m_i]), together with T-censoring at the end of the episode.
- Whatever the robot observes after the MOVE is a *different* event, for example the resident retrieving o from ℓ:
  - its occurrence depends on the resident's reaction model and on the robot's observation coverage;
  - its timing includes search time.
  - So it is not a sample of τ_i. [interpretation]

**Consequence for the problem class.** The data the robot can learn WHEN from, D_e = {(min(τ_i, m_i, T), type_i)}, depends on the robot's own past decisions. The learning problem therefore includes an **exploration–exploitation trade-off**, carried by the existing actions:
- **WAIT** keeps the interval uncensored. It yields WHEN evidence, at the cost of current exposure (M_h).
- **MOVE** can reduce burden now. It censors the evidence, and it risks ΔE_H < 0 if τ_i < ∞ (the resident still needed the object).
- **No new action is introduced.** Information is gathered by WAITing, or by acting later.

## 2. What this obliges (definition-level requirements)
- **R1. Censored intervals are data, not "no return".** A learner or belief must use a MOVE-censored interval as the information "τ > m". It must not drop the interval, and must not count it as a no-return.
  - [verified, code] The reference accumulator's `HouseholdBelief.p_return` currently excludes `censored_robot` intervals (complete-case).
  - That is unbiased only if censoring is independent of τ. Robot MOVEs are chosen from the same history, so independence is not guaranteed. [interpretation]
  - The accumulator stays a reference (G3 results unchanged), and the limitation is now explicit.
- **R2. Information exposure is reported.** Every series result reports, per household, the resolved vs censored WHEN intervals per episode alongside (ΔE_H, M_h). G3 already does this (fig6, bottom row): under BeliefRef-observe2, censored counts reach 4–12 per household by e5 [verified].
- **R3. Learning is evaluated over the whole experience.** In repeated-episode studies, outcomes are reported per episode index from e = 1, so the cost of exploring is visible. They are still reported as a pair, never as a scalar, and never only at convergence. [proposed operationalisation; detailed protocol belongs to the learner-study design]

## 3. Scope and open points
- The observe-first schedule (WAIT in e0–e1, `BeliefRef-observe2`) is one hand-set heuristic, not a chosen exploration method. The learner algorithm is still not selected (GO §16).
- **Deferred to the learner-study design (Ruby 2026-12-03):**
  - whether the resident's reaction model (search vs trust) is a household dimension, which changes how informative post-MOVE observations are;
  - the exploration method;
  - estimators for censored WHEN data (for example, survival-style).
- [missing evidence] There is no literature check on policy-dependent, censored feedback in household or assistive robotics, so no novelty claim yet. The related textbook notions are right-censoring (survival analysis) and exploration under policy-dependent feedback (bandits, RL).

## 4. Mentor Lens (formulation change)
- 1 General case — **CONCERN**: censoring counts were measured at T1 only (G3/G3_v2), in 4 scripted households with one heuristic schedule. The claim is a structural property of WAIT/MOVE plus public history, not an empirical rate.
- 6 Causal validity — **PASS**: censoring follows from the action semantics (MOVE removes the object from the counterfactual no-touch trajectory), not from a fitted model.
- 7 Science relevance — **PASS**: it makes WHEN learning non-trivial in exactly the way a learner must handle.
- 8 One sentence — "Once the robot puts something away, it can no longer find out whether the resident would have come back for it, so a robot that learns WHEN has to choose when to find out."
