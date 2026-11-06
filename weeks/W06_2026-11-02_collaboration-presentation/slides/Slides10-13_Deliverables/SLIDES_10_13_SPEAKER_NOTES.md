# Speaker notes — Slides 10–13

Embedded as PowerPoint speaker notes in `20261102 - Homeostasis 6.2 - ZJR.pptx`; this file mirrors them.


## Slide 10 — Three Research Threads, One Household Decision

Three research threads, one household decision.  (~65 s)
[Transition in from 09: These experiments helped us clarify the research challenge. We also see several connections to existing work, each offering a different perspective on how to approach it.]
- Thread A, personalized placement: PARSEC learns household-specific preferred arrangements from scene context - the WHERE question.
- Thread B, anticipating human needs: STOT / HOMER and SLaTe-PRO use temporal object and activity histories to predict routine use and future needs - close to our WHEN question, where a resident may set an object down without finishing the activity.
- Thread C, anticipatory intervention: Greg and Tom's Anticipatory TAMP reasons about how today's arrangement affects the cost of future tasks, including preparation; recent work on robots that take initiative (GAP) studies unprompted assistance and closed-loop human response.
- Our question sits where these meet: an object has been left behind, the activity may be unfinished - which object, where, and when should the robot intervene?
- We are not claiming these broad directions are new: future object use, unprompted proactive assistance and anticipatory planning are all studied. We are asking whether this specific intervention setting is a useful research challenge that brings them together. Note: Homeostasis currently uses pre-sampled resident intentions with action-dependent access consequences, not fully human-adaptive behavior.

**References:**
- Ramachandruni & Chernova, PARSEC: Preference Adaptation for Robotic Object Rearrangement from Scene Context, 2025. https://arxiv.org/abs/2505.11108
- Patel & Chernova, Proactive Robot Assistance via Spatio-Temporal Object Modeling, CoRL 2022. https://arxiv.org/abs/2211.15501
- Patel et al., Predicting Routine Object Usage for Proactive Robot Assistance, CoRL 2023. https://arxiv.org/abs/2309.06252
- Dhakal et al., Anticipatory Task and Motion Planning: Improved Rearrangement in Persistent Continuous-Space Environments, RA-L 2026. https://arxiv.org/abs/2407.13694
- Patel & Chernova, Robots That Take Initiative: A Framework for Building and Evaluating Proactive Robots, arXiv 2026. https://arxiv.org/abs/2609.28910

**Transition: Given these research connections, we're considering two possible abstractions for the intervention decision.**

## Slide 11 — Two Possible Paths Toward a Solution

Two possible paths toward a solution.  (~70 s)
[Transition in from 10: Given these research connections, we're considering two possible abstractions for the intervention decision.]
- Path A, belief-first: from public history, estimate the household's preferences and the probability that an object will still be needed, then make a risk-aware WAIT or MOVE decision. Open question: is the hidden state predictable enough from public cues to estimate intervention risk reliably?
- Path B, consequence-first: for each candidate action, predict its downstream effects - future mess, access risk, timing cost - and choose the action that is worth it, possibly without reconstructing every hidden activity label. Open question: can we estimate the downstream value of MOVE versus WAIT? That needs credible action-conditioned evaluation and counterfactual comparisons.
- The difference: A predicts hidden needs; B predicts intervention consequences. Both aim at better decisions, and they are not mutually exclusive - a learned belief can be an input to consequence-aware planning.
- Both use the same public-history interface at deployment. If privileged supervision is ever used offline, it must be disclosed and evaluated under a clear protocol.
- Neither path is implemented or validated as our solution, and neither is claimed to be novel in isolation. We are trying to decide which representation is most useful.

**Transition: Before committing to either direction, however, we think a few fundamental properties of the benchmark need to be validated.**

## Slide 12 — Three Experiments That Would Change Our Minds

Three experiments that would change our minds.  (~60 s)
[Transition in from 11: Before committing to either direction, however, we think a few fundamental properties of the benchmark need to be validated.]
- These are research validations that could change our direction - not a bug list. Proposed, not completed.
- 1. Public information value. Today the initial state leaks the true preferred placement (x0 = theta), and we do not know how much hidden future-use risk is predictable from public history. Next: remove the shortcut under a separately versioned scenario distribution, and test whether public histories carry generalizable information. Criterion: can a public-information policy beat simple heuristics on held-out scenarios, with no private labels at inference?
- 2. Counterfactual decisions. The agent probe shows locally plausible single-step choices, but disconnected snapshots cannot measure long-term decision quality. C2 found some action-order sensitivity, not a widespread capacity bottleneck. Next: compare MOVE(book), MOVE(mug) and WAIT from the same state under the same resident scenario, then move to closed-loop sequential evaluation. Criterion: do different choices produce measurable differences in tidiness, resident access, or robot effort?
- 3. Realism and generalization. The household distribution is limited and resident behavior is simple; intentions are mostly pre-sampled, though access outcomes do respond to robot moves. Next, after gates 1 and 2: more layouts, objects, routines and resident responses, with prespecified held-out regimes. Criterion: do the central findings hold in genuinely different households, not just engineered stress cases?

**Transition: So we have a candidate validation roadmap, but we'd really value your perspective on which aspect of the problem is most meaningful to pursue first.**

## Slide 13 — Where Should We Focus Next?

Where should we focus next?  (~30 s, then discussion)
[Transition in from 12: So we have a candidate validation roadmap, but we'd really value your perspective on which aspect of the problem is most meaningful to pursue first.]
- Q1: what should the robot learn - hidden resident commitments, or the expected future consequences of candidate interventions? Which representation is most useful for deciding when to act?
- Q2: what would make this a convincing household benchmark? Which observable cues and resident responses are essential, without making the setting unnecessarily complex - how do we balance realism, learnability, and controlled evaluation?
- Our proposed immediate next step is to evaluate the decision-relevant information in public household history. That is a near-term direction, not an established solution.

**Closing: At this stage, we're trying to identify the most meaningful and tractable core of the problem rather than committing to a complicated solution too early. I'd love to hear your thoughts, especially given your work on anticipation and preparation.**
