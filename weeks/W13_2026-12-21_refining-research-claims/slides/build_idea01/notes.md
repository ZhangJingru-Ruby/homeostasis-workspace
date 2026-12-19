Speaker notes for the W13 Idea 01 module (one block per physical slide; parsed by build_idea01.py).

=== 1
SAY: Last week Tom pointed us to Greg Stein's preparation work, so this module puts the two closest lines side by side. Patel and Chernova score a proactive robot by the goals the human completes. The value of a trajectory is the sum of v over completed goals, and the robot maximises the expected change in that value minus the change in cost, relative to a no-robot trajectory. Dhakal, Stein and colleagues instead reduce the expected cost of future tasks. The anticipatory cost of a state is the probability-weighted optimal cost of each future task from that state, and preparation chooses the state that minimises it. Both objectives are about tasks: achieving goals, or making future tasks cheaper. Our question is: what if the arrangement of the home is itself something the human values?

MECHANISM:
- Patel: value enters only through completed goals g_t in G_c. The robot helps by raising ΔV or lowering ΔC (Eq. 5–6).
- Dhakal: a state is good if future tasks τ ~ P(τ) are cheap from it (2023 Eq. 3). Preparation is the argmin over states (Eq. 4). AntTAMP carries this to continuous TAMP (§3.2 Eq. 2–3).

DETAIL:
- Notation: Patel writes V(ξ) (Eq. 2). We add the subscript "goal" to contrast it with V_state on slide 3. h_t is Patel's hidden user state (hunger, fatigue, external events).
- Dhakal 2023 writes V*_A.P.(s) = Σ_τ' P(τ') V*_τ'(s). We rename it C_ant(s) because it is a cost, which keeps it apart from the values V.
- "2023–2026" spans Dhakal et al., ICRA 2023 (arXiv 2305.04692) and Anticipatory TAMP (arXiv 2407.13694; RA-L 2026).

LIMITS: This contrasts the objectives as instantiated in these papers, not their representational capacity.
- Patel's general formalism can include tidying goals and preferences, because v depends on s_t and h_t.
- Anticipatory planning already acts without a current task (preparation).
- Both lines already support timing, preparation and tidying in suitable settings.
- So the claim is not "they cannot". It is that their instantiated objectives value goals and future task costs, not persistent household states.

SOURCES:
- Patel & Chernova, arXiv 2609.28910, §II-A Eq. 2, 5–6 and §III-A3 (π^r = argmax E[ΔV − ΔC]).
- Dhakal et al., arXiv 2305.04692, §III-B Eq. 3–4.
- Dhakal et al., arXiv 2407.13694, §3.2 Eq. 2–3.
- All three verified against the arXiv PDF text on 2026-12-19: weeks/W13_2026-12-21_refining-research-claims/slides/2026-12-19_source-register-idea01.md.
- W12 feedback: weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Meeting with Tom and Yixuan.txt L57, L63.

IF ASKED:
- "Patel's v(g, s, h) already depends on the state. Isn't this covered?" Only if a tidying goal is in the goal set. The question is whether persistent state value is represented and learned without being an upcoming goal. A recurring tidying goal is our strongest baseline (slide 4).
- "Isn't preparation exactly this?" Preparation optimises expected future task cost. The book case on the next slide holds the future task cost fixed while the preferred state differs.

=== 2a
SAY: Last week Tom asked for an example that the extension covers and the previous work does not. Here is one. The resident has finished reading and left the book on the dining table. Nobody needs the book again within the horizon, and we do not predict that the human will put it away. Later, the robot will set the table. The sideboard is next to the table, so it is cheap. The bookshelf is further away, but this household keeps books on the shelf. A GAP-style policy leaves the book until a relevant goal appears. A task-cost preparation planner may move it to the sideboard if clearing the table early is worthwhile. A state-aware policy moves it to the shelf if the state benefit justifies the extra cost. These are illustrative decisions, not outputs of any algorithm.

MECHANISM: Every policy faces the same goals and future tasks; they differ only in what they value. The bookshelf move costs more and returns no task benefit within the horizon. Only a value on the household state makes it worthwhile.

DETAIL: Early vs late restoration (a thought experiment; not shown on the slide).
- Two trajectories have identical realised goal values, identical action costs and the same final state.
- The only difference: the robot restores the book at 14:00 in one and at 21:00 in the other.
- Goal value and task cost cannot tell them apart. The time-averaged state deviation (V_state, slide 3) differs by seven additional hours of exposure.
- This isolates the duration term.

LIMITS: Illustrative, not measured.
- Assumptions: the resident knows where the book is, or search costs are held equal across destinations; no future book retrieval within the horizon; no predicted human relocation; all moves are feasible.
- No universal ranking of policies is implied. With other costs or preferences, the decisions change.
- A finite horizon does not show that a real household preference is intrinsic rather than instrumental. It may stand in for a longer-horizon search cost.

SOURCES:
- weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md (Example / formulation).
- Patel & Chernova §III-A: GAP = grounding, anticipation, planning; candidates come from current and future task graphs.
- Dhakal et al. 2023 Eq. 4 (preparation).
- The example is authored (a declared prior), not data.

IF ASKED:
- "Patel could add a tidying goal." Yes. An explicit recurring or time-sensitive tidying goal is our strongest alternative and a required baseline (slide 4).
- "Why not add the resident's search cost to the task planner?" That is the second strong alternative. The controls in the next builds hold search costs fixed to separate it.

=== 2b
SAY: Control 1: cancel the table setting. Now neither task-driven policy has a reason to touch the book: there is no relevant goal and no future task cost. The state-aware policy still returns it to the shelf. Maintenance can still matter when nothing is planned.

LIMITS: Relative to the base case, only the future table-setting task is removed (the dashed plates disappear). Everything else is unchanged. Illustrative.

=== 2c
SAY: Control 2: a different household with the same task and search costs. This household keeps current books on the sideboard. The task-driven decisions do not change, because nothing they value has changed. The state-aware decision follows the household: WHERE changes.

LIMITS: Only θ changes (the household's acceptable resting places, shown by the dashed blue slot). Task costs and resident search costs are held equal by construction. Here the decision coincides with the task-cost planner's, which is incidental.

=== 2d
SAY: Control 3: the reading is not finished, so the resident will come back to it. The shelf is still the right resting place, but resting is not yet applicable. Moving the book now could add a retrieval cost for the resident, so the state-aware policy should wait: WHEN changes. I grey out the two task-driven policies because their choice here depends on whether they model the resident's return, and I do not want to claim one.

MECHANISM: q_t(o) = 0 while the reading commitment in z is active. The preferred-slot marker fades to show this. q is applicability, not a hard veto: a MOVE remains possible.

LIMITS: Illustrative. In practice the unfinished state is latent (z) and must be inferred. The retrieval cost of a premature MOVE belongs in the task/human cost term, not in D.

=== 3
SAY: Here is what we propose to add. We keep Patel's task objective, the expected change in goal value minus cost. Next to it we add a state-maintenance objective, the expected change in V_state. We report the two as a pair rather than summing them. V_state is minus the time-average of a deviation D over the episode. The minimal D runs over objects. For each object, it asks whether the object is outside its household-acceptable set; that is WHERE. That check is weighted by q, whether the resting preference currently applies given latent activities; that is WHEN. Duration enters through the time integral: the earlier the home is restored, the less deviation accumulates.

MECHANISM: Same goals and costs, different state occupancy. V_state separates trajectories that goal value and task cost treat as equal (early vs late restoration).

DETAIL:
- θ: household preference parameters.
- Θ_θ(o): acceptable resting locations of object o.
- ℓ_t(o): location of o at time t.
- z_t: latent activity commitments.
- q_t(o) in [0, 1]: applicability of o's resting preference under z_t. It is not a hard action veto.
- ΔV_state(π) = V_state(ξ^π) − V_state(ξ′), where ξ′ is the no-robot counterfactual, as in Patel.
- Task-related search, retrieval and recovery stay in the cost term, not in D.

LIMITS:
- Proposed, not implemented or tested.
- No scalar, weights, ε-constraint or dominance rule is approved. The policy rule and the learning algorithm are deferred.
- Our canonical W07 outcomes ΔE_H and M_h remain unchanged and are narrower metrics. Neither this pair nor ours is exactly Patel's net benefit.

SOURCES:
- weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md.
- Patel & Chernova §II-A Eq. 5–6 and §III-A3.
- W07 MEDOC §2: weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md.
- W11 formulation addendum F1 (unchanged).

IF ASKED:
- "Why not one scalar?" A weight would hide the trade-off we want to measure. First show whether the pair moves differently across policies.
- "Isn't D just a goal in disguise?" A time-sensitive maintenance goal could encode it. The claim is about representing and learning persistent, personalised, activity-conditioned state value, not about notation.

=== 4
SAY: So this is a Type 2 claim: a variation of Patel's setting plus a proposed approach. The variation is persistent, personalized, activity-conditioned household-state value. The limitation we expect is that task-driven assistance can overlook valuable maintenance actions, even with accurate task predictions. The proposed approach reasons jointly about task benefits and desirable household states. In one line: learn what the human wants to do, and what the human wants their home to be like. This is a hypothesis; nothing is tested yet.

DETAIL: One possible instantiation generates explicit maintenance candidates alongside GAP's task candidates and evaluates both objectives. It is not a chosen algorithm.

EXPERIMENT:
- A discriminating test holds the task predictions, the legal action space and the action costs fixed.
- It compares a task-driven policy, a task-cost policy with resident search cost, and a state-aware policy on the pair (J_task, ΔV_state).
- Household preferences and state value must be evaluated independently of the method, not by the model the method uses. This avoids a circular evaluator.

LIMITS:
- Hypothesis, not verified.
- No guaranteed Pareto dominance or monotonicity.
- A time-sensitive maintenance goal could encode the proposed objective. If so, the contribution is the learned, activity-conditioned representation, not the objective.
- No evidence yet on real-world prevalence.

SOURCES:
- weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_spec_idea01-slides-v1.md (Slide 4).
- weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md (Open questions and boundaries).

IF ASKED:
- "What is the strongest alternative?" Two: (1) an explicit recurring or time-sensitive tidying goal in Patel's goal set; (2) a task-cost planner that includes the resident's search cost. Our method must add something beyond both.
- "What would falsify it?" If the strong alternatives reach the same pair of outcomes with matched task predictions, action space and costs, then state value adds nothing.
