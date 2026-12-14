=== 1
SAY:
Last week Tom suggested we move toward an engineering-science contribution: a concrete claim anchored in existing work. The claim is either a better approach in an established setting, or a meaningful variation of the setting together with a better approach. I have done an initial review of Line 1, Patel and Chernova, and Line 3, the 2026 when-to-act papers. Today I would like to discuss three candidate directions that come out of our WHERE and WHEN work. For each one I will show what exists, what we would change, the single claim we would make, and what could make it fail.

LIMITS:
This is a preliminary literature review. No new experiments were run this week, and all three directions are candidate hypotheses.

SOURCES:
weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Tom_Suggestion_in_Slack.md (12-09 Type 1/2; 12-10 engineering science; 12-11 start in the real world).

=== 2
SAY:
Everything today starts from one paper: Patel and Chernova's 2026 "Robots That Take Initiative". It gives a common framework for proactive assistance. The human pursues goals, the robot takes initiative without being asked, and the robot is judged by its effect on human outcomes. Instead of inventing an unrelated formulation, I use this as our shared basis. Each of our ideas is then either a better approach inside an established instance of this framework, Type 1, or a meaningful variation of the instance, Type 2.

DETAIL:
- Patel & Chernova define three levels of proactivity: L0 reactive, L1 collaborative (goal known), L2 unprompted (neither goal nor human policy known). Homeostasis is L2.
- Their method GAP (Grounding, Anticipation, Planning) learns from passive object-relocation logs.
- They evaluate in closed loop with a simulated human who reacts to the robot (VirtualHome + HOMER+ routines).

SOURCES:
arXiv 2609.28910v1 §I, §II-B, §IV-A, §V. Register row L1-3.

=== 3
SAY:
Here is the formulation, simplified. The human acts from the state and their goal. In the unprompted setting, the robot acts from the state and the interaction history only. The interaction is a joint trajectory of states, robot actions and human actions. The robot is judged by the difference it makes: the extra goal value it enables minus the extra human and robot cost it causes, both measured against the same episode without the robot. Type 1 keeps this setting and improves the approach. Type 2 changes the setting in a meaningful way and then improves the approach.

DETAIL:
- **Human:** a^h_t = π^h(s_t, g_t).
- **Robot:** the general form is a^r_t = π^r(g_t, π^h, s_t, ξ_0:t−1) (Eq. 4); the slide shows the L2 form π^r(s_t, ξ_0:t−1).
- **Trajectory:** ξ = s_0, a^r_0, a^h_0, s_1, … (Eq. 1).
- **Value:** V(ξ) = Σ over completed goals of v(g_t, s_t, h_t).
- **Costs:** C_h = Σ c_h(a^h_t); C_r is often 0.
- **Objective:** ΔV = V(ξ) − V(ξ′) and ΔC = (C_h + C_r)(ξ) − (C_h + C_r)(ξ′), where ξ′ is the no-robot trajectory; π^r = argmax E[ΔV − ΔC] (§III-A3).
- **Simplified on the slide:** superscripts are written as underscores, h_t is omitted, and the levels are collapsed. This is not literal code from the paper.

LIMITS:
- Patel's general framework already supports hidden human states (h_t), human costs (C_h), and preferences, which the appendix discusses under cost modelling.
- Our ideas are therefore about instantiated problem settings and methods, not about missing terms.
- The paper's experiments use a fully observed environment and uniform per-action costs (except perturbations).

SOURCES:
arXiv 2609.28910 §II-A Eqs. 1–6, §II-B, §III-A3, §IV-A2, App. B. Register row L1-3.

IF ASKED:
Q: Do we adopt the scalar ΔV − ΔC? A: No. Homeostasis keeps two outcomes, human effort ΔE_H and preference burden M_h (W07), and does not combine them without justification.

=== 4
SAY:
Now, starting from our WHEN and WHERE work, here are three candidate directions. The first is about what the robot maintains. Our setting is persistent household-state maintenance: beyond completing an immediate task, the household should stay in a state this resident finds acceptable, across activities and across days. That depends on household preferences, on whether activities are unfinished, and on the long-term state. The robot may need to intervene even when nobody requested anything. So the question is: what should a proactive household robot maintain over time?

MECHANISM:
Interrupted cooking (W07 §3): the spice is left on the counter. It may still be needed because the cooking is paused, or it may be ready to store. Household-state value and immediate task usefulness can agree or conflict.

SOURCES:
weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md §1–3. CONTEXT/STATE.md (canonical formulation).

=== 5
SAY:
Existing work has two broad emphases. Task-centred assistance anticipates needs and supports activities. In Patel's line, SLaTe-PRO predicts upcoming object use and activities, and GAP anticipates goals and places objects ahead of time. Zhang and colleagues assist an ongoing multi-step plan without interrupting it. Placement-centred organisation learns a person's arrangement preferences and restores them: Housekeep, TidyBot, My House My Rules. These are emphases, not exclusive categories. The candidate gap is explicitly evaluating persistent household-state maintenance together with unfinished human activities.

DETAIL:
- **STOT (CoRL 2022)** already models object movements in space and time.
- **SLaTe-PRO (CoRL 2023)** predicts object relocations and activities.
- **GAP (2026)** combines goal anticipation with placement decisions scored by a learned acceptance estimate.
- **Zhang et al. 2026 (NIABench):** the human plan is given and fixed; non-interruption is a hard rule; effort is measured as HumanStepSaved.
- **Housekeep (ECCV 2022):** crowdsourced placement preferences, finding misplaced objects.
- **TidyBot (IROS / AuRo 2023):** an LLM summarises a few user examples into placement rules.
- **My House, My Rules (CoRL 2021):** a GNN-VAE user preference vector from 75 users.
- **Also relevant, not on the slide:** ConSOR (IROS 2023), and Lee et al. 2026 (activity-phase memory).

LIMITS:
- **Overlap:** previous work is neither exclusively task-centred nor exclusively tidying-focused, and placement-preference research already handles user-specific arrangements.
- **Uncertain:** whether any of these evaluates long-horizon arrangement burden together with hidden activity continuation. I have not found one, but my search is not exhaustive.

SOURCES:
Register rows L1-1, L1-2, L1-3, L3-1, R-1 to R-4 (2026-12-14_source-register.md).

=== 6
SAY:
This is our existing formulation from W07. WHERE: the household has a set of acceptable placements for each object, specific to that household. WHEN: whether an activity will continue is hidden, as is whether the object will be needed again. OVER TIME: the arrangement's desirability can vary with the activity and persists across days. We evaluate two human outcomes and keep them separate: the human effort saved, and the time-averaged arrangement burden. The robot's actions remain WAIT or MOVE one object.

DETAIL:
- **Effort (eq. 1):** C_H(π; ω) = Σ_k (t_find + t_retrieve + t_clear + t_recover). ΔE_H = E[C_H(π_0) − C_H(π)] (eq. 2).
- **Burden (eq. 4):** M_h(π) = E[(1/T) ∫ D_h(X_t, c_t) dt], with D_h = 0 when the arrangement is acceptable (eq. 3). The acceptable set Θ_h(o, c) can contain several places.
- **F1 addendum:** robot MOVEs right-censor WHEN evidence.

LIMITS:
- The formulation is canonical. Its W11 implementation is simulated: a scripted resident, authored households, simulated seconds.
- The context-dependent Θ_h is a proposed extension.

SOURCES:
W07 MEDOC §2 eq. 1–7. weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md.

=== 7
SAY:
So the first claim is Type 2, a problem-setting extension. Patel's instantiated setting values completed goals and counts human action costs. We would extend it with persistent household-state value over time: a household-specific arrangement burden alongside human effort, under hidden activity intentions. The hypothesis is that goal-oriented assistance may miss beneficial maintenance decisions. This is not a claim that Patel's mathematics forbids state preferences; it is an explicit operational problem class, and the question is whether existing goal-oriented policies handle it well.

EXPERIMENT:
- **Smallest informative test:** adapt GAP-style task-oriented baselines to the same information and action interface (public history; WAIT/MOVE). Compare them with a policy that reasons explicitly about persistent household-state value and latent activity continuation. Report ΔE_H and M_h separately, per household and per episode.
- **Proposed burden quantity:** M_h(π) = E[(1/T) ∫ D_h(X_t, c_t) dt], kept separate from effort.
- **Falsifier:** an adapted GAP-style policy matches the state-aware policy on both outcomes across households.

LIMITS:
- Hypothesis only; no result is asserted.
- Household preferences in our simulation are authored. Real preference evidence is needed.

SOURCES:
arXiv 2609.28910 §II-A (V over completed goals, C_h), §IV-A2 (uniform action cost). W07 MEDOC eq. 4, 6.

=== 8
SAY:
The main risk is that homeostasis may simply be another goal. A state objective may be easy to add to an existing goal-based method, and if household preferences do not create a real trade-off with effort, the variation will not motivate a new method. So the critical test is whether an adapted GAP-style policy can close the gap. If it can, our contribution reduces to a benchmark variation rather than a method.

LIMITS:
- Weak problem differentiation is the most serious counterargument.
- Simulated placement preferences do not establish real household preferences.
- We need real-world preference evidence (Tom, 12-11) and matched-baseline experiments.

IF ASKED:
Q: Would a negative result still be useful? A: Yes. It would show that goal-oriented methods already cover persistent maintenance, and we would then pivot to Idea 2 or 3.

=== 9
SAY:
The second idea asks: what happens after the robot intervenes? Moving an object does not necessarily cause an immediate, observable response. The environment changes; later, during some activity, the person encounters the change; then they search, retrieve, correct the placement, or adapt. The cost depends on what the person remembers, where they expect the object, what they are doing, and what alternatives they have. The main idea is to predict these actual human consequences, extending our earlier closed-loop human modelling.

MECHANISM:
The W11 resident (hh2) keeps a private memory of object placements. It searches differently when starting a new activity (acceptable/habitual places first) and when resuming one (remembered place first). Missing-object reactions are search or trust. All of this is scripted.

SOURCES:
weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT I/act1_build/act1_notes.md (=== 1-6). homeostasis@0dca140 hh2/resident.py.

=== 10
SAY:
The primary baseline is Patel's closed-loop evaluation. Their LLM user, when it notices a robot move, uses the day's context and its planned activities for about the next two hours to accept, undo or redirect. Importantly, they also have a scripted user that reacts only when an object is not where it expects, at the point of need, which already overlaps with encounter-triggered response. Mangin and colleagues plan supportive behaviours in a POMDP with uncertain human preferences and explicit task consequences. So human effort and behaviour-dependent planning are not new by themselves.

DETAIL:
- **Patel & Chernova 2026 (§IV-A1, App. D-B2):** VirtualHome + HOMER+. The LLM (gpt-4o-mini) is queried per robot move. Metrics: net actions saved, perturbed actions, F1; uniform action cost except perturbations. Offline F1 above 0.6 collapses to about 0.2–0.3 or lower in closed loop (§IV-B).
- **Mangin, Roncone & Scassellati 2022 (Front. Robot. AI):** supportive actions (wait, hold, bring, clean) in collaborative assembly. Preferences are hidden and learned from feedback. Rewards are event-based (missing part −15, uncleaned −15). The user study had 4 participants (preliminary).

LIMITS:
- **Uncertain:** whether Patel's LLM user's acceptance decisions predict real human effort; the authors themselves call for real-user validation (§VII).
- **Difference:** Patel predicts *acceptance* of a move; Mangin optimises event rewards in a task model. Neither predicts the delayed search and recovery cost of a household placement from the person's expectations.

SOURCES:
Register row L1-3; redesign register H-3.

=== 11
SAY:
Three further lines matter. Shekhar and colleagues plan with separate human and robot beliefs when the human is absent for part of the execution, and decide when to inform the human or delay actions. Kolb and colleagues infer what a person believes about object locations: objects moved while the person was not looking stay at their old location in the person's belief, and the robot notifies them about relevant ones. Nikolaidis and colleagues model how humans adapt to a robot over repeated interaction. Delayed awareness and human beliefs therefore have strong precedents.

DETAIL:
- **Shekhar, Favier & Alami 2024 (arXiv 2409.18545):** an epistemic HATP. AND-OR search with perspective taking; belief divergence while execution is not shared; chooses communication and when to act. Preliminary experiments in 2 domains.
- **Kolb et al. 2026 (arXiv 2604.11020):**
  - Belief model: the human belief is an object list with locations, updated only for objects the person is inferred to have seen (gaze, field of view, raycast).
  - Assistance: objects whose believed and actual locations diverge are filtered by an LLM for activity relevance, then the person is notified. Best F1 0.68.
  - Evaluation: VirtualHome, with a Stretch demo and no quantitative real-world results.
- **Nikolaidis, Hsu & Srinivasa 2017 (IJRR):** the Bounded-Memory Adaptation Model inside a decision process; human-subject experiments.

LIMITS:
- **Closest prior art:** Kolb et al. are very close to our distinction between where the object is and where the person expects it.
- **Difference [interpretation]:** they notify about divergence; they do not predict the downstream search or recovery cost of a placement, or use it to decide WAIT/MOVE.
- **Uncertain:** how well any of these belief models predicts real household search behaviour.

SOURCES:
2026-12-14_source-register-redesign.md rows H-1, H-2, H-4.

=== 12
SAY:
What we would do is model encounter-conditioned human consequences. First, keep a belief about where the resident expects each object to be. Second, predict when, in which future activity, they will encounter it. Third, when expected and actual states differ, predict their search, retrieval, clearing or correction behaviour. Fourth, estimate the delayed human effort, and use it to inform WAIT or MOVE. The key distinction is between predicting whether an action is accepted and predicting its actual downstream consequences for the person.

DETAIL:
- **Inputs:** next-use uncertainty; start vs resume context; household acceptable placements; resident-specific recovery (search vs trust).
- **Link to Tom's seeds:** unequal recovery cost of wrong placements (a), and the user's search cost (b).

LIMITS:
- This is proposed, as the tag shows.
- The W11 resident is an initial scripted example, not a validated human behaviour model.

SOURCES:
W11 ACT I notes 1-6. Tom Slack 2026-12-09 seeds (a) and (b). W07 MEDOC eq. 1.

=== 13
SAY:
So the claim for Idea 2 is Type 1: the same proactive household object-assistance setting, with a better approach. The baseline is Patel's closed-loop human models together with GAP. Our approach is encounter-grounded human cost prediction: the person's expected object locations, the next relevant encounter, the resulting search and recovery actions, and the resulting effort, which is not the same for every placement. The hypothesis is that better predictions of delayed human consequences lead to better intervention decisions.

EXPERIMENT:
"Better" needs two levels of evidence:
- **A. Prediction:** the response model predicts real or independently annotated human behaviour (search order, search time, corrections) more accurately than Patel's LLM and scripted user models.
- **B. Decisions:** a policy using these predictions achieves better ΔE_H and M_h than acceptance- or timing-based baselines (GAP-style, placement/timing heuristic) under matched observations, plus an oracle upper bound.
- **Smallest informative experiment:** level A first, on a small real dataset of object retrievals after unobserved moves.
- **Falsifier:** no gain in predictive accuracy, or no decision gain under matched information.

LIMITS:
- Hypothesis only.
- Human cost in assistance planning is classic (Fern et al. IJCAI 2007 / JAIR 2014; Mangin 2022), so the novelty must come from the encounter-grounded prediction.

SOURCES:
arXiv 2609.28910 §IV-A, §V. Redesign register H-2, H-3. Register row R-5.

=== 14
SAY:
The risk here is direct: encounter-based reactions already exist. Patel's scripted user reacts at the point of need, and human belief modelling is established; Kolb and colleagues already track false beliefs about object locations. A second risk is circular evaluation: if we hand-author a search model and build a policy that anticipates exactly that model, it wins by construction. So the critical test is whether encounter-grounded cost prediction improves real-world validity and decisions.

LIMITS:
A useful study needs:
- real human behavioural evidence, or independently calibrated response models;
- model-misspecification and cross-household tests;
- matched action and information budgets;
- comparison against both of Patel's human-response models.
If neither predictive validity nor decisions improve, this Type 1 claim is weakened.

SOURCES:
arXiv 2609.28910 §IV-A1. Redesign register H-1, H-2.

=== 15
SAY:
The third idea starts from a limitation: a robot cannot always know enough from passive observation. It is uncertain about object states, about the resident's intentions, and about household preferences. There are three ways to acquire information. It can observe passively, including simply waiting. It can look, choosing where and when to sense. Or it can ask the resident. These reveal different things and cost different amounts. So the question is: which information is worth acquiring?

MECHANISM:
Our F1 addendum showed that WAITing is itself a way of gathering evidence: once the robot moves an object, it can no longer observe whether the resident would have come back for it.

SOURCES:
F1 addendum §1. W11 meeting: Yixuan, "active perception plus object search".

=== 16
SAY:
In Patel's line, SLaTe-PRO predicts future object use and activities, and asks the user a question about an upcoming activity or a specific object. It chooses the question with the highest expected information gain over its predictions, and asks only above a threshold. Beyond Patel, Greigarn and colleagues pick sensing actions that reduce uncertainty about the next task action rather than about the state. Ernst and colleagues explicitly decide what, how and when a robot observes the context its decisions depend on. So decision-aware sensing is established prior art.

DETAIL:
- **SLaTe-PRO (§5.2):** EIG = Σ_u p(u)[H(p_reloc) − H(p_reloc | u)]. Threshold 0.5; objects above 90 % confidence excluded; one query per prediction. The answer corrects the latent state. Selection is a heuristic over a learned model, not a trained query policy.
- **Greigarn, Branicky & Çavuşoğlu 2019 (IEEE Access):** conditional entropy of the next task-related action; simulation only.
- **Ernst et al. 2026 (Front. Robot. AI):** named context variables, observers as behaviour trees, a context manager; DLR mobile manipulator tending lab machines; centrifuge state ~92 % vs ~70 % for a naive observer.

LIMITS:
- **Uncertain:** whether any of these handles human-centred acquisition costs, such as interrupting a resident, together with household outcomes. Greigarn is simulation-only; Ernst has no humans.
- **Difference:** our candidate contribution must be tied to human-centred proactive assistance and to the choice among observe, look and ask.

SOURCES:
Register row L1-2. Redesign register I-1, I-2.

=== 17
SAY:
What we would build is one information-acquisition system. It keeps beliefs about objects and placements, about hidden activities and next-use times, and about household preferences. It can acquire information passively by waiting, by sensing with a new viewpoint, or by querying the resident. These options have different costs and different effects on the person's experience, but they all serve the same assistance decision.

DETAIL:
- **WAIT:** collects naturally occurring evidence.
- **LOOK:** chooses a viewpoint or sensing time.
- **ASK:** queries the resident, at an interruption cost.

LIMITS:
- The canonical Homeostasis action space is WAIT and MOVE.
- LOOK and ASK are proposed extensions, not implemented actions (hence the "proposed" tag).

SOURCES:
CONTEXT/STATE.md (canonical formulation). F1 addendum.

=== 18
SAY:
The claim for Idea 3 is Type 2. Patel's instantiated setting assumes routine observations, with optional user queries in SLaTe-PRO. We would extend it to costly, multimodal acquisition under partial observability. The household and the resident are only partly observed; the robot explicitly chooses among passive observation, sensing and querying; each has a cost in time, travel or interruption; and the outcomes are human-centred. The hypothesis is that decision-aware acquisition improves assistance at comparable observation cost.

EXPERIMENT:
- **Method:** choose acquisition actions by their expected downstream decision consequences, not by entropy reduction alone.
- **Baselines:** SLaTe-PRO-style EIG; fixed or heuristic observation; random or budget-matched querying; no acquisition; an oracle-information upper bound. All use the same observation and interaction budgets.
- **Smallest informative test:** one kitchen scenario with WAIT / LOOK / ASK, comparing EIG and decision-aware selection at equal budgets.
- **Falsifier:** EIG querying performs as well under matched acquisition costs.

LIMITS:
- Value of information is not new (Howard 1966; Krause & Guestrin 2009; Boutilier 2002 for preference elicitation).
- Patel 2026 assumes a fully observed environment (Fig. 1), with partial observability only as an extension (App. B-C).

SOURCES:
arXiv 2309.06252 §5.2. arXiv 2609.28910 Fig. 1, App. B-C. Register rows R-6 to R-9.

=== 19
SAY:
The counterargument is that decision-aware sensing already exists. Information may not change the intervention at all, and a method may look better only because it received more observations. So the critical test is whether we get better human outcomes under matched acquisition costs. A clear negative result, where information-gain querying does just as well at the same cost, would falsify the claim.

LIMITS:
Potential confounders:
- the method wins only because it gets more information;
- queries are unrealistically cheap, or the cost of ASK is not in the evaluation;
- passive observation is already sufficient;
- "decision value" is undefined while human effort and preference burden remain separate outcomes.
We should report improvement on both outcomes rather than introduce an unexplained scalar reward.

SOURCES:
Redesign register I-1, I-2. Register rows R-6, R-7.

=== 20
SAY:
Next week has three parts. First, read Line 2 carefully, especially expected future-task costs and Courteous Anticipation. Second, search for real and simulated household datasets that cover object movement over time, routines and preferences, activity continuation and interruption, search and correction behaviour, partial observability, and responses to robot actions. Third, use that evidence to judge which of the three directions gives the strongest and most testable contribution. I would really value your feedback on which direction to pursue.

DETAIL:
Line 2 papers:
- Dhakal, Talukder & Stein (ICRA 2023);
- Anticipatory TAMP (RA-L 2026);
- Talukder, Arnob & Stein (arXiv 2411.12837, submitted to ICRA 2025);
- Courteous Anticipation (arXiv 2607.20289).

IF ASKED:
Q: Collect our own data? A: Tom's 12-11 note suggests a real multi-day dataset would be very valuable; its scope will be decided after the search.

SOURCES:
Tom Slack 2026-12-11. Register rows L2-1 to L2-4.
