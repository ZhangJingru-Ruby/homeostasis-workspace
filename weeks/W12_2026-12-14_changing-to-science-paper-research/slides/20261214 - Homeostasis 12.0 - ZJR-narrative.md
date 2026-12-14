# W12 deck · Gate A · Narrative and selection
2026-12-14 · `ruby-research-slides` v0.3.1 · content contract: `Slides Instruction.md` (Ruby; Gates A–E pre-authorised) · status: **for Ruby's review**

## 1. Audience and what they know
- **Who will be there:** Tom Silver (advisor) and Yixuan Huang (mentor). Both know the project, the WHERE & WHEN formulation (W07 MEDOC, F1) and the W11 system.
- **What changed since W11:** Tom's Slack messages of 12-09/10/11 asked us to move into "engineering science": pick one line of papers and state a Type 1 or Type 2 claim. Tom also suggested starting from the real world.
- **What they don't know yet:** what we took from Line 1 (Patel & Chernova) and Line 3 (2026 when-to-act papers), and which candidate claims follow from our past work.
- No historical recap is needed.

## 2. Narrative (Ruby's agreed story; order fixed)
**Problem setting → human consequences → information acquisition.** Patel's framework is the principal reference.

| # | Beat | One sentence | Key |
|---|---|---|---|
| 1 | opening | We are looking for concrete, literature-anchored claims, building on WHERE & WHEN | |
| 2 | framework | Patel & Chernova's formalism (human, robot, joint interaction, ΔV − ΔC) is our reference frame; Type 1 and Type 2 claims are positioned against it | ★ |
| 3 | idea1-landscape | Existing work mainly emphasises task-centred assistance or placement-centred organisation | |
| 4 | idea1-setting | Homeostasis is persistent household-state maintenance: WHERE, WHEN, OVER TIME | |
| 5 | idea1-claim | Idea 1, Type 2 candidate: persistent state value plus latent activity needs; task-oriented methods may fall short here | ★ |
| 6 | idea2-literature | Patel's closed-loop LLM user accepts, undoes or redirects robot moves; related work models interruption, activity phases and other agents' future costs | |
| 7 | idea2-mechanism | Candidate: human consequences arise when the resident later encounters the changed state | |
| 8 | idea2-decision | From measuring effort to anticipating it: placement-dependent, delayed human costs inform WAIT/MOVE | |
| 9 | idea2-claims | Idea 2 gives two claims: Type 2 (human model changes policy evaluation) and Type 1 (cost-aware policy) | ★ |
| 10 | idea3-baseline | SLaTe-PRO selects user queries by expected information gain | |
| 11 | idea3-sources | Passive observation, active sensing and active querying are three acquisition modes with different costs | |
| 12 | idea3-decision-value | Idea 3: acquire information for its decision value, not for entropy reduction alone | ★ |
| 13 | next | Next week: Line 2, datasets and simulators, sharper claims. Question: which direction? | |

## 3. What the audience should leave with
1. All three directions sit in Patel's L2 (unprompted) setting, and each names a precise comparison to existing work.
2. The three directions are separable: problem setting (Type 2) · human-consequence model and policy (Type 2 → Type 1) · decision-relevant information acquisition (Type 2 → Type 1).
3. Nothing has been tested yet. Next week grounds the directions in Line 2 and in real household data.

## 4. Questions for the advisors
- **Main question (closing slide):** which direction offers the most meaningful extension of existing proactive-assistance research?
- **In the notes, if time allows:**
  - Is a reconstructed Patel-style LLM user (plus their scripted user) a fair baseline for Idea 2?
  - Should real-world grounding (Tom's 12-11 dataset suggestion) come before choosing the claim, or after?
  - Should we contact Maithili Patel now or after we pick a claim?

## 5. Budget
- **Size:** 13 main slides (12 messages + cover), 0 backup, 12–18 min of speaking. That is under the W09 reference (20 slides, ~14 messages).
- **Words:** target ≤ 35 visible words per slide. The text-only design is Ruby's explicit requirement for this deck ("NO visualizations").
- **Placement of key beats:** they fall at slides 2, 5, 9 and 12, spread across the deck because there is one key beat per idea. This is Ruby's order and needs no flag.

## 6. Selection summary (full table: `…-selection.md`)
- **Essential:** the 12 messages above.
- **Visible evidence:** paper names with years only. There are no numbers and no figures.
- **Notes:** method details of each paper, with section receipts; W07/F1/W11 grounding; caveats; IF ASKED answers.
- **Omitted:** all W11 numbers (+15.8 s, −3.65 s, 40/48, …), W11 engineering phases, perception pipeline, learner study / dep-v1, Liu et al. 2026 on the slides (it goes to the notes), STREAK details, and the closed-loop F1 numbers on the slides (they go to the notes).

## 7. Open choices for Ruby (implemented with a default; easy to change)
1. **Cover.** "Where Next for Homeostasis?" replaces "Homeostasis-at-home" as the cover title (Ruby's headline). The name and date are kept from the classic cover.
2. **Pink returns on slide 13** (Ruby's instruction). The skill's colour-uniqueness rule would forbid this, so the manifest declares slides 1–2 and 13 as one "Framing" session (a bookend). The discrepancy is named here instead of being silently resolved.
3. **Build states.** None were added, so the deck is 13 physical slides. Morph pairs are 4→5 (the central phrase) and 11→12 (the three modes collapse into one row). A WHERE/WHEN/OVER TIME build on slide 4 can be added if wanted.
4. **Two small visible qualifiers.** "Proposed human-response model" on slide 7, and current/proposed tags on slide 11. Guardrails C and F require these; without them the slides would read as implemented.
5. **Slide 2 objective corrected** to the paper's E[ΔV − ΔC] relative to the no-robot trajectory (see the source register).
