# Homeostasis at Home — Simplified Problem Formulation (A4)

**Working version for Nov 2, 2026 meetings | October 31, 2026**

This is a proposed simplification of the previously agreed formulation, **not a replacement of the benchmark semantics**. Current Notion text was not independently fetched in this session; the preserved concepts are grounded in the Oct 16 agreed formulation, Week 4 meeting, and subsequent benchmark descriptions.

## 1. One-sentence research question

**When should a household robot intervene to maintain preferred object arrangements without disrupting the resident's ongoing activities?**

The robot must learn household-specific preferences and choose actions from observable history, although the resident's current commitments and future object needs are hidden.

## 2. 60-second explanation for Greg

A household robot is not always given explicit tidying commands. Instead, it repeatedly observes where residents use and leave objects. An object left on a desk may be available for tidying, or may still be needed for an unfinished activity. The robot also does not initially know where that household wants the object to rest. It must decide whether to wait or move an object to a legal placement. Moving too early may make the resident unable to find the object; waiting too long leaves the home untidy. We study how a robot can make these decisions using only observable household history, and evaluate both timely tidying and the consequences of unwanted intervention.

**Core difficulty:** A plausible placement is not necessarily a worthwhile intervention.

## 3. Formal problem-setting paragraph (draft)

We consider a robot operating over time in a household containing a resident, a set of movable objects, and legal resting placements. Each household has hidden preferences over where objects should rest when they are no longer needed for an activity. Residents intermittently use, put down, resume using, or leave objects; their ongoing commitments and future object needs are not directly observable. At each decision time, the robot receives a public observation of the household and may either **WAIT** or **MOVE** one movable object to a legal placement. The robot's method selects actions from the public interaction history, without access to hidden preferences, activity status, or future resident intentions. A move can improve tidiness, but may disrupt an unfinished activity or interfere with the resident's subsequent access. We evaluate policies over repeated interactions by timely tidying, the time released objects remain away from preferred placements, resident access failures, and robot intervention effort. We do not prescribe a particular inference architecture or a single fixed weighting of these objectives.

### Minimal formal core

Let \(h\) index a household, \(\mathcal O_h\) its objects, and \(\mathcal L_h(o)\) the legal resting placements of object \(o\). Its hidden acceptable resting preference is \(\theta_h(o)\subseteq \mathcal L_h(o)\), nonempty. At time \(t\), the resident's unfinished commitments and expected future accesses are latent; current object placements and other permitted observable signals enter the public observation \(y_t\).

The method sees only the public specification and the history

\[
H_t=(y_0,a_0,y_1,a_1,\ldots,y_t),
\]

and selects

\[
\pi(H_t)\in\{\operatorname{WAIT}\}\cup\{\operatorname{MOVE}(o,\ell):o\in\mathcal O_h,\ell\in\mathcal L_h(o)\}.
\]

A particular benchmark instance may restrict moves (e.g. one object per 15-minute step). The generic setting does not require a 15-minute step, three objects, or a specific tidying deadline.

Report policy outcomes as a **vector**, without implicitly declaring a weighted scalar objective:

\[
\big(\underbrace{\mathrm{SR}_G}_{\uparrow},\underbrace{\mathrm{Mess}}_{\downarrow},\underbrace{\mathrm{AccessFailures}}_{\downarrow},\underbrace{\mathrm{Moves}}_{\downarrow}\big).
\]

Here \(G\) is an evaluation-configured timeliness threshold, not a universal definition of the problem.

## 4. Three essential difficulties (not three prescribed models)

1. **Personalization.** The resting preference is specific to the household and distinct from an object's most frequently observed location. The evaluation distribution must offer legitimate, nontrivial preference evidence without leaking \(\theta_h\) at initialization.
2. **Temporal uncertainty.** Put-down does not imply that an object has been released. The robot cannot directly observe ongoing commitments, silent releases, or future returns. It should reason under uncertainty rather than be required to recover hidden labels perfectly.
3. **Intervention trade-off.** Acting too early can disrupt a resident; delaying can accumulate mess or miss timely opportunities. Multi-object prioritization is one possible manifestation, but is not claimed to be a dominant bottleneck in the current three-object example.

## 5. What the technical appendix retains

- Household and legal-placement schema, household sampling distribution, clock/calendar and resident zones.
- Resident activity commitments and resident location memory \(\varepsilon_t(o)\), used to define real failed accesses.
- HELD/PARKED/RELEASED status as a *derived* view of object possession and unresolved activity commitments, not an additional independent random label. HELD is observable by the specified interface; PARKED/RELEASED remain hidden.
- Public observations (object locations, resident zone, clock/context, public placement changes, optional sparse feedback), plus the private-ground-truth boundary.
- Exact event ordering, legal-action validation, opportunity HIT/MISS/PREEMPTED/CENSORED semantics and fixed reference denominators.
- Assumptions of stationary within-deployment preference for the current setting, exogenous scheduled resident intentions with action-dependent physical/access outcomes, and abstract MOVE execution; stochastic preference drift and real-world manipulation failures are future extensions.

**Important:** A MOVE on a PARKED object is not automatically an access failure. Disruption is counted when an actual resident access fails, and restoring an object to the resident's remembered location may sometimes help.

## 6. Problem class vs benchmark instance vs scientific evidence

| Layer | What belongs here | What must not be conflated |
|---|---|---|
| **Problem class** | Hidden household preference and commitments; public histories; WAIT/MOVE; consequential evaluation | Exact timer, layout or one particular resident generator |
| **Example benchmark** | Current 3 objects, 7+7 days, 15-min decisions, G=60, pre-sampled resident intentions, symbolic MOVE | Realistic home population; proof that available public histories solve hidden release |
| **Validity checks** | Variation of x0, temporal distributions R0/R1/R2, genuine capacity pressure, public predictability, metric sensitivity | Definition of the research task itself |
| **Candidate methods** | Agent, fixed wait, risk-aware temporal policy, future learned planners | Required factorization of the Problem class |

## 7. What the latest experiments say (slides, NOT core formulation)

**Pure Agent snapshot probe.** 100 stratified single-case requests; 98 valid and 2 API failures. Of 53 MOVE actions, 47 moved a released/out-of-preference object into its true preferred placement. This shows locally plausible actions; it does not establish long-term deployment performance or the ability to detect silent releases.

**Experiment W, corrected v2.** At G=60, true-WHERE Wait60 achieves 94.1%, 84.5%, and 84.0% SR in R0, R1, and R2; the privileged reactive release-aware reference achieves 99.9%, 99.7%, and 99.8%. In all three regimes Wait60 has zero *ordinary* MISS, with losses dominated by PREEMPTED opportunities after intervention before silent release. Silent releases occurring >60 minutes after putdown rise from 25.4% (R0) to 71.9% (R1) and 69.7% (R2). A tested public-gap timing rule underperforms fixed waiting; public-history decision usefulness remains unproven.

**C2.** Occasional action-order effects exist, but the available cohorts do not establish full-deployment, unavoidable capacity shortages; do not frame object scheduling as the dominant established challenge.

**Formulation consequence:** The research question remains meaningful; specific benchmark instances still need validation that (a) hidden preferences are not trivially disclosed, (b) public evidence has measurable decision value, and (c) plausible alternative actions have consequential differences. Those are benchmark-validity criteria, not extra requirements for the abstract Problem class.

## 8. Suggested presentation framing

### Greg — first-contact slide

**Title:** *Autonomous Tidying Is a Decision About Intervening*

**Question:** *Should the robot move this object now, and if so where, when the resident may still need it?*

**Three phrases:** Household-specific norms · Hidden future use · Consequences of acting or waiting

**Spoken explanation (~30s):** “Our robot does not receive a tidy-up command. It observes a resident's normal routine, learns the resident's preferred resting places for objects when they are no longer needed, and decides whether to leave objects alone or put them away. The difficult part is that the same visible mess can be a finished activity or a paused activity. So the goal is not just to put objects in plausible places but to choose interventions that help without interrupting the resident.”

### Tom & Yixuan — formulation revision slide

**Title:** *Simplifying the Problem, Not the Difficulty*

**Keep:** hidden household preferences, latent commitments, public-only sequential methods, real intervention consequences, four evaluation metrics.

**Move to appendix:** detailed activity states/objects, resident memory implementation, event ordering, reward/metric bookkeeping, 60-minute timer and 3-object instance.

**Research boundary:** Current evidence proves fixed-wait distribution sensitivity but does not yet prove a public-history learner can close the release-aware gap. Continue testing public information value before investing in a complex learned method.

## 9. Open but non-blocking decisions

- Should the paper's formal objective remain a multi-metric comparison, or should a separately specified utility family be introduced for policy selection? Do not retroactively choose weights that favor an observed method.
- How to instantiate non-leaky but learnable preference evidence after changing `initial.locations`? This is a benchmark design choice.
- What observable temporal cues are genuinely predictive of future access/commitments? This is the next validity/solution-interface experiment, not an assumption to assert.

**Status:** Draft A4 scientific-language simplification; no modifications to code, metrics, or the formally frozen experimental records.
