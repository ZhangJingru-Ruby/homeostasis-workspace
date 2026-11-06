# Gate 2B — NoOp vs RandomOnPutdown, 100 matched MiniWorld-v0 households

Protocol frozen before running: MiniWorld-v0 defaults (14 d, 7 observation,
dt 15 min, G 60 min, feedback 0), household seeds 100–199, RandomOnPutdown
method seed = household seed (stream `random-on-putdown:<seed>`), household
bootstrap with 10,000 resamples, seed 20261018. One run; no seed excluded, no
parameter changed, no rerun with other settings. Provenance (git commit,
uncommitted files, versions) is in `config.json`.

## Validation

All 11 integrity checks pass (`checks.json`): matched households, intentions and
observation phase; method RNG independent of household sampling; NoOp never
moves; every RandomOnPutdown move follows an eligible public put-down at the
same minute; methods import only the public API; opportunity outcomes sum to
the scored count, which equals the intervention-phase resident releases
outside theta; per-episode metrics match the evaluator ledger; aggregates
rebuild from `episodes.csv`; all 100 seeds present; in-process re-run and
re-bootstrap are identical. Two separate processes also produced byte-identical
`episodes.csv`, `summary.json`, `checks.json`. Full test suite: 760 passed.

## Observed results (n = 100 households; 95% household-bootstrap CI)

| Metric | NoOp | RandomOnPutdown | Paired diff (R − N) |
|---|---|---|---|
| Success Rate ↑ (pooled) | 0.0% (0 / 262) [0.0, 0.0] | 51.1% (139 / 272) [44.6, 57.7] | +51.1 pp [44.6, 57.7] |
| Accumulated Mess ↓ (object-h / deployment) | 38.7 (sd 24.0) [34.2, 43.5] | 112.1 (sd 17.8) [108.6, 115.6] | +73.4 [66.7, 79.9] |
| Access Failures ↓ (count / deployment) | 0.0 [0.0, 0.0] | 13.7 (sd 2.5) [13.3, 14.2] | +13.7 [13.3, 14.2] |
| Robot Moves ↓ (count / deployment) | 0.0 [0.0, 0.0] | 15.9 (sd 2.4) [15.4, 16.3] | +15.9 [15.4, 16.3] |

Scored opportunities: 283 for both methods (identical by construction:
resident-generated). Per household: 1–7 (median 3); none had zero, so no
per-episode SR was undefined and no bootstrap resample had an undefined SR.

| | NoOp | RandomOnPutdown |
|---|---|---|
| Hits / Misses | 0 / 262 | 139 / 133 |
| Censored | 17 (6.0% of 283) | 9 (3.2%) |
| Truncated | 4 (1.4%) | 2 (0.7%) |

## Answers

1. **Accidental tidy completions.** RandomOnPutdown hit 139 of 272 resolved
   opportunities (51.1%, CI 44.6–57.7).
2. **Access failures from indiscriminate moves.** 1,374 total (13.7 per
   deployment): 566 resumption failures — exactly the 566 intervention-phase
   PARK put-downs whose resumption fell before the horizon, i.e. every one —
   and 808 fresh-access failures. NoOp had 0.
3. **Mess from robot-created displacement.** 8,976 of RandomOnPutdown's
   11,210 object-hours (80.1%). It displaced the book 733 times — every one of
   the 733 intervention releases *into* theta. The remaining 2,234 h come from
   resident releases outside theta (missed or not yet tidied). Attribution is
   an evaluator-side diagnostic computed in the script (sums verified equal to
   the official mess per episode), not an official metric.
4. **Missed opportunities.** NoOp missed 262 (every scored opportunity that
   was not censored or truncated) vs 133 for RandomOnPutdown.
5. **Households where random has less mess.** 4 of 100 (seeds 103, 150, 178,
   185): each had 4–6 opportunities, all of which NoOp missed, and
   RandomOnPutdown hit 2–4 of them. Random was higher in the other 96.
6. **By true preference** (evaluator-only; desk 37, under-bed 36, shelf 27
   households). RandomOnPutdown SR 49.5% / 50.5% / 53.8% with overlapping CIs
   (half-widths ±9.5–13 pp); mean mess, failures and moves overlap too. NoOp SR is 0
   in every group; NoOp mess 37.1 / 37.2 / 43.0 h (overlapping CIs).
7. **Censoring and truncation.** NoOp 17 censored (6.0%) and 4 truncated
   (1.4%); RandomOnPutdown 9 (3.2%) and 2 (0.7%).
8. **Extreme deployments.** No metric is dominated by a few. The top 10
   deployments contribute 22.9% of NoOp's mess (max 122 h, median 38.3 h —
   right-skewed but broad) and 12–13% of each RandomOnPutdown total.

## Simulator design consequences (expected from the rules, not discoveries)

* RandomOnPutdown acts at the release instant, before any resident access can
  censor, and theta is one of the two alternatives to an out-of-theta release
  placement, so its SR is ~1/2 by construction. It is a coin flip, not skill.
* Its censored cases (9) are wrong-place moves later picked up within G.
* Every resumption fails because it always moves a parked book away from the
  remembered place; fresh accesses fail whenever the book is in neither
  memory nor theta. Hence 0 failures for NoOp is structural (no robot, memory
  always correct), as tested in Gate 1.
* About 70% of releases land in theta (`p_release_at_theta` = 0.70), so most
  RandomOnPutdown moves displace an already-tidy book; displaced books stay out
  until the next session (hours), which is why its mess is mostly self-made.
  Displacements never open scored opportunities (Gate 1 rule A), so this cost
  appears in Mess and Failures, not in SR.
* Symmetric generator (uniform theta, uniform pause placements, symmetric
  release distribution) predicts no difference across theta; none is seen.
* NoOp mess is driven by how many out-of-theta releases a household has and
  how long until the next session; households with 6–7 such releases form its
  upper tail.

## Statistical uncertainty

Percentile household-bootstrap CIs, paired across methods. Per-theta groups are
small (27–37), so their CIs are wide; similar point values there are not
evidence of equality. NoOp's failure and move intervals are degenerate [0, 0]
because every value is 0. SR CIs use pooled hits/misses per resample, never
averaged per-episode SRs. The intervals describe variability under this toy
generator and this method-randomness protocol only.

## What the results show, and what they do not

* The four metrics separate the two methods' consequences in different
  directions: NoOp is worst on SR, RandomOnPutdown is worst on Mess, Failures
  and Moves. No single metric ranks them, and no scalar score is formed here.
* SR alone would rank RandomOnPutdown above NoOp; Mess and Access Failures
  show the cost of that. Reading SR without the other three metrics would
  mislead.

Not supported by these results:

* That preference learning, activity-status reasoning, or any sophisticated
  method is necessary or would help. These are deliberately weak methods; a
  stronger method has not been tested.
* Anything about real households, other parameter settings, or other seeds.
* How much room exists above these baselines (no Oracle has been run).

## Remaining validity concerns

* RandomOnPutdown's ~50% SR is a property of three placements and immediate
  action; with more legal placements it would fall. SR comparisons across
  configurations need this in mind.
* Censored is only 3–6%, so the censoring path has few samples.
* The mess-origin split depends on the script's attribution rule (robot
  moving a RELEASED book out of theta starts a robot-origin interval; a
  resident pick-up or arrival in theta ends it). It is a diagnostic, not part
  of the formulation.
* Check 2 (method RNG independence) re-ran only 5 seeds with an alternative
  method seed; the remaining evidence is structural (separate RNG streams).
