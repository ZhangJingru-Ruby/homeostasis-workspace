# Homeostasis at Home — Slides 10–13 Final Strategy and Production Brief

Prepared November 2, 2026. Presentation context: Greg Stein (22:00) followed by Tom Silver/Yixuan Huang (22:30).

## Story continuity
- Slides 02–05: original WHERE & WHEN motivation, formal problem, canonical household engine, KinDER symbolic 3D replay.
- Slides 06–09: outcome-sensitive baselines, WHERE/WHEN diagnostic limitations, Pure Agent as formulation probe, benchmark design criteria.
- Slides 10–13: **Existing research perspectives → candidate solution abstractions → concrete scientific validations → discussion decisions**.
- Do not repeat the three benchmark-design criteria from Slide 09 as generic Challenges. Translate them into experiments and research decisions.
- Do not claim current work is the first unprompted proactivity / closed-loop proactive assistance / future-aware rearrangement. Related work already addresses these topics.
- This is an early-stage project: the benchmark and diagnostic experiments are implemented, but no decision-improving learned Homeostasis solution has yet been validated.

## Slide 10 — Where Homeostasis Meets Existing Research
**Job:** Connect to research threads and Greg's interests, not a novelty scoreboard.

**Header:** `Three Research Threads, One Household Decision`
**Visual:** three visually equal columns feeding a shared Homeostasis question.

1. **Personalized Placement — WHERE?**
   - `PARSEC (2025)`
   - Short copy: `Learn resting preferences from household scene context.`
2. **Anticipating Human Needs — WHEN / FUTURE USE?**
   - `STOT / HOMER (2022) · SLaTe-PRO (2023)`
   - Short copy: `Use temporal object and activity histories to predict future needs.`
3. **Anticipatory Intervention — WHY ACT NOW?**
   - `Anticipatory TAMP (Dhakal, Silver, Stein; RA-L 2026) · GAP (Patel & Chernova; 2026)`
   - Short copy: `Reason about future costs and proactive action consequences.`

**Shared footer:** `Homeostasis: Which object, where, and when should the robot intervene without disrupting unfinished activities?`

**Speaking (~60–75s):**
"These strands of research provide complementary perspectives. Personalized rearrangement asks where objects should go. Longitudinal object-use modeling asks what people may need next. Greg and Tom's anticipatory TAMP work considers how current arrangements affect later tasks, and recent proactive-robot work studies action initiation and closed-loop human response. Our current question is how these ideas meet when an object is left behind but the resident's activity may be unfinished. We don't want to claim those broad directions are new. We want to identify whether this specific intervention problem leads to a useful research challenge."

**Accuracy:** AntTAMP includes preparation; GAP addresses unprompted assistance and closed-loop human adaptation. Homeostasis currently has pre-sampled resident intentions with action-dependent access consequences, not fully human-adaptive behavior. Do not claim uniqueness without a finer literature audit.

## Slide 11 — Two Possible Paths Toward a Solution
**Job:** Convert abstract perspectives into two *testable modeling choices*, not a pre-committed algorithm.

**Shared top input:** `Public household history + inferred household-specific WHERE`

**Left flow: Path A — Belief-First**
`Public history → Preference / future-use belief → Risk-aware WAIT or MOVE`
- Hypothesis: estimating whether an object will still be needed supports intervention decisions.
- Bottleneck: the hidden state may be only partially predictable from public cues.

**Right flow: Path B — Consequence-First**
`Public history + candidate action → Predicted downstream outcomes → Choose an intervention`
- Hypothesis: learning future mess, access risk and timing costs may be more decision-relevant than explicit state classification.
- Bottleneck: credible action-conditioned training and evaluation need a validated resident response model and counterfactual comparisons.

**Bottom copy:** `Two complementary abstractions for the same decision, not confirmed winning methods.`

**Speaking (~65–75s):**
"We are considering two related approaches. The first estimates hidden preferences and the probability an object will still be needed, then makes a risk-aware action decision. The second models candidate actions through their expected future consequences, possibly without explicitly reconstructing every hidden activity label. Both use the same public-history interface and both need proper sequential outcome evaluation. We're not proposing that either is novel in isolation or already validated; we're trying to decide what representation is most useful."

**Notes:** Do not describe these as mutually exclusive. At deployment, model input is legitimate public history; any privileged supervision during offline development must be disclosed and evaluated under a clear protocol.

## Slide 12 — Three Experiments That Would Change Our Minds
**Job:** Translate Slide 09 criteria into *specific next validations*, not another list of generic shortcomings.

**Visual:** three sequential validation gates with concise question and measurable outcome.

**1. Establish learnable uncertainty**
- Repair initialization leakage (`x0 = theta`) under a separately versioned scenario distribution.
- Audit public cues and matched histories for whether resident needs are partially identifiable.
- Test: Can a public-information policy outperform simple fixed heuristics on held-out scenarios without private labels at inference?

**2. Evaluate intervention consequences**
- Compare `MOVE(book)`, `MOVE(mug)`, and `WAIT` from the same state and same available resident intention schedule; use consistent continuation protocols.
- Move beyond single-step snapshots to online/sequential deployment metrics.
- Test: Do alternative legal actions generate consequential differences in mess, access failures, delay, and effort?

**3. Test robustness beyond the toy household**
- Add diversified layouts, behavioral patterns, objects, and richer resident responses only after the first two gates establish signal and consequences.
- Use prespecified distributions and held-out regimes.
- Test: Do findings persist across different households, not just engineered stress cases?

**Speaking (~55–65s):**
"To turn our current testbed into a strong benchmark, we see three next tests. We should remove the initial preference shortcut and show that legal household history contains useful but imperfect cues. We should compare future effects of alternative actions, rather than only judging an isolated MOVE. Then we should test generalization and richer resident responses. These are tests that could change our research direction, not just items on an implementation checklist."

**Current evidence boundaries:** R0/R1/R2 reveal fixed-wait limitations, but do not prove public-policy recoverability. C2 shows some order-sensitive action cases, not frequent global capacity-forced misses. Pure Agent has 100 independent off-policy cases, not a full deployment. Resident intention schedules are mainly pre-sampled, though access outcomes can respond to robot moves.

## Slide 13 — Where Should We Focus Next?
**Job:** Invite expert feedback and produce decisions, not a generic Future Work ending.

**Q1: What should the robot learn to make better interventions?**
`Hidden resident commitments — or the expected future consequences of candidate actions?`

**Q2: What makes this a convincing long-lived household problem?**
`Which observable cues and resident responses matter most, without building an unnecessarily complicated simulator?`

**Bottom commitment:** `Immediate next test: decision-relevant information in legitimate public household history.`

**Closing (~25–35s):**
"At this stage, we want to identify the most meaningful and tractable core of the problem before committing to a complicated solution. I'd love to hear your perspective, especially given your work on anticipation, preparation, and the effect of decisions on future tasks."

## Visual production instructions
- Continue in latest version of `20261102 - Homeostasis 6.0- ZJR.pptx` (or the Codex-produced continuation), preserving all prior slides and art direction.
- Titles: Times New Roman; body/diagram labels: JetBrains Mono (fallback Consolas etc.).
- Use existing restrained palette; maintain WHERE blue and WHEN pink wherever already established.
- Slide 10: visually connected three research threads; short citations/year labels, source references in speaker notes or small footer. Do not create a dense table.
- Slide 11: two distinctive parallel editable flows, not two dashboards.
- Slide 12: a process/experiment roadmap with actionable tests and clear priority.
- Slide 13: two large questions, substantial whitespace, a calm discussion endpoint.
- Native editable PowerPoint text/shapes. Never flatten an entire slide.
- Do not introduce a new experimental result or an additional algorithm as already demonstrated.

## Fallback for a tight meeting
If Greg discussion starts early or time runs short, present Slide 10 in 30–40 s, Slide 11 in 40 s, Slide 12 as a single 30-s summary, then hold Slide 13 for discussion. Keep 13 as the stopping point.

## References (reviewed November 2, 2026)
- Dhakal et al., *Anticipatory Task and Motion Planning: Improved Rearrangement in Persistent Continuous-Space Environments*, RA-L 2026. https://arxiv.org/abs/2407.13694
- Patel & Chernova, *Proactive Robot Assistance via Spatio-Temporal Object Modeling*, CoRL 2022. https://arxiv.org/abs/2211.15501
- Patel et al., *Predicting Routine Object Usage for Proactive Robot Assistance*, CoRL 2023. https://arxiv.org/abs/2309.06252
- Ramachandruni & Chernova, *PARSEC: Preference Adaptation for Robotic Object Rearrangement from Scene Context*, 2025. https://arxiv.org/abs/2505.11108
- Patel & Chernova, *Robots That Take Initiative: A Framework for Building and Evaluating Proactive Robots*, arXiv Sep 2026. https://arxiv.org/abs/2609.28910
- Gregory Stein / GMU RAIL research overview. https://gjstein.com/research/
