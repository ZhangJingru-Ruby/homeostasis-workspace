# Speaker notes — Slides 06–09

Embedded as PowerPoint speaker notes in `20261102 - Homeostasis 6.2 - ZJR.pptx`; this file mirrors them.


## Slide 06 — Tidying Success ≠ Household Benefit

Tidying success is not household benefit.  (~45 s)
- After building the interaction loop, we asked a simple question: can the benchmark tell helpful tidying apart from harmful interference?
- NoOp never acts. It never disrupts the resident - zero access failures - but objects stay out of place, so timely tidying success is 0%.
- Random reacts to every put-down and moves the object to a random legal place. It gets about 50% timely success. But accumulated mess goes UP, from about 206 to 305 object-hours per household, and it causes about 26 access failures per household.
- So more tidying can make the household worse. The benchmark measures whether an intervention helped, not just whether an object was moved.
- Caveats if asked: these are separate metrics, not a weighted score, and Random is not 'better overall'. Access failures are simulator outcomes, not measured human annoyance. 500 matched synthetic households, 14-day deployments.

**Transition: This led us to examine the two missing pieces of a useful intervention: WHERE an object belongs and WHEN it should be moved.**

## Slide 07 — Two Questions, Two Different Challenges

Two questions, two different challenges.  (~75 s)
- We used diagnostic controls to look at WHERE and WHEN separately.
- WHERE (left): keep the same 60-minute waiting rule and only change the placement. Frequency-based placement gives 68.8% timely success; the true preferred placement gives 94.4% - plus 25.6 points - and mess drops from 105.7 to 8.6 object-hours per household. So placement errors matter a lot in the current benchmark.
- But this also exposed a shortcut: in the current example the initial object locations equal the hidden preferences, x0 = theta. We have not yet shown nontrivial preference-learning difficulty once that shortcut is removed.
- WHEN (right): now hold WHERE correct. A fixed 60-minute wait already reaches 94.4%; our privileged release-aware reference reaches 99.9%. The SR gap looks small - but the fixed wait still causes 3.31 access failures per household, versus zero. Correct placement and high success do not guarantee the robot leaves the resident alone.
- The release-aware reference sees the private RELEASED state. It is not deployable, and we do not claim its gap is recoverable from public information.
- A separate synthetic timing stress test (Experiment W, different seeds/code version) shows the fixed timer is distribution-dependent: Wait60 drops from 94.1% (R0) to 84.5% / 84.0% under broader pause timing (R1/R2).
- These two gaps are specific diagnostic comparisons, not a decomposition of how important WHERE vs WHEN is. Neither is claimed to be more important.

**Transition: That brought us to a different kind of test: what would a general-purpose reasoning agent do with only public household history?**

## Slide 08 — A Plausible Action Is Not Necessarily a Good Decision

A plausible action is not necessarily a good decision.  (~80 s)
- We then used a strong general-purpose model as a pure agent. Think of it as a probe of our problem formulation - not a new algorithm and not an agent ranking.
- 100 independent, stratified single-decision cases. The agent sees only legitimate public household history and chooses a legal WAIT or MOVE.
- 98 of 100 responses were valid (the other 2 were API rate-limit errors). Of the 53 MOVEs it chose, 47 moved a RELEASED object into its true preferred place, by private offline classification. This is a descriptive breakdown of selected MOVEs - not accuracy and not a success rate.
- One real case (ID c9b21353b15, notes only). The book had sat on the desk overnight; the agent chose MOVE(book -> bookshelf). Privately, that was a RELEASED-to-preference move. The mug was another candidate; a researcher-only diagnostic label says its deadline window was one step away. That label was NOT given to the model, and it does not define the uniquely correct action - so this is not an agent error.
- The real question: was moving the book better than moving the mug, or waiting? We do not know. Answering it needs the alternatives rolled forward under the same future resident intentions and compared on mess, access, and timing outcomes. We have not run that.
- So: legal action - evaluated. Local plausibility - partially characterized. Sequential decision quality - not yet evaluated.
- If asked: no full-deployment SR, no long-term superiority, no claim the agent detects silent releases, no causal effect of action choice. x0 = theta may also help placement here. 5 MOVEs touched PARKED objects; PARKED does not prove harm.

**Transition: Rather than ranking the agent, this experiment helped us understand what our benchmark still needs to evaluate.**

## Slide 09 — One Challenge. One Benchmark. Many Perspectives.

One challenge, one benchmark, many perspectives.  (~55 s)
- These experiments taught us something more useful than which baseline wins.
- The challenge: when and where should a household robot intervene, under hidden preferences and unfinished human activities?
- For that to be a meaningful benchmark, we think three conditions must hold. These are our proposed design criteria - not a theorem, and not yet all satisfied.
- 1. Meaningful uncertainty: the robot should not already know the answer. Today the initial state leaks the preferred placements, so we need preferences and resident needs that are hidden but learnable.
- 2. Decision-relevant evidence: public history should be useful but imperfect. Stress tests show fixed waiting is fragile, but whether public observations can close the privileged gap is still open.
- 3. Consequential actions: acting vs waiting should change the future. Baselines already capture mess and disruption; the single-step agent probe cannot yet measure sequential quality; and C2 found some order-sensitive cases, but no demonstrated widespread capacity bottleneck. We need paired tests of alternative interventions.
- That gives one challenge and one benchmark that several approaches can attack - preference learning, temporal beliefs or intention inference, consequence-aware planning. These are possible directions, not things we have implemented or validated.

**Transition: These findings give us one coherent research challenge, but several possible methodological directions.**
