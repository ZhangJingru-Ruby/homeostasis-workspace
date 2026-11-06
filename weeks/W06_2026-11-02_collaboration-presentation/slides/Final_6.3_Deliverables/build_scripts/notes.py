# Speaker-note updates (executed inside build.py; S = slide list after reordering)

set_notes(S[0], """Homeostasis at home.
- The opening question: when and where should a household robot intervene - without being asked?
- I will first define the problem, then show what our current testbed and diagnostics reveal, then discuss potential directions, the challenges that make the problem nontrivial, and three open questions where we would value your perspective.""")

old3 = S[2].notes_slide.notes_text_frame.text
set_notes(S[2], """Learning WHERE, deciding WHEN.
- We formulate autonomous tidying as a sequential decision problem. There is no tidying request.
- Hidden WHERE: theta_h(o), the household-specific preferred resting placement of object o.
- WHEN: sigma_t(o), the object-use status tied to resident activities - HELD, PARKED, or RELEASED. Not every part of sigma is hidden: HELD can often be observed. The critical hidden distinction is PARKED versus RELEASED - whether the resident still has an unfinished commitment to the object - together with uncertain future object needs.
- The method never receives theta or the private status. They only show up indirectly, through what the robot can observe.
- Public history H_t = (y_0, a_0, ..., y_t), compactly (y_{0:t}, a_{0:t-1}). Each public observation y_t = (x_t, p_t, c_t, E_t, F_t): object locations x_t, resident location p_t, time/context c_t, observable interaction events E_t, and optional feedback F_t. F_t is part of the broader formulation; we are not claiming rich resident feedback is implemented in the current benchmark. Previous robot actions a_{0:t-1} are also part of the history.
- At every step the policy maps that history to an action: a_t = pi(H_t), either WAIT or MOVE(object, place).
- WHEN is a decision under uncertainty - we do not require an explicit 'activity finished' classifier.
- We evaluate outcomes as a vector, with no fixed weighting: timely tidying, accumulated mess, resident access failures, and robot moves.
Transition: To study this, we need a household that actually runs - so we built one.""")

set_notes(S[6], """Two questions, two different challenges.  (~75 s)
- We used diagnostic controls to look at WHERE and WHEN separately. The large numbers are the baselines; the small grey numbers are privileged references that use information a deployable method does not have.
- WHERE (left): baseline = frequency placement with the 60-minute wait. It reaches 68.8% timely success and 105.7 object-hours of accumulated mess per household. Keeping the same timing rule but giving the true preferred placement - a privileged reference - gives 94.4% and 8.6 (+25.6 points). So placement errors matter a lot in the current benchmark.
- But this also exposed a shortcut: in the current example the initial object locations equal the hidden preferences, x0 = theta. We have not yet shown nontrivial preference-learning difficulty once that shortcut is removed.
- WHEN (right): baseline = fixed 60-minute wait with true WHERE. It already reaches 94.4% - but still causes 3.31 resident access failures per household. The privileged release-aware reference (also with true WHERE) reaches 99.9% with 0.00 access failures. Correct placement and high success do not guarantee the robot leaves the resident alone.
- The release-aware reference sees the private RELEASED state. It is not deployable, and we do not claim its gap is recoverable from public information.
- A separate synthetic timing stress test (Experiment W, different seeds/code version) shows the fixed timer is distribution-dependent: Wait60 drops from 94.1% (R0) to 84.5% / 84.0% under broader pause timing (R1/R2). This shows sensitivity to timing distributions; it does not establish a publicly recoverable improvement.
- These two gaps are specific diagnostic comparisons, not a decomposition of how important WHERE vs WHEN is. Neither is claimed to be more important.
Transition: That brought us to a different kind of test: what would a general-purpose reasoning agent do with only public household history?""")

set_notes(S[7], """A plausible action is not necessarily a good decision.  (~90 s)
- We used a strong general-purpose model as a pure agent - a probe of our problem formulation, not a new algorithm and not an agent ranking. The goal is to see what our formulation currently tests and what it still fails to evaluate.
- 100 independent, stratified, off-policy single-step cases; 98 valid responses (2 API rate-limit errors). The agent sees only legitimate public household history and chooses a legal WAIT or MOVE.
- Of the 53 MOVEs it chose, 47 moved a RELEASED object into its true preferred place, by private offline classification. This is a descriptive breakdown of selected MOVEs - not accuracy, not a full-deployment success rate.
Observed behaviors (left):
- Quiet scenes: WAIT in 14 of 20. The agent is not simply moving every object immediately. However, the current initialization (x0 = theta) may simplify its understanding of WHERE.
- Multiple candidates: in the deadline cells it produced 6 MOVEs of the privately designated focus object, 7 MOVEs of other objects, and 7 WAITs. The agent makes diverse selections among candidate interventions; choosing an object other than the private focus object is not automatically an error - the focus label does not define the uniquely optimal action.
- Resident memory: some PARKED-object moves occur where the resident's remembered placement differs from the household's long-term preference, theta_h(o) != epsilon_t(o). Restoring the remembered place may be reasonable; a PARKED move is not automatically harmful. Its downstream consequences have to be evaluated.
- Together: local action plausibility does not establish sequential intervention quality.
The BOOK / MUG case (right):
- One real case (ID c9b21353b15, notes only). The book had sat on the desk overnight; the agent chose MOVE(book -> bookshelf). Privately, that was a RELEASED-to-preference move - a reasonable choice. The mug was another candidate; a researcher-only diagnostic label says its deadline window was one step away. That label was NOT given to the model, and it does not define the uniquely correct action - so this is not an agent error.
- The real question: was moving the book better than moving the mug, or waiting? We do not know. Answering it needs the alternatives rolled forward under the same future resident intentions and compared on mess, access, and timing outcomes. We have not run that.
- If asked: no full-deployment SR, no long-term superiority, no claim the agent detects silent releases, no causal effect of action choice. 5 MOVEs touched PARKED objects; PARKED does not prove harm. Some order-sensitive cases exist, but no widespread one-MOVE-per-step capacity bottleneck has been demonstrated.
Transition: Rather than ranking the agent, these probes helped us see what the problem could offer as a research setting.""")

set_notes(S[8], """The potential of Homeostasis.  (~50 s)
- Stepping back from the individual results: why do we think this setting is worth developing?
- 1. A joint WHERE and WHEN decision problem. Household-specific resting preferences determine where objects belong; unfinished resident activities and uncertain future needs determine when the robot should intervene. Together they decide WAIT or MOVE. This is the original motivation of the project.
- 2. A testbed for intervention consequences. We evaluate more than placement correctness: robot actions affect tidying outcomes, resident access to objects, accumulated mess, and intervention cost. We have built a canonical household engine, a configurable scenario distribution, and KinDER 3D symbolic replay. KinDER currently supports scene grounding and symbolic replay, not verified physical manipulation.
- 3. Multiple perspectives, open solutions. Early baselines and the Pure Agent probes show some local capabilities, but reliable long-term intervention under hidden resident needs is unresolved. The setting could support public-history inference, preference learning, temporal reasoning, and intervention-consequence prediction and planning.
- One challenge, one benchmark, multiple perspectives - this is an aspiration and a research direction. The present synthetic benchmark is not yet a validated benchmark, and none of these method directions is implemented or validated.
Transition: Several research threads already touch parts of this decision.""")

n10 = S[9].notes_slide.notes_text_frame.text
n10 = n10.replace("[Transition in from 09: These experiments helped us clarify the research challenge. We also see several connections to existing work, each offering a different perspective on how to approach it.]",
                  "[Transition in from 09: If this is the potential, where does it sit relative to existing work? We see several connections, each offering a different perspective on the same decision.]")
set_notes(S[9], n10)

n11 = S[10].notes_slide.notes_text_frame.text
n11 = n11.replace("Transition: Before committing to either direction, however, we think a few fundamental properties of the benchmark need to be validated.",
                  "Transition: Before committing to either direction, it is worth being explicit about what makes the problem itself nontrivial.")
set_notes(S[10], n11)

set_notes(S[11], """What makes this problem nontrivial?  (~50 s)
[Transition in from 11: Both paths only make sense if the problem has three properties.]
- This slide is about the scientific difficulty of the problem itself - not a validation roadmap or an experiment list.
- 1. Meaningful uncertainty: the robot should not already know the answer. It does not directly know the household's preferred placements or whether the resident still needs an object. That uncertainty has to be genuine rather than accidentally removed by shortcuts - for example, today's initialization x0 = theta leaks WHERE.
- 2. Decision-relevant evidence: public history should contain useful but imperfect clues. A solution should be able to learn something relevant to intervention decisions from observable history, without receiving the hidden answer directly - but we also should not make the problem artificially hard by removing every useful observable signal.
- 3. Consequential actions: WAIT and MOVE should lead to meaningfully different futures. Intervening, delaying, or choosing another object should affect tidying, resident access, future object use, and intervention effort. We want decisions with real downstream consequences, not merely locally plausible action labels.
Transition: These three properties lead directly to the questions we would most like your views on.""")

set_notes(S[12], """Some open questions.  (~30 s, then discussion)
- Q1, problem novelty: what is the distinctive research challenge in Homeostasis? Relative to proactive assistance, personalized rearrangement, and anticipatory planning, which aspect of household intervention is genuinely worth investigating? We are asking about scientific positioning - not claiming that no related work exists.
- Q2, observability: what can a robot actually infer from household history? Which public observations can support decisions under hidden household preferences and unfinished human activities? The focus is information that improves actions, not necessarily perfect recovery of hidden activity labels.
- Q3, benchmark validity: what would make this a convincing research benchmark? How do we create realistic, learnable, consequential intervention decisions without shortcuts or unnecessary complexity? This is about the credibility and scientific usefulness of the setting, not just fixing implementation bugs.
- If useful: our tentative near-term step is to evaluate the decision-relevant information in public household history - a direction, not an established solution.
Closing: At this stage, we are trying to identify the most meaningful and tractable core of the problem before committing to a complicated solution. I'd love to hear your thoughts, especially given your work on anticipation and preparation.""")
