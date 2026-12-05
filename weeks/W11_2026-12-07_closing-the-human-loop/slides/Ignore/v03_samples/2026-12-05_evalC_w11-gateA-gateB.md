# Evaluation C: v0.3 Gates A + B applied to the W11 content brief

Status: **evaluation artefact for the v0.3 skill, not the W11 deck.** No slides were built from it beyond the Gate C samples. Inputs:
- the v1 content brief (46 KB, about 20 subsections and 35+ sub-items; summarised by a subagent because of its size)
- Ruby's agreed narrative (redesign request, section 3)
- the Phase IV receipts

Bias: the author of v0.3 applied v0.3 here. An independent run (a fresh agent given only the skill and the brief) has not been done; it needs Ruby's approval under the subagent policy.

## Gate A: narrative and selection

**Audience.** Tom (advisor) and Yixuan (mentor). They know the W07 formulation (WAIT/MOVE, ΔE_H and M_h as a pair), W09's perception→TAMP loop and its "What's next" map (human observation circled). They have not seen anything from W11 Phases I–IV.

**They should leave with:**
1. The human loop is closed in simulation: a scripted resident and a sensor-driven robot share one kitchen, and the robot never reads private state.
2. Whether a MOVE helps depends on the person's future and search behaviour, and the two outcomes see different errors (effort sees WHEN, burden sees WHERE).
3. Evidence about the person is physically limited by viewpoint and sampling rate. This motivates a bounded kitchen with one wall camera before any learning.

**Questions for the advisors:** (a) bounded kitchen + wall RGB-D as the first setting? (b) search/reaction as household parameters the learner must handle? (c) 7+7 deployments with censoring-aware WHEN learning as the next study?

**Budget.** 15 messages, about 20 main slides (cover + 15 + 4 build states), 4 backup slides. Ruby's scale reference is 12–15 main messages, and W09 had 14 messages on 20 slides. Speaking time is unknown; ask Ruby.

| Bin | Content |
|---|---|
| Essential (15 messages) | recap map · loop demo · information boundary · households differ · two futures · where the resident looks first · planner's kitchen · same MOVE helps or harms · effort vs burden · who can see the resident · between snapshots · bounded kitchen · three evidence channels · days not episodes + censoring · three decisions |
| Visible evidence | V6 loop clip; V9 matched-pairs clip; V1 camera views; −7.0 / +2.0 s; 0.0 / −7.5 s; 7/7 and 0/7; 0/55 vs 55/55; 40 → 48/48; 96 deployments |
| Notes | effort/burden equations; strict-MOVE definition; planning-vector ledger; search-model rules; +2.0 s = recover 6.0 − find 4.0; WP6 cell sizes; WP5 continuity; travel 113.7 m; processing 12× |
| Backup | strict contract + privileged inputs; full observation table; WP6 probe cells; identity tracker v1 → v2.2; known limits |
| **Omitted** | TOML excerpts; the tea extension (one sentence in the notes of "two futures"); registry and CounterPick internals; detector internals; version histories; the witnessed-awareness audit; costs; F1 C1–C4 wording (proposed, not approved; backup only if asked); per-seed tables |

## Gate B: visual storyboard

Session colours: built = pink, discovered = blue, next = green. Titles are numbered (1.x / 2.x / 3.x), as in W09. No dividers.

| # | beat | objective | dominant visual (mechanism) | visible content | evidence | link |
|---|---|---|---|---|---|---|
| 1 | — | cover | source cover | Homeostasis-at-home · Closing the human loop · date | — | — |
| 2 | recap | we left off at "human observation" | W09's final map, red outline already on human observation (`map`) | "Recap" · objective in 2 lines | W09 s20 | W09 bookend |
| 3 | loop | the loop really runs | V6 clip, full width, 30 fps source (`demo`) | caption: cooks → steps away → robot MOVEs → resident returns · "replay of sim, idle time compressed" | V6_sensor_prpl_full.mp4 | from map to the kitchen |
| 4 | architecture | the robot never reads private state | kitchen in the centre; resident (private: preferences, plan, memory) left; robot right; evaluator below; boundary line (`flow`) | 6 short labels | pipeline explainer, episode.py | the kitchen from 3 |
| 5 | build of 4 | the hidden path is cut | red ✗ on resident → robot (`build`) | "robot never reads" | prpl_sensor.py ledger | — |
| 6 | human-model | households differ in acceptable places | two kitchen strips A/B; acceptable = outline, habit = filled (`comparison`, `spatial`) | A stores away · B keeps handy | households_kitchen_p4.toml | same strip reused through the deck |
| 7 | human-model | the plan is scripted; what a MOVE costs comes from the world | time axis: cook → step away → future A (spice needed again) / B (clear counter) (`temporal`) | 2 branch labels | activity.py#cooking | the strip's spice |
| 8 | human-model | an acceptable place is free only if the person looks there | Gate C sample 1 (`spatial`, `comparison`) | 0.0 s · −7.5 s | WP3 §C | same strip |
| 9 | perception-execution | it plans in the kitchen it sees | Gate C sample 2 (`flow`) | 7/7 · 0/7 | WP2 | same strip as truth vs input |
| 10 | same-move | the same MOVE helps or harms | V9 2×2 clip + one caption (`demo`, `comparison`) | "panels not time-synchronised" | V9_matched_pairs_grid.mp4 | futures from 7 |
| 11 | build of 10 | the numbers | big numbers under the columns (`number`) | −7.0 s · +2.0 s | WP2 loop_priv.json | — |
| 12 | metrics | effort sees WHEN, burden sees WHERE | 2-D plane, effort × burden, four probe points (`quantitative`) | too early · on time/right · on time/wrong · too late | WP6 receipt_table.json | why one score fails |
| 13 | observation | where the camera sits decides what exists | Gate C sample 3 (`demo`, `comparison`) | 0/55 · 55/55 | WP1 | key finding at 0.65 of the main deck |
| 14 | build of 13 | looking around is expensive | third column: touring robot (`build`) | 54/108 · 114 m · 23/48 events | WP1 table | — |
| 15 | observation | between snapshots | Gate C sample 4 (`temporal`) | 40 → 48/48 | WP1 micro-trace | Morph from 13 |
| 16 | bounded-setting | Proposed: one kitchen, one wall camera | the same strip with the camera and the robot's park pose (`spatial`) | "Proposed" · 3 region labels | WP1 recommendation | the strip again: one world |
| 17 | channels | three kinds of evidence over a day | one day's time axis with marks: watched / after a MOVE / feedback (`temporal`) | 3 labels | WP4, feedback.py | from 15's axis |
| 18 | deployment | days, not episodes | 14 day cells: 7 watch, 7 WAIT/MOVE (`temporal`) | 96 deployments, continuity 96/96 | WP5 | — |
| 19 | build of 18 | acting hides the answer | a MOVE cell with a censored return marker (`build`) | "after a MOVE, the return is not observed" | F1 addendum | the science question |
| 20 | question-decisions | three decisions | the recap map, outline moved to "learning"; 3 questions (`map`) | Proposed: scope · sensing · learning | — | W09 bookend closes |
| B1–B4 | backup | answer likely questions | tables | as listed in Gate A | receipts | — |

## Check against v0.3 (measured where possible)

- **Selection.** 15 essential messages out of about 35 brief items. The omitted list is explicit, and all of the brief's 14 diagram types were weighed: 9 appear as visuals; architecture, CounterPick, registry, feedback flow and censoring math went to builds, notes or omission.
- **Narrative.** Ruby's 12 beats are kept in order (`w11-draft-*-overlay.json` beat ids). The observation finding first appears at slide 13 of 20 (0.65), versus 0.70 in v1. The bounded setting is at 0.8, as in v1, because Ruby's narrative places it in Act III.
- **Fragmentation.** 4 build states instead of separate explanation slides; GIF and numbers are combined through builds (slides 10–11) rather than a GIF slide plus a text slide.
- **Not measured.** Whether the advisors would follow it, the meeting length, whether the recurring kitchen strip reads as Ruby's style. Ruby decides those at Gates A–C.
