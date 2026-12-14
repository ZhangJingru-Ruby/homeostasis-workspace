=== 1
SAY:
Last week Tom suggested that we move toward an engineering-science contribution: pick one line of papers and make a concrete claim. That claim is either a better method in the same problem setting, Type 1, or a meaningful variation of the setting where existing methods may struggle, plus a better method, Type 2. Our WHERE and WHEN work gives us a foundation for this. This week I read Line 1, Patel and Chernova, and Line 3, the 2026 when-to-act papers. Today I want to present three preliminary directions and hear which one you think is worth turning into a concrete claim.

LIMITS:
This is a preliminary literature review. There are no new experiments this week. All three directions are candidates, not verified contributions. Line 2 (Stein's anticipatory planning) has only been checked for identity and abstracts; the close reading is next week.

SOURCES:
weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Tom_Suggestion_in_Slack.md (2026-12-09 Type 1/2; 2026-12-10 "engineering science"; 2026-12-11 "start in the real world"). Source register: slides/2026-12-14_source-register.md.

=== 2
SAY:
Patel and Chernova's 2026 paper gives a unified formalism for proactive robots, and I will use it as our reference frame. The human acts toward goals. The robot acts from the state and the interaction history. Both act on one shared environment. The robot is judged by its effect relative to a world without the robot: the extra goal value it enables minus the extra human and robot cost it causes. Their highest level, unprompted proactivity, is our case: the robot knows neither the goal nor the human policy, only the state and the history. With Tom's two claim types in mind, the question is where our WHERE and WHEN work extends this.

DETAIL:
Simplified from Patel & Chernova (2026), arXiv 2609.28910, §II-A.
- Human: a^h_t = π^h(s_t, g_t).
- Robot: a^r_t = π^r(g_t, π^h, s_t, ξ_0:t−1) (Eq. 4).
- Trajectory: ξ = s_0, a^r_0, a^h_0, s_1, …; the state "evolves under the joint actions". There is no explicit transition function.
- V(ξ) = Σ over completed goals of v(g_t, s_t, h_t), where h_t is a hidden user state such as hunger or fatigue.
- C_h = Σ c_h(a^h_t). C_r is often assumed zero.
- ΔV = V(ξ) − V(ξ′) and ΔC = (C_h + C_r)(ξ) − (C_h + C_r)(ξ′), where ξ′ is the no-robot trajectory. π^r = argmax E[ΔV − ΔC] (§III-A3).
- Levels (§II-B): L0 reactive (everything known), L1 collaborative (goal known), L2 unprompted, π^r(s_t, ξ_0:t−1).
- On the slide: superscripts are written as underscores, h_t is omitted, the history is written as ξ, and the levels are reduced to one comment line.
- Their method for L2 is GAP (Grounding, Anticipation, Planning). An LLM curates and labels goals. Task graphs, a particle filter and a transformer are learned to anticipate upcoming goals. A heuristic planner scores candidate placements, partly with a learned acceptance estimate. It learns from passive object-relocation logs.

LIMITS:
The framework already contains human cost and a hidden user state. Its appendix discusses preferences (under cost modelling), partial observability and multiple users as extensions. Our directions therefore concern problem instances, evaluation models and decision methods, not missing terms in the formalism. W07 keeps two outcomes (ΔE_H, M_h); we do not adopt their scalar ΔV − ΔC.

SOURCES:
arXiv 2609.28910v1 §II-A (Eqs. 1–6), §II-B, §III-A3, §V, App. B. Register row L1-3. Contract correction 1: the objective is written as Δ relative to the no-robot trajectory, not as V − C_h − C_r.

IF ASKED:
Q: Why L2? A: Homeostasis gets no task request and no human plan; it decides WAIT or MOVE from public history only, which is exactly π^r(s, ξ).
Q: Is GAP our baseline? A: It is the natural Type 1 baseline for Ideas 1 and 2, adapted to our observation and action interface with matched information.

=== 3
SAY:
Roughly, existing work emphasises one of two things. Task-centred work anticipates what the person needs and supports ongoing or future tasks. Patel's SLaTe-PRO predicts upcoming object use and activities. Their 2026 GAP anticipates goals and prepares objects ahead of time. Zhang and colleagues help during a known multi-step plan without interrupting it. Lee and colleagues remember the phases of an activity to decide when to help. Placement-centred work learns which arrangements a household accepts and restores them: Housekeep, My House My Rules, TidyBot and ConSOR. These are emphases, not clean categories, and several papers sit in both.

DETAIL:
- STOT (Patel & Chernova, CoRL 2022): a spatio-temporal GNN that predicts where and when objects move. This is placement reasoning in service of tasks.
- SLaTe-PRO (Patel, Prakash & Chernova, CoRL 2023): predicts object relocations and activities, and can query the user.
- GAP (Patel & Chernova 2026): anticipates goals; its planner scores placements with a learned acceptance estimate.
- Zhang et al. 2026 (Assistance Without Interruption): NIABench in AI2-THOR. The human's step list is given and fixed, and non-interruption is a hard requirement.
- Lee et al. 2026 (CoRL 2026): Procedural Assistance Memory, a finite-state machine of activity phases with assistance rules, updated by daily reflection.
- Liu et al. 2026 (also Line 3, not on the slide): a VLM reasons over before/after snapshots of state changes.
- Housekeep (ECCV 2022): crowdsourced placement preferences; find and rearrange misplaced objects.
- My House, My Rules (CoRL 2021): a GNN-VAE preference vector learned from 75 users.
- TidyBot (IROS / Autonomous Robots 2023): an LLM summarises a few user placement examples into rules.
- ConSOR (IROS 2023): completes an arrangement from a partially arranged scene.
- Bold references come from Tom's suggested lines.

LIMITS:
These are broad emphases, not mutually exclusive categories. Patel's own line already mixes the two (STOT and SLaTe-PRO predict relocations; GAP learns placement acceptance). Line 2, Stein's anticipatory planning, reasons about the future costs of the states that plans leave behind; it is neither purely task-centred nor placement-centred.

SOURCES:
Register rows L1-1, L1-2, L1-3, L3-1, L3-2, L3-3, R-1 to R-4.

IF ASKED:
Q: Why put GAP on the task side if it places objects? A: Its objective is goal value and user actions saved, and placement acceptance enters as a score for candidate moves. Persistent household-state value over time is not part of its objective. This is my interpretation of emphasis, not a claim that GAP cannot represent it.

=== 4
SAY:
Our setting, Homeostasis, combines these concerns as persistent household-state maintenance. Take interrupted cooking. The spice container is left on the counter. It may still be needed because the cooking is only paused, or it may be ready to be stored. To decide, the robot has to reason about WHERE this particular household accepts things, WHEN an activity is really finished and what the resident may need next, and OVER TIME, how its interventions change the household across days, even when nobody asked for anything. So the value of a good household state and the value of the immediate task can differ.

MECHANISM:
Canonical formulation (W07 MEDOC, extended by the F1 addendum): WAIT or MOVE one object, from public history only. Two outcomes are reported as a pair, never as a scalar:
- ΔE_H, the human effort saved, in seconds of searching, retrieving, clearing and recovering (eq. 1–2).
- M_h, the time-averaged household preference burden (eq. 4), with a household-specific, set-valued acceptable-placement set Θ_h(o, c).

DETAIL:
Cooking user case (W07 §3): at 18:05 the spice is put down on the counter; at 18:06 the robot decides. In future A the resident resumes and uses the spice; in future B the counter must be cleared for a new task. The same MOVE helps in B and hurts in A.

LIMITS:
Households and residents in our simulation are authored. Context-dependent preferences Θ_h(o, c) are a proposed extension (W07 §2B).

SOURCES:
weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md §1–3; weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md; CONTEXT/STATE.md (canonical formulation).

=== 5
SAY:
So the first candidate claim is Type 2, a problem variation. We keep Patel's framework but study household-state maintenance over repeated days. Preferences about the arrangement persist and are household-specific, often with several acceptable places. Whether an activity is finished or will continue is hidden. The robot intervenes without explicit task requests. And we report human effort and time-averaged preference burden as two separate outcomes. The hypothesis is that task-oriented assistance may be insufficient here. We could test it by adapting task-oriented baselines, for example a GAP-style policy, and comparing them with state- and activity-aware policies under matched observations and realistic resident behaviour.

LIMITS:
- Patel's formalism can represent this setting: state value can enter through v and the hidden user state h_t. The question is whether existing *instantiated* methods perform well when persistent arrangement value and latent activity needs drive the decisions.
- No such experiment has been run.
- Risk: a task-oriented method with one added state term might close the gap. The contribution would then be the problem instance, not a method.
- "Realistic resident behaviour" needs grounding in real data (Tom, 12-11).

IF ASKED:
Q: What would falsify it? A: If an adapted GAP-style policy matches the state- and activity-aware policies on both ΔE_H and M_h across households and routines, this variation does not break existing methods.
Q: What is matched? A: The same public observations, action space, households, seeds and resident behaviour for every policy, plus an oracle with access to the hidden activity state for headroom.

SOURCES:
W07 MEDOC §2 (eq. 2, 4, 6); arXiv 2609.28910 §II-A, §V (GAP).

=== 6
SAY:
Idea 2 starts from Patel's closed-loop evaluation. Their simulated user follows routines from the HOMER+ dataset in VirtualHome. When it notices that the robot has moved an object, an LLM sees the day's history and the user's planned actions for the next two hours. It then decides to accept the move, undo it, or redirect the object to where it will next be needed. Their main finding is that offline evaluation overstates performance: prior methods drop sharply once the user reacts. Related work models other human factors: avoiding interruption, remembering activity phases, and the future costs one agent's actions impose on others.

DETAIL:
- **Patel & Chernova 2026, §IV-A1 and App. D-B2.** The LLM is gpt-4o-mini. It is queried per robot move, except when the move matches the user's next action. The prompt frames the decision as "you just noticed the robot moved…", and the paper's terms are accept/allow, undo and redirect.
- **Patel & Chernova 2026, scripted alternative user.** It does not react at the moment of the move; it relocates an object only when the object is not where it expects it.
- **Metrics (§IV-A2).** Net actions saved (skipped minus undo), perturbed actions and F1. "Uniform cost per action, except for perturbations."
- **Offline vs closed-loop F1 (§IV-B).** SLaTe-PRO 0.634 offline drops to 0.216 (LLM user) and 0.264 (scripted user). STREAK 0.677 drops to 0.002 and 0.296.
- **Zhang et al. 2026.** The human's plan is given and fixed, so there is no closed loop. Non-interruption is a hard requirement. Human effort is measured as HumanStepSaved.
- **Lee et al. 2026.** Activity-phase memory, a finite-state machine updated by daily reflection.
- **Courteous Anticipation (Talukder, Phillips & Stein 2026).** It involves several robots. Each robot learns a GNN estimate of the cost of its own future tasks, trained offline on planner-solved sampled tasks. The planner minimises its own immediate cost plus the sum of every robot's estimated future cost. Humans are not modelled.

LIMITS:
- These papers do model human cost: Patel counts user actions saved and perturbed, and Zhang counts human steps saved.
- Patel's authors state that action costs are uniform and that the LLM user proxy should be validated in real user studies (§VII).

SOURCES:
arXiv 2609.28910 §IV-A1, §IV-A2, §IV-B, §VII, App. D-B2. arXiv 2605.01368 §I, III-B, V-A, VI. arXiv 2610.21211 abstract. arXiv 2607.20289 §IV Eq. 3, §V-B, §VII. Register rows L1-3, L3-1, L3-3, L2-4.

IF ASKED:
Q: Is Line 3's strict no-interruption right? A: Tom's hotel case, where the user wants everything reset regardless, suggests it can be a preference rather than a rule. That is a candidate variation, but not the focus today.
Q: Human as the other agent (Tom's seed c)? A: Courteous Anticipation trains each robot's future-cost estimator from planner rollouts. For a person that estimator would have to be inferred from passive observation. I will read this closely next week.

=== 7
SAY:
Our own resident model suggests another way to represent the human response. In interrupted cooking, the robot may move the spice while the resident is away. Nothing visible happens at that moment. The consequence appears later, when the resident comes back. They look where they expect the spice to be, perhaps search, retrieve it, need the counter cleared, correct the placement, or simply accept and adapt to the new arrangement. So a useful human model should generate consequences through these encounters. Three moments differ here: when a response is modelled, when the behavioural consequence actually happens, and when the robot can observe it.

MECHANISM:
The W11 resident (hh2) works as follows:
- It keeps a private, placement-level memory per object, updated only by its own actions, its own inspections, or being informed.
- Search is context-dependent. When starting a new activity it looks at the acceptable (habitual) places first; when resuming, it looks first where it remembers leaving the object. Inspection is local.
- Missing-object reactions are search or trust.
- Times come from a declared model (walk 1.0 m/s, inspect 4 s, take 3 s).

DETAIL:
How this compares with Patel:
- Their LLM user decides allow, undo or redirect when it notices the move, using the next ~2 h of its plan.
- Their scripted user already acts at the point of need: it relocates an object that is not where it expects.

Our candidate extension has four parts:
- an encounter-triggered response grounded in the activity context (start vs resume);
- a search cost that depends on where the object went;
- consequences that the robot may never observe;
- attribution of a delayed cost back to the robot action that caused it.

LIMITS:
- This is a candidate modelling mechanism, labelled "Proposed" on the slide. I do not claim it is more realistic than an LLM user; that needs real human evidence.
- The W11 resident is scripted, its households are authored, and its seconds are simulated.
- Novelty risk: Patel's scripted user overlaps with the "encounter" part. The delta must be shown against both of their user models.

SOURCES:
weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT I/act1_build/act1_notes.md (=== 1-6; homeostasis@0dca140 hh2/resident.py#expected_order, acquire, look, TimeModel). F1 addendum. arXiv 2609.28910 §IV-A1, App. D-B2.

IF ASKED:
Q: Is the encounter model more realistic? A: Unknown. It is a hypothesis. A real multi-day dataset of where people look for and put things (Tom, 12-11) would test it.

=== 8
SAY:
If human consequences arrive through encounters, the robot should anticipate them before acting, not only measure them afterwards. This unifies two of Tom's suggestions: not all wrong placements cost the same, and optimise the user's search rather than the robot's placement accuracy. In W07 we already defined human effort as search, retrieval, clearing and recovery time. Placements differ: the far counter and a closed cupboard are both "wrong", but they cost very different amounts to recover from. So a candidate method would predict these downstream costs and future encounters, and choose WAIT or MOVE for better expected human outcomes.

DETAIL:
Possible inputs:
- uncertainty about when the object is next used;
- where the resident will search first (start vs resume);
- the household's placement preference;
- future task needs, such as counter space;
- resident-specific recovery behaviour (search vs trust).
Related priority question (book vs mug): put away first what will be needed last.

LIMITS:
- Human cost in assistance planning is not new. Fern et al.'s decision-theoretic assistant (IJCAI 2007, JAIR 2014) minimises user effort, Patel's framework has C_h, and Stein's anticipatory planning learns the expected cost of future tasks.
- The potential novelty is narrower: learning and predicting household-specific, encounter-dependent, delayed intervention costs, and using them to choose proactive actions.
- Human effort (ΔE_H) and preference burden (M_h) stay separate. No new objective has been approved.
- Circularity risk: if we author the resident's search model, a search-aware robot wins by construction. We need a misspecification test or real data.

SOURCES:
W07 MEDOC eq. 1–2, 4, 6. Tom Slack 2026-12-09 seeds (a) and (b). arXiv 2609.28910 §IV-A2 (uniform action cost). Register rows R-5, L2-1.

=== 9
SAY:
This gives two possible claims. The Type 2 claim is about the closed-loop human model. Hold the robot's action traces and the underlying human activities fixed, swap the human-response model (including a carefully reconstructed Patel-style user), and ask whether recovery effort, its timing, the feedback the robot sees and, most importantly, the ranking of policies change. The Type 1 claim is about the policy. In one common setting, compare policies that use different estimates of future human cost: a GAP-style policy, a placement or timing heuristic, a human-consequence-aware policy, and an oracle upper bound, all with matched information.

EXPERIMENT:
- **Type 2.** Fixed action traces × {LLM user (Patel-style), scripted point-of-need user, encounter-conditioned resident}. Outcomes: ΔE_H, M_h, timing of consequences, observed feedback, and the rank correlation of policies across human models.
- **Type 1.** The same households, seeds, observations and action space for every policy. The oracle gets the true future relocations, as in Patel's oracle.

LIMITS:
- These are candidate hypotheses, not results.
- The Type 2 claim is convincing only if at least one human model is calibrated against human evidence.
- A null result would also be informative: if the policy ranking does not change, the details of the human model do not matter for evaluating policies.
- Baselines must be adapted fairly, with no privileged inputs.

IF ASKED:
Q: Which first? A: Type 2 is cheaper because it reuses traces and needs no new learner. Type 1 is the method claim Tom asked for. This is my interpretation, and I would like your view.

=== 10
SAY:
Idea 3 is about information. SLaTe-PRO, from Patel's line, is a strong starting point. It predicts future object relocations and activities from routine history. When it is uncertain, it can ask the user one question: an activity query, like "will you be having dinner soon?", or an object query, like "will you have cereal today?". It picks the question with the highest expected information gain, which is the expected reduction in entropy of its relocation predictions, and asks only if that gain is above a threshold. The answer then corrects the model's latent state and updates the predictions.

DETAIL:
- **Selection (§5.2).** EIG = Σ_u p(u) [H(p_reloc) − H(p_reloc | u)]. The candidates are the activity query plus the objects without confident predictions; objects above 90 % confidence are excluded. The threshold is 0.5, with one query per prediction (§7.3).
- **Updating from the answer.** An activity answer is encoded and blended with the predicted latent (weight 0.8). An object answer corrects the latent, and the rollout is recomputed.
- **Model.** A transformer encoder, a GNN decoder and a latent temporal transformer.
- **Results.** F1 0.43 (prior work) → 0.57 → 0.60 with queries. SLaTe-PRO queried about 18 % of its predictions, against 8 % for STOT.

LIMITS:
Query selection is a heuristic computed from a learned predictive model; it is not a trained query policy. Information is measured on predictions, not on the downstream assistance decision.

SOURCES:
arXiv 2309.06252v2 §4, §5.2, §7.3; PMLR 229 (CoRL 2023). Register row L1-2.

=== 11
SAY:
Querying the user is only one way to acquire information. A robot can learn passively, by observing routines, and in our setting also by WAITing: our F1 addendum showed that once the robot moves an object, it can no longer see whether the resident would have come back for it, so waiting is itself a way to gather evidence. It could do active sensing, choosing when and where to LOOK. And it can actively ask. These three differ in cost, in what they assume the robot can observe, and in what they reveal.

DETAIL:
- **Passive.** The F1 addendum states that a MOVE right-censors WHEN evidence: the robot observes only (min(τ, m), 1[τ ≤ m]).
- **Active sensing.** Viewpoint, timing and coverage. The W11 Phase IV observation study compared fixed, routine, adaptive and external sensing on a replay (EVIDENCE_READY, not reviewed).
- **Active querying.** About intention, preference or object use. A query has an interruption cost, which is why Zhang et al. treat non-interruption as a hard rule.

LIMITS:
Only WAIT and MOVE are in our canonical formulation; LOOK and ASK are proposed, as the slide tags show. Patel 2026 assumes a fully observed environment (Fig. 1) and treats partial observability as an extension (App. B-C).

SOURCES:
weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md §1. W11 README (Phase IV). arXiv 2609.28910 Fig. 1, App. B-C. W11 meeting: Yixuan, "active perception plus object search".

=== 12
SAY:
So the candidate third direction is decision-relevant information acquisition for proactive assistance. Information can reduce uncertainty without changing what the robot should do. Before acquiring information, we can ask three questions. Will it change our action? Will it improve human outcomes? Is it worth what it costs to observe or to ask? Different uncertainties may call for different actions: where an object is may call for a LOOK, whether an activity is unfinished for a WAIT or an ASK, and the household's preference for an ASK or for more passive observation.

DETAIL:
- **Candidate Type 2.** Proactive assistance with explicit LOOK and ASK actions and acquisition costs, under partial observability.
- **Candidate Type 1.** Choose among WAIT, LOOK and ASK by the predicted downstream decision value (the expected change in ΔE_H and M_h caused by the decision) rather than by entropy reduction alone. The baseline is SLaTe-PRO-style EIG selection.

LIMITS:
- Value of information is classic: Howard 1966. Krause & Guestrin (JAIR 2009) show that it is hard to compute even in simple models. Preference elicitation has been formulated as a POMDP (Boutilier 2002), and active perception goes back to Bajcsy (1988).
- The potential contribution is a specific decision problem and method for human-centred proactive assistance, not value of information itself.
- With two outcomes, "decision value" needs a comparison rule that does not collapse them into a scalar (a Pareto comparison or a constraint). That is open.
- None of this is implemented.

SOURCES:
Register rows R-6 to R-9, R-5, L1-2.

IF ASKED:
Q: How would decision value be measured with two outcomes? A: Report the probability that the acquired information changes the chosen action, plus the expected change in each outcome separately.

=== 13
SAY:
Next week has three priorities. First, read Line 2 critically, especially future-task cost and courteous anticipation, because that is the most natural bridge to Greg's group. Second, search for household datasets and simulators that cover object relocations, routines, preferences, human responses, longitudinal behaviour and realistic observation limits; this follows Tom's advice to start in the real world. Third, keep sharpening the three ideas into concrete Type 1 and Type 2 claims, with fair baselines and a minimum informative experiment. My question for you: which direction offers the most meaningful extension of existing proactive-assistance research?

DETAIL:
Line 2:
- Dhakal, Talukder & Stein, ICRA 2023.
- Anticipatory TAMP, RA-L 2026.
- Talukder, Arnob & Stein (arXiv 2411.12837, submitted to ICRA 2025).
- Courteous Anticipation, 2026.
Dataset criteria: object relocations, human routines, household preferences, human interaction and response, longitudinal behaviour, realistic observation limits.

IF ASKED:
Q: Should we collect our own dataset? A: Tom's 12-11 note suggests it would be very valuable. The scope (homes, days, sensing) is to be decided after the dataset search.
Q: Should we contact Maithili Patel? A: Yes, once one claim is chosen, so the conversation is concrete.

SOURCES:
Tom Slack 2026-12-11. CONTEXT/STATE.md next steps. Register rows L2-1 to L2-4.
