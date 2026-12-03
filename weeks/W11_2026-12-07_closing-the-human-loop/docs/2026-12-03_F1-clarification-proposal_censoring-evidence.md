# F1 clarification — PROPOSED (not approved; Ruby decision)
2026-12-03 · Phase III WP4 · Approved source unchanged: `docs/2026-12-03_formulation-addendum-F1_when-censoring.md`.
Why: the WP4 ledger shows that under partial observation, not every interval ended by a robot MOVE or by the episode end yields a valid right-censored pair (min(τ_i, m_i), 1[τ_i ≤ m_i]). R1 ("censored intervals are data") needs evidence that τ_i > m_i.

Proposed wording (additive, no new action, no new objective):
- **C1 Origin.** τ_i is measured from the parked start s_i. A resident's presence at the workspace without an observed interaction with o neither resolves nor restarts interval i.
- **C2 Valid right-censoring.** A MOVE at m_i yields "τ_i > m_i − s_i" only if o was observed on the workspace at every robot observation in [s_i, m_i] under a declared coverage assumption (`confirmed`). Otherwise the interval is **interval-censored or missing**, not right-censored.
- **C3 Unobserved ≠ negative.** An interval whose object or workspace became unobserved is `unresolved` (missing or interval-censored), never "no return". An episode end with o confirmed on the workspace is administrative right-censoring at the last confirming observation.
- **C4 Event-time resolution.** An observed return or put-back is interval-censored in (t_prev, t_obs] by the observation schedule. A learner using point times must state that approximation.
- **R2 (extended).** Report per household: observed return / put-back / confirmed robot-censored / unconfirmed / administrative / unresolved / possible-event counts.

Not proposed: any estimator, any change to WAIT/MOVE, eq. 1–7, or the evaluation partition.
