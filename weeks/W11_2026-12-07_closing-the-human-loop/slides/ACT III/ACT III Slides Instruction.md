# W11 Research Presentation — ACT III Implementation & Final Assembly Brief

## 1. Task and Authority

Complete the third and final act of the W11 Homeostasis at Home research presentation:

**ACT III — Where We Should Go**

**Learning from Limited Human Evidence**

Ruby and her research collaborator have completed the scientific narrative and visual storyboard for all three acts.

ACT I establishes the engineering foundation.

ACT II explains the scientific findings and observation bottleneck.

ACT III translates those findings into a focused research setting and a concrete learning problem.

Your role is primarily **presentation implementation, not independent research planning or narrative redesign**.

Use the latest `ruby-research-slides` skill and the existing ACT I and ACT II PowerPoint drafts as the immediate visual references.

Ruby is satisfied with the visual direction of ACT I.

Preserve that visual language throughout ACT III.

Do not independently redesign earlier slides, introduce new research topics, select a final learning algorithm, or promote proposed scientific decisions into approved decisions.

---

# 2. Research Sources

Canonical workspace:

`ZhangJingru-Ruby/homeostasis-workspace`

Active week:

`weeks/W11_2026-12-07_closing-the-human-loop/`

Application repository:

`ZhangJingru-Ruby/homeostasis`

Reviewed application reference:

`w11-p4-observation-interaction @ 0dca140`

Read the latest repository state and verify relevant references before authoring.

### Canonical context

- `CONTEXT/STATE.md`
- `CONTEXT/WORKFLOW.md`
- `CONTEXT/MENTOR_LENS.md`
- Current W11 README
- Latest `ruby-research-slides` skill and associated references
- Existing ACT I and ACT II presentation drafts and manifests

### Research formulation and evidence

Paths relative to the W11 folder:

```
docs/2026-12-03_formulation-addendum-F1_when-censoring.md

docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md

docs/2026-12-04_phase4_evidence_dossier.md

docs/2026-12-04_pipeline_explainer.md

experiments/P2/REPORT.md

experiments/P3/WP4/REPORT.md

experiments/P4/WP1/REPORT.md
experiments/P4/WP2/REPORT.md
experiments/P4/WP3/REPORT.md
experiments/P4/WP4/REPORT.md
experiments/P4/WP5/REPORT.md
experiments/P4/WP5/wp5_embodied.json
experiments/P4/WP6/REPORT.md

experiments/P4/media/MEDIA_MANIFEST.json
```

### Application implementation

```
experiments/w11/p2/hh2/
├── feedback.py
├── deployment.py
├── intervals.py
├── belief.py
├── history.py
├── resident.py
└── episode.py

experiments/w11/p4/
├── kitchen_rig.py
├── obs_configs.py
└── obs_study.py
```

Recover the original W07 research objective and metric definitions from:

`CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md`

The content in this brief has already been checked against the above implementation and receipts.

Verify factual details when writing speaker notes.

If a supplied description conflicts with primary evidence, report the discrepancy and make the smallest necessary correction.

Do not expand the visible slides simply because additional implementation information exists.

---

# 3. Visual Continuity

Use the actual delivered ACT I and ACT II slides as the immediate reference.

Reuse their native editable shapes wherever appropriate:

- Kitchen geometry.
- Countertop regions.
- Spice and bowl representations.
- Resident illustration.
- Mobile manipulator illustration.
- Camera symbols and fields of view.
- Movement paths.
- Timeline vocabulary.
- Spatial uncertainty and acceptable-region conventions.

The audience should recognize the same household and physical objects throughout the presentation.

### ACT III visual identity

- 16:9 canvas, 13.333 × 7.5 inches.
- Background `#EBE8DF`.
- Consolas typography.
- Centered numbered titles.
- ACT III session accent: green, using the canonical skill token, approximately `#A9D18E`.
- Thin connectors and generous whitespace.
- Red sketched focal annotations where scientifically useful.
- Meaningful byObject Morph transitions.

Follow the exact current skill conventions when illustrative values differ from canonical design tokens.

### Restrictions

Do not create:

- Corporate roadmap dashboards.
- Grids of colored text cards.
- Dense future-work checklists.
- Large paragraphs inside rectangular containers.
- Decorative visual elements.
- Generic architecture diagrams composed entirely of boxes.
- Additional technical slides for every code explanation.

All ACT III explanatory diagrams and timelines should be native editable PowerPoint graphics.

Previously generated PNGs may be inspected as scientific references, but must not be inserted as finished explanatory figures.

ACT III does not require another long simulation video. Its visual purpose is to synthesize the evidence already established in ACT I and ACT II.

---

# 4. Narrative and Information Budget

ACT III begins immediately after ACT II's observation findings.

The audience already understands:

1. How the human–robot loop works.
2. How the same physical MOVE can produce different human consequences.
3. Why Human Effort and Preference Burden capture distinct outcomes.
4. Why physically obtaining useful human evidence is difficult.
5. Why sparse observations can miss important interactions.

ACT III should answer:

**Given these findings, what problem should we actually try to solve?**

Use six substantive communication objectives and approximately eight physical slides.

| Slide | Headline                               | Dominant visual                    |
| ----- | -------------------------------------- | ---------------------------------- |
| 3-1   | A Focused Research Setting             | Whole-home to kitchen spatial zoom |
| 3-2   | What Can the Robot Learn From?         | Three physical evidence channels   |
| 3-3   | Sparse Feedback as Additional Evidence | Actual feedback trace              |
| 3-4   | Learning Across Days                   | Persistent 7+7 deployment timeline |
| 3-5A  | Interventions Change Learning Evidence | Natural interaction timeline       |
| 3-5B  | Interventions Change Learning Evidence | Intervention-censored timeline     |
| 3-6A  | Towards the Learning Problem           | Unified research framework         |
| 3-6B  | Towards the Learning Problem           | Three advisor discussion questions |

The A/B suffixes identify progressive presentation states and should not appear in the visible titles.

Do not create additional substantive topics.

An optional Morph reveal on Slide 3-1 or 3-4 is acceptable if it substantially improves the visual explanation, but is not mandatory.

Intended ACT III speaking duration: approximately six minutes, followed by discussion.

---

# 5. Slide-by-Slide Implementation

## Slide 3-1 — A Focused Research Setting

### Headline

**3.1 A Focused Research Setting**

### Communication objective

Explain why narrowing the initial physical environment can preserve the scientific Homeostasis problem while reducing unrelated engineering complexity.

This is a reasoned research-scope decision, not a retreat from the original research objective.

### Material

Create a native spatial illustration of a general household floor plan.

Highlight the kitchen region.

Zoom into the kitchen and nearby storage.

The enlarged kitchen should contain:

- Preparation region.
- Resting region.
- Nearby open storage.
- Spice and bowl.
- Resident.
- Mobile manipulator.
- Elevated fixed RGB-D camera.
- Robot parking position away from the resident, presented as a candidate configuration.

Short observation annotations:

`Fixed external RGB-D`

`Onboard local look`

`Distinguishable objects`

Central takeaway:

**Narrow the workspace, not the research question.**

### Organisation

Use a physical spatial zoom rather than a comparison between abstract text panels.

The household outline should initially occupy one portion of the slide, while the enlarged kitchen occupies the dominant area.

Where appropriate, use Morph to enlarge the highlighted kitchen region while moving the other rooms out of view.

Preserve the kitchen geometry and object representations introduced in the earlier acts.

Use open countertop storage, not an illustration of the robot operating an unvalidated drawer or cabinet.

The external camera should be shown as a proposed observation configuration.

Do not imply that the entire illustrated kitchen has already been validated as one complete sensor-derived longitudinal deployment.

### Speaking script

Based on the observation experiments, I've been reconsidering the physical scope of our research.

Originally, we were thinking about a robot operating throughout the entire household.

But in order to study household-specific WHEN and WHERE decisions, do we really need to solve whole-home navigation, human tracking, arbitrary activity recognition, and all kinds of manipulation at the same time?

I think we may not.

My current preference is to start with a kitchen workspace and nearby places where objects can be stored.

Within this smaller workspace, we can still have multiple objects, different activities, temporary interruptions, personalized placements, and meaningful consequences of robot interventions.

For observation, one candidate setup is a fixed external RGB-D camera for monitoring object interactions, together with the robot's onboard local observation before manipulation.

This allows us to reduce some of the perception and navigation complexity without removing the fundamental Homeostasis problem.

I'd like to discuss whether this would be a reasonable initial research setting.

### Technical notes

Explain the distinction between narrowing the physical setting and changing the general problem formulation.

The following remain essential:

- Personalization.
- Temporal uncertainty.
- Partial observability.
- Intervention trade-offs.
- Limited observations and interactions.
- Household-specific learning.
- Sparse feedback.

Ruby has approved the kitchen workspace plus nearby storage as the current primary embodied research setting.

The precise layout, external sensing assumptions, and identity assumptions remain open for discussion.

#### Physical region capabilities

Explain the Phase IV kitchen binding:

| Region        | Role                | Current evidence                 |
| ------------- | ------------------- | -------------------------------- |
| COUNTER_LEFT  | Preparation region  | Existing countertop manipulation |
| COUNTER_RIGHT | Resting region      | Existing countertop manipulation |
| SIDE_COUNTER  | Nearby open storage | Placed 7/7; strict 5/7           |
| DRAWER        | Closed storage      | Symbolic only                    |

The two non-strict SIDE_COUNTER cases each involved a collision-reverted step.

Do not describe this destination as fully reliable.

Distinguish the current Phase IV kitchen binding from the earlier P3 binding used in V6 and V9.

In those earlier recordings, COUNTER_RIGHT represents storage. In the newer kitchen binding it represents a resting region.

#### Wall-run kitchen versus island

Explain the actual island visibility probe:

- Render-only geometry, approximately 0.9 × 0.6 m.
- The ceiling camera sees both objects with the resident positioned on the far side.
- The existing counter-tuned onboard observation configuration sees at most one object.
- An island-specific onboard observation configuration would need to be designed.
- No island manipulation or collision feasibility has been validated.

The island remains a plausible alternative, not an experimentally demonstrated superior layout.

The recommended initial setting is the existing wall-run kitchen because of its available manipulation and sensor-derived execution evidence.

#### External sensing recommendation

Explain the proposed candidate configuration:

```
Elevated external RGB-D
Sampling interval: approximately 5 s
Onboard local look before manipulation
Distinguishable objects
Idle robot away from the workspace
```

Explain why the current replay evidence motivates this choice.

Also explain the counterarguments:

- Installation cost.
- Privacy.
- Continued occlusion risk.
- Processing overhead.
- Unresolved lookalike identity.
- Unsupported direct use recognition.
- No concurrent observation-motion study.

The 5-second external observation replay has not yet been fully integrated with the sensor-derived manipulation loop over a complete longitudinal deployment.

Do not claim that external sensing solves the observation problem.

### Sources

- `experiments/P4/WP1/REPORT.md`
- `experiments/P4/WP2/REPORT.md`
- `docs/2026-12-04_phase4_evidence_dossier.md`
- `experiments/P4/media/V3_kitchen_scope.png` (reference only)

---

## Slide 3-2 — What Can the Robot Learn From?

### Headline

**3.2 What Can the Robot Learn From?**

### Communication objective

Identify three complementary sources of household-specific learning evidence.

### Material

Three aligned illustrations using the same physical kitchen scene.

#### Passive observation

Show the resident naturally moving an object to a storage location while the robot observes.

Label:

`Natural behavior`

#### Implicit interaction

Show a previous robot MOVE followed by the resident relocating the object again.

Label:

`Reaction to a MOVE`

#### Explicit feedback

Show the resident providing a short statement.

Speech bubble:

`I was still using it.`

Label:

`Resident's statement`

Connect the three illustrations to:

**Household-specific WHEN & WHERE**

Bottom annotation:

`Complementary, incomplete evidence`

### Organisation

Use the same geometry and recognizable physical objects in all three illustrations.

The difference between the illustrations should be the source of information, not the room layout.

Do not use three large labeled cards or independent architecture diagrams.

Use thin connectors to converge the evidence streams.

Preserve the speech bubble as a potential Morph object for the next slide.

### Speaking script

Once we have a more focused physical setting, the next question is what information the robot should actually learn from.

I think there are three complementary sources of information.

The first is passive observation.

The robot can observe how the resident normally uses objects, leaves them on the workspace, and puts them away.

The second is implicit interaction evidence.

After the robot moves an object, the resident may retrieve it again or move it somewhere else.

But this behavior does not necessarily tell the robot why the resident did it.

The third is explicit sparse feedback.

For example, the resident may occasionally tell the robot, "I was still using it," or "Please put it here instead."

These channels provide different kinds of information.

I think an interesting learning problem is how to combine them efficiently, rather than assuming that we can directly observe the resident's preferences.

### Technical notes

#### Passive observations

Use the illustrative example:

```
Day 1: Spice → SIDE_COUNTER
Day 2: Spice → SIDE_COUNTER
Day 3: Spice → COUNTER_RIGHT
```

Explain that observed placement frequency can provide evidence about habitual behavior.

It does not establish a complete acceptable placement set.

The resident's observed choice may also depend on activity context, distance, or available capacity.

Similarly, observed object-reuse timing does not deterministically establish the next interaction time.

#### Implicit interaction evidence

Suppose the robot executes:

```
MOVE(spice, SIDE_COUNTER)
```

A later observation finds the spice on the preparation counter.

Possible explanations include:

- The robot intervened too early.
- The destination was unacceptable.
- The resident started another activity.
- The workspace requirements changed.

These explanations can produce similar physical observations.

Use an illustrative public event:

```
event = {
    "type": "relocated",
    "obj": "spice",
    "from": "SIDE_COUNTER",
    "to": "COUNTER_LEFT",
    "actor": "not_robot"
}
```

Explain each field.

The actor label is only permitted when supported by the actual attribution mechanism.

The event records an observed or inferred physical change. It does not automatically establish a complaint, a correction, or an incorrect robot decision.

#### Existing reference accumulator

Explain the simplified implementation:

```
if e["type"] in (
    "relocated", "put_down_inferred"
):
    if e["actor"] == "not_robot":
        if e["to"] != self.ws:
            self.where[e["obj"]][e["to"]] += 1
```

Explain every variable.

Each non-robot relocation to a storage placement increments a reference count for that object and destination.

The reference strategy can select a reachable destination with the largest count.

Limitations:

- Does not recover the full acceptable set.
- Does not reliably distinguish habitual from merely acceptable locations.
- Does not account adequately for capacity constraints or context.
- Does not establish whether a relocation was a correction.
- Is a reference baseline, not the proposed learning method.

#### Action-space boundary

The canonical intervention action space remains:

[
\mathcal A=
{\mathrm{WAIT},\mathrm{MOVE}(o,\ell)}.
]

ASK and INFORM remain deferred.

ASK would introduce an active information-acquisition mechanism.

INFORM would change the resident's knowledge and potentially alter intervention consequences.

The current sparse feedback channel is resident-initiated.

Do not silently introduce a dialogue-based action space.

### Sources

- `experiments/w11/p2/hh2/history.py`
- `experiments/w11/p2/hh2/belief.py`
- `experiments/w11/p2/hh2/feedback.py`
- `experiments/P4/WP4/REPORT.md`

---

## Slide 3-3 — Sparse Feedback as Additional Evidence

### Headline

**3.3 Sparse Feedback as Additional Evidence**

### Communication objective

Demonstrate how an actual resident experience produces a scoped public feedback message.

### Material

Use the verified WP4 symbolic example:

`K_AA · Seed 140`

Illustrate the bowl being moved away from its remembered location.

Show the resident failing to find it at the expected location and eventually finding it elsewhere.

Speech bubble:

**I was still using that.**

Native event sequence:

```
360 s          Robot MOVE
1043.7 s       Failed resume access
1080 s         Feedback delivered
```

Robot-side reference evidence:

```
when_hold["bowl"] += 1
```

Key takeaway:

**Silence ≠ consent**

Reference:

`experiments/P4/media/V7_sparse_feedback_trace.png`

Inspect this reference but redraw the explanatory diagram natively.

### Organisation

The physical resident experience should dominate the upper portion.

Place the short event sequence below.

The final evidence update should occupy only one line of code.

If using a proportional timeline, preserve the actual relative temporal distances.

Otherwise, explicitly design it as an event sequence with non-proportional spacing.

Do not represent the approximately 684-second and 36-second gaps as equivalent time intervals.

The object in this actual trace is the bowl, not the spice.

Do not change it for visual convenience.

Use the speech bubble from Slide 3-2 as a meaningful progressive visual connection.

### Speaking script

To make explicit feedback available in our current system, I restored a resident-initiated sparse feedback channel.

Here is one actual example from a symbolic experiment.

The robot moves the bowl at 360 seconds.

Later, when the resident resumes the activity, they fail to find it at the expected location and eventually find it somewhere else.

Under our candidate feedback model, the resident may express that they were still using the object.

At the next robot decision epoch, this message enters the robot's public history as explicit feedback.

Unlike an ordinary observed relocation, it provides more direct information about the resident's temporal requirement.

However, feedback is sparse and optional.

If the resident says nothing, the robot should not interpret that as evidence that its intervention was correct.

Currently, we have implemented the information channel and a reference evidence representation, but not a learner that uses this feedback to improve its decisions.

### Technical notes

#### Historical feedback protocol

Recover the original W05 feedback semantics:

- CORRECTION.
- COMPLAINT.
- GOOD_JOB.

The historical GOOD_JOB trigger depended on an evaluator-side usefulness label.

That label is unavailable to the real resident and robot.

Explain why using it would create an unrealistically informative learning signal.

The candidate `fb-v1` protocol replaces this with messages based on the resident's own experienced events, memory, preferences, and commitments.

#### Message vocabulary

| Message     | Meaning                                                       |
| ----------- | ------------------------------------------------------------- |
| still_using | Failed resume access followed by finding the object elsewhere |
| leave_here  | Modeled witnessing of a MOVE involving a still-needed object  |
| not_there   | Object found at an unacceptable destination                   |
| put_instead | Resident expresses a habitual destination                     |
| thanks      | Object found at an acceptable destination                     |

Explain that the existing witnessing model has the timing artifact identified in ACT II.

Do not present `leave_here` as validated visual witnessing.

Explain that `thanks` provides destination-specific evidence, not proof of correct intervention timing.

Some access hooks do not explicitly recheck complete object release, so the positive message must not be interpreted as a comprehensive approval of the MOVE.

#### Feedback-generation mechanism

Simplified pseudocode:

```
if first_inspection_succeeded:
    return

if found is None:
    return

if found == own_last_placement:
    return

if ctx == "RESUME":
    offer("still_using")
```

Explain every condition.

The resident must experience the relevant access failure.

The resident must eventually find the object.

The found location must differ from their own recorded previous placement.

`offer()` creates an opportunity to send a message, not a guaranteed message.

#### Sparsity

Explain three modes:

```
none
occasional
budget1
```

Declared probabilities in occasional mode:

```
p = {
    "still_using": 0.5,
    "leave_here": 0.5,
    "not_there": 0.3,
    "put_instead": 0.3,
    "thanks": 0.2
}
```

These probabilities are authored simulation assumptions.

They are not calibrated human feedback frequencies.

Explain the simplified eligibility mechanism:

```
u = rng.random()

eligible = (
    (obj, kind) not in used
    and within_budget
)

if eligible and u < p[kind]:
    outbox.append(message)
```

Explain:

- Independent feedback random-number stream.
- At most one sent message per object and kind per episode.
- Optional total message budget.
- Delivery at the next eligible robot decision epoch.

#### Public message

Illustrative representation:

```
message = {
    "obj": "bowl",
    "says": "still_using",
    "source": "resident_initiated",
    "basis": "explicit"
}
```

Explain that this is a structured feedback interface.

No actual speech recognition, natural language understanding, or dialogue system is implemented.

The English speech bubble is an interpretation of the structured message.

#### Reference evidence update

Actual core mechanism:

```
if s in ("still_using", "leave_here"):
    self.when_hold[o] += 1
```

Explain each variable.

The feedback is stored and associated with the robot's latest recorded MOVE of the relevant object, when available.

This association is not guaranteed causal attribution in every possible scenario.

The counter does not directly determine a future WAIT duration or MOVE decision.

It is a reference evidence representation, not a learner.

#### Validation

960 symbolic episodes:

[
4\times20\times2\times2\times3=960.
]

Explain the factors:

- Four households.
- Twenty development seeds.
- Two reference policies.
- Two awareness assumptions.
- Three feedback modes.

Report:

- No messages in no-feedback mode.
- Budget enforced.
- Public-history whitelist checks passed.
- No changes in measured C_H or M_h across feedback modes under the current policies.

Explain why the last result is not evidence that feedback is useless.

The current policies deliberately do not consume feedback for decision-making.

The experiment verifies channel isolation and outcome neutrality.

Feedback-expression time is not counted in the approved effort metric.

Communication burden and real feedback reliability remain unvalidated.

### Sources

- `experiments/P4/WP4/REPORT.md`
- `experiments/w11/p2/hh2/feedback.py`
- `experiments/w11/p2/hh2/episode.py`

---

## Slide 3-4 — Learning Across Days

### Headline

**3.4 Learning Across Days**

### Communication objective

Explain the restored longitudinal experiment protocol and the distinction between persistent household deployment and independent reset episodes.

### Material

Draw fourteen consecutive day markers.

Days 1–7:

`Observation phase`

`WAIT only`

Days 8–14:

`Execution phase`

`WAIT / MOVE`

Use a continuous horizontal arrow spanning all fourteen days.

Label:

**One persistent household**

Below, show two identical kitchen arrangements connected across a day boundary.

```
Day k · End → Day k+1 · Start
```

Transferred state:

`Object arrangement`

`Resident memory`

`Robot experience`

Two restrained validation findings:

**96/96**

`Symbolic deployments continuous`

**3/3**

`Embodied continuity sessions`

Add the essential distinction:

`Privileged planning`

to the embodied result.

### Organisation

Use the native timeline archetype.

The fourteen-day sequence should be the dominant visual.

Use blue for the observation phase and green for the execution phase, while preserving the ACT III title accent.

Do not create a separate slide for the day schedule, reset implementation, or individual reference-policy outcomes.

A small Morph reveal of the two validation numbers is optional.

Do not display learning curves implying that a learning method has been evaluated.

### Speaking script

Another important change is how we define the robot's experience over time.

Previously, many of our experiments were independent episodes in which we reset the environment before each activity.

However, for household-specific learning, I think we need a persistent deployment.

So I restored our original seven-day observation plus seven-day execution protocol.

During the observation phase, the robot can obtain information, but it is not allowed to move household objects.

During the execution phase, it can decide whether to WAIT or MOVE, while continuing to accumulate information.

Most importantly, we do not reset the object arrangements between days.

The resident retains their memory, and the robot retains its accumulated experience.

This means that a decision made today can have consequences for the resident's activities tomorrow.

We have validated the continuity of this protocol in 96 symbolic deployments and performed a shorter three-session embodied check.

The full longitudinal learning experiment has not been conducted yet.

But we now have an experimental protocol in which such learning can be studied.

### Technical notes

#### Terminology

Explain four different units:

- Activity instance: one execution of an activity program.
- Session/day: one modeled daily interval containing multiple activities.
- Deployment: consecutive sessions in one persistent household.
- Independent reset episode: a controlled trial initialized from a specified arrangement.

Do not conflate the 14-day deployment with a single activity or ordinary reset episode.

#### Session duration

The default protocol is:

```
observation_days = 7
execution_days = 7
session_s = 4 * 3600
```

A day currently represents a four-hour measured session, not a complete 24-hour simulation.

Explain the actual daily activity schedule:

```
DEFAULT_DAY = [
    {
        "program": "tea",
        "window_s": [0.0, 900.0]
    },
    {
        "program": "cooking",
        "run_as": "cooking_seq",
        "window_s": [3600.0, 4500.0]
    }
]
```

Tea starts within the first 15 minutes.

Cooking starts between 60 and 75 minutes.

Explain `cooking_seq` and why activities need to prepare workspace that may contain objects left over from previous sessions.

#### Cross-day physical consequences

Use the actual example from WP5:

`K_AA, Never, seed 161, day index 10`

The bowl is still on the preparation counter at the beginning of that session.

The resident performs 9.6 seconds of clearing work.

This demonstrates a type of consequence that independent reset episodes can conceal.

#### State persistence

Explain simplified deployment pseudocode:

```
for day in range(obs_days + exe_days):

    intentions = draw_day(profile, seed, day)

    result = run_episode(
        world=world,
        intentions=intentions,
        setup_world=(day == 0),
        ...
    )

    memory = result.resident.memory
    previous_obs = result.history.last_obs
```

Identify this as explanatory pseudocode rather than the exact executable interface.

Explain:

- Day iteration.
- Day-specific exogenous intention sampling.
- Matched intention streams across policies.
- Reuse of the same world object.
- Initialization only before the first session.
- Resident memory carried forward.
- Robot reference objects retained.

Explain the observation-phase MOVE guard.

```
guard = (
    lambda t, a:
        "observation_phase: MOVE prohibited"
) if ph == "observation" else None
```

Even if the policy proposes MOVE during the observation phase, the protocol blocks and records it.

The robot does not receive privileged demonstrations.

#### Important continuity limitations

Do not claim that every form of temporal memory persists.

| State                     | Current treatment          |
| ------------------------- | -------------------------- |
| Physical arrangement      | Preserved                  |
| Resident memory and zone  | Preserved                  |
| Accumulated belief counts | Preserved                  |
| Feedback evidence         | Preserved                  |
| Previous observation      | Passed to the next session |
| Unfinished commitments    | Not preserved              |
| Open WHEN intervals       | Reinitialized per session  |
| Continuous global clock   | Incomplete                 |

Explain that `IntervalLedger.begin_episode()` resets open intervals.

The reference HouseholdBelief also resets its episode-local open and pending states.

Day-local clocks restart from zero.

The system supports persistent arrangements and accumulated experience, but not yet fully consistent cross-day temporal-evidence semantics.

#### End-of-day tail

Explain the actual mechanism:

```
res.advance_to(float("inf"))
```

The resident finishes the outstanding agenda after the measured horizon.

No robot decisions occur in this unmeasured tail.

The corresponding work is not included in the preceding measured Human Effort.

A declared guard can put down objects that remain held.

No guard put-downs were required in the reported 96 deployments.

This is a modeling assumption, not evidence of a complete overnight behavior model.

#### Exact validation

Symbolic:

[
4\times3\times2\times4=96
]

Complete deployments:

- Four households.
- Three reference policies.
- Two search models.
- Four development seeds.
- 1,344 sessions.
- 96/96 arrangement continuity.
- Zero executed observation-phase MOVEs.

Embodied:

- PRPLLab3D-o2.
- Household H_AA.
- Seed 104.
- Three consecutive two-hour sessions.
- Zero observation sessions.
- Privileged planning.
- 3/3 strict MOVEs.
- Physical state not reset between sessions.

Use `wp5_embodied.json` as the primary execution receipt.

The WP5 report contains an outdated opening statement saying the embodied continuity check was not run. The later section and independent receipt establish that it was completed.

Do not describe the three-session check as a full 7+7 sensor-derived deployment.

Explain that 7+7 is configurable and historically motivated, not an empirically established optimal observation budget.

### Sources

- `experiments/w11/p2/hh2/deployment.py`
- `experiments/w11/p2/hh2/belief.py`
- `experiments/w11/p2/hh2/intervals.py`
- `experiments/P4/WP5/REPORT.md`
- `experiments/P4/WP5/wp5_embodied.json`

---

## Slide 3-5A — Interventions Change Learning Evidence

### Headline

**3.5 Interventions Change Learning Evidence**

### Communication objective

Introduce the natural interaction time that the robot would like to learn.

### Material

One dominant native physical timeline.

At the beginning:

- Spice parked on the workspace.
- Resident temporarily away.

At the end:

- Resident returns and interacts with the spice.

Label:

`WAIT`

```
Parked ───────────── Next interaction
             τ
```

Short annotation:

`Natural interaction time`

### Organisation

Make this visual exceptionally simple.

Use the same spice, countertop, and resident symbols.

The audience should understand the temporal variable before the intervention is introduced.

Do not show survival-analysis terminology or complex notation yet.

Preserve all timeline objects and shape names for the following Morph state.

### Speaking script

There is one more difficulty that I think is particularly interesting for our learning problem.

Suppose the resident leaves an object on the countertop.

The robot wants to learn how long it will be before the resident interacts with that object again.

If the robot waits, it may eventually observe that interaction.

This provides evidence about the resident's natural behavior.

---

## Slide 3-5B — Interventions Change Learning Evidence

### Headline

Keep exactly the same title:

**3.5 Interventions Change Learning Evidence**

### Communication objective

Explain how robot interventions change the evidence available for future WHEN learning.

### Material

Retain the natural WAIT timeline.

Reveal a second aligned timeline.

```
WAIT

Parked ─────────────── Next interaction
               τ


MOVE

Parked ───── Robot MOVE ········· ?
             m                Counterfactual
```

Illustrate the robot moving the spice before the natural interaction would occur.

After the MOVE, the original natural continuation becomes a dashed line with a question mark.

Optional compact mathematical annotation:

[
\tau>m
]

with the essential accompanying condition:

`With sufficient observation coverage`

Central takeaway:

**Assistance changes what we can learn.**

### Organisation

Use Morph to preserve the original timeline while introducing the intervention.

The emphasis is the lost counterfactual observation, not the mechanical manipulation itself.

The second timeline must visually communicate that the original no-touch continuation is no longer observable after the MOVE.

Do not show the counterfactual event as something known to the actual robot.

Keep detailed interval-ledger categories in speaker notes.

### Speaking script

However, if the robot puts the object away before that interaction occurs, it changes the subsequent world state.

The robot can no longer directly observe when the next interaction would have occurred without its intervention.

Even if the resident retrieves the object afterwards, that interaction may now involve additional searching or retrieval, and its timing has been affected by the robot.

So the data that the robot learns from depends on its own decisions.

And as we saw in the observation experiment, we also cannot automatically assume that an interaction did not happen just because we did not observe it.

I think this introduces an interesting trade-off between helping the resident now and obtaining better information for future decisions.

This is something I would like to investigate when designing the actual learning method.

### Shared technical notes for Slides 3-5A and 3-5B

#### Approved F1 formulation

Recover the approved F1 addendum.

Explain:

- A parked interval begins at the observed interval origin.
- (\tau_i) is the elapsed time until the next relevant resident interaction under a no-touch continuation.
- The interaction type may be a return to use or a put-back.
- (m_i) is the elapsed time when the robot intervenes.

A MOVE before the natural next interaction makes the subsequent no-touch event time counterfactual.

#### Illustrative example

Without intervention:

```
0 min      Object parked
10 min     Resident retrieves object
```

With intervention:

```
0 min      Object parked
5 min      Robot MOVE
10 min     Resident returns
12 min     Resident finds object
```

Explain that the 12-minute event is not necessarily a sample of the original natural interaction time.

It is affected by the intervention and resident response.

If there is sufficient evidence that no earlier interaction occurred, the MOVE at five minutes provides:

[
\tau>5\text{ min}.
]

This is right-censored evidence.

It is neither an exact event time nor a negative observation.

#### Partial observability

Reconnect to the ACT II use-and-return example.

Identical object placements at every sampled observation do not prove that no interactions occurred between samples.

Therefore, the validity of a right-censored lower bound depends on the observation coverage assumption.

The actual `confirmed` flag in the current ledger is a declared coverage convention. It does not independently establish that every between-snapshot event was observable.

#### IntervalLedger v1

Explain the six actual evidence categories:

```
KINDS = (
    "observed_return",
    "observed_put_back",
    "robot_censored",
    "admin_censored_T",
    "unresolved_unobserved",
    "possible_event"
)
```

Explain each category in elementary Chinese.

Distinguish:

- Observed interaction evidence.
- Robot-induced truncation.
- Administrative censoring.
- Missing or unresolved observations.
- Possible but unclassified interactions.

Observed event times are generally bounded by adjacent observation timestamps.

Do not claim that every observed event has an exact continuous event time.

#### Actual bookkeeping audit

Use the hand-built test:

```
60 s      Parked
600 s     Resident returns
660 s     Robot MOVE
```

Old reference result: 120 s.

IntervalLedger result: 600 s.

Explain that the correct elapsed time from the original observed interval origin is:

[
660-60=600\text{ s}.
]

A resident arriving at the workspace is not equivalent to the resident interacting with the object.

Explain the new ledger's preservation of the original `start_obs`.

The ledger runs beside the frozen reference accumulator.

It does not alter policy decisions.

#### F1 clarification status

F1 is approved.

The later C1–C4 clarification remains proposed:

- C1: Preserve original parked-interval origin.
- C2: Require sufficient coverage for valid right-censoring.
- C3: Missing observations are not negative evidence.
- C4: Represent event times at their actual observational resolution.

Do not describe these clarifications as approved canonical changes.

No final censoring-aware estimator has been selected.

Do not claim that survival analysis is our chosen learning method or that F1 is an established novel contribution.

The supported research motivation is:

**WHEN learning involves action-dependent and incompletely observed evidence.**

### Sources

- `docs/2026-12-03_formulation-addendum-F1_when-censoring.md`
- `docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md`
- `experiments/P3/WP4/REPORT.md`
- `experiments/w11/p2/hh2/intervals.py`
- `experiments/w11/p2/hh2/belief.py`

---

## Slide 3-6A — Towards the Learning Problem

### Headline

**3.6 Towards the Learning Problem**

### Communication objective

Synthesize the engineering substrate and scientific findings into the next-stage research question.

### Material

One unified scientific framework.

At the top, show the familiar bounded kitchen:

- Resident.
- Objects.
- Mobile manipulator.
- Nearby storage.
- Candidate external observation infrastructure.

Below, show three evidence streams:

`Observations`

`Interactions`

`Feedback`

These converge into:

`Household-specific learning`

The learning mechanism should remain abstract and explicitly unresolved.

At the bottom:

**WHEN?**

`Wait or intervene`

**WHERE?**

`Choose a placement`

Research question:

**How can a robot learn when and where to intervene from limited human observations and interactions?**

### Organisation

Use a physical-scene-centered framework rather than a generic software architecture diagram.

The physical environment and evidence streams should lead naturally to the central learning mechanism.

The two final outputs, WHEN and WHERE, should be visually prominent.

Do not draw a specific neural-network architecture, survival model, Bayesian estimator, or reinforcement-learning algorithm.

No such choice has been approved.

This is a research-question synthesis, not a proposed final method.

### Speaking script

So, to summarize what I have learned from building this system, I think we now have a much more concrete understanding of the Homeostasis problem.

We have a configurable household model, a physical intervention pipeline, human-centered evaluation metrics, and a persistent deployment protocol.

But more importantly, we now have a better understanding of what information is actually available to the robot, and how the robot's own interventions can affect that information.

For the next stage, I would like to focus on the learning problem itself.

My current preference is to start with a bounded kitchen workspace, use a well-defined observation configuration, and investigate how the robot can learn household-specific WHEN and WHERE decisions from limited observations and interactions.

---

## Slide 3-6B — Towards the Learning Problem

### Headline

Keep the same title:

**3.6 Towards the Learning Problem**

### Communication objective

Conclude the presentation with three concrete scientific decisions for advisor discussion.

### Material

Retain a smaller version of the preceding research framework.

Reveal three concise discussion questions.

**01 — Physical scope**

`A bounded kitchen workspace as the first setting?`

**02 — Information assumptions**

`What is the minimum useful human evidence?`

**03 — Learning formulation**

`How should intervention-dependent evidence be used?`

### Organisation

Use Morph to reduce the preceding research framework and make room for the questions.

Use simple numbered typography and generous whitespace.

Do not put the questions into three large colored containers.

Keep the learning question visually connected to the kitchen illustration.

The final slide should remain on screen during advisor discussion.

Do not add a generic Thank You slide.

### Speaking script

There are three things I would particularly like to discuss with you.

First, whether this smaller physical setting is an appropriate starting point.

Second, what sensing and interaction assumptions we should make, and what information is actually necessary for the robot to learn useful decisions.

And third, whether the intervention-dependent nature of the evidence is something we should explicitly consider in the learning formulation.

Rather than continuing to improve every engineering component, I think we should now identify which of these difficulties should become the focus of our actual learning-method study.

### Shared technical notes for Slides 3-6A and 3-6B

#### Original research objective

Recover Tom's original research objective from the verified W07 source.

Preserve the general goal: build a robot that learns when and where a resident wants objects put away through limited observations and interactions.

The proposed bounded workspace does not replace that general objective.

#### Proposed first learning study

A candidate question:

**What human evidence is sufficient for a robot to rapidly learn useful household-specific intervention decisions under partial observability?**

This is a recommendation for discussion, not a newly approved formulation.

#### Competing research hypotheses

Explain three candidate hypotheses.

**Hypothesis A: Passive observation may be sufficient.**

Natural human object-interaction histories may already provide enough information for useful WHEN and WHERE decisions.

The central challenge could be representing temporal uncertainty and observation coverage correctly.

**Hypothesis B: Intervention outcomes provide essential evidence.**

Passive observation alone may not reveal how a resident responds to robot interventions.

Observed post-intervention behavior may resolve additional decision-relevant uncertainty.

**Hypothesis C: Sparse explicit feedback resolves critical ambiguities.**

A small number of resident-initiated statements may resolve uncertainty that remains difficult to distinguish using physical observations alone.

These hypotheses are not necessarily mutually exclusive.

Their relative importance may depend on household behavior, observation quality, and intervention history.

None has been experimentally established as the winning hypothesis.

#### Recommended research sequence

Keep this primarily in speaker notes rather than creating additional visible future-work slides.

Study 1: Learnability and information sufficiency.

Investigate whether different legal evidence channels can distinguish decision-relevant WHEN and WHERE requirements.

Study 2: Longitudinal learning and decision-making.

Evaluate learning across repeated household experience using the restored deployment protocol.

Study 3: Embodied validation.

Investigate whether the resulting improvements survive sensor-derived observation, object ambiguity, and physical manipulation constraints.

#### Information ablation design

Potential information conditions:

```
Passive observation

Observation + implicit interaction evidence

Observation + implicit interaction + explicit feedback
```

Explain that directly allowing one group to act while preventing another group from acting changes more than information availability.

It also changes:

- World trajectories.
- Resident behavior.
- Future observation opportunities.
- Intervention consequences.

A cleaner initial experiment could compare learners on a common logged interaction history with selectively withheld evidence.

Subsequent closed-loop experiments can then evaluate the actual consequences of different information-acquisition and intervention strategies.

This is a proposed direction, not an approved experimental protocol.

#### Necessary scientific dependencies

Before strong learning claims, review:

- The observation contract and obtainability of human–object events.
- F1 clarification and cross-day temporal semantics.
- Search, cleanup, and awareness assumptions.
- Effort attribution and its known blind spots.
- Longitudinal experience persistence.
- The difference between symbolic and embodied information access.

Do not turn these dependencies into another engineering-heavy roadmap.

#### Evaluation

Preserve the approved outcome pair:

[
\Delta E_H,\qquad M_h.
]

Do not combine them into a scalar reward without explicit approval.

Potential additional learning-study diagnostics:

- Resolved and unresolved temporal intervals.
- Robot-induced censoring.
- Observation exposure and coverage.
- Number of sparse messages.
- Learning-stage human costs.
- Household-specific decision improvement over time.

The evaluation should consider the whole experience trajectory, not only the final converged policy.

Do not claim that the 7+7 schedule is optimal.

#### Advisor questions

Prepare accurate answers to the following:

1. Does restricting the kitchen simplify away the scientific problem?
2. Is a fixed external RGB-D camera an acceptable deployment assumption?
3. What evidence is truly necessary for WHEN and WHERE learning?
4. Can the robot distinguish a correction from a normal relocation?
5. Should passive observation be the primary baseline?
6. Is sparse feedback necessary or merely helpful?
7. Is censoring the main research contribution?
8. Can a learner already be trained in the current system?
9. Why are there seven observation days?
10. Which human-model assumptions should be fixed, varied, or learned?

Make clear which answers are verified findings and which are research recommendations.

---

# 6. Speaker Notes Requirements

Follow the notes conventions used in the accepted ACT I and ACT II slides.

For each substantive slide, embed:

```
SAY
Natural English speaking script.

UNDERSTAND
Detailed Chinese explanation with English technical terminology.

LIMITS
Relevant assumptions and unsupported interpretations.

ADVISOR QUESTIONS
Likely questions and accurate responses.

SOURCES
Exact repository paths and experimental references.
```

The UNDERSTAND section should explain the implementation at an elementary level.

For code, explain:

- What each variable means.
- What the function receives.
- What each condition checks.
- What the function returns or modifies.
- What the resident knows.
- What the robot knows.
- What the evaluator knows.
- Which operations have physical effects.
- Which statements are conceptual pseudocode.
- Which assumptions limit the mechanism.

For experimental results, explain:

- Exact evaluation tier.
- Environment.
- Experimental condition.
- Number of cases.
- Meaning of the denominator.
- Verified outcome.
- Limitations of the conclusion.

Use the full technical explanations in this brief.

Do not transfer them into visible slide paragraphs or additional technical slides.

---

# 7. Scientific Claim Boundaries

Maintain these distinctions throughout ACT III.

| Do not confuse                                                       | Required interpretation                                     |
| -------------------------------------------------------------------- | ----------------------------------------------------------- |
| Bounded kitchen with a new general formulation                       | Physical scope is narrowed; general objective remains       |
| Proposed external camera setup with an approved universal assumption | Infrastructure remains a scientific discussion point        |
| Render-only island with manipulation capability                      | Island has visibility evidence only                         |
| Observed placement with complete preference knowledge                | Placement behavior is partial evidence                      |
| Post-MOVE relocation with confirmed correction                       | The resident's motivation can remain ambiguous              |
| Sparse feedback interface with natural language interaction          | Current messages are structured                             |
| Feedback ingestion with learning improvement                         | Feedback is not consumed by the current decision policies   |
| Silence with consent                                                 | No-feedback events do not establish approval                |
| Latest MOVE association with certain causal attribution              | Message attribution can remain ambiguous                    |
| 7+7 sessions with full 24-hour days                                  | Current measured sessions are four hours                    |
| Physical continuity with complete temporal continuity                | Open intervals and global clock semantics remain incomplete |
| Three embodied sessions with full sensor-derived deployment          | The embodied check uses privileged planning                 |
| F1 with approved C1–C4 clarification                                | F1 is approved; clarification is proposed                   |
| Declared coverage with verified continuous observability             | Between-snapshot interactions can remain missing            |
| Censored evidence with no-return evidence                            | Valid censoring provides a limited lower bound              |
| Reference accumulator with a final learner                           | No final method has been implemented or selected            |
| Scientific motivation with established novelty                       | Novelty and relative importance remain unverified           |

Do not independently approve a learning formulation, estimator, human behavior hypothesis, or sensing assumption.

---

# 8. Cross-Act Consistency Check

Before assembling the complete presentation, perform a targeted factual consistency review across ACT I, ACT II, and ACT III.

Preserve the earlier slides' approved narrative and visual design.

Only correct factual discrepancies, inconsistent labels, or unsupported interpretations.

Do not redesign their compositions.

Pay particular attention to the following verified findings.

### 8.1 Future B effort attribution

The latest workspace audit records that the V9 Future B result of +2.0 seconds consists of:

```
Avoided recover: 6.0 s
Added find:      4.0 s
Net effort saved: 2.0 s
```

Verify this against the raw action records and update relevant speaker notes.

Do not describe the result as simply eliminating two seconds of clearing work.

The activity still motivates the need for preparation space, but the measured effort categories must be accurate.

### 8.2 COUNTER_RIGHT semantics

The earlier P3 binding used in V6 and V9 treats COUNTER_RIGHT as storage.

The newer P4 kitchen binding treats COUNTER_RIGHT as a resting region.

Ensure that the actual simulation evidence is described using its corresponding binding.

Do not silently apply the newer kitchen semantics to an earlier execution.

### 8.3 Observation-study terminology

Use:

`Matched non-use events`

rather than general human activity recognition accuracy.

Preserve the fact that the 48-event denominator excludes 16 unsupported use events.

Keep observation travel labeled as estimated rather than physically executed.

Do not use detector failures as proof of geometric invisibility.

### 8.4 Feedback and awareness

Keep the distinction between:

- Modeled informed awareness.
- Modeled witnessing.
- Actual resident-initiated structured feedback.
- Future ASK/INFORM actions.

Do not claim that the current system implements real notification or dialogue.

### 8.5 Longitudinal protocol

Ensure that the earlier discussion of persistent memory is consistent with ACT III.

The system preserves arrangements and accumulated experience.

It does not yet preserve every unfinished temporal interval or maintain fully continuous global timing.

### 8.6 Scientific proposal status

Ensure that the following remain proposed or unresolved throughout the deck:

- Precise external-camera infrastructure.
- Island versus wall-run kitchen.
- Distinguishable-object assumption for the first learner study.
- Human search and cleanup hypotheses.
- F1 clarification C1–C4.
- Final estimator and learning architecture.
- Information-sufficiency study design.
- Revised effort attribution.

Report every factual change made to an earlier act.

If a correction requires substantial restructuring or conflicts with an approved slide design, leave the original slide unchanged and flag the issue for Ruby instead.

---

# 9. Complete Presentation Assembly

The intended final presentation structure is:

| Act                           | Substantive messages | Expected physical slides |
| ----------------------------- | -------------------- | ------------------------ |
| ACT I — What We Built        | 8                    | approximately 10         |
| ACT II — What We Discovered  | 7                    | approximately 10         |
| ACT III — Where We Should Go | 6                    | approximately 8          |

These numbers are guidance, not a mandatory exact page count.

Morph states are not independent substantive messages.

Preserve any appropriate opening slide inherited from the approved template.

The deck should communicate one continuous story:

```
We can now physically intervene.

Successful intervention is not necessarily helpful.

Obtaining the information needed to help is itself challenging.

A focused physical setting enables us to study
household-specific learning from limited human evidence.
```

Check the transitions between acts.

ACT I → ACT II:

> Does a successful MOVE actually help the human?

ACT II → ACT III:

> Given these observation limitations, what should our initial research setting be?

ACT III → Discussion:

> What information is necessary for a robot to learn useful WHEN and WHERE decisions?

Do not insert redundant summary slides between acts.

The complete speaking duration is approximately 22–24 minutes, including media playback, subject to Ruby's rehearsal.

Do not automatically shorten the detailed UNDERSTAND notes to meet the speaking duration.

---

# 10. Quality Assurance

Implement ACT III using the latest `ruby-research-slides` skill.

Treat the supplied narrative and storyboard as Ruby's authorization to implement the specified ACT III sequence.

Do not independently repeat narrative planning or generate a competing deck concept.

Before delivery:

1. Inspect the existing ACT I and ACT II visual language.
2. Reuse native physical illustrations where appropriate.
3. Verify all numbers, code explanations, and protocol details.
4. Build native editable ACT III diagrams.
5. Preserve meaningful Morph continuity.
6. Embed the complete speaker notes.
7. Render every ACT III slide.
8. Inspect full-resolution renders.
9. Run the structural inspector and presentation-quality audit.
10. Apply relevant Mentor Lens checks.
11. Perform the targeted cross-act factual consistency review.
12. Assemble a versioned complete presentation.
13. Render and inspect the complete deck for integration problems.
14. Verify that earlier media and transitions remain intact.

Automated PASS results are not substitutes for actual visual inspection.

If real PowerPoint media playback, font rendering, or Morph playback cannot be tested on the available host, explicitly report those as unverified.

Do not claim subjective visual approval on Ruby's behalf.

---

# 11. Deliverables and Stop Condition

Produce a standalone editable ACT III draft and, where technically safe, an integrated copy containing ACT I, ACT II, and ACT III.

Suggested integrated filename:

`20261207 - Homeostasis 11.0 - ZJR - full draft.pptx`

Preserve all prior presentation versions.

Do not overwrite the accepted ACT I draft.

Provide:

- Editable ACT III presentation.
- Integrated full presentation draft.
- Complete embedded speaker notes.
- Full-resolution slide previews.
- ACT III contact sheet.
- Complete-deck contact sheet.
- Slide-level evidence and provenance manifest.
- Structural and presentation-quality audit results.
- Cross-act factual correction log.
- Short implementation report identifying deviations and unresolved issues.

If ACT II has not yet passed Ruby's subjective review, identify the integrated presentation as a provisional full draft.

Do not claim the complete deck is approved or frozen.

Do not modify:

- Research implementation.
- Canonical problem formulation.
- Frozen experiments.
- Research decision records.
- Presentation skill.

Do not initiate further engineering or learning experiments.

Stop after ACT III and the integrated presentation have been implemented and inspected, ready for Ruby's final review and rehearsal.

---

## Final Reminder

ACT III is not a list of unfinished engineering work.

It is the scientific conclusion of the entire presentation.

Show why narrowing the physical environment preserves the core research question.

Show what evidence the robot can learn from.

Show why household experience must persist across days.

Show how the robot's actions change the evidence available for future learning.

Then conclude with a focused research question and three meaningful decisions for advisor discussion.

**Narrow the workspace. Preserve the scientific problem. Make the learning challenge concrete.**
