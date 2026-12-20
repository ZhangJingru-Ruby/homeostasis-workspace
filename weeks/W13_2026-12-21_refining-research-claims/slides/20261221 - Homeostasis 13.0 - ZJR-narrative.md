# W13 deck · Gate A · Narrative and selection
2026-12-20 · Work · ruby-research-slides v0.3.1 · content authority: `../sessions/2026-12-20_research_idea02-approach-logic.md` (fill-in v2.1, APPROVED by Ruby as the logic skeleton) and the Idea 01 module (`20261221 - Homeostasis 13.0 - ZJR - Idea01.pptx`, framing frozen 2026-12-19).
Status: Ruby approved the slide design in chat on 2026-12-20 and authorised autonomous execution of Gates A–E ("Make your own decisions. Strictly follow your design, our blank-fill, and the skill."). Ruby's subjective review of the rendered deck and the Mac check are still pending.

## 1. Audience and what they know
- **Who:** Tom (advisor) and Yixuan (mentor). Meeting Mon 2026-12-21 ~22:30 CST (planned/ASSUMED).
- **They know:** the W12 deck with three candidate ideas; Patel & Chernova 2026 as the common reference; W07 WHERE/WHEN.
- **W12 feedback this deck answers:** Tom L57 (an example the extension covers and Patel does not) → the book; Tom L63 (Stein's preparation line) → slide 1.1; Tom L132 (commit to one direction) → one idea; Tom L135–138 (partial observability must be entangled, not stapled) → Part 3; Yixuan L144/L153 (define the information gain and the objective) → slide 3.5.
- **Not yet seen:** Idea 3 folded into Idea 1 as its approach layer; the V_state formulation; decision-value asking.

## 2. Narrative (question-led; Ruby's fill-in order is authoritative)
| Beat | Slide | One sentence | Key |
|---|---|---|---|
| logic | L1 | One idea, one line of argument: Problem → Claim → Approach → Next. | |
| existing | 1.1 | Patel scores completed goals; Stein cuts future task cost; tidying lines learn placement once. | |
| gap | 1.2 | The state of the home between two tasks has value: over time, per household, per activity. | |
| example | 1.3 (2a–2d) | The finished book: three policies decide differently; controls isolate maintenance value, WHERE and WHEN. | ★ |
| design-goal | 1.4 | One decision, two values, compared as a pair. | |
| reference | 2.1 | Patel's objective sums value over completed goals and compares against no robot. | |
| ref-gap | 2.2 | Between two completions V_goal is constant: duration, household and activity are not scored. | |
| change | 2.3 | Add V_state, a time integral of WHEN × WHERE deviation; only the value term changes. | ★ |
| claim | 2.4 | Type 2: task-driven assistance overlooks maintenance even with perfect prediction; state-aware reasoning helps where the two diverge. | ★ |
| logic | L2 | Idea 02 is not a second claim; it is how Idea 01 decides. | |
| approaches | 3.1 | GAP acts from passive logs; SLaTe-PRO asks by entropy; anticipation uses future cost; Line 3 never interrupts. | |
| missing | 3.2 | The quantities our extension needs live in the human's head, not in the scene. | ★ |
| fail-random | 3.3 | Routine predicts "usually", not "today"; our scoring penalises early and late per hour. | |
| fail-example | 3.4 | Book and glasses: same entropy, different decision value; watching cannot tell paused from finished. | ★ |
| approach | 3.5 (+build) | Decision-value asking: ask about z or θ when the answer flips WAIT/MOVE and the stake exceeds one interruption; three question economics. | ★ |
| why | 3.6 | A direct continuation of Idea 01 with a built-in baseline, no circularity and a losable test. | |
| lose | 3.7 | Expected outcome against never-ask, entropy, always-ask and timer (hypothesis). | |
| next | L3 | Three questions for the advisors. | |

## 3. The audience should leave with
1. One idea: maintain the home, not just the next task. The claim is Type 2 against Patel & Chernova 2026; only the value term changes.
2. The extension's hidden quantities (paused/finished, accepted place, how much they care) are mental, so the approach is asking, rationed by decision value rather than entropy.
3. Everything is a hypothesis. The first experiment's baselines are already on slide 3.7.

## 4. Questions for the advisors (slide L3)
1. Commit to this direction?  2. Decision-value asking: paper 1 or paper 2?  3. Comparing the pair (task, state): which policy rule?

## 5. Budget
17 messages → 23 physical slides (cover + 3 logic-line states + 3 book controls + 1 approach build). W09 reference: 20 slides / 14 messages. Excess: Ruby's requirement that every fill-in blank is a slide title (13 blanks) and the logic line as a moving map. ~20–25 min speaking (ASSUMED; Ruby sets the time). Visible words: statement slides 12–35; schematic/maths slides 30–50; the three table slides (3.2, 3.5, 3.7) 50–60, flagged as expected for formal tables.

## 6. Selection summary (full table: `…-selection.md`)
- **Essential:** the 17 messages above, all taken from the fill-in v2.1.
- **Visible evidence:** paper names and years; the four equations verified in the Idea 01 source register; the book schematic.
- **Notes:** symbol legend for 2.3; Idea 01 closing line; VOI and decision-aware sensing prior art; SLaTe-PRO query details; W11 Phase IV as unreviewed side evidence; LIMITS on every hypothesis slide.
- **Omitted:** W12 Idea 2 (encounter), active sensing beyond one label, "acting destroys evidence", Patel's continual retraining, all W11 numbers and media, the policy rule and learning algorithm, weights/scalar/dominance, the real-world dataset discussion, VOI classics on the slide.

## 7. Decisions taken by Work (Ruby authorised; flagged for her review)
1. 17 messages kept (no 15-minute trim).
2. Slide 2.3 symbol legend in notes; "only the value term changes" carried by the module heading because the frozen slide has no free height.
3. The Idea 01 closing line ("Learn what the human wants to do…") moved to the notes of 2.4; it is not in the fill-in.
4. Slide L3 carries the three advisor questions (required `next` role; not in the fill-in).
5. Slide 3.5 keeps the VOI-form criterion with the visible label "how the pair is compared: deferred policy rule".
6. Cover keeps the template title "Homeostasis-at-home" (skill rule: replace subtitle and date only); the deck title is the subtitle.
7. Session colours: Parts 1–2 blue (Idea 01 module), Part 3 green (W12 Idea 3), logic line and Next pink (W12 framing).
