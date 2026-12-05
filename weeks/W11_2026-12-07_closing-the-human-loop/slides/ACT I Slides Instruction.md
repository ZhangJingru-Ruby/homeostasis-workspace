
# W11 Research Presentation — ACT I Implementation Brief

## 1. Task and Authority

Create ACT I of my W11 Homeostasis at Home research presentation:

**ACT I — Closing the Human Loop**

Use the latest `ruby-research-slides` skill, including its native drawing utilities, source-derived template, scientific visual grammar, Morph conventions, and quality assurance workflow.

This task is different from the previous presentation-generation attempts.

Ruby and her research collaborator have already developed the scientific narrative, selected the relevant evidence, determined the communication objectives, and designed the individual slides.

**Your role is now primarily presentation implementation, not independent narrative planning.**

The slide designs below are authoritative for this draft. Do not expand them into a comprehensive technical presentation, reorganize the research story, or introduce additional substantive topics.

The previous 52-slide draft is rejected. Its speaker notes and evidence references may be useful, but its structure and visual compositions must not be reused.

Do not create ACT II or ACT III yet.

---

## 2. Research Sources

Canonical workspace:

`ZhangJingru-Ruby/homeostasis-workspace`

Active week:

`weeks/W11_2026-12-07_closing-the-human-loop/`

Application repository:

`ZhangJingru-Ruby/homeostasis`

Reviewed scientific implementation:

`w11-p4-observation-interaction @ 0dca140`

Read the latest workspace state and verify references before authoring.

Primary sources:

- `CONTEXT/STATE.md`
- `CONTEXT/MENTOR_LENS.md`
- W11 README
- W09 original meeting transcript
- `docs/2026-12-04_pipeline_explainer.md`
- `docs/2026-12-04_phase4_evidence_dossier.md`
- `experiments/P4/WP2/REPORT.md`
- `experiments/P4/WP3/REPORT.md`
- `experiments/P4/media/MEDIA_MANIFEST.json`

Application sources:

```text
experiments/w11/p2/
├── configs/
│   ├── households_kitchen_p4.toml
│   └── prpl_kitchen_p4.toml
└── hh2/
    ├── profile.py
    ├── activity.py
    ├── resident.py
    ├── episode.py
    ├── history.py
    ├── policy.py
    ├── perception_core.py
    ├── prpl_sensor.py
    └── prpl_env.py
```

Also inspect:

`experiments/w11/p3/counter_skill.py`

All workspace experiment and media paths in the following slide specifications are relative to the W11 folder unless otherwise stated.

The scientific content below has already been checked against these sources. Recheck implementation details when preparing speaker notes, but do not expand the slide content simply because additional information is available.

If you discover a factual discrepancy, report it explicitly and make the smallest necessary correction.

---

## 3. Visual Language

Follow `ruby-research-slides` v0.3 or its latest compatible revision.

The primary visual reference remains my actual W09 presentation:

`weeks/W09_2026-11-23_perception-integration/slides/20261123 - Homeostasis 9.0- ZJR.pptx`

Visually inspect the reference deck before implementing ACT I.

### Design foundation

- 16:9 canvas, 13.333 × 7.5 inches.
- Background `#EBE8DF`.
- Consolas body text.
- Centered, numbered, 36 pt bold slide titles.
- ACT I session color: pink `#F49BA1`.
- Dark, readable explanatory text.
- Red `#C00000` sketched annotation as a focal pointer when needed.
- Generous whitespace.
- Two-second byObject Morph where appropriate.
- Native editable PowerPoint illustrations and text.

The small diagrams in the slide descriptions below should be interpreted as specific compositional instructions, not as permission to invent new layouts.

### Visual vocabulary

Use recurring physical elements throughout ACT I:

- Neutral beige countertop surfaces.
- A muted pink spice object.
- A muted blue bowl object.
- A simple, recognizable resident figure.
- A simple blue mobile-manipulator representation.
- Consistent placement regions.
- Thin arrows and dashed movement paths.
- Dashed boundaries for acceptable placements, private information, or uncertainty, with their meanings clearly distinguished.

Use the native drawing helpers supplied by the skill wherever appropriate.

These visual elements should remain recognizable across slides and Morph states.

Do not use:

- Grids of colored text cards.
- Large text-filled rectangles.
- Corporate dashboard styling.
- Equal-sized boxes for every abstract concept.
- Decorative icons that do not communicate scientific meaning.
- Dense paragraphs on slides.
- Unnecessary section-divider pages.

### Media

Only genuine simulation GIFs may be inserted as non-editable graphical assets for this task.

Do not reuse previously generated PNG figures.

Existing PNGs may be inspected as references for the scientific content, but all explanatory diagrams, architecture figures, timelines, and data visualizations must be redrawn natively in PowerPoint.

If a verified simulation source is MP4, convert the selected segment to GIF while preserving visual quality and useful motion cadence.

Do not automatically reduce the source to 10 FPS. Inspect the converted animation and report its effective frame rate, resolution, and any temporal compression.

Do not use generated or invented camera images as experimental evidence.

---

## 4. Narrative and Information Budget

ACT I tells one continuous story:

1. Remind the audience of the W09 roadmap.
2. Show the current complete interaction loop.
3. Explain the architecture behind that loop.
4. Explain how we represent different households.
5. Explain how those households generate activities with different future requirements.
6. Explain how the resident reacts when the robot changes the world.
7. Explain what the robot can actually observe.
8. Explain how the robot turns observations into physical interventions.

The audience should finish ACT I understanding the current system without having to read its technical documentation.

There are **eight substantive communication objectives**.

The default physical slide sequence should contain approximately ten slides:

- Eight primary slides.
- One additional Morph build for Slide 1-5.
- One additional Morph build for Slide 1-8.

Additional Morph states for Slide 1-1 or Slide 1-6 are optional only if they materially improve the explanation.

Do not add a slide for every subsection of the technical explanations.

Do not add a separate ACT I divider unless explicitly requested later.

The intended speaking duration is approximately 8–9 minutes, including the opening demonstration.

Do not introduce detailed metric studies, observation-cost results, longitudinal-deployment experiments, or the full sparse-feedback mechanism. These are reserved for ACT II and ACT III.

---

# 5. Slide-by-Slide Implementation

## Slide 1-1 — Where We Left Off

### Headline

**1.1 Where We Left Off**

### Communication objective

Recover the shared research roadmap and explain why this week's priority was closing the human loop.

### Material

Recreate the previous project roadmap natively.

Its central relationship is:

```text
Homeostasis at Home
├── Robot perception & manipulation
└── Human observation & interaction
```

Visible annotations:

- `W09 foundation`
- `W11 focus`

Final takeaway:

**Close the human loop.**

Do not include new experimental numbers.

### Organisation

Use the composition of W09 slides 2 and 19–20 as the primary reference.

Create a sparse project map with transparent text and thin connectors.

Place a red sketched highlight around the human-observation branch.

Optionally use a short Morph sequence in which the red highlight moves from the robot-perception branch to the human-observation branch.

Do not replace the roadmap with two large colored panels.

### Speaking script

Before introducing what I've done this week, let me briefly go back to our roadmap from the last meeting.

Previously, our main focus was connecting perception with mobile manipulation, so that the robot could execute pick-and-place actions based on its own observations.

At the end of the meeting, we discussed whether I should continue improving that perception pipeline or start introducing the human.

We agreed that the priority should be to close the human loop first.

So this week, I focused on introducing human behavior into the system and integrating it with our existing perception and manipulation pipeline.

Let me first show you what the current system looks like.

### Technical notes

Recover the original W09 meeting transcript, especially the final discussion around 22:30–24:54.

Explain that Yixuan recommended prioritizing the human loop over further perception-only engineering. Tom agreed.

W09 established a manipulation foundation. It did not establish a complete personalized assistance system.

Do not imply that every earlier perception issue has now been solved.

---

## Slide 1-2 — What We Have Built

### Headline

**1.2 What We Have Built**

### Communication objective

Give the audience a concrete understanding of the current human–robot interaction loop before explaining its components.

### Material

A large genuine simulation GIF.

Caption:

**Human activity → Robot intervention → Human response**

Small qualification:

`Scripted resident · Diagnostic policy · Simulated execution`

### Media sources

Primary:

`experiments/P4/media/V6_sensor_prpl_full.mp4`

Alternative:

`experiments/P4/media/V6_sensor_prpl_clip.mp4`

The full recording begins with an approximately eight-second pipeline card. The shorter recording begins with an approximately six-second card.

Inspect the actual recordings and remove the redundant introductory card from the selected presentation segment.

Select a segment that communicates the complete causal sequence:

```text
Human activity
    ↓
Temporary departure
    ↓
Robot observation and MOVE
    ↓
Physical execution
    ↓
Subsequent human behavior
```

Do not remove an important human consequence merely to shorten the animation.

### Organisation

GIF Hero composition.

The animation occupies almost the entire content area below the title.

Use only one short caption and the essential qualification.

Do not add a side panel of architecture descriptions or success statistics.

### Speaking script

Before explaining the architecture, I'd like to first show you the entire loop.

Here we have a resident carrying out a cooking activity.

The resident uses the objects and then temporarily leaves the countertop. During this period, the robot obtains observations and uses a simple diagnostic policy to decide whether to move an object.

Once the robot decides to move the object, it executes actual mobile manipulation in PRPLLab3D.

The important part is that the resident subsequently interacts with the changed environment, rather than simply replaying an unaffected, prerecorded human trajectory.

So we now have a loop in which the robot changes the world, and that change can affect the resident's subsequent behavior.

Of course, the resident is still scripted, and the robot is not yet using a learned household policy.

### Technical notes

Explain the exact experiment:

- KinDER `PrplLab3D-o2`.
- Two distinguishable cube proxies representing spice and bowl.
- Interrupted Cooking.
- Household `H_AA`, seed 100, Future B.
- T3-prpl-sg sensor-derived observation and reconstructed planning.
- External RGB-D plus onboard observations.
- 60-second decision epochs.
- Kinematic, non-colliding resident proxy.

The policy is `ProbeMove`, not a learned method.

Its simplified decision rule is:

```python
if already_attempted_move:
    return WAIT

if spice_not_observed_on_workspace:
    return WAIT

if fewer_than_two_non_detection_epochs:
    return WAIT

return MOVE("spice", "COUNTER_RIGHT")
```

Explain every condition.

The experimenter chooses the target object. The triggering rule depends on public observations.

The legacy non-detection counter can include unknown observations, so two non-detection epochs must not be described as reliable proof of two minutes of human absence.

The resident's future requirements are private.

The simulation animation originates from the earlier identity-continuity version, whose relevant execution outcomes were reproduced under the final v2.2 tracker. Verify the exact provenance in the media manifest.

Do not show the Future A/B effort comparison here. That is an ACT II result.

---

## Slide 1-3 — How the Loop Works

### Headline

**1.3 How the Loop Works**

### Communication objective

Explain the entire architecture and its information boundaries in one coherent visual.

### Material

A physical kitchen illustration at the center of the slide, containing a resident, countertop objects, and a mobile manipulator.

Human-side information flow:

```text
Private household profile
          ↓
Sampled intentions
          ↓
Resident behavior
          ↕
Shared execution world
```

Robot-side information flow:

```text
Shared execution world
          ↓
Perception + public history
          ↓
WAIT / MOVE
          ↓
Physical planning & execution
          ↓
Shared execution world
```

Additional channels:

```text
Resident-initiated feedback → Public history

Execution world + Private household state → Evaluation
```

Use small, short labels rather than paragraphs.

### Organisation

The shared physical world is the dominant visual.

Place the human mechanism above or to the left, the robot mechanism above or to the right, and the evaluator below.

Human private information and robot information must be visually distinguished.

Use a thin dashed boundary or a short `Private` label on the household-model side.

The sparse-feedback arrow should be unobtrusive. Its detailed mechanism will be discussed later.

Ensure all arrows have scientifically correct direction.

Do not create an additional standalone information-boundary slide.

The next slide should visually zoom into the human side.

### Speaking script

The system consists of two agents interacting with the same physical world.

On the human side, we define a household profile containing the resident's preferences and behavioral habits. Based on this profile, we generate activity intentions and execute them through reusable human behaviors.

The robot, however, does not know these private preferences or future intentions.

It can observe the environment, maintain its own history, and receive whatever feedback is available from the resident.

Based on that information, it decides whether to WAIT or MOVE an object.

If it decides to MOVE, we pass that decision to the physical planning pipeline.

The robot changes the shared world, and the resident subsequently continues their activity in that changed world.

Separately, an evaluator measures the resulting human consequences.

Let me first explain the human side.

### Technical notes

Explain the distinction between:

- Execution world: actual physical and simulated state.
- Resident private state: intentions, preferences, commitments, and imperfect memory.
- Robot state: observations, public history, available feedback, and its own action reports.

Use a concrete example: a robot moves the spice without the resident noticing. The world state changes, but the resident's remembered location need not change.

Include an explanatory pseudocode version of `run_episode()`:

```python
for t in decision_epochs:
    resident.advance_to(t)

    obs = observer.observe(t)
    history.append_observation(obs)
    belief.ingest(new_events, obs)

    action = policy.act(history, belief)

    if action == MOVE:
        report = world.robot_move(action)
        resident.on_robot_move(report, t)
        history.attach_robot(action, report)
```

Explain every line in simple language.

Clarify that `belief.ingest()` is conditional on the relevant accumulator being enabled.

Feedback, when enabled, is delivered into public history before the decision.

Explain the turn-based scheduling assumption:

- Resident actions advance to the decision epoch.
- Robot observes and may execute.
- A robot MOVE is atomic in household time.
- The resident then continues.
- This is not concurrent real-time human–robot physics.

The ordinary robot policy must not read private household preferences or future intentions.

Privileged diagnostic oracles exist as separately labeled experimental references.

---

## Slide 1-4 — Modeling Different Households

### Headline

**1.4 Modeling Different Households**

### Communication objective

Show how different residents can have different acceptable arrangements and behavioral habits in the same physical setting.

### Material

Two aligned top-down kitchen illustrations.

Left:

**Stores it away**

Show the spice on the side counter.

A green dashed outline identifies the side counter as acceptable.

Right:

**Keeps it handy**

Show the spice on the main counter's right resting region.

Green dashed outlines identify both that region and the side counter as acceptable.

Use identical kitchen geometry in both illustrations.

Below the illustrations, include this concise real TOML excerpt:

```toml
[placement.A]
theta.spice = { default = ["SIDE_COUNTER"] }

[placement.B]
theta.spice = { default = [
    "COUNTER_RIGHT", "SIDE_COUNTER"
] }
```

Bottom takeaway:

**Acceptable ≠ habitual**

Optional small qualification:

`Authored symbolic kitchen profiles`

### Organisation

The two physical illustrations dominate the upper half.

Place the configuration excerpt below or beside them using an editable, unfilled Consolas text box.

Keep the code readable, preferably 18–20 pt.

Do not include all timing parameters or a full profile schema on this page.

If a progressive reveal is useful, retain the kitchen illustrations and replace the code with:

`2 timing profiles × 2 placement profiles`

`4 households`

This is optional and should not become a separate research topic.

### Speaking script

Instead of assuming there is one correct arrangement for everyone, I represent each household using a configurable profile.

Imagine two residents living in exactly the same kitchen.

The first resident prefers storing the spice on the side counter after using it.

The second resident prefers keeping frequently used objects within reach, but also accepts the side counter.

So there are two acceptable locations for the second resident, although only one is their habitual location in our current model.

Here is a small excerpt from the actual configuration.

Besides placement preferences, we can also vary timing habits, interruption durations, the probability of using an object again, and cleanup behavior.

Currently, these are manually authored household profiles, not preferences learned from real people.

### Technical notes

Explain `HouseholdProfile.from_config()`.

A TOML file is a structured collection of settings. Loading a different profile changes the simulated resident without requiring changes to the robot policy or activity engine.

Explain:

```python
def theta(self, obj, context="default"):
    t = self.placement["theta"][obj]
    return list(t.get(context, t["default"]))
```

For every line, explain:

- How the object-specific preference record is selected.
- How a context-specific preference is retrieved.
- Why the default is used when no special context exists.
- Why a list is returned.

Explain the mathematical meaning of the acceptable set:

\[
\Theta_h(o,c)
\]

The current ordered list also encodes a habitual-first convention. The first entry is not a learned complete preference ranking.

Explain the actual timing presets:

| Parameter               |        A |          B |
| ----------------------- | -------: | ---------: |
| Cooking interruption    | 3–8 min | 12–25 min |
| Probability of Future A |      0.7 |        0.3 |
| Cleanup probability     |      0.9 |        0.5 |
| Cleanup delay           | 2–6 min |  5–15 min |

Explain each parameter individually.

The four configurations are `K_AA`, `K_AB`, `K_BA`, and `K_BB`.

Timing and placement presets are combinable, but each preset changes several parameters. This is not a perfectly isolated causal factorial experiment.

Important evidence boundary:

The four-object Phase IV kitchen configuration is primarily validated at the symbolic T1 tier.

The previous sensor-derived animation uses the older two-object PRPL countertop binding and `H_AA`.

They share the household engine, but they are not one fully integrated four-object sensor-derived deployment.

Do not imply that the drawer or every symbolic placement is a verified robot manipulation destination.

---

## Slide 1-5A — From Intentions to Activities

### Headline

**1.5 From Intentions to Activities**

### Communication objective

Show how the same initial activity can lead to different future object requirements.

### Material

A large illustrated Interrupted Cooking timeline.

Four consecutive physical states:

```text
Acquire → Use → Suspend → Resume
```

Represent the spice and bowl consistently.

At `Suspend`, show both objects on the countertop and the resident temporarily leaving.

At `Resume`, branch the illustration into two possible futures.

**Future A**

`Spice + bowl`

Show both objects needed again.

**Future B**

`Bowl + clear preparation space`

Show the bowl and a highlighted clear preparation region.

Bottom caption:

`Same initial activity, different future requirements`

### Organisation

Use four lightly drawn physical states rather than four text boxes.

The timeline occupies the upper portion.

The two future branches occupy the lower portion.

Keep the same physical objects and countertop throughout.

The branch itself should be the central visual insight.

### Speaking script

Once we have a household profile, we can generate different activities for that resident.

Let me use Interrupted Cooking as an example.

The resident first retrieves the spice and the bowl, uses both objects, and then temporarily leaves the kitchen.

However, when they return, there are two possible futures.

In Future A, the resident still needs both objects.

In Future B, the spice is no longer needed, but the resident needs the bowl and a clear preparation region.

At the time when the robot might intervene, these different future requirements are not necessarily observable.

That is why an object being left on the countertop does not automatically mean that it is ready to be put away.

---

## Slide 1-5B — From Intentions to Activities

### Headline

Keep exactly the same title:

**1.5 From Intentions to Activities**

### Material

Retain the previous illustrated timeline, scaled to occupy the left portion of the slide.

Reveal this simplified pseudocode on the right:

```python
def cooking(intent):
    acquire("spice", "bowl")
    use("spice", "bowl")

    suspend(intent.away_s)

    if intent.variant == "future_A":
        acquire("spice", "bowl", ctx="RESUME")
    else:
        acquire("bowl", ctx="RESUME")
        clear_region("PREP")
```

Small label:

`Simplified ActivityProgram`

Key takeaway:

**Authored intentions, world-dependent behavior**

### Organisation

Duplicate Slide 1-5A and preserve matching shape names for Morph.

Move and scale the existing timeline to make room for the pseudocode.

Use a single red sketched focal pointer around the future-dependent branch in the code.

Do not create a filled code card.

If the code is too wide, shorten or wrap individual lines without changing their meaning. Do not make the text excessively small.

### Speaking script

The activity program itself is relatively simple.

We specify the activity structure and its requirements, and sample the particular intentions for this activity.

We then execute the program through shared resident primitives.

However, what happens inside each primitive depends on the actual execution world.

For example, if the robot has already moved the spice, acquiring it again may require searching and retrieving it.

So the activity structure is scripted, but we do not need to predefine a separate human outcome for every possible robot intervention.

### Shared technical notes for Slides 1-5A and 1-5B

Provide a thorough, beginner-friendly explanation of the four layers:

```text
HouseholdProfile
      ↓
draw_intentions()
      ↓
ActivityProgram
      ↓
Resident primitives
```

#### Intentions

Explain the actual sampling mechanism in `profile.py`:

```python
fut = "A" if rng.random() < tm["future_A_prob"] else "B"

params = {
    "variant": f"future_{fut}",
    "cook1_s": _u(rng, tm["cook1_min"]),
    "away_s": _u(rng, tm["cook_away_min"]),
    "cook2_s": _u(rng, tm["cook2_min"])
}
```

Explain `rng.random()`, the probability comparison, the chosen variant, and how `_u()` samples a duration and converts minutes to seconds.

Provide an explicitly illustrative intention dictionary:

```python
intent = {
    "variant": "future_A",
    "cook1_s": 360,
    "away_s": 300,
    "cook2_s": 420
}
```

Explain that matched Never and MOVE comparisons preserve the same exogenous intentions.

The robot does not receive this dictionary.

#### ActivityProgram

Explain the actual `cooking(r, act, v)` implementation.

Explain:

- `r`: the resident controller.
- `act`: the unique activity instance identifier.
- `v`: sampled intentions and parameters.
- `yield from`: suspend the program while the primitive executes, then continue with its returned result.
- `acquire()`: obtain an object through actual access and search operations.
- `not_found`: the activity may abandon if a required object cannot be acquired.
- `use()`: a modeled activity-duration interval, not detailed physical cooking.

The displayed pseudocode intentionally omits some operations, including explicit navigation, putting objects down, commitment updates, failure handling, and final completion.

Its `acquire("spice", "bowl")` syntax is conceptual shorthand. The actual implementation acquires objects individually.

#### Object-level commitments

Explain the actual suspension logic:

```python
r._set_commit(act, "bowl", "parked_needed")

r._set_commit(
    act,
    "spice",
    "parked_needed"
    if fut == "future_A"
    else "released"
)
```

Explain `parked_needed` and `released` in ordinary language.

A single activity can still require one object while no longer requiring another.

Do not equate the private commitment state `held` with a sensor-confirmed physical grasp.

#### Clearing space

Explain `clear_region()`.

It checks whether object footprints interfere with the required preparation region, rather than merely checking whether the countertop contains objects.

The resident attempts to clear interfering objects and place the bowl in the required space.

The activity can fail or abandon if it cannot obtain the necessary resources.

Do not claim that every apparent clearing benefit is necessarily recorded in the `clear` effort category. Actual category attribution depends on the trace.

---

## Slide 1-6 — The Resident Reacts to the World

### Headline

**1.6 The Resident Reacts to the World**

### Communication objective

Explain the resident's conditional search mechanism through a concrete spatial example.

### Material

Two aligned spatial illustrations using the same kitchen geometry.

Both show:

- A remembered location on the preparation counter.
- The spice's actual location at habitual storage.
- The same initial resident position.

Upper illustration:

**START a new activity**

The resident goes directly to the habitual location.

Short label:

`Found`

Lower illustration:

**RESUME an activity**

The resident first checks the remembered location.

Show a red cross at the empty remembered location.

Then show the additional path to habitual storage.

Short labels:

`Not here → Found`

Caption:

`Context-dependent search · Configurable behavior hypothesis`

Optional progressive code reveal:

```python
if ctx == "RESUME":
    candidates = remembered + acceptable
else:
    candidates = acceptable + remembered

for location in candidates + fallback:
    if inspect(location, obj):
        return take(obj)
```

Label:

`Simplified context_v1 search`

### Organisation

The two search paths should be the dominant visual.

Use dashed movement paths, recognizable objects, and short spatial labels.

Do not create separate text panels explaining START and RESUME.

The actual movement difference should explain the mechanism before the audience reads any code.

An optional Morph reveal may move the spatial comparison left and reveal the short pseudocode on the right.

Do not create a separate Tea activity slide.

### Speaking script

One important part of the resident model is how the resident actually finds and acquires an object.

Suppose I previously used the spice and left it on the preparation counter. The robot then moves it to its habitual storage location.

If I am starting a new activity, I may first look at the habitual storage location.

But if I am resuming an unfinished activity, I may first look where I remember leaving the spice.

If the object is no longer there, I need to inspect another location and potentially spend additional time searching and retrieving it.

So we introduce a context-dependent search model while keeping the original memory-first behavior as another configurable hypothesis.

The same acquisition mechanism can be reused across different activities.

For example, the newly added Tea activity uses the same primitives for fetching objects, waiting, resuming, and retrieving objects again.

We do not need to implement a separate reaction system for every activity.

### Technical notes

Explain the resident memory representation:

```python
memory = {
    "spice": "COUNTER_LEFT",
    "bowl": "COUNTER_RIGHT"
}
```

It stores placement regions, not exact poses or slot-level coordinates.

Explain the actual `expected_order()` mechanism:

```python
order = (
    rem_l + hab
    if ctx == "RESUME" or rem_recent
    else hab + rem_l
)
```

Explain every variable:

- `rem_l`: valid remembered-location list.
- `hab`: ordered acceptable placement list.
- `ctx`: START or RESUME.
- `rem_recent`: optional recency-based priority.
- Duplicate candidate locations are removed.

START prioritizes the entire ordered acceptable list, not exclusively its first entry.

RESUME prioritizes remembered location.

Fallback search uses known declared placements, with deterministic zone-first or seeded random ordering.

It does not globally query the object's true location.

Explain the important limitation of `look()`:

```python
present = self.w.placement_of(obj) == placement
```

The simulated resident receives accurate local placement information after visiting and inspecting that location.

This is modeled local inspection, not realistic human visual perception.

Explain `take()`:

```python
self.w.resident_take(obj, t)
self.holding.append(obj)
self._mem(obj, HELD, "own_action")
```

Explain how these lines update the execution world, the resident's holding state, and private memory.

Explain the declared TimeModel:

```toml
v_walk_mps = 1.0
t_inspect_s = 4.0
t_take_s = 3.0
t_put_s = 3.0
```

Walking duration is declared route length divided by assumed walking speed.

Inspection, taking, and putting down have declared fixed durations.

These are simulated assumptions, not human-subject measurements.

Explain the distinction between total action time and the current effort categories.

The first expected-location access is nominal activity in the frozen attribution convention. Subsequent search and retrieval are charged to `find` and `retrieve`.

The candidate `attr_v2` additionally accounts for failed expected-location access, but has not replaced the approved metric.

Explain that CLEANUP is handled through separate put-back behavior and search/trust reaction assumptions.

#### Activity extensibility

Include a short explanatory Tea pseudocode example in the notes:

```python
def tea(intent):
    make_room(2)
    acquire("mug")
    acquire("tin")
    use("mug", "tin")

    release("tin")
    suspend(intent.steep_s)

    if intent.variant == "forget":
        abandon()
    else:
        acquire("mug", ctx="RESUME")
        drink()
```

Explain which operations correspond to actual primitives.

The added Tea capability required a localized activity function, registry and requirements entries, and authored parameters. Generic intention sampling was extended.

This demonstrates reusable resident behavior mechanisms, not automatic generation of arbitrary human activities.

---

## Slide 1-7 — What the Robot Actually Sees

### Headline

**1.7 What the Robot Actually Sees**

### Communication objective

Explain how robot observations become object identities and a public interaction history.

### Material

A large visual transformation:

```text
RGB-D → 3D instances → Object identity
                            ↓
                     Public history
```

Illustrate:

1. A camera view of two countertop objects.
2. Two spatial point clusters or geometric instances.
3. Correspondence to the spice and bowl identities.
4. A short event timeline.

Visible annotations:

`Human: detected / not detected / unobserved`

`Objects: identified / ambiguous / unobserved`

Key takeaway:

**Detection ≠ identity**

### Organisation

Use W09's perception section as the main visual reference.

The left side shows camera evidence, the middle shows detected instances, and the right shows interpreted object identities.

The public-history timeline sits below these transformations.

Use a red focal pointer around the identity-association step.

Where appropriate, illustrate two lookalike objects whose identities cannot be resolved.

Use genuine camera-view animation extracted from verified source media if available.

Native schematic point clusters must be visibly identified as illustrative. They must not be represented as measured point clouds.

Do not insert `V6_pipeline_card.png` into the slide.

Do not add separate slides for camera calibration, detection thresholds, tracker repair history, or event schema.

### Speaking script

On the robot side, we continue using the perception-grounded approach from the previous meeting.

The robot receives RGB-D images. Using depth information and camera calibration, we can reconstruct three-dimensional points and detect individual object instances.

But detecting an object is not the same as knowing which household object it is.

For example, if the resident moves two similar objects while the robot is not observing them, their identities may become ambiguous.

We therefore maintain object correspondence over time using spatial continuity and appearance information.

We also record whether the resident is detected in the observation region and how object arrangements change between observations.

These observations are converted into a public history, which is available to the household-level policy.

However, the robot still does not directly know which activity the resident is performing or whether the resident has finished using an object.

This distinction will become important when we discuss the observation problem.

### Technical notes

Explain RGB, depth, camera intrinsics, and extrinsics from first principles.

Explain how depth pixels become three-dimensional points.

The following is an illustrative pinhole-camera equation:

\[
x_c=\frac{(u-c_x)z}{f_x},
\qquad
y_c=\frac{(v-c_y)z}{f_y}.
\]

Explain each variable and why camera pose is necessary to transform points into world coordinates.

Explain the declared empty-scene background and geometric object detection mechanism.

Current objects are cube proxies with declared models. This is not general semantic household-object recognition.

Explain the integrated observation configuration:

- Fixed external corner RGB-D.
- Robot base RGB-D.
- Robot wrist RGB-D.

Multiple detections are fused into a common coordinate representation.

Explain the distinction between geometric detection and identity association.

Explain:

- Declared initial identity seeds.
- Position continuity.
- Appearance consistency.
- Time-bounded continuity.
- Competitor consistency.
- Identity ambiguity.

The current continuity window is 90 seconds, but it is not an unconditional assumption of correct identity within that interval.

The final tracker does not assign household identities to off-support instances in the resident's hand or in the air.

Lookalike swaps can remain fundamentally unobservable under sparse snapshots.

Explain the resident detector as zone-level detection of a calibrated proxy, not general activity recognition.

Provide a clearly illustrative observation record:

```python
observation = {
    "t": 120,
    "human": {
        "COUNTER_FRONT": "detected"
    },
    "objects": {
        "spice": "COUNTER_LEFT",
        "bowl": None
    },
    "object_state": {
        "spice": "detected",
        "bowl": "unobserved"
    }
}
```

Explain every field.

`None` does not mean that the bowl no longer exists.

Explain how `PublicHistory` compares observations and produces typed events.

These events are derived from observed state changes, not obtained from the resident's private activity log.

Direct use recognition and reliable held-object state inference remain unsupported.

---

## Slide 1-8A — From Perception to Action

### Headline

**1.8 From Perception to Action**

### Communication objective

Explain how a symbolic household intervention becomes an actual physical manipulation.

### Material

At the top:

```text
MOVE(spice, COUNTER_RIGHT)
```

Two large aligned spatial illustrations:

Left:

**Execution world**

Show the actual kitchen and robot observing the target.

Short annotation:

`Onboard local look`

Right:

**Reconstructed planning world**

Show the internally reconstructed kitchen and a planned manipulation path.

Short annotation:

`Bilevel planning`

Connect the two worlds with a thin arrow representing pose estimation and reconstruction.

Use a return arrow to indicate execution of the generated plan in the original world.

Planning input labels:

`Observed poses`

`Proprioception`

`Declared geometry`

Physical skill sequence:

`CounterPick → Place → Retreat`

### Organisation

The two world representations dominate the composition.

They should share the same countertop geometry and object symbols, while being visually distinguishable as actual and reconstructed representations.

Use dashed boundaries for the reconstructed world.

The local observation may be illustrated with a camera field of view.

The manipulation should be illustrated using a physically meaningful path rather than a generic sequence of rectangular boxes.

Avoid adding a separate CounterPick tutorial slide.

### Speaking script

Once the household-level policy decides which object to move and where, we still need to translate that decision into an actual physical action.

For the household-level decision, knowing that the spice is on the left side of the countertop may already be sufficient.

But for manipulation, we need a much more accurate object pose.

So before executing a MOVE, the robot takes another local observation using its onboard cameras.

We reconstruct the physical state required by the planner using perceived object poses, robot proprioception, and declared scene geometry.

We then pass this reconstructed state to the existing KinDER bilevel planner.

Because we now need to retrieve objects from a countertop rather than only from the floor, I also added a CounterPick skill.

It allows the robot to approach, grasp, lift, and retreat from the countertop.

The resulting plan is then executed in the actual simulation environment.

---

## Slide 1-8B — From Perception to Action

### Headline

Keep the same title:

**1.8 From Perception to Action**

### Material

Retain and slightly shrink the two world illustrations.

Reveal two large numerical findings below.

**7/7**

`Strict MOVEs`

`Distinguishable objects`

**0/7**

`MOVE attempts`

`Unresolved lookalike identities`

Small qualification:

`PRPLLab3D · Two-object development cases`

### Organisation

Use the big-number visual language from W09.

Numbers should be approximately 72 pt where the composition permits, with concise explanatory labels.

The numbers should not be placed inside decorative cards.

Preserve the preceding world's geometry and shape identities through Morph.

Use the ACT I session color for prominent numbers, with restrained red/green scientific annotations only where meaningful.

Do not display the full experiment table.

Do not write `0/7 success` for the lookalike condition. No physical MOVE was attempted.

### Speaking script

In the current sensor-derived PRPLLab3D experiments, all seven attempted MOVEs with distinguishable objects satisfied our strict execution criteria.

The corresponding human outcomes were also identical to the matched privileged reference.

However, when the objects had identical appearances and their identities became unresolved, the robot did not execute any MOVEs.

So we now have a working perception-to-action loop in PRPLLab3D under these scoped conditions.

Object identity and unknown occupancy remain important limitations.

Now that we can physically execute interventions and generate human responses, the next question is: does a successful MOVE actually help the human?

### Shared technical notes for Slides 1-8A and 1-8B

#### Local look

Explain why household-level region information is insufficient for grasping.

Explain `PrplSensorObserver.local_look()`:

1. Retrieve the currently identified target position.
2. Return to the declared park pose if necessary.
3. Obtain onboard base and wrist observations.
4. Detect candidate object instances.
5. Associate the closest sufficiently plausible instance.
6. Apply the nearest-neighbor margin test.
7. Refuse execution if the target cannot be uniquely associated.

Explain that this is a fixed local-observation protocol, not a general active-viewpoint planner.

#### Reconstructed planning world

Explain why the KinDER planner requires structured physical state rather than raw images.

Explain the actual initialization:

```python
out = np.full(space.shape, np.nan)
```

`NaN` means that the corresponding field has not yet been assigned a valid value.

The current two-object planning state contains approximately 50 structured numerical fields describing physical state.

It is not an arbitrary learned feature embedding.

Explain the following conceptual reconstruction pseudocode:

```python
out[robot_fields] = proprioception
out[fixture_fields] = known_geometry
out[target_pose] = local_look_fit
out[other_poses] = perceived_estimates
```

Explain each assignment and its information source.

The simulated robot's own fields can be read from the observation vector as a proprioception analogue. Other true object-state fields must not be copied into the planning vector.

Explain the declared object models and fixture poses.

Explain `fit_cube()`: obtain three-dimensional points from instance masks, apply the declared support height and object geometry, and estimate a target pose.

Explain the per-field provenance ledger.

Explain the truth-perturbation test and precisely what it establishes: the tested reconstruction output is unchanged when prohibited non-robot truth fields are perturbed.

Do not interpret this as proof that the entire system is free of every possible privileged assumption.

#### Unknown occupancy

Explain the two existing modes:

- `exclude`: unknown objects are omitted from the planning scene.
- `conservative`: recent last-known object poses may be retained, with refusal when an unknown object was last seen at the destination.

Unknown obstacle handling remains incomplete.

Do not present the conservative mode as a general safety guarantee.

#### Bilevel planning

Explain the discrete symbolic layer using:

```text
PickCounterLeft(spice)
PlaceRight(spice)
```

Then explain the continuous layer:

- Base position.
- Approach parameters.
- Arm configuration.
- Grasp.
- Motion feasibility.
- Collision checking.

The planner reconstructs a physical environment from the estimated state and searches for an executable plan.

The plan is then executed in the original environment.

The current execution is open-loop. A local observation before execution is not continuous visual feedback or replanning.

#### CounterPick

Explain why the original floor-pick skill was insufficient for countertop-sourced objects.

Explain the newly added application-side skill:

```text
Approach
    ↓
Grasp
    ↓
Lift
    ↓
Retreat
    ↓
Retract
```

The existing Place capability is reused.

The mechanism depends on declared countertop geometry and tested approach ranges.

It is not a guarantee of arbitrary countertop manipulation.

#### Strict MOVE

Explain the actual strict execution contract:

- Intended object grasped.
- Correct destination region.
- Maximum non-target displacement below 5 mm throughout the trajectory.
- No collision-reverted steps.
- Empty gripper.
- Completed retreat.

The strict evaluator uses simulator truth, while the ordinary policy receives only the permitted observation and action-report information.

#### Exact validation conditions

Recover the seven-case experiment from `experiments/P4/WP2/REPORT.md`.

Explain:

- PRPLLab3D-o2.
- Spice and bowl proxies.
- Interrupted Cooking.
- ProbeMove with experimenter-selected target.
- Development seeds 100–102, combined into seven cases.
- 60-second decision epochs.
- Combined external and onboard sensing.
- Reconstructed planning.
- Matched privileged reference.

Distinguishable objects:

- Seven attempted MOVEs.
- Seven strict successes.
- Matched Human Effort and Preference Burden identical to privileged reference in these cases.

Lookalike objects:

- Seven cases.
- Zero MOVE attempts because of unresolved identities.
- This is conservative handling of uncertainty, not successful re-identification.

These are scoped development cases, not held-out generalization experiments.

The physical environment, resident model, observation assumptions, and manipulation capabilities remain limited.

---

# 6. Speaker Notes Requirements

The slide materials above are the visible layer.

The technical notes are the private presenter-preparation layer.

**Never transfer the detailed technical explanations into additional visible text or additional slides.**

For each slide, embed speaker notes containing:

```text
SAY
Natural English speaking script.

UNDERSTAND
Detailed, beginner-friendly explanation of the
mechanisms, code, variables, and experiment setup.

ASSUMPTIONS
The limitations relevant to the slide.

ADVISOR QUESTIONS
Likely questions and accurate answers.

SOURCES
Exact repository paths and experiment references.
```

Use English for the spoken presentation script.

Use Chinese mixed with the original English technical terminology for the UNDERSTAND explanations, so that Ruby can study the mechanisms comfortably.

Explain code at a very elementary level. Do not assume that the reader remembers the implementation.

In particular, explain:

- What a variable represents.
- What a function receives.
- What it returns.
- When physical state changes.
- What information is available to each agent.
- Why a conditional branch exists.
- What happens if an operation fails.
- Which elements are conceptual pseudocode rather than executable functions.
- Which details have been omitted from the visible pseudocode.

The notes should help Ruby understand and defend the work, not merely memorize a polished speech.

The notes may be extensive.

The visible slides must remain sparse.

---

# 7. Expected Slide Sequence

Use this as the implementation checklist.

| Slide | Headline                         | Dominant visual                      |
| ----- | -------------------------------- | ------------------------------------ |
| 1-1   | Where We Left Off                | Roadmap and red highlight            |
| 1-2   | What We Have Built               | Genuine simulation GIF               |
| 1-3   | How the Loop Works               | Physical world-centered architecture |
| 1-4   | Modeling Different Households    | Aligned kitchen examples and TOML    |
| 1-5A  | From Intentions to Activities    | Illustrated Cooking timeline         |
| 1-5B  | From Intentions to Activities    | Morph reveal of pseudocode           |
| 1-6   | The Resident Reacts to the World | Spatial search-path comparison       |
| 1-7   | What the Robot Actually Sees     | Sensor-to-history transformation     |
| 1-8A  | From Perception to Action        | Execution and reconstructed worlds   |
| 1-8B  | From Perception to Action        | Morph reveal of 7/7 and 0/7          |

The A/B suffixes identify implementation states. Do not include them in the visible slide titles.

All slides belong to the same ACT I session and use the same session color.

Do not add new substantive messages.

---

# 8. Content Explicitly Reserved for Later Acts

Do not introduce the following as additional ACT I sections:

- Full Future A versus Future B effort comparisons.
- Complete Human Effort and Preference Burden definitions.
- The 15,360-episode metric-validation matrix.
- Human awareness sensitivity results.
- Detailed active-observation costs.
- External-camera frequency comparisons.
- The kitchen-scope research recommendation.
- Sparse-feedback generation probabilities.
- The full 7+7-day deployment protocol.
- Intervention-conditioned censoring.
- Proposed future learning algorithms.

These topics already have a planned narrative role in ACT II or ACT III.

Do not independently move them into ACT I.

---

# 9. Authoring and Review Workflow

The narrative and storyboard for ACT I are supplied directly in this brief.

Treat this as Ruby's explicit authorization to implement the specified ACT I sequence using the latest skill.

Do not repeat the entire narrative-planning process or generate an alternative presentation proposal.

Use the approved source-derived template.

Apply native PowerPoint drawing, Morph conventions, speaker notes, evidence provenance, and visual inspection.

Before completing ACT I:

1. Render every physical slide.
2. Inspect its actual composition.
3. Compare it visually against W09.
4. Check that the physical mechanisms, rather than text boxes, dominate.
5. Check that the visible slide material matches this specification.
6. Verify the pseudocode and technical notes against actual implementation.
7. Verify all experimental claims against the receipts.
8. Verify that only genuine simulation GIFs are embedded as graphical assets.
9. Check Morph shape continuity.
10. Run the structural inspector, presentation audit, and relevant Mentor Lens checks.

Do not use an automated PASS as a substitute for visual judgment.

If a slide does not reproduce the intended visual mechanism, revise that slide before delivery.

If actual PowerPoint GIF playback or Morph playback cannot be tested on the render host, explicitly report it as unverified.

---

# 10. Deliverables and Stop Condition

Produce a standalone, editable ACT I PowerPoint draft.

Suggested filename:

`20261207 - Homeostasis 11.0 - ZJR - ACT I draft.pptx`

Also provide:

- Rendered preview of every slide.
- Slide contact sheet.
- Editable native diagrams.
- Embedded simulation GIF.
- Complete speaker notes.
- Slide-level evidence and provenance manifest.
- Structural and presentation-quality audit results.
- A short implementation report identifying any deviation from this brief.

Save the presentation under the current W11 slides workspace.

Preserve all earlier drafts.

Do not modify the research system, canonical formulation, experimental results, or presentation skill as part of this task.

Do not create ACT II or ACT III.

Do not freeze the full presentation.

Stop after ACT I has been implemented and inspected, ready for Ruby's review.

---

## Final Reminder

The goal is not to produce the largest amount of scientifically correct content.

The goal is to implement the specific research story and visual explanations that Ruby has already designed.

One kitchen. Consistent objects. Recognizable human and robot. Clear spatial and temporal relationships. Genuine simulation evidence. Minimal visible text. Detailed private speaker notes.

The audience should look at the slide and listen to Ruby explain the science.

**Follow the storyboard. Show the mechanism. Do not turn the explanation into the presentation.**
