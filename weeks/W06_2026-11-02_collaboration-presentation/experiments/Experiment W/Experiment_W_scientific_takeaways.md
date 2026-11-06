# Experiment W | Scientific interpretation and follow-up (Oct 31, 2026)

Data: `WHEN_SUFFICIENCY_REPORT.md`, `FROZEN_PROTOCOL.md`, and 31,500 rows of `per_household.csv`. The results below are from corrected v2 only. Derived values are in `experiment_w_derived_diagnostics.csv`.

## Confirmed mechanism

At G=60, Wait60 is anchored to the last public put-down, while a release can be immediate or occur silently after a pause. Wait60 scored **zero ordinary MISS** in all three regimes. Its remaining lost opportunities are overwhelmingly **PREEMPTED**, indicating moves before the later silent release. The number of silent releases more than 60 minutes after put-down rises R0→R1/R2 (271→745/777), almost in lockstep with preemptions (270→743/773). This is an aggregate correspondence, not a per-case causal proof.

Best tested fixed-wait SR (G=60): R0 94.1%, R1 84.5%, R2 84.0%. Privileged release-aware SR: 99.9%, 99.7%, 99.8%. The rise in gap is induced by the deliberately broadened pause distributions; it is not evidence yet that a public-history learner can close the gap.

## New per-household findings

- Wait60 access failures occur in 94.8%, 99.4%, 98.4% of households in R0, R1, R2 (7 intervention days), despite relatively high SR.
- Retrospectively choosing the best of 0/30/60/90/120-minute policies **separately for each household** raises pooled SR by only 0.20, 0.38, 0.43 percentage points respectively versus Wait60. This hindsight diagnostic uses final outcomes (not publicly deployable), optimizes SR only, and does not assess intervention-cost trade-offs. It suggests that merely assigning each household one fixed timeout from this grid is unlikely to close the privileged gap.
- Same-seed paired household bootstrap of (release-aware − Wait60) SR gap in percentage points: R0 ~[5.21, 6.51], R1 ~[14.17, 16.30], R2 ~[14.67, 16.86] (95% intervals, 10,000 resamples). The *additional* gap in R2 vs R1 is ~0.55 pp, bootstrap interval about [-0.95, 2.04]. The experiment does not establish an added effect from R2 household/context probabilities over the broader pauses of R1.

## Critical limitation

`PublicGap75` estimates the 75th percentile of next-pickup gaps (not the posterior of current PARKED/RELEASED status, nor expected intervention outcomes). It often waits longer than G, hence its poor SR is not evidence that public-history reasoning is impossible. Report's exploratory Brier improvement on the next-pickup task is small (R2: 0.1696 to 0.1654); it is not yet a direct test of release-state inferability. R2 alters context-dependent pause/abandon probabilities, **not household-specific pause duration laws**.

## Single decisive next experiment

On frozen R1/R2 distributions, create a public-only risk/decision audit: compare observable feature sets (elapsed since put-down; object; weekday/weekend; resident zone; household history) on **held-out households** to predict status or near-future access risk, using private labels only for offline supervised diagnostic training/evaluation. Measure calibration and the effect on downstream choices. If observable signal exists, evaluate a simple risk-aware WAIT/MOVE method on entirely unseen seeds against Wait60 and the privileged reference with matched scenarios and the same four metrics. A high privileged oracle score by itself is not evidence of public learnability.

## Presentation guidance

**Greg:** Show why an apparently strong timer breaks: R0 74.6% of silent releases occur within 60m of put-down versus 28–30% in R1/R2; Wait60 SR drops 94→84%, while privileged timing remains ~100%. Label synthetic stress, and ask whether available history supports anticipating release/resumption.

**Tom/Yixuan:** Explicitly report zero Wait60 MISS, dominant PREEMPTED, failed PublicGap75 due to waits >G, and the still-unanswered observability gap. Do not claim R2 proves household-specific timing learning, or that privileged oracle superiority is publicly achievable.

## Provenance constraints

The run uses a new `experiment-w` source version (corrected v2, commit `2e66ec3`), 500 seeds 3000–3499 in each of 3 synthetic regimes × 3 scoring deadlines × 7 methods. The 31,500 rows are repeated policy/evaluation runs on matched households, not 31,500 independent households. The initial `x0=theta` remains, but all compared methods received true WHERE, isolating the timing question. The previous v1 carryover bug invalidates v1 outputs only; run validation of corrected v2 is documented, though a full regression suite was not run.
