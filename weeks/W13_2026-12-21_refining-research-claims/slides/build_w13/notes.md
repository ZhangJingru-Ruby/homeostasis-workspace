Speaker notes for the W13 deck (one block per physical slide key; parsed by build_w13.py). Blocks 2a–2d come from build_idea01/notes.md; block 2.3 is prefixed to the Idea 01 slide-3 notes.

=== cover
SAY: This week I bring one idea instead of three. The title is the claim: maintain the home, not just the next task. I will go from the problem to the claim to the approach, and the approach is where last week's information-acquisition idea now lives.

SOURCES: weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-20_research_idea02-approach-logic.md (fill-in v2.1, approved logic skeleton).

=== L1
SAY: Here is the whole argument on one slide, and I will come back to it twice. The problem part asks what existing work considers, what it misses, why that matters, and what we want to design. The claim part names the reference formulation, what it does not score, our change, and the claim. The approach part does the same for methods: what exists, what they miss, why they fail on our problem, what we propose, and why it should win. I start with the problem.

LIMITS: Last week's Idea 2 (encounter-conditioned human model) is not in this deck. Idea 3 (information acquisition) is now the approach layer of Idea 1, following Yixuan's suggestion (W12 L144).

SOURCES: W12 meeting transcript L132 (commit to one direction), L135-138 (entanglement), L144/L153 (define the information gain).

=== 1.1
SAY: Three lines of work are close to us, and all three are about tasks or about one-shot placement. Patel and Chernova learn routines and help with the goals the human is about to pursue; their value sums over completed goals only. Greg Stein's anticipatory planning lets the robot act without a current task, but the reason is always to reduce the expected cost of future tasks. The tidying lines learn where things belong in this household, but they tidy once; there is no time axis.

DETAIL: Patel writes V(ξ); the subscript goal is ours, to contrast with V_state later. Dhakal 2023 writes V*_A.P.(s); we call it C_ant because it is a cost. The tidying column stands for placement-centred lines such as Housekeep, TidyBot and My House, My Rules (W12 deck, slide 5); none is cited by name on the slide.

LIMITS: This is the objectives as instantiated. Patel's v(g, s, h) can in principle contain a tidying goal; anticipatory planning already supports preparation. The claim is not "they cannot", it is "they do not value the state between tasks".

SOURCES: Idea 01 source register P-1, D-1, D-2 (verified against arXiv PDFs 2026-12-19); W12 redesign register (tidying lines).

IF ASKED: "Stein's preparation already acts without a goal." Yes, and the book example holds the future task cost fixed while the preferred state differs, which is where the two separate.

=== 1.2
SAY: What none of them considers is that the state of the home between two tasks has value of its own. That value accumulates over time: a book on the dining table for seven hours is not the same as one hour. It differs per household: the same book belongs on the shelf in one home and on the sideboard in another. And it depends on the current activity: while the resident is reading, the book on the table is not wrong at all.

MECHANISM: Same goals, same actions, different state occupancy. The early-versus-late restoration thought experiment (Idea 01 notes) isolates the duration term.

LIMITS: Illustrative time axis; the clock times are authored, not data. Whether real households carry non-instrumental state preferences is an open empirical question (Idea 01 freeze).

SOURCES: fill-in v2.1 §1a; weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md.

=== 1.4
SAY: So we want one decision that weighs two values: the task benefit the human receives, and the state of the household. We report them as a pair and never sum them, because a weight would hide the trade-off we want to measure.

LIMITS: No weights, scalar or constraint are approved (Idea 01 freeze). The policy rule that compares the pair is deferred.

SOURCES: fill-in v2.1 §1a.

=== 2.1
SAY: Our reference work is Robots That Take Initiative. The human acts on their own goals; the robot sees the scene and the history and chooses actions. The value of a trajectory is the sum, over completed goals, of the value of each goal. The robot maximises the expected change in value minus the change in human cost, where the change is measured against the same household without a robot. The red mark is on the sum index: value enters only through completed goals.

DETAIL: Eq. 2, V(ξ) = Σ_{g_t∈G_c} v(g_t, s_t, h_t); Eq. 5-6 define ΔV and ΔC against the no-robot trajectory ξ'; §III-A3 gives π_r = argmax E[ΔV − ΔC]. h_t is the hidden user state. Robot cost C_r is often zero in their setting.

SOURCES: Patel & Chernova, arXiv 2609.28910, §II-A and §III-A3, verified against the PDF (Idea 01 register P-1).

=== 2.2
SAY: In their terms the gap is this: value is settled only at the moment a goal completes. Between two completions V_goal is a constant. So how long an object sits in the wrong place, in which household it counts as wrong, and during which activity it does not count as wrong, are three things the score never sees.

MECHANISM: The step function is a schematic of Eq. 2 over time: flat between completions, a jump at each completion. The flat segment is where our state value lives.

LIMITS: Schematic, not a plot of any run.

SOURCES: fill-in v2.1 §1a; Patel Eq. 2.

=== 2.3
SAY (W13 framing): Only the value term changes. The human model, the robot's action space and the comparison against the no-robot trajectory are all Patel's. What we add is a state value, accumulated over time, whose deviation factors into WHEN and WHERE.

DETAIL (symbol legend, kept off the slide): θ this household's preference; z_t the hidden activity state (paused or finished); q_t(o) whether object o should be at rest now; ℓ_t(o) where o is now; Θ_θ(o) the locations this household accepts for o. The pair reported is (E[ΔV_goal − ΔC], E[ΔV_state]).

=== 2.4
SAY: So this is a Type 2 claim: a variation of Patel's setting, plus a proposed approach. The limitation we expect is that task-driven assistance overlooks valuable maintenance actions even when its task predictions are perfect. The hypothesis is that explicit state-aware reasoning improves the trade-off in the settings where task benefit and maintenance diverge. In one line, from last week's freeze: learn what the human wants to do, and what the human wants their home to be like. Nothing is tested yet.

EXPERIMENT: Hold task predictions, legal actions and costs fixed; compare a task-driven policy, a task-cost policy with resident search cost, and a state-aware policy on the pair. Preferences and state value must be evaluated independently of the method.

LIMITS: Hypothesis. The strongest alternatives are an explicit recurring or time-sensitive tidying goal and a task-cost planner with resident search cost. No dominance or monotonicity is claimed.

SOURCES: fill-in v2.1 §1a; Idea 01 freeze and spec slide 4.

=== L2
SAY: Back to the line. We now have a problem and a claim. The approach is the next link, and I want to say clearly what it is not: it is not a second claim. Last week I presented information acquisition as a separate idea, and Tom asked whether partial observability is really entangled with the proactive decision. Here is the entanglement: the value term we just added depends on something the robot cannot see. So the approach is how Idea 01 decides.

SOURCES: fill-in v2.1 §0; W12 transcript L135-138, L144.

=== 3.1
SAY: Four existing approaches, and what each one knows from. GAP learns routines from passive relocation logs, predicts the next goals, generates candidate actions and acts. SLaTe-PRO adds questions to the human; which question is chosen by how much it reduces the uncertainty of the prediction, that is by entropy. Anticipatory planning acts on expected future task cost. The non-intrusive line treats interruption as a hard constraint: never interrupt.

DETAIL: SLaTe-PRO selects activity and object queries by expected entropy reduction of the relocation distribution, threshold 0.5, one query per prediction (2309.06252 §5.2). GAP = grounding + anticipation + planning with a learned acceptance model (2609.28910 §III). Zhang et al. 2026 (NIABench) make non-interruption a requirement, not a cost.

SOURCES: W12 register L1-2, L1-3, L3-1; Idea 01 register D-1, D-2.

=== 3.2
SAY: What they miss is that our extension changes what the robot needs to know, and where that knowledge lives. Patel's robot needs the next task, its time and where objects are. Those are facts of the scene and of the routine: you can look, and you can learn from logs. We need three more things. WHEN: is the reading paused or finished? That is an intention. It is invisible; waiting resolves it but costs hours; a question resolves it at once. WHERE: the place this household accepts for the book. That is a preference, rarely demonstrated, learnable by passive observation only slowly, and answerable once. And how much they care: the strength of the preference, which leaves no trace in object trajectories at all. Scene facts can be seen. Mental facts must be asked.

MECHANISM: Idea 01's value term contains q_t (applicability under z_t) and Θ_θ. Neither is a function of the scene s_t.

LIMITS: Patel 2026 Fig. 1 assumes a fully observed environment and lists partial observability as an extension (App. B-C). Patel's acceptance model does learn from user reactions; whether it can separate paused from finished is not verified [missing evidence]. W11 Phase IV compared fixed, routine, adaptive and external observation on PrplLab3D RGB-D; those results are EVIDENCE_READY and unreviewed, and are not used here.

SOURCES: fill-in v2.1 §1b table; W12 register L1-3.

IF ASKED: "Active sensing could resolve WHERE things are." Yes: the physical half of WHERE is a scene fact. Looking is a candidate under the same yardstick (slide 19 notes). The preference half is not.

=== 3.3
SAY: Why do these approaches fail on our problem? First, because the randomness got expensive. A routine says this household usually reads from two to three. It does not say how long today's reading lasts. Under Patel's scoring a wrong guess is cheap: the user notices, corrects it, and it counts as one error. Under our scoring the same wrong guess is charged per hour, in both directions. Too early, and the resident has to search for the book and was interrupted. Too late, and state value drains for every hour the book sits there. Same randomness, higher price, and no user correction closes it.

LIMITS: Illustrative axes. Patel's closed-loop user does react immediately (LLM user, §IV-A1); the scripted user relocates an object only when it is not where expected. Our scoring is the proposed V_state.

SOURCES: fill-in v2.1 §1b; W12 register L1-3 (§IV-A1, §IV-A2 uniform cost).

=== 3.4
SAY: Second, because the existing information criterion looks at the wrong thing. Two objects on the table after lunch: a book and a pair of reading glasses. The robot is fifty-fifty on both: is the reading over? The glasses live on this table anyway and will be needed for television, so whatever the answer, they stay. One bit of uncertainty, zero value. The book is different: finished means shelf, paused means stay. One bit of uncertainty, and the answer flips the decision. An entropy criterion would ask about either equally. A decision criterion asks only about the book. And note that watching the book cannot tell paused from finished at all; one question can. But a question interrupts.

MECHANISM: VOI = expected improvement of the decision from the answer. It is zero when the best action is the same under every answer, whatever the entropy.

LIMITS: Authored example. VOI itself is classical (Howard 1966).

SOURCES: fill-in v2.1 §1b; W12 register R-6.

=== 3.5
SAY: So what we propose is decision-value asking. Compare the two criteria. SLaTe-PRO picks the question that most reduces the entropy of where objects will go. We ask a question when the expected objective after hearing the answer, minus the objective now, exceeds the cost of one interruption. The question is about the activity state z or the preference θ, and the action is wait or move. J is the pair from Idea 01; how the pair is compared is the policy rule we have deferred. In words: ask when the answer can flip wait versus move, and the state-hours or search cost at stake exceed one interruption. Asking exists in SLaTe-PRO, and value of information is from 1966. Our delta is the variable we ask about and the yardstick we use.

DETAIL: Entropy criterion: 2309.06252 §5.2 (activity and object queries, threshold 0.5). Decision-theoretic VOI: Howard 1966; computing optimal VOI is #P-complete even for naive Bayes (Krause & Guestrin 2009), so any implementation will be myopic. Looking is a candidate action under the same yardstick (decision-aware sensing: Greigarn 2019, Ernst 2026); it is secondary here because the hidden quantities are mental.

LIMITS: Proposed. Writing the criterion in VOI form presupposes a way to compare the pair J; none is approved. c_ask is a cost in the same currency as ΔC (human actions / interruption).

SOURCES: fill-in v2.1 §1b; W12 registers L1-2, R-6, R-7, I-1, I-2.

IF ASKED: "How do you compare the pair?" Open. One candidate is to require no loss in state value and compare task benefit, but that is a policy rule we have not approved. "Why not just add asking to GAP?" That is the entropy baseline on slide 22.

=== 3.5b
SAY: Three kinds of questions have different economics. Where this household keeps the book, and whether they care, are one-time investments: ask once, early, and it holds for months. Whether today's reading is finished is a recurring question that returns with every activity; it is the main source of interruption and must be rationed, asked only when the stakes are high, for instance when a table-setting task is due. And timing: ask at a transition between activities, not in the middle of one.

LIMITS: Schematic week; the reading intervals are authored.

SOURCES: fill-in v2.1 §1b.

=== 3.6
SAY: Why this approach for this claim? The value of a question is computed from the state value, so it is a direct continuation of Idea 01, not a new problem. If the robot never asks, the approach collapses to GAP with maintenance candidates scored by state value, which is exactly the first baseline. Preferences and their strength come from the resident's answers, not from our own model, which removes the circular evaluator risk. And it turns Tom's stapling objection into a test we can lose: if a perceive-then-decide pipeline does as well, this layer is unnecessary.

LIMITS: Each line is an argument, not a result.

SOURCES: fill-in v2.1 §1b; W12 transcript L135-138.

=== 3.7
SAY: This is what we expect, and it is a hypothesis. Never asking cannot tell paused from finished and learns WHERE slowly. Asking by entropy spends interruptions on answers that change nothing, and asks about where things go rather than whether the activity is over. Always asking explodes the interruption cost. A timer, wait N minutes after the last touch, is the cheapest competitor and will be too early or too late wherever activity durations vary. Decision-value asking should gain state value and reduce search at the same number of questions or fewer. If the timer ties, the information story is unnecessary.

EXPERIMENT: Same households, same routines, same action costs; vary only the asking policy. Report the pair plus the number of questions and the interruption cost. Timer N must be tuned for the baseline, not chosen to lose.

LIMITS: Not tested. No simulator or dataset chosen yet; Patel's HOMER+ households are a candidate.

SOURCES: fill-in v2.1 §1b opponent table.

=== L3
SAY: Three questions for you. First, do we commit to this direction? Second, does decision-value asking belong in the first paper or the second? Third, how should the pair be compared, that is, which policy rule? After that I will search for the simulator or dataset and write the minimum experiment.

SOURCES: narrative §4; W12 transcript L150 (commit by the end of the next meeting).
