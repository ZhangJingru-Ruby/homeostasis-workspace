# Ruby's presentation design language (recovered 2026-12-04)

Read this before Gate B (storyboard). It describes how Ruby's own decks communicate, not only which fonts they use. Tokens are in [design tokens](design-tokens.md); visual mechanisms in [scientific visual grammar](scientific-visual-grammar.md).

## Corpus and method

| Deck | Status | Used as |
|---|---|---|
| W09 `20261123 - Homeostasis 9.0- ZJR.pptx` (20 slides) | frozen by Ruby (W09 README) | **primary reference** (newest; template source) |
| W07 7.0 (14), W05 (12), W04 4.0 (29), W03 3.0 (22), W02 2.0 (17), W01 1.0 (18) | Ruby's weekly decks [interpretation: no build scripts beside them] | secondary references |
| W06 6.0–6.3 | built by scripts (`build_scripts/` beside the deck) | excluded |
| W11 draft v1 (52) | rejected by Ruby 2026-12-04 | negative example |

Every deck was rendered with `scripts/render_deck.sh` (LibreOffice; Consolas approximated by DejaVu Sans Mono) and inspected as contact sheets, with full-size views where needed. The audit in `scripts/audit_deck.py` measured the decks, and slide geometry was read from the OOXML. Slide numbers below are 1-based deck order.

## What the numbers say

| | W09 | W07 | W04 | W03 | W11 v1 (rejected) |
|---|---|---|---|---|---|
| main slides / substantive messages | 20 / 14 | 14 / 13 | 29 / 27 | 22 / 18 | 46 / 41 |
| Morph build states | 4 | 0 | 0 | 3 | 1 |
| native visible words (excl. titles) | 293 | 165 | 44 | 105 | 4,178 |
| words per message | 21 | 13 | 2 | 6 | 102 |
| slides whose text is an embedded image | 2 | 6 | 24 | 7 | 0 |
| content slides with real evidence (media, chart, table, big number) | 94 % | 92 % | 96 % | 90 % | 14 % |
| body text size (median) | 18 pt | 20–24 pt | (images) | (images) | 12.5 pt |
| text-in-box panels / prose paragraphs ≥ 20 words | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 70 / 30 |

Older decks paste equations, tables and diagrams as images, so their native word counts understate what the audience reads (W04's formulation slides hold about 40–80 words each, inside images). W09 is the cleanest measurement because most of its text is native. Calibrated percentiles are in `reference-profile.json`.

## W09, slide by slide

| # | What the slide does | Device |
|---|---|---|
| 1 | Cover: project, one-line topic, name, date | Times New Roman, centred, wide empty margins |
| 2 | **Recap**: last week's system map; red hand-drawn ellipse on the part this week attacks; objective as 5 short lines | map + highlight (image + freeform) |
| 3 | "1. What We Have Built": three headline results, each a number + one line | big-number table, no decoration |
| 4 | "2. What the Robot Actually Sees": vertical pipeline, red box on the new component | flow as image + red highlight |
| 5 | Detector choice: 3-row result table left, grid of real camera crops right | small table + evidence grid |
| 6→7 | Real figure full-width; Morph: figure shrinks left, two 👉 annotations appear right | progressive build |
| 8 | "3. From Perception to Action": 2×3 grid of real sim GIFs, privileged vs perceived, one caption line | aligned evidence, caption under media |
| 9 | "4. How Robust is Our Pipeline?" (the deck's only divider; a question, not a label) | statement |
| 10 | Side-view schematic of shelf placement left; 3-step causal chain with arrows right; "only an evaluation change" | physical schematic + chain |
| 11 | "How accurate must the furniture prior be?": 6/6 vs 0/6 → "<1 mm remaining margin" | big numbers with an arrow |
| 12 | "Depth noise has a big impact": one bar chart, two caption lines | quantitative, one chart |
| 13→17 | "5. A Second Planner on the Same Robot": 5-state Morph — intro text → two planner frames ✅/❌ → third frame + sticker → release-height dot plot → plot + "30/70 → 65/70" | progressive build, constant title |
| 18 | "6. Two Planners": 10/10, 0.6 s vs 15–17 s, cat photo | big numbers, humour |
| 19→20 | "What's Next?": the recap map again; the red ellipse moves from perception to human observation; leftover text parked off-canvas | bookend Morph |

## Recurring principles (apply them)

1. **Open on a map of the project and mark where we are.** The recap reuses the same system map from week to week, and a red outline marks the branch this week attacks (W09 2, 4; W04 2; W03 19–20). The closing returns to that map and moves the highlight (W09 19→20). Continuity comes from the reused picture, not from a text recap.
2. **Numbered research sections live in the titles.** Titles read "1. What We Have Built", "4.2 How accurate must the furniture prior be?", "2. Two human-centred outcomes / A. …". The same title repeats across the slides of a section, and each section has a session colour. Dividers are rare: W09 has one, framed as a question.
3. **One dominant visual; text floats on the background.** No reference deck contains a text-in-box panel. Labels are short, set at 18–24 pt in Consolas, and placed next to what they name. Large areas stay empty.
4. **Real evidence carries the slide.** Sim frames, GIFs, experiment plots and camera crops appear on about 90 % or more of content slides. Explanation is a caption line or two 👉 annotations, not a paragraph.
5. **Findings appear as big numbers.** Ruby writes a session-coloured 72 pt number with a 32 pt word ("6/6 success", "30/70 → 65/70"), sometimes as a before → after pair. Only the result that answers the section's question is shown.
6. **Complex ideas are built with Morph.** Duplicate the slide, keep the title, and add one element per state (W09 13–17; W04 15–18 metrics 1→4; W03 16–18 terms of an equation, red arrows on 16). A figure can also shrink to make room for its annotation (W09 6→7). Elements are staged off-canvas so they slide in (W09 19).
7. **A red annotation layer directs attention.** Hand-drawn red ellipses and boxes, red curved arrows and red ✗ marks sit over an otherwise neutral visual (W03 12–14; W04 2, 4; W09 2, 4, 19–20). This is the focal pointer. Use it on one thing per slide.
8. **Mechanisms are drawn lightly.** Pipelines and architectures are monospace text trees with ↓ arrows (W03 3–4, 19–20; W05 5–6; W07 12–13; W09 2, 4), not grids of filled rectangles.
9. **A concrete example comes before the abstraction.** Examples include the Evening A / Evening B timeline and table (W04 22–23), the interrupted-cooking user case (W07 10) and "a naughty pair" A vs B (W03 7). The general rule follows the example.
10. **Comparisons are aligned.** Both conditions share one composition and differ in one variable: the same screenshot layout at routine_conformity 0.9 vs 0.3 (W03 9–10), side-by-side planner frames with ✅/❌ (W09 14–15), and dot-range rows against one limit line (W09 16–17).
11. **Engineering is framed by its scientific question.** "How robust is our pipeline?" leads into "4.1 A Stricter Rule First … only an evaluation change". Implementation details are named as such and stay short.
12. **The deck closes with direction.** "What's next?" ends with the map or with 2–4 numbered next steps (W03 22, W04 29, W05 12, W07 14). W05 11 sets two options side by side with their risks for the advisors to choose.
13. **Text is telegraphic.** Ruby writes fragments with arrows ("perceived state vs ground-truth state, 10 held-out scenes") and occasionally first person ("cuTAMP: I like to keep a safe margin"; "What do I want to know if I were the robot?"). Full sentences are rare.

## Deck-type differences

Progress decks (W01–W03, W09) are evidence-led and sparse. Formulation decks (W04, W05 2–3, W07 5–9) show definitions, equations and failure-mode tables, so they are denser. Even there, each slide holds one concept, and Morph builds the list (W04 15–18). Do not apply progress-deck sparsity to a formal definition the advisors must check. Do not let a progress deck become a formulation document either.

## Personal or superseded choices (do not imitate automatically)

- Stickers, memes and the cat photo (W03 2, 20; W09 15, 18) are Ruby's own humour. Never generate or insert them; leave a note if a slide has room for one.
- Emoji pointers 👉 (W09 7) appear in one deck. Allowed for annotations, not required.
- Coloured header bars with serif titles (W03, W05; pasted into W07 12–14) are an older style. W09 replaced them with plain session-coloured Consolas titles.
- Math as rendered images (W04, W07) was a tooling convenience. Native text or OMML is acceptable when editability matters.

## Selection: what W09 left out

The W09 README lists about nine workstreams: P0–P3, E1/E1c release-gap model, S1 reproduction, E2, E3, S2 cuTAMP feasibility, final sprint, viz pack, costs. The deck shows six numbered sections. It drops the release-gap formula, the falsified H6, per-seed tables and all but one cost figure ($5.67), and every slide carries one headline number. The advisors saw the story of the week, not its log.

## Ruby's verdict on the v0.3 native samples (2026-12-05)

Ruby reviewed the four Gate C samples against W09 and approved them as her visual language:
- **Recurring kitchen strip: yes.** The same schematic counter returns across slides as one world.
- **Native schematics for mechanisms: yes.** W09 used imported figures, but native, editable schematics are right for mechanisms.
- **Density: do not trim further.** The samples carried 32–38 words per slide against W09's 18.5. Native schematics carry their labels as slide text, whereas W09 kept them inside images. The audit will flag such slides above the W09 p95; for this slide type that flag is expected, not a defect.
- **Footer qualifier line: drop it.** Caveats go into the notes (LIMITS) and are said aloud. A qualification that prevents a misreading goes into a label or the title.
- **GIF first frame:** trim to the instants that show the subject.

These verdicts cover native schematic slides. They do not raise the density reference for evidence or statement slides.

## Layout families observed in W09 (positions in inches on the 13.33 × 7.5 canvas)

| Family | Source | Geometry |
|---|---|---|
| Full-area evidence + caption | W09 8, 12 | media x 0.4–1.4, y 1.5, width 10.5–12.6; one caption line centred at y 6.0–6.7 |
| Figure left + annotations right | W09 7, 10 | figure x 0.3–0.8, y 1.3–2.2, w 7.0–7.7; annotation column x 7.2–8.0, w 5–6 |
| Evidence grid + small table | W09 5 | table x 0.6, y 3.0, w 6.1; image grid x 7.3, w 5.3, full height; labels under the grid |
| Big-number pairs | W09 3, 11, 17, 18 | numbers at x 1.1–1.5 and 7.4–7.6, 72 pt; arrow between; caption block below |
| Map + highlight | W09 2, 19–20 | map w 7.2 at y 1.2–1.8; red freeform over the active branch; short objective lines lower right |
| Stacked plot build | W09 16–17 | context line y 1.4; plot y 1.9–4.4; second plot or big-number row y 4.3–6.2 |

Titles are centred, 36 pt bold, at y 0.2–0.6. Content starts at y ≥ 1.2 and leaves ≥ 0.3 in at the edges. These are observations, not grids that every slide must fill.
