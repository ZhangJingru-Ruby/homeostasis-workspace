# Real-deck evaluations (v0.3, 2026-12-05)

These evaluations use real decks, not synthetic fixtures. The approved decks are design references, not compliance fixtures. The W11 drafts are negative or pending examples. All numbers come from `scripts/audit_deck.py` (JSON files here). Visible words exclude titles, notes, and hidden or off-canvas text.

## A. Approved decks (calibration)

| deck | main slides | messages | build states | native words | words / message | text panels | labelled boxes | evidence share |
|---|---|---|---|---|---|---|---|---|
| W01 1.0 | 18 | 17 | 0 | 64 | 3.8 | 0 | 0 | 0.88 |
| W02 2.0 | 17 | 14 | 2 | 34 | 2.4 | 0 | 0 | 1.00 |
| W03 3.0 | 22 | 18 | 3 | 105 | 5.8 | 0 | 0 | 0.90 |
| W04 4.0 | 29 | 27 | 0 | 44 | 1.6 | 0 | 0 | 0.96 |
| W05 | 12 | 10 | 1 | 3 | 0.3 | 0 | 0 | 1.00 |
| W07 7.0 | 14 | 13 | 0 | 165 | 12.7 | 0 | 0 | 0.92 |
| **W09 9.0** | 20 | 14 | 4 | 293 | 20.9 | 0 | 0 | 0.94 |

Read this table with one caveat. W01–W07 paste most text as images (equations, tables, diagrams), so native words understate what the audience saw. The word-based references therefore rest mainly on W09 and on the native-text slides of W03 and W07 (46 slides pooled; `references/reference-profile.json`). Robust across all decks: zero text panels, zero labelled boxes, zero text under 12 pt, evidence on at least 88 % of content slides, 12–29 main slides. W06 is excluded because it was script-built. The visual analysis is in `references/design-language.md`.

## B. Rejected W11 draft v1 (negative example)

Run: `audit_deck.py "…draft v1.pptx" --manifest "…draft v1-manifest.json" --narrative w11-draft-v1-overlay.json` (overlay = Ruby's agreed beats mapped onto v1 by its manifest messages).

| Known failure (Ruby's rejection / redesign request) | Detected? | Evidence |
|---|---|---|
| Too long for its content | yes | 46 main slides and 41 messages, both above every reference deck (max 29 / 27); 11 of 12 beats over their budget |
| High visible text burden | yes | 4,178 native words vs W09's 293; 101.9 words per message vs ≤ 20.9; 28 % of words under 12 pt (reference 0 %); 175 slide flags "beyond reference max" on 39 slides |
| Too many technical explanations | yes (proxy) | 30 prose paragraphs (reference 0); notes 13,417 words; the "human-model" beat has 9 slides and 1,054 words against a budget of 2 |
| Repetitive compositions | partly | 33 of 42 content slides are text-panel (15), box-diagram (10) or text (8); 70 panels and 103 labelled boxes (reference 0 / 0). The layout-signature detector found only 1 repeat, so it is weak |
| Insufficient experimental visualisation | yes | evidence on 14 % of content slides (reference ≥ 88 %); 17 slides declared finding/evidence/comparison with no picture, chart, table, number or drawn diagram |
| Key findings buried late | yes, with the overlay | observation beat first at 0.70 of the main deck, bounded setting at 0.80; the "built" beats take 20 of 46 slides |
| Inappropriate media conversion | yes | GIFs at 10 fps and 1600 px wide from 30 fps 1080p sources (source cadence checked with ffprobe; G3, a 3 s slideshow, was converted faithfully) |
| Weak resemblance to Ruby's style | indirect | all of the above, plus declared focal points against 4–7 estimated salient objects on 22 slides; resemblance itself needs the rendered comparison and Ruby |

**Generality.** No slide count or word count is hard-coded. Every flag is a comparison with the reference profile or with the narrative plan, so the same mechanism applies to a future deck.

**Draft v2 (pending Ruby's review, a data point only).** 24 main slides, 531 words, 0 prose paragraphs: the density was fixed. It still has 52 labelled boxes and 8 panels, 15 of 23 content slides are box-diagram or text, and evidence share is 0.17. The visual vocabulary was not fixed.

## C. Long technical content brief

`weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/2026-12-05_evalC_w11-gateA-gateB.md`. Gates A and B were applied to the v1 brief.
- 15 essential messages were selected from about 35 items, with an explicit omitted list.
- Ruby's 12 beats are kept in order; the observation finding moves from 0.70 to 0.65 of the deck.
- About 20 main slides, including 4 build states.
- Each storyboard row names a visual mechanism.

Limitation: the author of v0.3 ran it. An independent agent run needs Ruby's approval.

## D. Representative visual samples (Gate C)

Files are in `weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/`: deck, manifest, notes, `render/`, `audit.md`, `compare_w09_vs_samples.png`. There are 4 native, editable slides:

1. household B search (spatial, aligned comparison)
2. the planner's kitchen (information flow on the physical layout)
3. who can see the resident (full-resolution V1 GIF, two cropped views, big numbers)
4. Morph continuation: between snapshots (temporal)

Gates:
- inspector `--strict`: 0 errors. Warnings: GIF crops; annotation words 28 and 40 on 3–4; a 3 % GIF thumbnail on 4; sample-scope deck rules.
- `validate.py`: passed.
- template-text grep: 0 matches.
- All PNGs rendered and inspected; 3 rounds of fixes for overlaps and wraps.
- Audit: 0 panels, 0 labelled boxes, evidence share 1.0. Median 38.5 words per slide, above the W09 p95. Part of this is labels that W09 kept inside images; part is real density. Ruby to judge.
