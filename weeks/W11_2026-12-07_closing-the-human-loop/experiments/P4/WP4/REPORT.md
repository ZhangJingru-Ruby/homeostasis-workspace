# P4 WP4 receipt — sparse resident-initiated feedback (candidate protocol fb-v1)
Status EVIDENCE_READY. T1 symbolic, kitchen binding, dev seeds 140–159. ASK/INFORM stay deferred; no learner uses feedback.

## Recovered semantics [verified source]
W05 `Problem Formulation for Homeostasis at Home.md` App. A: CORRECTION (released object seen outside θ, p_corr, ≤1 per out-of-place episode), COMPLAINT (failed access, p_comp), GOOD_JOB (first sight after a **useful** robot move, p_good); feedback immediate. A4 (Oct 31) lists "optional sparse feedback" — no further protocol found [missing evidence]. GOOD_JOB's trigger is an evaluator usefulness label → not reusable.

## fb-v1 (versioned candidate, `hh2/feedback.py`)
Opportunities come ONLY from the resident's own experience: failed RESUME access + found where they did not leave it → `still_using`; witnessed MOVE of an object an unfinished activity needs → `leave_here`; found where they did not leave it outside / inside their Θ → `not_there`/`put_instead` (50/50) / `thanks` (WHERE of that destination only). Separate seeded stream; ≤1 per (object, kind) per episode; optional budget; delivery at the next robot epoch as typed public event `resident_feedback` (basis explicit), kept apart from implicit observation events (basis observed/inferred). Robot side: `FeedbackEvidence` reference records (scoped per message, linked to the robot's own latest MOVE of the object). Feedback time is not effort.

## Results (`wp4_aggregate.json`, 960 episodes = 4 households × 20 seeds × {Immediate, WaitK} × {unaware, witnessed} × 3 modes)
- none: 0 messages; occasional: 70–111 delivered per 80 episodes; budget1: ≤1 per episode (53–67 episodes with feedback).
- **0/960 episodes changed C_H or M_h** across feedback modes (generation never alters the resident's actions); history whitelist problems 0.
- Unaware residents mostly produce `still_using` (failed resume accesses); witnessing residents mostly `leave_here`.
- Example trace (V7): K_AA s140 — resident's resume access fails at 1043.7 s → `still_using` (bowl) → delivered 1080 s → evidence `when_hold[bowl] += 1`, linked to the robot's MOVE at 360 s; the implicit `relocated` event at 1080 s is separate.
- Bug found and fixed during WP5: across sessions the resident's "where I left it" fell back to S0, producing feedback with no robot involved; fixed (carried own belief at session start); Never deployments now produce 0 feedback.

## Tests
`tests/test_p4_human_loop.py`: no evaluator/robot-internal imports; no robot ⇒ no feedback; budget + delivery timing + history whitelist; no-feedback ≠ consent (evidence untouched); reproducible.

## Mentor Lens
2 Provenance PASS · 5 Minimal information PASS (sparse, scoped) · 6 Causal validity PASS (outcome-neutral, separate RNG) · 1 General case CONCERN (probabilities declared, not calibrated; message vocabulary authored) · 7 Relevance PASS (WHEN-content messages are exactly the censored-interval evidence F1 lacks).
