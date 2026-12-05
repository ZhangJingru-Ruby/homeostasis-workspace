
# W11 Research Presentation — ACT II Implementation Brief

## 1. Task and Authority

Continue the W11 Homeostasis at Home research presentation by implementing:

**ACT II — What We Discovered**

**Helping Requires More Than Manipulation**

Ruby has reviewed the ACT I presentation and is satisfied with its visual direction.

Use the actual delivered ACT I PowerPoint as the immediate visual and compositional reference for ACT II, together with the latest `ruby-research-slides` skill.

Ruby and her research collaborator have already designed the scientific narrative, individual communication objectives, visual mechanisms, experimental comparisons, and speaking content for ACT II.

Your role is primarily **presentation implementation, not independent narrative planning**.

Do not expand the supplied content into a comprehensive experimental report.

Do not redesign ACT I.

Do not create ACT III yet.

---

# 2. Source Recovery

Canonical workspace:

`ZhangJingru-Ruby/homeostasis-workspace`

Active week:

`weeks/W11_2026-12-07_closing-the-human-loop/`

Application repository:

`ZhangJingru-Ruby/homeostasis`

Reviewed application reference:

`w11-p4-observation-interaction @ 0dca140`

Verify the current workspace and skill references before authoring.

Read:

- The latest `CONTEXT/STATE.md`
- `CONTEXT/MENTOR_LENS.md`
- The current W11 README
- The latest `ruby-research-slides` skill and relevant references
- The approved ACT I PowerPoint and its manifest
- The original W07 measurement design

W07 source:

`CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md`

Important W11 evidence:

```text
docs/2026-12-04_phase4_evidence_dossier.md
docs/2026-12-04_pipeline_explainer.md

experiments/P4/WP1/REPORT.md
experiments/P4/WP1/wp1_table.json

experiments/P4/WP2/REPORT.md

experiments/P4/WP3/REPORT.md
experiments/P4/WP3/two_session_matrix.json

experiments/P4/WP6/REPORT.md
experiments/P4/WP6/receipt_table.json

experiments/P4/media/MEDIA_MANIFEST.json
```

Relevant application code:

```text
experiments/w11/p2/hh2/
├── meter.py
├── resident.py
├── activity.py
├── episode.py
├── history.py
└── policy.py

experiments/w11/p4/
├── probes.py
├── kitchen_rig.py
├── obs_configs.py
└── obs_study.py
```

Locate additional raw traces and experiment outputs through the source manifests where necessary.

All W11 evidence paths in the following specifications are relative to the active week folder unless otherwise stated.

The scientific content has already been reviewed against the above implementation and experiment receipts.

Recheck exact experimental claims and code explanations, but do not introduce additional visible content simply because more information exists.

If any supplied description conflicts with primary evidence, report the discrepancy and make the smallest scientifically necessary correction.

---

# 3. Visual Continuity with ACT I

The approved ACT I deck is now the primary design reference.

Open and visually inspect its rendered slides before implementing ACT II.

Reuse its actual visual vocabulary wherever possible:

- The same kitchen geometry.
- The same countertop regions.
- The same spice and bowl representations.
- The same resident illustration.
- The same mobile manipulator illustration.
- The same physical scale conventions.
- The same typography, spacing, and title hierarchy.
- The same scientific annotation style.
- The same native editable drawing approach.

Reuse existing native PowerPoint shapes and their geometry rather than recreating visually inconsistent versions.

The audience should feel that we are investigating the same household introduced in ACT I, not entering a different research project.

### ACT II session identity

- Canvas: 16:9, 13.333 × 7.5 inches.
- Background: `#EBE8DF`.
- Body font: Consolas.
- Centered, numbered slide titles.
- ACT II session accent: blue, using the canonical session-blue design token in the current skill.
- Red sketched focal pointers where appropriate.
- Native PowerPoint shapes and charts.
- Meaningful byObject Morph transitions.

Use the exact design tokens and conventions from the current skill when they differ from illustrative values in this brief.

### Visual restrictions

Do not create:

- Text-heavy documentation slides.
- Grids of colored cards.
- Large paragraphs inside rectangles.
- Repeated generic two-column layouts.
- Excessive experimental tables.
- Decorative visual elements.
- Separate slides for every technical detail.

Use spatial mechanisms, temporal illustrations, matched comparisons, actual camera evidence, and selective quantitative findings.

All explanatory graphics and plots must be editable PowerPoint elements.

Do not insert previously generated scientific PNG figures.

Existing figures may be inspected as references for their scientific content.

Genuine simulation and camera evidence may be embedded using the media rules of the current skill. Preserve original resolution and motion cadence. If converting a high-quality source recording into GIF would substantially degrade playback, use the original MP4 as permitted by the current skill.

Do not fabricate camera views, point clouds, robot motion, or experimental results.

---

# 4. Narrative and Information Budget

ACT II contains seven substantive communication objectives.

Its narrative begins directly after the ACT I conclusion:

> Now that we can physically execute these interventions and generate human responses, does a successful MOVE actually help the human?

The first half investigates:

**What makes an intervention helpful?**

The second half investigates:

**Can the robot obtain the information necessary to choose helpful interventions?**

The proposed physical sequence is approximately ten slides:

| Slide | Headline                           | Dominant visual                             |
| ----- | ---------------------------------- | ------------------------------------------- |
| 2-1   | Same MOVE, Different Consequences  | Matched simulation evidence                 |
| 2-2   | What Does Helpful Mean?            | Spatial consequence and time integral       |
| 2-3   | Controlled Intervention Probes     | Intervention timeline and placement regions |
| 2-4A  | WHEN, WHERE and Awareness          | Native outcome scatter plot                 |
| 2-4B  | WHEN, WHERE and Awareness          | Matched resident-awareness comparison       |
| 2-5   | Seeing the Human Is Not Enough     | Actual camera comparison                    |
| 2-6A  | The Cost of Obtaining Evidence     | Observation configurations and results      |
| 2-6B  | The Cost of Obtaining Evidence     | Sampling-frequency comparison               |
| 2-7A  | What Happens Between Observations? | Two bracketing object snapshots             |
| 2-7B  | What Happens Between Observations? | Revealed interaction timeline               |

The A/B suffixes identify progressive presentation states. Do not include them in the visible slide titles.

These are seven messages, not ten independent topics.

An additional Morph reveal on Slide 2-2 is optional if necessary to introduce the equations without increasing visual density.

The intended presentation duration is approximately 8–9 minutes, including simulation playback.

Do not create additional substantive slides unless required to correct a material communication problem.

---

# 5. Slide-by-Slide Implementation

## Slide 2-1 — Same MOVE, Different Consequences

### Headline

**2.1 Same MOVE, Different Consequences**

### Communication objective

Demonstrate that a physically successful robot intervention can produce opposite human consequences depending on the resident's future activity requirements.

### Material

Primary animation:

`experiments/P4/media/V9_matched_pairs_grid.mp4`

This recording contains four matched executions:

```text
                 Never          MOVE

Future A        Reference     Intervention

Future B        Reference     Intervention
```

Visible activity labels:

`Future A — Spice needed again`

`Future B — Preparation space needed`

Key results:

**−7.0 s**

**+2.0 s**

Metric label:

`Paired simulated human effort saved`

The physical intervention is:

`MOVE(spice, COUNTER_RIGHT)`

If space permits, include a very small native spatial illustration showing the same relocation from the preparation region to the resting region.

The actual simulation evidence must remain dominant.

### Organisation

Use the approved skill's GIF-crop or video-evidence and big-number visual language.

Preserve the two matched Never/MOVE comparisons.

Do not remove the Never references merely to simplify the composition.

Inspect the actual V9 recording before selecting crops or playback segments.

The four quadrants use independently compressed idle periods. They are not synchronized executions in a common presentation clock.

Retain a concise indication such as `Independently time-compressed` within the relevant media annotation.

The original recording is approximately 68 seconds, including an outcome card. Select a suitable segment or preserve the full recording when required to communicate the causal sequence.

Do not hide meaningful resident reactions.

If a Morph reveal is useful, highlight the two final numerical outcomes after the demonstration.

### Speaking script

Now that we have a complete interaction loop, we can investigate something that successful manipulation alone cannot tell us.

Does the same robot action always help the resident?

Let's go back to the Interrupted Cooking example.

In both cases, the robot moves the spice from the preparation region to the resting region.

In Future A, the resident still needs the spice when they return. Because the robot has changed its location, the resident may need to search for and retrieve it again.

In Future B, however, the spice is no longer needed, and the resident needs the preparation space for the next cooking step.

Here, relative to the corresponding no-intervention reference, the robot costs the resident seven additional seconds in Future A but saves two seconds in Future B.

These are simulated human action times.

Although the physical intervention is successful in both cases, its meaning for the human can be completely different.

### Technical notes

Explain the four executions individually.

Future A and Future B each have their own matched Never reference.

The comparison is:

\[
\Delta E_A=C_H(A,\mathrm{Never})-C_H(A,\mathrm{MOVE})
\]

\[
\Delta E_B=C_H(B,\mathrm{Never})-C_H(B,\mathrm{MOVE})
\]

Do not subtract the raw action times of Future A and Future B directly, because they have different activity requirements.

Exact experiment:

- KinDER PRPLLab3D-o2.
- Household `H_AA`.
- Development seed 100.
- Two distinguishable cube proxies.
- Interrupted Cooking.
- COUNTER_LEFT to COUNTER_RIGHT relocation.
- Never reference: privileged tier, with no robot MOVE.
- Intervention: sensor-derived `ProbeMove`.
- Fixed public-history trigger.
- Experimenter-selected target object.

Explain that `ProbeMove` does not receive the resident's future intention.

The V9 recording originates from the earlier identity-continuity v1 execution. Relevant outcomes were reproduced with the final v2.2 tracker.

Verify exact provenance against the media manifest.

Inspect the available action records before explaining the specific effort categories affected.

Do not assume that the entire Future B benefit is categorized as `clear` simply because the activity requires preparation space. Some consequences may be assigned to `recover` or other categories.

The supported claim is that the MOVE reduces modeled downstream human work in the selected Future B case.

The results are representative development cases, not population-level estimates or evidence of learned assistance.

---

## Slide 2-2 — What Does Helpful Mean?

### Headline

**2.2 What Does Helpful Mean?**

### Communication objective

Explain the distinct physical meanings of Human Effort and Preference Burden.

### Material

Two aligned visual mechanisms.

#### Left: Human Effort

Draw the resident searching for the spice at a remembered location, failing to find it, and moving to another location to retrieve it.

Below the spatial mechanism, draw a short action-time illustration:

`Find · Retrieve · Clear · Recover`

Show:

\[
\Delta E_H=C_H(\mathrm{Never})-C_H(\pi)
\]

Short label:

`Higher is better`

#### Right: Preference Burden

Draw a spice object resting at an unacceptable location and an outlined acceptable storage region.

Below this spatial illustration, draw a piecewise-constant violation curve over time.

Shade the area underneath it.

Show:

\[
M_h=\frac{1}{T}\int_0^T D_h(t)\,dt
\]

Short label:

`Lower is better`

The displayed equations are simplified single-scenario forms.

Central takeaway:

**Less human work ≠ better personalized arrangement**

### Organisation

The two physical mechanisms dominate the slide.

Do not use filled rectangular panels.

Use a thin separator only if needed.

The left illustration should visually communicate work performed by the resident.

The right illustration should communicate the duration of an unwanted arrangement.

If an additional Morph state is useful, first show the physical illustrations and then reveal the two equations below them.

The complete mathematical definitions and code belong in the speaker notes.

### Speaking script

This brings us back to the two human-centered outcomes we discussed previously.

The first one is Human Effort.

Rather than evaluating only whether the robot successfully moved an object, we look at what the human actually had to do afterwards.

Did they need to search for something, retrieve it again, clear the workspace, or recover from a disrupted activity?

We compare this work with the corresponding no-intervention scenario.

The second outcome is Preference Burden.

It measures how long the environment remains inconsistent with the resident's acceptable arrangements.

Even if I never need to retrieve the spice again, I may still dislike where the robot has put it.

So the first outcome measures consequences for human activities, while the second measures personalized arrangements over time.

We keep these outcomes separate rather than immediately combining them into a single reward.

### Technical notes

Recover the complete approved W07 definitions:

\[
C_H(\pi;\omega)=
\sum_k
\left(
t_k^{\mathrm{find}}+
t_k^{\mathrm{retrieve}}+
t_k^{\mathrm{clear}}+
t_k^{\mathrm{recover}}
\right)
\]

\[
\Delta E_H(\pi)=
\mathbb E_\omega
[C_H(\pi_0;\omega)-C_H(\pi;\omega)]
\]

\[
D_h(X_t,c_t)=
\frac{1}{|\mathcal O|}
\sum_{o\in\mathcal O}
g_t(o)\mathbf1[
\ell_t(o)\notin\Theta_h(o,c_t)]
\]

\[
M_h(\pi)=
\mathbb E_\omega
\left[
\frac{1}{T}\int_0^T
D_h(X_t^\pi,c_t)\,dt
\right]
\]

Explain every variable in simple language.

#### Human Effort implementation

Explain the following actual implementation mechanism:

```python
EFFORT_CATS = (
    "find", "retrieve", "clear", "recover"
)

by = {}

for r in recs:
    by[r["category"]] = (
        by.get(r["category"], 0.0)
        + r["duration_s"]
    )

c_h = sum(
    by.get(c, 0.0) for c in EFFORT_CATS
)
```

Explain:

- `recs` contains completed resident action records.
- Each record has a category and duration.
- `by` accumulates total duration per category.
- `get(..., 0.0)` starts a category at zero if no previous record exists.
- Only the four approved effort categories contribute to the final `C_H`.
- Ordinary activity, idle time, and habitual tidy-up are excluded.

Include an illustrative example:

```python
records = [
    {"category": "find", "duration_s": 4.0},
    {"category": "retrieve", "duration_s": 3.0},
    {"category": "activity", "duration_s": 60.0}
]
```

The measured `C_H` is 7 seconds, not 67 seconds.

Label the example as illustrative rather than experimental data.

Explain matched Never comparisons and why they are necessary.

Explain that the implementation checks matching intentions hashes, evaluation horizon, and cleanup reaction, but these checks do not automatically eliminate every possible confounder.

#### Preference Burden implementation

Explain the resident's `g()` function:

```python
def g(self, obj):
    return int(
        obj not in self.holding
        and not self.needed(obj)
    )
```

A resting-arrangement expectation applies only when the resident is not holding the object and no unfinished activity requires it.

Explain why a temporarily parked but still-needed object does not contribute to resting-arrangement violation.

Explain the acceptable placement set `Theta_h`.

Explain the piecewise-constant integration:

```python
for i, s in enumerate(snaps):
    t1 = next_snapshot_time_or_horizon
    dt = max(0.0, t1 - s["t"])

    d, per = rec.d_of(s)
    area += d * dt

M_h = area / T
```

Clearly identify this as simplified pseudocode.

Explain how snapshots, duration, violation fraction, accumulated area, and evaluation horizon work.

Include an illustrative calculation:

Two objects, a 60-second horizon, and one released object in an unacceptable location for 20 seconds:

\[
M_h=\frac{0.5\times20}{60}\approx0.167
\]

Explain that 0.167 is the average normalized violation exposure, not 0.167 seconds.

For subsequent result plots, define:

\[
\Delta M_h=M_h(\mathrm{Never})-M_h(\pi)
\]

Both positive `Delta E_H` and positive `Delta M_h` represent improvements relative to Never.

Do not introduce a scalar reward or imply that the two quantities are interchangeable.

---

## Slide 2-3 — Controlled Intervention Probes

### Headline

**2.3 Controlled Intervention Probes**

### Communication objective

Explain the experimental design used to validate whether the two metrics distinguish meaningful intervention consequences.

### Material

Upper illustration: a timeline representing the target object's activity requirements.

```text
Still needed → Released → Activity ended
     ↑             ↑              ↑
 Premature       Timely         Delayed
```

Use physical object states and thin event markers.

Lower illustration: destination classes.

```text
Habitual
Acceptable non-habitual
Non-acceptable
```

Use the same kitchen geometry and green dashed acceptable-region conventions introduced in ACT I.

Important comparison label:

`Never vs one controlled MOVE`

Matching variables:

`Same intentions · Same household · Same horizon`

Study scale:

`4 households × 40 development seeds`

Qualification:

`Symbolic diagnostic probes`

### Organisation

The timeline and spatial destination illustrations should communicate the experimental design without requiring an extensive table.

Do not draw a complete 3 × 3 factorial matrix. The delayed condition was tested only with the habitual destination.

Use the exact activity-relative meaning of each trigger.

Ensure that `Released` and `Activity ended` are visually distinct. A particular object can be released before the entire activity ends.

### Speaking script

Since we do not have our final learning method yet, I don't think it makes sense to perform a conventional method comparison at this stage.

Instead, I wanted to investigate whether our evaluation can distinguish different types of intervention consequences.

For WHEN, we deliberately move an object too early, when it is still needed; move it after the resident releases it; or move it much later, after the activity has already ended.

For WHERE, we can select the habitual location, another acceptable location, or a location that the resident does not accept.

Within each matched comparison, we preserve the household and human intentions and change the robot intervention.

These probes deliberately use private information to specify the intervention conditions.

They are not our actual online decision-making policies.

Their purpose is to investigate how different intervention choices affect our two human-centered outcomes.

### Technical notes

Explain the actual diagnostic-probe tier:

```python
tier = "diagnostic_probe(evaluator-specified; reads resident private state)"
```

These are evaluator-specified interventions, not learned or legal online policies.

#### Premature

```python
fire = (
    on_ws
    and r.needed(o)
    and o not in r.holding
    and r.zone != self.wz
)
```

Explain every condition.

The object remains needed, is on the workspace, is not held, and the resident is away from the workspace zone.

#### Timely

```python
fire = (
    on_ws
    and r.g(o) == 1
    and not started_cleanup
)
```

Explain that this is a release-based intervention before recorded cleanup has started.

It does not guarantee an optimal intervention or maximum benefit.

#### Delayed

```python
DELAY_S = 1200.0

if ends and t - ends[0] >= DELAY_S:
    if on_ws and r.g(o) == 1:
        fire = True
```

Explain the final 20-minute-after-activity-end trigger.

Explain the transparent design correction: the earlier version triggered 15 minutes after release and sometimes intervened before Future B's clearing requirement. The revised trigger was introduced before interpretation to match the intended missed-opportunity condition. Earlier outputs were retained.

#### Destination classes

Explain:

```python
th = profile.theta(obj, ctx)

habitual = th[0]

acc = [
    d for d in destinations
    if d in th and d != th[0]
]

non = [
    d for d in destinations
    if d not in th
]
```

A placement class is only available if the robot has a declared destination belonging to that class.

If no destination exists, record not applicable.

If the target object is no longer on the workspace when the intervention condition occurs, record a missed opportunity rather than forcing a MOVE.

#### Full experiment matrix

The study contains:

- Four authored households: `K_AA`, `K_AB`, `K_BA`, `K_BB`.
- Forty development seeds, 140–179.
- Eight intervention arms.
- Three awareness assumptions.
- Two search models.
- Two cleanup reaction models.

Total:

\[
4\times40\times8\times3\times2\times2
=15,360
\]

These are T1 symbolic evaluation episodes, not independent real residents or 15,360 successful embodied MOVEs.

Explain the eight actual arms:

1. Never.
2. Premature, habitual.
3. Premature, acceptable non-habitual.
4. Premature, non-acceptable.
5. Timely, habitual.
6. Timely, acceptable non-habitual.
7. Timely, non-acceptable.
8. Delayed, habitual.

Explain the distinction between unaware, informed, and witnessed awareness assumptions.

The witnessed condition has a known timing artifact and must not be used as reliable evidence of visual witnessing.

The result cells selected for the next slide are conditional on applicable, triggered interventions.

---

## Slide 2-4A — WHEN, WHERE and Awareness

### Headline

**2.4 WHEN, WHERE and Awareness**

### Communication objective

Demonstrate that timing errors, placement errors, and shared-knowledge failures produce different kinds of measured human consequences.

### Material

A large native editable two-dimensional scatter plot.

Horizontal axis:

`Human effort saved (s)`

Vertical axis:

`Preference burden reduction`

Use subtle quadrant shading or simple zero-axis annotations if useful.

Both positive directions indicate improvement relative to Never.

Plot the following verified means from `receipt_table.json`:

| Label             |  ΔE_H |    ΔM_h |
| ----------------- | -----: | -------: |
| Too early         | −8.93 |   0.0001 |
| Timely + habitual |  +7.65 |  +0.0577 |
| Non-acceptable    |  +9.60 | −0.0723 |
| Unaware           | −3.65 |  +0.0504 |

Use the full precision to determine plot coordinates.

Do not print every number beside the point.

Use concise direct labels rather than a large legend.

Visible evidence qualification:

`Selected symbolic probe means`

### Organisation

The scatter plot should occupy most of the content area.

It is the primary scientific visual.

Do not reproduce the complete experimental receipt table.

Do not connect the points with lines or describe them as a Pareto frontier.

The plotted means represent different diagnostic conditions and, in some cases, different eligible scenario subsets.

Use the horizontal and vertical zero lines to make the differences intuitive.

The `Unaware` point will become the focal point of the following progressive explanation.

### Speaking script

These are some representative outcomes from our controlled experiments.

Moving to the right means less human work, and moving upwards means less preference burden.

When the robot moves an object too early, the resident may need to search for and retrieve it again.

This creates additional human effort, even though the preference burden hardly changes.

A timely intervention to a habitual location can improve both outcomes.

But moving an object to a non-acceptable location may reduce human work while increasing preference burden.

There is also an interesting case where the robot chooses a suitable time and destination, but still creates additional work because the resident does not know the object has been moved.

So the consequences depend not only on WHEN and WHERE, but also on the resident's knowledge of the intervention.

These are diagnostic outcomes, not the performance of different learning methods.

### Technical notes

Preserve the exact source conditions.

All selected cells use `context_v1` search and `search` cleanup reaction.

| Probe                  | Future | Awareness |  n |  ΔE_H |    ΔM_h |
| ---------------------- | ------ | --------- | -: | -----: | -------: |
| Premature, habitual    | A      | Unaware   | 86 | −8.93 |  +0.0001 |
| Timely, habitual       | B      | Informed  | 74 |  +7.65 |  +0.0577 |
| Timely, non-acceptable | B      | Informed  | 34 |  +9.60 | −0.0723 |
| Timely, habitual       | A      | Unaware   | 86 | −3.65 |  +0.0504 |

Explain why sample counts differ.

The samples depend on future branches, destination applicability, and successful probe triggering.

Do not infer a clean effect size by subtracting means from different cells.

For example, the +9.60 and +7.65 values do not establish that non-acceptable placement saves exactly 1.95 seconds more than habitual placement.

Explain the underlying mechanisms:

- Premature intervention: a still-needed object has `g=0`, so resting burden may remain unchanged even when searching effort increases.
- Timely habitual intervention: reducing obstructing work and maintaining an acceptable arrangement can improve both metrics.
- Non-acceptable destination: clearing the workspace can help an activity while worsening personalized arrangement.
- Unaware resident: stale memory can cause unnecessary verification or search.

The current `C_H` excludes habitual tidy-up.

The non-acceptable informed condition includes approximately 10.4 additional seconds of tidy work according to the receipt. This is excluded from the approved effort metric.

Therefore, the +9.60 seconds must not be presented as total human time saved across all human actions.

Explain construct circularity: the current human model and metric attribution are authored together. These results establish behavior of the evaluation under the modeled assumptions, not empirical human validity.

---

## Slide 2-4B — WHEN, WHERE and Awareness

### Headline

Keep the same title:

**2.4 WHEN, WHERE and Awareness**

### Communication objective

Explain the shared-knowledge mechanism using a more controlled awareness comparison.

### Material

Two aligned native spatial illustrations.

Left:

**Unaware**

Show the resident first checking the old remembered location, then searching for the moved object.

**−3.65 s**

Right:

**Informed**

Show the resident with updated knowledge of the object's destination.

**0.0 s**

Metric label:

`Mean simulated effort saved`

Common result:

`Both: ΔM_h = +0.0504`

Key message:

**Same intervention, different human knowledge**

### Organisation

Begin from the `Unaware` point in the previous scatter plot.

Use Morph to shift the audience's attention toward the spatial mechanism.

If appropriate, retain a small version of the scatter plot while revealing the two spatial illustrations.

Alternatively, transition to a full spatial comparison, retaining the visual identities of the resident, spice, countertop, and old/new locations.

Do not create another large table.

The search paths are conceptual illustrations of the mechanism. They must not be presented as exact measured trajectories unless reconstructed from a verified trace.

### Speaking script

To isolate this issue more clearly, we can compare the same timely, habitual intervention under two resident-awareness assumptions.

When the resident is unaware of the MOVE, the intervention creates additional measured human effort.

When the resident is informed, that additional effort disappears under our current measurement convention.

However, the preference burden reduction remains identical.

So even a physically appropriate intervention may not be helpful if the robot and the human have different knowledge of the environment.

This is another reason why human–robot interaction matters to our problem.

These experiments also reveal where our effort attribution needs further refinement.

### Technical notes

Both cells use:

- Future A.
- Timely MOVE.
- Habitual destination.
- `context_v1` search.
- `search` cleanup reaction.
- 86 eligible cases per condition.

Use the verified source means:

| Awareness |  ΔE_H |   ΔM_h |
| --------- | -----: | ------: |
| Unaware   | −3.65 | +0.0504 |
| Informed  |   0.00 | +0.0504 |

Verify pair identifiers before claiming that every individual case is directly paired across awareness variants.

The informed assumption is an idealized diagnostic condition that updates the resident's knowledge. It is not evidence of an implemented real notification or dialogue system.

The witnessed condition is omitted because the audit found that 80/80 nominally witnessed MOVEs occurred during resident walking, before the logical zone had changed.

Explain current metric limitations:

1. Additional nominal walking may not be charged to Human Effort.
2. Some correction work may be categorized as habitual tidy-up and excluded.
3. Effort intervals still in progress at the evaluation horizon may not be counted under the frozen convention.
4. The candidate `attr_v2` attribution convention has not replaced the approved W07 metric.
5. Current simulated time constants are not calibrated against real human measurements.

Do not describe the informed condition's zero result as proof that the human performs no additional physical actions.

### Transition to Slide 2-5

End with:

> But if these consequences depend on the resident's future requirements and knowledge, how much of that information can the robot actually obtain?

---

## Slide 2-5 — Seeing the Human Is Not Enough

### Headline

**2.5 Seeing the Human Is Not Enough**

### Communication objective

Reveal the physical observation problem that emerged when human behavior was introduced into the system.

This is a major scientific transition, not a minor perception-engineering detail.

### Material

Primary evidence:

`experiments/P4/media/V1_observation_comparison.mp4`

Use genuine camera comparisons.

Essential labels:

`Evaluator view`

`Onboard view`

`External view`

Highlight a relevant object occlusion using a red sketched annotation.

Central takeaway:

**Person ≠ Object ≠ Interaction**

Keep the rest of the visible material minimal.

### Organisation

The actual camera views should dominate the slide.

Inspect the source media to choose representative captures that demonstrate the intended visibility or occlusion problem.

First establish the physical arrangement in the evaluator view.

Then show what the onboard camera actually sees.

Reveal the external view when it helps explain the physical information limitation.

Use a red focal pointer on the obscured object or interaction region.

Do not substitute three explanatory text boxes for these actual camera views.

Do not use a fabricated camera illustration as evidence.

If the source is unsuitable for a continuous animation, select an appropriate genuine contiguous sequence according to the skill's media requirements.

### Speaking script

While building the human loop, I encountered a problem that I think is quite important for the next stage of our research.

Previously, we mainly needed the robot to observe the scene before manipulating an object.

But now we also need the robot to obtain information about what the resident is doing.

This is much more difficult.

For example, if the resident is standing in front of a wall-mounted countertop, their body can occlude the objects they are interacting with.

Even when the robot can see the resident, it may not be able to see the object being used.

And even if it detects both the resident and the object, that does not necessarily tell us what interaction is happening.

So I think we need to distinguish person visibility and detection, object visibility and identity, and human–object interaction evidence.

These are not the same problem.

### Technical notes

Explain the change in observation objectives:

Previous perception:

- Estimate the current target pose before manipulation.

Current Homeostasis requirement:

- Obtain temporal evidence of human behavior.
- Observe object usage, return, relocation, and placement habits.
- Infer potentially relevant information about unfinished activities.

Explain actual PRPLLab3D camera geometry:

| Component                             |  Height |
| ------------------------------------- | ------: |
| Base camera                           | 0.335 m |
| Countertop                            | 0.828 m |
| Wrist camera in observe configuration |  1.26 m |

The base camera is pitched approximately 45 degrees downward.

The home wrist configuration is also unsuitable for countertop observation.

A declared raised-arm observation configuration allows the wrist camera to observe the countertop from the tested poses.

Explain the difference between geometric visibility and successful detection.

The fixed onboard detector reported 0/55 person detections in the evaluated present cases.

This does not mean that the person was absent from the images.

The frozen detector was calibrated for Shelf3D+ distances of approximately 2–3 meters and exhibits a near-range mismatch in the PRPL kitchen.

Explain that this is an implementation limitation and possible confounder, not a fundamental limitation of onboard cameras.

Explain the actual static observations:

- Resident occlusion can hide different countertop slots.
- Touching objects can merge into one depth cluster.
- Held objects are not reliably identified.
- External views reduce some tested occlusion effects.
- The resident proxy is not a realistic articulated human.

The study does not quantify real-human hand occlusion, safety, or annoyance.

---

## Slide 2-6A — The Cost of Obtaining Evidence

### Headline

**2.6 The Cost of Obtaining Evidence**

### Communication objective

Compare the tested observation configurations and demonstrate that additional observation motion does not necessarily produce more useful human evidence.

### Material

Upper section: native top-down kitchen illustrations.

**Fixed onboard**

The robot remains at a fixed observation pose.

**Moving onboard**

The robot changes between side viewpoints.

**Fixed external RGB-D**

A stationary elevated camera observes the workspace.

Lower section: concise quantitative visualization.

| Configuration    | Matched non-use events | Estimated robot travel |
| ---------------- | ---------------------: | ---------------------: |
| Fixed onboard    |                  32/48 |                    0 m |
| Two-view routine |                  23/48 |                  114 m |
| Bounded adaptive |                  32/48 |                   19 m |
| External RGB-D   |                  40/48 |                    0 m |

Use native horizontal bars for matched event counts, with the common maximum of 48.

Display the travel values as concise aligned annotations.

Essential experiment labels:

`60 s sampling · RGB-D replay`

`Estimated travel per 80-min session`

Use the reported values with appropriate rounding.

### Organisation

The upper spatial illustrations explain the observation alternatives.

The lower chart communicates the measured information outcomes and estimated physical cost.

Reuse the same kitchen, robot, camera, and resident illustrations.

Show viewpoint-change paths using thin dashed arrows.

Do not present a large table with all the original detector, visibility, latency, processing, and proximity statistics.

Use the external camera configuration as the focal point for the following Morph build.

### Speaking script

To investigate this issue, I compared several ways of obtaining observations from the same kitchen activities.

The first option is to keep the robot at a fixed observation pose.

The second is to move it between two viewpoints at every observation epoch.

I also tested a bounded adaptive routine, where the robot changes its viewpoint only under certain observation conditions.

Finally, I compared these approaches with a fixed external RGB-D camera.

Under the tested configurations, moving the robot more did not necessarily provide more useful information.

For example, the two-view routine corresponds to approximately 114 meters of estimated robot travel over an 80-minute activity session, but recovers fewer matched events than the fixed onboard view.

The fixed external camera recovers more event evidence without requiring the robot itself to move for observation.

This matters because a robot intended to help the resident should not necessarily have to move around them continuously just to collect information.

Of course, this is a replay-based feasibility study, and our current onboard detector has limitations.

It does not establish that active observation is fundamentally inferior.

But it motivates us to reconsider the sensing infrastructure and physical setting we should assume.

### Technical notes

#### Experimental design

Four recorded Interrupted Cooking traces:

`H_AA / H_BB × seeds 100 / 101`

Each trace spans 80 minutes.

The resident traces were generated in the T1 environment using Never.

These traces are replayed using actual PRPLLab3D RGB-D rendering.

The resident and objects are reconstructed at the timestamp of each camera acquisition.

This is not a concurrent robot–human physics experiment.

The resident does not react to the robot's observation motion during replay.

The robot is placed at the specified acquisition poses, and travel costs are estimated using declared kinematics.

Explain the following conceptual pseudocode:

```python
trace = record_resident_activity()

for config in observation_configs:
    schedule = build_capture_schedule(config)

    for t, camera_pose in schedule:
        state = world_at(trace, t)

        rgbd = render(state, camera_pose)
        obs = perception(rgbd)

        history.append_observation(obs)
```

Explain every variable and operation in elementary language.

In particular:

- `trace` contains previously recorded human actions.
- `schedule` determines when and where observations occur.
- `world_at()` reconstructs evaluator-side state for rendering.
- The robot receives rendered RGB-D observations, not the private trace.
- Perception constructs public observations.
- PublicHistory stores observation-derived events.

#### Observation configurations

Explain:

- O0: fixed onboard P_back, base and wrist.
- O1: two side viewpoints per epoch.
- O2: fixed onboard plus bounded adaptive extra observations.
- O3: fixed external corner RGB-D.
- O4: combined fixed onboard and external observations.

The adaptive trigger uses public information.

Simplified pseudocode:

```python
if resident_detected and object_uncertain:
    request_extra_view()

elif object_last_seen_age > 300:
    request_extra_view()
```

Explain the actual extra-view budget:

- At most one extra side view per epoch.
- At most 20 extra views per 80-minute session.

This is a diagnostic observation routine, not a learned active-perception policy.

#### Observation travel

Explain the declared kinematics:

```text
Base speed:          0.5 m/s
Rotation speed:      1.0 rad/s
Arm reconfiguration: 2.0 s
Capture:             0.5 s
```

The original reported robot travel and observation-time estimates are:

| Configuration |  Travel | Observation time |
| ------------- | ------: | ---------------: |
| Fixed onboard |     0 m |           40.5 s |
| Two-view      | 113.7 m |            438 s |
| Adaptive      |  18.8 m |            142 s |
| External      |     0 m |              0 s |

The external zero refers to robot-side observation-motion/capture overhead, not zero external-sensor computation.

The two-view observation overhead is approximately 9% of an 80-minute session under the declared kinematics.

Do not present this as measured human annoyance or experimentally observed interruption time.

#### Event denominator

There are 48 evaluated non-use events across the four traces.

They include retrieve, park, resume, put-back, clear, relocate, and leave.

There are also 16 use events, which do not have an implemented direct recognizer and are excluded from the 48-event denominator.

Explain the three observability levels:

- Geometric: relevant pixels are visible during an event.
- Informative: observations contain potentially relevant direct or before/after information.
- Recognised: an observation-derived public event satisfies the evaluator's matching rule.

Explain the matching mechanism from `obs_study.py`:

```python
if ev["family"] == "use":
    rec = None
else:
    rec = any(
        e["type"] in fam
        and ev["t0"] < e["t"] <= t_hi
        and same_object_or_zone(e)
        for e in pub
    )
```

Clearly label this as simplified pseudocode.

Explain `ev`, `pub`, `fam`, the event-matching window, and the object/zone consistency requirement.

For example, a disappeared or relocated public event may provide evidence corresponding to a pickup event.

This is not comprehensive activity classification or a full independent event precision/recall evaluation.

#### Interpretation

Potential contributors to the weaker two-view result include:

- Object occlusion.
- Cluster merging from oblique viewpoints.
- Changed acquisition timestamps.
- Identity association.
- Near-range detector mismatch.

The experiment does not isolate their individual effects.

Use the bounded conclusion:

> The tested observation-motion routines did not improve event coverage sufficiently to justify their estimated observation travel.

Do not claim that a better active-perception strategy could not improve the result.

---

## Slide 2-6B — The Cost of Obtaining Evidence

### Headline

Keep the same title:

**2.6 The Cost of Obtaining Evidence**

### Communication objective

Separate temporal sampling frequency from camera placement.

### Material

Retain the external RGB-D camera illustration from the previous slide.

Place it prominently in the center.

Label:

`Same external camera`

Show the comparison:

**Every 60 s**

**40/48**

**Every 5 s**

**48/48**

Metric label:

`Matched non-use events`

### Organisation

Use Morph to move the existing external camera illustration toward the center.

Fade out the other observation configurations.

Reveal two large numbers connected by a thin arrow.

Do not introduce new diagrams or a new experimental table.

The visual should communicate that the camera remains unchanged while the sampling interval changes.

### Speaking script

Another important factor is observation frequency.

When we keep the external camera in exactly the same position and increase the observation frequency from once every 60 seconds to once every five seconds, the number of matched non-use events increases from 40 to 48.

So camera placement is only part of the problem.

The temporal sampling of observations also determines what information the robot can obtain.

### Technical notes

This comparison uses the same external camera configuration and changes the sampling interval.

It is a cleaner sampling-frequency comparison than directly comparing onboard 60-second observations with external 5-second observations.

Explain the distinction between the 48 matched non-use events and unsupported direct use recognition.

The 5-second result must not be described as complete human activity understanding.

The distinguishable-object condition is essential.

Lookalike objects remain unresolved after handling, even with more frequent sensing.

Explain the processing-cost trade-off:

| Sampling | Reported views per session | Reported processing time |
| -------- | -------------------------: | -----------------------: |
| 60 s     |                         81 |                   18.2 s |
| 5 s      |                        961 |                  214.5 s |

These are experiment-specific processing statistics, not measured real-robot latency.

Keep these additional numbers in the notes.

The supported conclusion is that more frequent sampling improved the evaluated evidence coverage under the tested external-camera and distinguishable-object conditions.

---

## Slide 2-7A — What Happens Between Observations?

### Headline

**2.7 What Happens Between Observations?**

### Communication objective

Introduce the ambiguity created by sparse temporal observations.

### Material

Two identical spice-placement illustrations.

Left:

`120 s`

Spice on the preparation counter.

Right:

`180 s`

Spice returned to the same slot.

A long thin timeline connects the two captures.

The middle remains empty, with a small question mark.

Question:

**Was the spice used?**

### Organisation

This slide should be exceptionally sparse.

Use large physical illustrations at either end of the timeline.

Make the unchanged object placement visually obvious.

Do not reveal the intermediate interaction yet.

The audience should experience the information ambiguity before seeing the explanation.

### Speaking script

Let me give a very simple example of why temporal sampling matters.

Suppose the robot observes the spice at 120 seconds and observes it again at 180 seconds.

In both observations, it is in exactly the same place.

Can we tell from these object arrangements whether the resident used the spice in between?

---

## Slide 2-7B — What Happens Between Observations?

### Headline

Keep the same title:

**2.7 What Happens Between Observations?**

### Communication objective

Reveal a real declared interaction trace that is invisible to sparse object-placement snapshots.

### Material

Retain the original 120-second and 180-second endpoint illustrations.

Reveal a third illustration at 145 seconds showing the resident holding the spice.

Explicitly represent this as the actual simulated state, not a guaranteed robot observation.

Draw the exact interaction intervals from `micro_use_and_return()`:

```text
133–136 s    Take
136–156 s    Use
156–159 s    Put down
```

Use a native timeline with correct relative time spacing.

Draw two aligned observation rows:

```text
60 s sampling: 120 s                         180 s

5 s sampling:  120 · 125 · 130 · ... · 175 · 180
```

Visually highlight the intermediate 5-second samples occurring while the spice is held.

Central takeaway:

**Identical object snapshots ≠ no interaction**

Supporting media reference:

`experiments/P4/media/V2_observation_motion_missed_events.mp4`

The primary communication mechanism is the native timeline, not another long video.

### Organisation

Use Morph from Slide 2-7A.

Keep the original endpoint objects, countertop geometry, timeline endpoints, and title unchanged.

Reveal the actual intermediate human interaction and the denser sampling row.

Use matching shape names to preserve continuity.

The visual explanation should make it immediately obvious why the 60-second observations miss the interaction.

Do not imply that the 5-second camera directly recognizes the held state or semantic use.

Distinguish actual simulated states from information recovered by the observer.

### Speaking script

In this example, the resident takes the spice, uses it for twenty seconds, and returns it to exactly the same place.

With one observation every minute, the robot sees the same object placement before and after the interaction.

Even if both placement observations are perfectly accurate, they do not tell us whether the spice was used in between.

With more frequent observations, the robot can recover more evidence of the pickup and put-back.

But our current system still cannot directly recognize the use itself.

So the problem is not simply how accurately we estimate the current world state.

It is also whether we obtain the events that are relevant to learning the resident's behavior over time.

This motivates a question about how we should define the initial physical setting of our research.

Instead of simultaneously solving whole-home observation, activity recognition, navigation, and manipulation, perhaps we should focus on a smaller workspace while preserving the core WHEN and WHERE learning problem.

### Shared technical notes for Slides 2-7A and 2-7B

The source is the actual declared micro-trace in:

`experiments/w11/p4/obs_study.py`

Function:

`micro_use_and_return()`

Exact action records:

| Action   | Start |   End |
| -------- | ----: | ----: |
| Take     | 133 s | 136 s |
| Use      | 136 s | 156 s |
| Put down | 156 s | 159 s |

The actual object-state changes are:

```python
change_log = [
    {
        "t": 136.0,
        "obj": "spice",
        "placement": "HELD"
    },
    {
        "t": 159.0,
        "obj": "spice",
        "placement": "COUNTER_LEFT",
        "slot": "prep"
    }
]
```

Explain each field.

The take action completes at 136 seconds, when the spice enters the HELD state.

The put-down completes at 159 seconds, when it returns to the original preparation slot.

The object placements at 120 and 180 seconds are therefore identical.

Do not claim that every component of the two RGB-D observations is identical. The resident may still be visible while departing.

The important statement is that the bracketing object arrangements are identical and the key object interaction lies between the sparse acquisition times.

At 5-second sampling, 140, 145, 150, and 155 seconds fall within the held interval.

This makes intermediate evidence available.

However, direct held-object recognition and use recognition remain unsupported in the current observer.

Explain the implications for WHEN learning:

```text
No observed interaction
```

must not automatically be interpreted as:

```text
No interaction occurred
```

A learner that makes this mistake could overestimate the probability that an object has been released and intervene too early.

This is a research risk motivated by the observation evidence, not an empirically demonstrated learning-policy failure.

Explain why observation coverage, missing events, and temporal uncertainty will matter to the next learning study.

---

# 6. Speaker Notes Requirements

Use the same notes structure and language conventions as the approved ACT I presentation.

For each substantive slide, include:

```text
SAY
Natural English speaking script.

UNDERSTAND
Detailed Chinese explanations with English technical terminology.

LIMITS
Important assumptions and unsupported interpretations.

ADVISOR QUESTIONS
Likely questions and accurate answers.

SOURCES
Exact repository-relative paths and experimental references.
```

The notes are essential.

They should help Ruby understand every mechanism and experimental result without needing to memorize the implementation.

For every relevant code excerpt, explain:

- What each variable represents.
- Where the information comes from.
- What each condition checks.
- What the function returns.
- What the evaluator knows.
- What the robot knows.
- When a physical effect occurs.
- Which parts are simplified pseudocode.
- Which limitations matter to the scientific interpretation.

For every quantitative result, explain:

- Which exact experiment produced it.
- The environment and evaluation tier.
- Which variables were held fixed.
- Which variables changed.
- The denominator and unit.
- Whether it is a representative case or an aggregated result.
- Which conclusions are justified.
- Which conclusions are not justified.

The detailed notes must not become additional visible slide material.

Do not introduce separate footer qualifier lines contrary to the current skill. Integrate essential qualifications into short labels or titles, and place routine limitations in the notes.

---

# 7. Important Scientific Claim Boundaries

Preserve the following distinctions throughout ACT II:

| Do not confuse                                                  | Required interpretation                                      |
| --------------------------------------------------------------- | ------------------------------------------------------------ |
| Successful physical MOVE with helpful intervention              | Human consequences must be evaluated separately              |
| Simulated action seconds with measured human time               | Time constants are declared model assumptions                |
| Current Human Effort with all human work                        | Nominal activity and habitual tidy are excluded              |
| Metric diagnostics with human-subject validation                | Current behavior is conditional on authored models           |
| Diagnostic probes with learned policies                         | Probes deliberately access private evaluator information     |
| Selected probe means with a common matched frontier             | Different cells may have different eligible scenario subsets |
| Informed awareness with implemented notification                | Informed is an idealized diagnostic condition                |
| Person visibility with person detection                         | The current detector has calibration limitations             |
| Object detection with object identity                           | Lookalike correspondence remains unresolved                  |
| Event matching with semantic activity recognition               | Direct use recognition remains unsupported                   |
| RGB-D replay with concurrent simulation                         | The human does not react to observation motion during replay |
| Estimated travel with executed robot trajectories               | Costs derive from declared kinematics                        |
| Proximity with annoyance                                        | Human annoyance has not been measured                        |
| 48/48 non-use events with complete human understanding          | The denominator excludes unsupported use events              |
| Identical object snapshots with identical complete observations | Other observable information may differ                      |
| Missing observation with confirmed absence                      | Important events may occur between captures                  |

Do not overstate the generality of the findings.

Do not claim that external sensing is universally superior to onboard or active perception.

Do not claim that we already have a learned Homeostasis policy.

---

# 8. Content Reserved for ACT III

Do not independently add slides about:

- The detailed bounded-kitchen proposal.
- The final external-camera infrastructure choice.
- A full physical kitchen geometry audit.
- The alternative island layout.
- Sparse-feedback generation probabilities.
- Formal ASK or INFORM action design.
- The 7+7-day deployment protocol.
- Longitudinal memory semantics.
- Intervention-conditioned censoring.
- Proposed future learning algorithms.

These topics have a planned narrative role in ACT III.

ACT II should establish the scientific motivation for them, not prematurely resolve them.

Additional experiment details, including the cross-session search sensitivity and the embodied WHERE capability audit, may be retained in speaker notes or a concise evidence reference. They should not become new main slides.

---

# 9. Implementation and Review Workflow

The narrative and storyboard for ACT II are explicitly supplied in this brief.

Treat this as authorization to implement the specified ACT II sequence.

Do not independently repeat the entire narrative-planning process.

Use the current `ruby-research-slides` skill and the approved ACT I deck.

Before delivery:

1. Verify the ACT I visual reference and reuse its native illustrations where appropriate.
2. Verify all numerical values against primary experiment receipts.
3. Inspect the actual V9, V1, and relevant V2 media.
4. Verify media resolution, motion cadence, and playback provenance.
5. Build the native diagrams, scatter plot, bar chart, and timelines.
6. Preserve meaningful Morph continuity.
7. Embed detailed speaker notes.
8. Render every ACT II slide.
9. Inspect each full-resolution render.
10. Compare ACT II with the approved ACT I visual language.
11. Run the structural inspector and presentation-quality audit.
12. Apply the relevant Mentor Lens checks.
13. Report unresolved scientific or visual limitations.

Do not rely solely on automated QA.

If the rendered slide appears text-heavy or visually inconsistent with ACT I, revise it before delivery.

If actual PowerPoint Morph or media playback cannot be independently verified, report that limitation explicitly.

---

# 10. Deliverables and Stop Condition

Produce a complete editable ACT II PowerPoint draft.

Prefer appending ACT II to a new versioned copy of the approved ACT I presentation if this can be done without changing the approved ACT I slides.

Suggested filename:

`20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft.pptx`

If integration risks modifying the approved ACT I deck, deliver ACT II as a standalone editable draft instead.

Preserve the approved ACT I file and all earlier drafts.

Provide:

- Editable ACT II slides.
- Genuine simulation and camera media.
- Detailed embedded speaker notes.
- Full-resolution rendered previews.
- Slide contact sheet.
- Slide-level evidence and provenance manifest.
- Structural and visual audit results.
- A concise implementation report identifying deviations from this brief.

Do not modify the research code, canonical formulation, frozen experimental results, or presentation skill.

Do not generate ACT III.

Do not freeze the complete presentation.

Stop after ACT II has been implemented and inspected, ready for Ruby's review.

---

## Final Reminder

ACT I established that we can build and execute a human–robot interaction loop.

ACT II must show what building that loop taught us.

First, show that helping a resident involves more than physically successful manipulation.

Then, show that obtaining the human evidence required for helpful interventions is itself a challenging physical and temporal problem.

The observation findings are the scientific turning point of this presentation.

Use the same kitchen, consistent objects, recognizable human and robot illustrations, genuine experimental evidence, restrained numerical results, and detailed private notes.

**Show the consequences. Reveal the information bottleneck. Lead naturally to the next research question.**
