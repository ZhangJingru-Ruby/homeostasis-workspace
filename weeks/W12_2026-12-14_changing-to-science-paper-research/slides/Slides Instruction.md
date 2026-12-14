
# Claude Code Handoff: Homeostasis W12 Research Presentation

## 0. Mission

Create a complete, polished, editable PowerPoint presentation for Ruby's W12 Homeostasis research meeting with Tom Silver and Yixuan Huang.

**Presentation title:** *Where Next for Homeostasis?*

**Subtitle:** *Revisiting Proactive Assistance: Three Candidate Research Directions*

**Target:** 13 slides, approximately 12–18 minutes of presentation, followed by scientific discussion.

**Deliverable:** A complete `.pptx`, including carefully written speaker notes, verified literature references, and a presentation-quality QA report.

This is a preliminary scientific discussion, not a presentation of established new research results.

The objective is to communicate three coherent research directions emerging from our previous WHERE & WHEN work, grounded in existing proactive assistance literature.

**Do not redesign the scientific narrative from scratch.** The content, structure, slide sequence, and scientific positioning below have already been discussed with Ruby.

Your primary responsibilities are:

- Implement this presentation in Ruby's established visual style.
- Check the factual accuracy of literature descriptions.
- Preserve scientific nuance in speaker notes.
- Make every slide extremely concise and visually elegant.
- Deliver a presentation ready for Ruby's review.

---

## 1. Repository and Workflow

### Canonical repository

`ZhangJingru-Ruby/homeostasis-workspace`

### Target week

`weeks/W12_2026-12-14_changing-to-science-paper-research/`

### Mandatory initial reading

Read the following files before implementing anything:

1. `CONTEXT/WORKFLOW.md`
2. `CONTEXT/STATE.md`
3. `.claude/skills/ruby-research-slides/SKILL.md`
4. `.claude/skills/ruby-research-slides/references/narrative-planning.md`
5. `.claude/skills/ruby-research-slides/references/design-language.md`
6. `.claude/skills/ruby-research-slides/references/design-tokens.md`
7. `.claude/skills/ruby-research-slides/references/archetypes.md`
8. `.claude/skills/ruby-research-slides/references/speaker-notes.md`
9. `weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Tom_Suggestion_in_Slack.md`

Also read:

- W11 README and relevant scientific documents.
- The W07 MEDOC formulation.
- The approved W11 F1 WHEN-censoring addendum.
- The W09 presentation reference and available W11 approved visual examples.

If the W12 README does not exist, proceed using the existing week directory and verified repository context. Do not invent its contents.

### Required slide skill

**Use `ruby-research-slides v0.3.1` as the governing skill.**

Use the established template, rendering infrastructure, editable shapes, Morph encoding, notes system, and QA procedures.

Do not start from a generic PowerPoint theme.

Do not use `pptxgenjs` or `python-pptx` to generate the deck from scratch. Follow the repository's slide skill.

### Authorization

Ruby authorizes autonomous execution through Gates A–E for this specific deck.

Produce the required narrative, selection, storyboard, samples, full deck, and QA artifacts. You may proceed between gates without waiting for separate approval, provided you preserve this agreed scientific content and visual direction.

If you discover a substantive scientific error, record the issue, make the smallest evidence-supported correction, and clearly flag it in the final report.

Do not modify canonical context files, approved scientific decisions, or research implementation code.

---

## 2. Scientific Narrative

### Audience

Tom Silver and Yixuan Huang.

Both are familiar with the Homeostasis project, its previous WHERE & WHEN formulation, and recent discussions about shifting toward a clearer engineering-science contribution.

The audience does not need an extended historical recap.

### Main story

We have studied proactive household assistance through the WHERE & WHEN problem.

After reading Patel's line of work and the recent when-to-act literature, we believe Patel's general framework provides a promising foundation for formulating more concrete scientific claims.

We propose three related directions.

**Idea 1: From Task Assistance to Household Homeostasis**

A possible problem-setting extension involving persistent household-state maintenance, latent human activities, and household-specific preferences.

**Idea 2: Encounter-Aware Human Adaptation and Human-Cost-Driven Proactive Assistance**

A possible extension of closed-loop human modeling, leading to decision policies that anticipate delayed, context-dependent human costs.

**Idea 3: Information Acquisition for Proactive Assistance**

A possible framework for choosing among passive observation, active sensing, and active querying based on their relevance to downstream intervention decisions.

### Narrative logic

**Problem Setting → Human Consequences → Information Acquisition**

Each idea should be independently understandable but connected to the others.

### Claim taxonomy

Use Tom's definitions precisely.

**Type 1:** Same problem setting as existing work, better approach.

**Type 2:** Meaningful variation of an existing problem setting, where established methods may no longer work as well, followed by an improved approach.

For this deck:

- Idea 1: Primarily **Type 2**.
- Idea 2: **Type 2 → Type 1**, covering human-response modeling and intervention decision making.
- Idea 3: **Type 2 → Type 1**, covering information acquisition and decision-aware acquisition policies.

These are candidate research directions, not verified contributions.

### Scientific tone

Use exploratory but intellectually confident language.

Examples:

- "A possible extension..."
- "This suggests a candidate problem setting."
- "One hypothesis is..."
- "We could test..."
- "An interesting question is..."

Avoid defensive rhetoric and repetitive phrases such as "This is not X, but Y."

Do not devote visible slide space to lengthy limitations, novelty disclaimers, or literature qualifications.

Put those details in speaker notes, while keeping the spoken explanation accurate.

---

## 3. Presentation Design Requirements

### Overall style

Match Ruby's W09 and approved W11 research slides.

This presentation has a special requirement:

**NO visualizations are needed.**

Use concise English phrases, a few carefully organized text elements, occasional arrows or separators, and generous whitespace.

Do not add:

- Illustrations
- Generated images
- GIFs or videos
- Charts or plots
- Decorative icons
- Colored information cards
- Flowchart boxes
- Dense literature tables

A short conceptual arrow sequence is acceptable when essential to the reasoning.

### Design tokens

| Property             | Requirement                                              |
| -------------------- | -------------------------------------------------------- |
| Canvas               | 16:9, 13.333 × 7.5 in                                   |
| Background           | `#EBE8DF`                                              |
| Cover font           | Times New Roman                                          |
| Body font            | Consolas                                                 |
| Main titles          | 36 pt, bold, centered                                    |
| Main visible phrases | Prefer 18–24 pt                                         |
| Minimum text         | 12 pt                                                    |
| Title colors         | Session palette below                                    |
| Regular text         | Dark, high contrast                                      |
| Transition           | Morph byObject, approximately 2 seconds when appropriate |
| Text containers      | Transparent, no filled boxes                             |
| Editing              | Native editable text and shapes                          |

### Section colors

- Part 1: Pink `#F49BA1`
- Part 2: Blue `#A8C4DA`
- Part 3: Orange `#F4B183`
- Part 4: Green `#A9D18E`
- Final slide: Return to the introductory pink.

Use section colors for large titles and selective emphasis only. Do not use pastel colors for small body text.

### Composition

Follow the existing Ruby slide style:

- One communication objective per slide.
- Strong typographic hierarchy.
- Minimal visible language.
- Large empty margins.
- Consistent alignment.
- No decorative cards or unnecessary shapes.
- No paragraphs on slides.

Keep literature explanations, scientific caveats, methodology details, and alternative interpretations in speaker notes.

A reference name and year may be visible where useful, but do not clutter the slide with full citations or URLs.

### Slide transitions

Transitions should support continuity rather than merely add movement.

Prefer Morph for progressive disclosure within a concept.

Do not create unnecessary extra slides simply to demonstrate animation.

The approved slide sequence contains **13 substantive slides**. Minor build states are acceptable if needed, but they must not create additional scientific messages.

---

# 4. Exact Slide-by-Slide Storyboard

The following is the content contract.

Preserve the order, messages, and research positioning.

Minor wording adjustments are allowed for clarity and actual slide fit.

## SLIDE 1

### Headline

**Where Next for Homeostasis?**

### Visible content

**Revisiting Proactive Assistance**

Three Candidate Research Directions

Preliminary Literature Review · W12

### Organisation

Classic Ruby cover.

Use centered Times New Roman, generous vertical whitespace, and the approved cream background.

No graphics.

### Speaker notes

Explain briefly:

- Tom recommended identifying precise scientific claims anchored in existing literature.
- Our WHERE & WHEN research provides a foundation.
- We have investigated Lines 1 and 3.
- Today we present preliminary directions for discussion.

### Transition

Introduce Patel's framework as our starting point.

---

## SLIDE 2

### Headline

**1. Patel's Proactive Assistance Framework**

### Visible content

**Patel & Chernova, 2026 · Robots That Take Initiative**

Central editable monospaced pseudo-code:

```python
Human:  a_h = π_h(s, g)

Robot:  a_r = π_r(g, π_h, s, history)

Joint interaction:
        human + robot → next state

Objective:
        maximize V(ξ) - C_h(ξ) - C_r(ξ)
```

Bottom:

**Type 1:** Better approach, same setting

**Type 2:** Meaningful variation of the setting

### Organisation

Paper reference above.

Large pseudo-code block in the center.

Type 1 and Type 2 as two aligned short phrases at the bottom.

No surrounding code-panel card.

### Scientific requirements

Verify the paper's actual formulation.

The pseudo-code is a **conceptual simplification**, not a verbatim transcription of its equations.

If the notation is materially inaccurate, correct it while preserving the simple Human / Robot / Interaction / Objective structure.

Clearly label the visible block or speaker notes:

"Simplified from Patel & Chernova (2026)."

Do not imply that preferences or human costs are absent from Patel's general framework.

### Transition

"Our previous WHERE & WHEN work suggests several directions within or beyond this formulation."

---

# PART 2 · IDEA 1

## SLIDE 3

### Headline

**2. What Existing Work Optimizes**

### Visible content

Two clean text columns.

**Task-Centered Assistance**

Anticipate human needs

Support ongoing / future tasks

References:

- **Patel et al., 2023**
- **Patel & Chernova, 2026**
- **Zhang et al., 2026**
- **Lee et al., 2026**

**Placement-Centered Organization**

Learn acceptable arrangements

Restore object placements

References:

- Housekeep, 2022
- My House, My Rules, 2021
- TidyBot, 2023
- ConSOR, 2023

### Organisation

Two columns on the open background.

Left column slightly more prominent.

No vertical dividing line is required.

Use bold paper names for papers from Tom's three suggested lines.

### Speaker notes

Briefly explain the emphasis of each line:

Task-focused assistance:

- Predicting future object use.
- Anticipating human goals.
- Selecting proactive actions.
- Minimizing interruptions.

Placement-focused organization:

- Learning household placement preferences.
- Restoring or arranging objects.
- Reasoning about appropriate object locations.

**Scientific caution:** These are broad research emphases, not mutually exclusive categories.

Existing research already overlaps task assistance and placement reasoning.

Patel's earlier STOT work and Line 2 anticipatory planning must not be mischaracterized as purely task-only.

Verify the individual references and their publication details.

### Transition

"Our setting combines these concerns through persistent household-state maintenance."

---

## SLIDE 4

### Headline

**2. A State Worth Maintaining**

### Visible content

Central main phrase:

**Persistent Household-State Maintenance**

Three supporting lines:

**WHERE** · Household-specific preferences

**WHEN** · Unfinished activities & future needs

**OVER TIME** · Desirable states without explicit tasks

### Organisation

Minimal central composition.

Use three short lines with generous vertical spacing.

Progressive Morph disclosure may be used for WHERE, WHEN, and OVER TIME.

### Speaker notes

Explain Homeostasis as a long-horizon household maintenance problem.

Use interrupted cooking as a brief verbal example:

A spice container on the counter may be temporarily needed for an unfinished activity, or it may be ready for storage.

The robot must consider:

- Household-specific acceptable arrangements.
- Whether an activity has been completed.
- What the resident may need next.
- How intervention changes the household over time.

Explain that household-state value and immediate task value may differ.

Reference the W07 MEDOC formulation and the established WHEN / WHERE research.

### Transition

"What makes this a concrete problem-setting extension?"

---

## SLIDE 5

### Headline

**2. Candidate Claim: Household Homeostasis**

### Visible content

**Type 2 · Problem Variation**

Large phrase:

**Persistent State Value + Latent Activity Needs**

Below:

**Hypothesis**

Task-oriented assistance may be insufficient for long-term household maintenance.

**Test**

Task-oriented baselines vs. state-aware interventions

### Organisation

The main phrase occupies the largest region.

Hypothesis and Test appear as two short left-aligned statements below.

Avoid boxed sections.

### Speaker notes

Make the Type 2 claim precise.

Our candidate variation studies household-state maintenance over repeated interactions, with:

- Persistent state preferences.
- Household-specific acceptable placements.
- Hidden activity completion or continuation.
- Autonomous intervention without explicit task requests.
- Human effort and time-averaged preference burden as distinct outcomes.

Do not claim Patel's broad mathematical formulation cannot represent this setting.

The question is whether existing instantiated methods perform well when persistent arrangement value and latent activity needs affect intervention decisions.

Proposed discriminating experiment:

Compare adapted task-oriented policies against state-/activity-aware policies under matched observations and realistic resident behaviors.

Do not claim such an experiment has already been completed.

### Transition

"To decide when to intervene, we need to understand what our actions actually do to the resident."

---

# PART 3 · IDEA 2

## SLIDE 6

### Headline

**3. How Do Humans Adapt to Assistance?**

### Visible content

Primary reference:

**Patel & Chernova, 2026**

Closed-loop human adaptation

LLM response: accept / undo / redirect

Below, smaller:

**Zhang et al., 2026** · Non-interruption

**Lee et al., 2026** · Activity-phase memory

**Courteous Anticipation, 2026** · Future costs of other agents

### Organisation

Patel occupies the upper half.

Three related references form a sparse list beneath.

Avoid a literature table.

### Speaker notes

Explain Patel's implemented closed-loop adaptation mechanism accurately.

Describe how its human simulator uses contextual information, including future activity context, when evaluating responses to robot relocations.

Explain accept / undo / redirect only to the extent supported by the actual paper.

Clarify its human-effort-related evaluation measures.

Briefly position the other works:

- Assistance Without Interruption.
- Procedural Assistance Memory.
- Courteous Anticipation.

Do not claim these papers have no human cost modeling.

### Transition

"Our own resident model suggests another way to represent human responses."

---

## SLIDE 7

### Headline

**3. Encounter-Conditioned Human Adaptation**

### Visible content

A minimal four-step text progression:

**Robot changes the environment**

↓

**Resident continues their activities**

↓

**Resident encounters the changed state**

↓

**Accept · Search · Correct · Adapt**

Bottom:

Delayed · Context-dependent · Sometimes unobserved

### Organisation

Vertical monospaced sequence.

Only text and small arrows.

No boxed flowchart.

### Speaker notes

Explain how this idea emerged from the interrupted cooking scenario and W11 resident modeling.

The robot might move an object while the resident is absent.

The resident's actual consequence may only emerge later when:

- They need that object again.
- They search for it.
- They need the space cleared.
- They correct the placement.
- They accept or adapt to the new arrangement.

A useful human response model should generate meaningful consequences through these encounters.

Distinguish:

1. When a human response is modeled or sampled.
2. When an actual behavioral consequence occurs.
3. When the robot can observe that consequence.

These are different events.

Patel's model already supports closed-loop adaptation.

Our candidate extension is encounter-triggered, activity-grounded response and downstream cost attribution.

Do not claim it is more realistic without validation against real human behavior.

### Transition

"Once human consequences are modeled, can we anticipate them before acting?"

---

## SLIDE 8

### Headline

**3. Human Cost in the Decision Process**

### Visible content

Large:

**From Measuring Effort to Anticipating Effort**

Below:

Search · Retrieve · Clear · Recover

Unequal placement costs

Future human encounters

Final line:

**Choose interventions for better expected human outcomes**

### Organisation

Use a strong central statement.

Three sparse supporting phrases.

The last line sits lower as the decision-making implication.

No diagram.

### Speaker notes

Unify Tom's suggestions:

"Not all bad placements cost the same."

"Optimize the user's search, not the robot's accuracy."

Connect them to W07's existing human-effort definition:

Human search, retrieval, manual clearing, and recovery time.

Also preserve the separate household preference-burden metric.

The candidate method would predict downstream human consequences before making WAIT / MOVE decisions.

Potential inputs:

- Next-use uncertainty.
- Expected search location.
- Household placement preference.
- Future task needs.
- Resident-specific recovery behavior.

Important:

Human costs have appeared in previous assistive decision-theoretic planning work and anticipatory planning.

The potential novelty is in learning and predicting **household-specific, encounter-dependent, delayed intervention costs**, and using them to select proactive actions.

Do not claim a new objective function has been approved.

Do not silently collapse Human Effort and Preference Burden into one scalar.

### Transition

"This suggests two specific possible claims."

---

## SLIDE 9

### Headline

**3. Two Possible Scientific Claims**

### Visible content

Two spacious sections.

**Type 2 · Closed-Loop Human Model**

Encounter-conditioned adaptation

*Do different human models change policy evaluation?*

**Type 1 · Assistance Policy**

Human-cost-aware intervention planning

*Can anticipated human costs improve decisions?*

### Organisation

Two vertically aligned sections.

Equal visual hierarchy.

No cards or boxes.

A simple separator is acceptable.

### Speaker notes

**Candidate Type 2**

Explore whether encounter-conditioned human adaptation changes:

- Experienced human recovery effort.
- Timing of intervention consequences.
- Observed feedback.
- Evaluation of proactive policies.
- Ranking among competing policies.

Potential experiment:

Hold robot action traces and underlying human activities fixed.

Compare alternative human-response models, including a carefully reconstructed Patel-style model.

Calibrate against human evidence when possible.

**Candidate Type 1**

Within a common proactive assistance setting, compare policies that use different estimates of future human costs.

Potential baselines:

- GAP-style proactive policy.
- Placement / timing heuristic.
- Human-consequence-aware policy.
- Oracle information upper bound.

Ensure baseline adaptations and information access are matched.

These are candidate hypotheses. They are not established results.

### Transition

"All these decisions depend on what the robot knows."

---

# PART 4 · IDEA 3

## SLIDE 10

### Headline

**4. Learning More Through Queries**

### Visible content

**Patel et al., 2023 · SLaTe-PRO**

Predict future object usage

Estimate uncertainty

Select an informative query

Update predictions from the answer

Bottom:

**Expected Information Gain · Entropy Reduction**

### Organisation

Paper name at top.

Four short lines with consistent alignment.

Information Gain is the visual focus.

### Speaker notes

Verify the original SLaTe-PRO methodology.

Explain how it predicts future activities and object use.

Describe the activity and object query types.

Explain the use of expected entropy reduction / expected information gain for selecting questions.

Clarify which part of the procedure is heuristic and which is learned.

Do not inaccurately describe it as an independently trained query-selection network unless the paper explicitly supports that claim.

Explain that this provides a strong and relevant baseline.

### Transition

"Querying the user is only one way to acquire information."

---

## SLIDE 11

### Headline

**4. Three Sources of Information**

### Visible content

**Passive Observation**

Observe routines · WAIT for evidence

**Active Sensing**

Choose when / where to LOOK

**Active Querying**

Choose when / what to ASK

### Organisation

Three vertically spaced text groups.

Do not use cards, icons, or pictures.

### Speaker notes

Passive observation:

Use available observations and naturally occurring human interactions to infer WHEN / WHERE.

Connect to the approved W11 WHEN-censoring formulation addendum.

Robot intervention may prevent observation of the resident's counterfactual return/use behavior.

Active sensing:

Potentially choose viewpoint, sensing time, or sensor coverage to reduce relevant uncertainty.

Distinguish proposed LOOK actions from existing implemented WAIT / MOVE decisions.

Active querying:

Ask the resident questions about intention, preferences, or object usage.

Account for the interruption and interaction cost of querying.

The three acquisition mechanisms have different costs, observability assumptions, and information content.

Do not imply that all three have been implemented in Homeostasis.

### Transition

"How should a robot choose which information to acquire?"

---

## SLIDE 12

### Headline

**4. From Information Gain to Decision Value**

### Visible content

Large:

**Information Gain → Decision Value**

Three questions:

Will this information change our action?

Will it improve human outcomes?

Is it worth the observation cost?

### Organisation

Centered, extremely sparse.

Can Morph from Slide 11 by reducing the three acquisition modes to one common decision question.

### Speaker notes

Present the candidate third research direction:

**Decision-Relevant Information Acquisition for Proactive Assistance**

Information may reduce uncertainty without changing an assistance decision.

Examples:

- Object identity or location uncertainty.
- Unfinished activity or intention uncertainty.
- Household preference uncertainty.

Different observation actions might be useful for different uncertainties.

Candidate Type 2:

Proactive assistance with explicit observation / query actions and acquisition costs under partial observability.

Candidate Type 1:

Select WAIT / LOOK / ASK using predicted downstream decision value rather than entropy reduction alone.

Acknowledge existing active sensing and value-of-information research.

The potential contribution is a specific decision problem and method tailored to human-centered proactive assistance, not the invention of Value of Information.

These are proposed methods, not implemented system capabilities.

### Transition

"These directions tell us what evidence and literature we should investigate next."

---

# PART 5 · NEXT WEEK

## SLIDE 13

### Headline

**5. Next Week: Research and Grounding**

### Visible content

**1 · Line 2 Literature**

Anticipatory planning · Future human costs

**2 · Datasets & Simulators**

Household routines · Preferences · Human interaction

**3 · Further Investigation**

Concrete claims · Baselines · Real-world grounding

### Organisation

Three vertically spaced sections.

Use the same minimalist typography as Slide 11.

Return to the introductory session color.

No separate thank-you slide.

### Speaker notes

Explain next week's priorities:

Read and critically examine Line 2, particularly future task cost and courteous anticipation.

Search for existing household datasets and simulators covering:

- Object relocations.
- Human routines.
- Household preferences.
- Human interaction and response.
- Longitudinal behavior.
- Realistic observation limitations.

Continue investigating the three candidate ideas, with special attention to:

- Concrete Type 1 / Type 2 claims.
- Fair baseline design.
- Minimum informative experiments.
- Grounding in real household behavior.

Close with one discussion question:

**Which direction offers the most meaningful extension of existing proactive assistance research?**

---

# 5. Literature Verification Requirements

Do not invent, misrepresent, or oversimplify literature claims.

Read the relevant original papers, prioritizing abstracts, formulation sections, methods, experiments, and relevant appendices.

At minimum verify the following sources.

## Line 1: Patel / Chernova

1. **Proactive Robot Assistance via Spatio-Temporal Object Modeling**, CoRL 2022.https://arxiv.org/abs/2211.15501
2. **Predicting Routine Object Usage for Proactive Robot Assistance**, CoRL 2023.https://arxiv.org/abs/2309.06252
3. **Robots That Take Initiative: A Framework for Building and Evaluating Proactive Robots**, 2026.
   https://arxiv.org/abs/2609.28910

## Line 2: Anticipatory Planning

4. **Anticipatory Planning: Improving Long-Lived Planning by Estimating Expected Cost of Future Tasks**.Find and verify the original publication.
5. **Anticipatory Task and Motion Planning**.https://arxiv.org/abs/2407.13694
6. **Anticipatory Planning for Performant Long-Lived Robot in Large-Scale Home-Like Environments**.https://arxiv.org/abs/2411.12837
7. **Courteous Anticipation: Improving Long-Lived Task Planning in Persistent Shared Environments**.
   https://arxiv.org/abs/2607.20289

## Line 3: Recent Proactive Assistance

8. **Assistance Without Interruption**.https://arxiv.org/abs/2605.01368
9. **Proactive Robot Assistance via Event-Driven Reasoning over State Changes**.https://arxiv.org/abs/2610.08344
10. **An Agentic Framework for Proactive Robots with Procedural Assistance Memory**.
    https://arxiv.org/abs/2610.21211

## Additional related work

Verify publication identity and relevant methods for:

- Housekeep
- My House, My Rules
- TidyBot
- ConSOR
- A Decision-Theoretic Model of Assistance
- Relevant active sensing / value-of-information literature

Do not add an exhaustive related-work survey to the main deck.

For every substantive literature claim, record the relevant source and supporting section or page in the speaker notes or research verification report.

If a claim cannot be verified, soften or remove it instead of fabricating supporting evidence.

---

# 6. Scientific Guardrails

The following distinctions are important.

### A. Patel's formulation versus its implementation

The general framework already accommodates human values and costs.

Our candidate extension concerns specific problem instances, evaluation models, and decision methods.

Avoid claiming that Patel excludes preferences or human effort.

### B. Task-centered versus placement-centered literature

These are useful descriptions of emphasis, not absolute categories.

Some existing work crosses both.

### C. Encounter-conditioned adaptation

This is a candidate human-response modeling mechanism.

Do not assert that it is empirically superior to an LLM-based human model.

Treat its validity as a hypothesis requiring real-world evidence.

### D. Human effort

The W07 formulation defines human effort as consequences expressed in search, retrieval, clearing, and recovery time.

The W11 implementation uses a declared simulation time model.

Do not claim measured human time savings in real households.

### E. Two human-centered outcomes

Preserve both:

- Human Effort, ΔE_H.
- Household Preference Burden, M_h.

Do not replace them with a single weighted objective without scientific justification and Ruby's approval.

### F. Information acquisition

The current canonical formulation primarily uses WAIT and MOVE actions.

LOOK and ASK are possible extensions.

Clearly distinguish existing capabilities from proposed actions.

### G. Novelty

All three ideas are candidates.

The presentation should identify precise comparisons to existing work.

Do not claim novelty from the mere presence of human cost, active sensing, information gain, preference learning, or closed-loop evaluation.

### H. Evidence

Do not convert previous simulated results into verified human behavior.

Do not invent experimental improvements, numbers, or comparative performance.

---

# 7. Speaker Notes

Every slide must have useful, natural English speaker notes.

Aim for approximately 60–120 words per slide where appropriate.

Follow the slide skill's notes format:

- `SAY`
- `MECHANISM`
- `DETAIL`
- `LIMITS`
- `SOURCES`
- `IF ASKED`

Skip headings that are not applicable.

The speaker notes should include enough information for Ruby to explain each claim naturally and answer probable advisor questions.

Keep the visible slides sparse.

Do not copy large paragraphs from the notes onto the slide canvas.

Use the first person where appropriate.

The tone should be confident, clear, conversational, and scientifically exploratory.

---

# 8. Narrative and Design QA

Before finalizing the deck, verify the following.

## Content

- Exactly 13 substantive slides, in the specified order.
- All three ideas are clearly distinguishable.
- The first idea has a concrete Type 2 candidate claim.
- The second idea distinguishes closed-loop human modeling from intervention policy optimization.
- The third idea builds naturally from information acquisition to decision value.
- Patel remains the principal reference framework.
- No unsupported novelty claims.
- No fabricated experimental evidence.
- No conflation of simulated and real human outcomes.

## Presentation

- Strong resemblance to Ruby's approved W09/W11 visual language.
- Minimal text and generous whitespace.
- No decorative images or generated visuals.
- Titles consistently aligned.
- Body text readable in PowerPoint.
- No clipping, overlap, inconsistent indentation, or awkward wrapping.
- Appropriate transitions without excessive animation.
- All slide text editable.
- Speaker notes present and accurate.

## Technical

Run the mandatory checks in the slide skill:

- Structural inspector.
- PowerPoint package validation.
- Text placeholder / leftover-content check.
- Presentation audit.
- Full-slide rendering.
- Visual inspection of every slide.
- Source and evidence verification.

Where possible, compare representative slides against Ruby's W09 references.

Report any uncertain PowerPoint-specific behavior, including actual Morph rendering and font substitution.

Automated validation is necessary but does not replace subjective visual review.

---

# 9. Output Artifacts

Save the work under the W12 `slides/` directory.

Recommended PowerPoint name:

`20261214 - Homeostasis 12.0 - ZJR.pptx`

Also produce:

1. A concise narrative document.
2. A slide-by-slide storyboard.
3. A research verification / source register.
4. The editable final PowerPoint.
5. A PDF or contact-sheet preview, if supported by the local slide skill.
6. A short QA and implementation report.

Keep intermediate files organized within the W12 slides directory.

Do not alter canonical STATE, TIMELINE, DECISIONS, or W12 README files.

Do not modify research code or run costly experiments as part of slide creation.

---

# 10. Final Delivery Report

When finished, report:

**Deliverables**

Exact paths to the final deck and review artifacts.

**Scientific corrections**

Any literature descriptions or claims adjusted during verification, with an explanation.

**Design implementation**

How the presentation follows Ruby's reference style, particularly typography, whitespace, and continuity.

**QA**

Which checks passed, which were not possible to verify, and any remaining warnings.

**Open scientific questions**

Only the few substantive uncertainties that matter to Ruby's next discussion with Tom and Yixuan.

Do not give Ruby a long implementation diary.

The goal is a coherent, visually elegant, scientifically defensible preliminary presentation.

**Most important instruction:**

Preserve the research story Ruby has established:

**Household Homeostasis → Human-Consequences-Aware Intervention → Decision-Relevant Information Acquisition.**

Build a presentation that makes this story immediately understandable, while keeping the detailed scientific reasoning in the speaker notes.
