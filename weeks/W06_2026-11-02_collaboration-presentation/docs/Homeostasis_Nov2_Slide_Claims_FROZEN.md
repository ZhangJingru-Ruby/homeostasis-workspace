# Homeostasis at Home | FROZEN presentation evidence

**Evidence cut:** 31 October 2026. **Meetings:** Greg Stein, 2 November 22:00; Tom Silver / Yixuan Huang, 22:30 (as scheduled).  
**Status:** Presentation-ready evidence selection, **not** proof of full source-code reproducibility or of real-household validity. No new experiments are authorized by this document.

## THE scientific story (retain this exact logical order)

1. **Problem.** Autonomous household tidying is a sequential intervention decision, not just a plausible-placement prediction. The robot observes public history but does not know household-specific resting preferences or whether an object remains committed to unfinished human activities.
2. **Why naive tidying can fail.** Fixed waiting can look excellent in timely-success metrics under one synthetic timing distribution while causing substantial resident disruption.
3. **What Experiment W resolved.** With known WHERE, R0 Wait60 reaches **94.1% SR**, versus **99.9%** for a private RELEASE-aware reactive reference. Under predeclared longer pause distributions (R1/R2), Wait60 falls to **84.5%/84.0%**, and the privileged comparison stays at **99.7%/99.8%**. The dominant ordinary-Wait60 failure under G=60 is **premature intervention**: zero ordinary MISS; **270/743/773 PREEMPTED** in R0/R1/R2. Silent releases >60 min after put-down rise **25.4% → 71.9% / 69.7%**.
4. **Why this is not a solved method.** Privileged reference benefits from the private RELEASED state. The only tested public-history timing rule, PublicGap75, *underperformed* fixed waiting. We have identified an information gap, **not** an already demonstrated publicly learnable advantage.
5. **What the Pure Agent adds.** A 100-case deliberately stratified, single-decision probe produced **98 valid / 2 API errors**. Among 53 selected MOVEs, **47** acted on RELEASED objects into the household's true preferred location; **5** moved PARKED objects; **1** moved a RELEASED object to the wrong preferred location. These are *action labels*, not downstream effects or episode-level performance.
6. **Next scientific question.** What public historical evidence, if any, makes future resident need predictable enough to support safer intervention decisions than fixed waiting?

## Suggested Greg slides (two compact result slides)

### G-Results 1 | **Why Fixed Waiting Appeared Sufficient**

Visual: **one clean G=60 bar plot**, not the 63-row table. Display R0/R1/R2 with **Wait60** vs **privileged Release-aware** SR:

| Regime | Wait60 | Privileged release-aware | Difference |
|---|---:|---:|---:|
| R0 · original timing | 94.1% | 99.9% | 5.86 pp |
| R1 · broader pauses | 84.5% | 99.7% | 15.22 pp |
| R2 · broader pauses + household/context variation | 84.0% | 99.8% | 15.77 pp |

Bottom strip: **Silent releases after 60 min: 25.4% / 71.9% / 69.7%**.  
One-sentence spoken takeaway: *“A fixed timer looked strong in our original synthetic household distribution largely because many hidden releases happened before it fired. That breaks under broader timing variation.”*  
Small footer: Synthetic stress distributions; common true WHERE; 500 matched households per regime; 7-day observation + 7-day intervention; G=60; release-aware is privileged, not deployable nor proven optimal.

### G-Results 2 | **Local Plausibility Is Not Yet Long-term Decision Quality**

Visual: two small neutral statistics: **98/100 valid actions** and **47/53 MOVE classifications: RELEASED → true preferred place**. Add a plain diagram or one trace example illustrating **WAIT vs moving an object that may be PARKED**.  
Spoken takeaway: *“A general-purpose agent can often propose reasonable single-step tidying actions. What we have not established is whether it can reliably anticipate the future consequences of acting or waiting in an entire household deployment.”*  
Footer: Deliberately stratified single-decision probe; **not** 98% household success or 88.7% episode success; complete frozen prompts/history missing from local backup.

### Optional opening motivation graphic

An object is on a desk while its resident is elsewhere. It could be **PARKED** for later resumption or **RELEASED** for tidying. Current visible location alone does not say whether MOVE is worthwhile. Avoid depicting PARKED → MOVE as automatically an access failure; a real later access outcome is required.

## Suggested Tom/Yixuan technical update (three slides)

### T-1 | **What Changed Since Week 5?**
- Week 5 concern: `true WHERE + Wait60` was already near 94% SR, seemingly leaving little WHEN headroom.
- New mechanism evidence: timer starts at public put-down, **not** hidden release. With G=60, Wait60 had **0 ordinary MISS**; its losses are overwhelmingly **PREEMPTED** after moving still-PARKED objects.
- Longer pause distributions convert this timing alignment into a **15-point** privileged gap. This answers why the original 94% happened, rather than asserting that history-based reasoning has been solved.

### T-2 | **Pure Agent Step 2.5: What It Shows / Cannot Show**
- 100 independent one-shot stratified diagnostic cases; 98 valid; 53 MOVE / 45 WAIT; 2 `RateLimitError`.
- 47/53 MOVE → RELEASED off θ into θ; 5 PARKED moves; 1 RELEASED nonpreferred destination.
- The 100 cases are not full online deployments. The exact model-visible history of silent-release matched pairs is missing locally; cannot claim correct detection of an invisible event. Agreement with privileged reactive heuristic = 56/98, **not accuracy**.

### T-3 | **Problem Validity: Boundaries and Next Hypothesis**
- The current example generator uses `x0 = θ`; it is a **WHERE shortcut**. It remains in W deliberately, where all methods have true WHERE to isolate WHEN.
- C2 identified *some* order-sensitive choices but **did not establish a frequent globally binding one-MOVE/step bottleneck**. Do not present prioritization as today's proven dominant difficulty.
- R2's added household/context probabilities have **not** demonstrated publicly learnable temporal personalization beyond R1. PublicGap75 failed in all regimes; observed gap to privileged oracle is **not** guaranteed recoverable by a legal model.
- **Next hypothesis:** Does public history carry calibrated predictive information about future use/commitment that can improve intervention outcomes on held-out households?

## Explicit NEVER-CLAIM items

- “Pure Agent achieves 98% success in deployment” (98% is valid response completion).
- “47/53 is the agent's overall tidying success rate” (it classifies selected MOVEs on a stratified snapshot dataset).
- “Agent detects silent release” (public paired inputs not recovered).
- “Oracle gap is achievable by a deployable public-history method” (oracle sees private object status).
- “R2 proves temporal personalization” (aggregate fixed gap closely tracks R1; positive public learning result lacking).
- “WAIT60's zero MISS means perfect timing” (there were extensive PREEMPTED opportunities and access failures).
- “31,500 independent households” (these are runs from 500 matched seeds per regime/G; 63 combinations).
- “C2 proves chronic capacity overload” (only local order sensitivity shown).
- “Results validated by full test suite” (W's targeted checks and aggregate file validation completed; full suite not reported).
- “The archived historical Oct baseline experiment was exactly reproduced” (its source commit is locally unavailable).

## Presentation visual policy

Use **experiment_w/figure_sr.svg** and **figure_tradeoff.svg** as verified original figures or derive a simpler G=60 slide from the frozen RESULT_TABLES; figures depict different metrics, avoid mixing denominators. Private Pure Agent case labels belong in the researcher archive only. No new numerical results may be inserted into frozen slides without a new evidence cut.

## Later, not for Nov 2

A public-information-value test, using **legal observation histories** and held-out households, is the next defensible scientific experiment. A corrected initialization plus a newly frozen Pure Agent set is useful later, but it does not by itself answer WHEN recoverability. Full paid agent deployment is postponed until information validity, sequential scoring, budget and resumability are established.
