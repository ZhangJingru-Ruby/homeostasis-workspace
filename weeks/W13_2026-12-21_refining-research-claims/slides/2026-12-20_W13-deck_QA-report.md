# W13 deck · Gate E · QA report
2026-12-20 · Work · `20261221 - Homeostasis 13.0 - ZJR.pptx` (23 physical slides, 17 messages) · build `build_w13/build_w13.py` · notes `build_w13/notes.md` · manifest `…-manifest.json`
Authorisation: Ruby 2026-12-20, "按照这个步骤进行 … 一直执行到 slides 制作全部结束 … Make your own decisions. Strictly follow your design, our blank-fill, and the skill." Gates A–E were run autonomously; Ruby's subjective review of Gates A–C and the Mac check are pending.

## Status: EVIDENCE_READY draft, not frozen

| Check | Result | Evidence |
|---|---|---|
| OOXML validation against the template | **passed** | `validate.py --original` → "All validations PASSED!" |
| Structural inspector (`inspect_pptx.py --strict`) | **passed** · 0 errors, 0 warnings | `…-inspect.json` (package, 12 pt floor, Morph byObject 2000 ms on every slide, title colour = session colour, claim labels, Lens 2/3/7/8 declared) |
| Leftover template text | **passed** · nothing printed | `slide_text.py` grep |
| Presentation audit (`audit_deck.py`, diagnostic) | **run** · see below | `…-audit.md` |
| LibreOffice render, 23 PNG at 110 dpi + contact sheet | **passed, visually reviewed** | `render/20261221 - Homeostasis 13.0 - ZJR/` (receipt: Consolas substituted by DejaVu Sans Mono, so horizontal fit is conservative) |
| W09 comparison sheet | **composed** | `render/…/compare-w09-vs-w13.png` (W09 2, 10, 11, 13 vs W13 2, 4, 17, 20, 16, 18, 19, 22) |
| Gate C sample deck (L1, 1.2, 3.4) | **built and rendered** (inspector 0 errors) | `samples_w13/` |
| Claims vs receipts | **checked** | equations as in the Idea 01 register (arXiv PDFs); SLaTe-PRO / Zhang / Howard rows from the W12 registers; all other content from fill-in v2.1 |
| Mentor Lens 2, 3, 7, 8 | PASS / NA / PASS / PASS | manifest `mentor_lens` |
| Microsoft PowerPoint (Mac): Consolas, sketched outline, Morph motion | **not run** | Morph playback was not verified in Microsoft PowerPoint |

## Visual review (checklist 1–9, full-size PNGs)
Three fix rounds were needed. Fixed: wrapped labels on 1.2 and 1.1; subscript box spacing on 2.1; overlapping text and ticks under the zones on 3.3; "?" over the labels on 3.4; note overlapping the red outline on 3.5; label collision on 3.5b; column crowding on 3.2 and 3.7. Final renders: no overflow, no overlap, one red outline per slide (none on 1.1, 1.4, 2.4), labels next to what they name, whitespace preserved on statement slides.

## Audit flags (expected; for Ruby's judgement)
- Visible words per slide: median 54; the formal slides (2.3 at 67, 3.2 at 87, 3.5 at 94, 3.7 at 75) exceed W09's max of 46. These are equations and the two fill-in tables Ruby asked to keep; the audit also counts subscript runs and symbol legends as words.
- "Declared mechanism/comparison but no picture…": the audit does not recognise native equations or rule-separated grids as visuals (slides 3, 10, 11, 15, 16, 19).
- Slide 9 declared `section` with 16 words: it is the Design Goal statement (two big words plus two lines), kept as Ruby's fill-in blank.
- Narrative "out of order" on slide 14 is the logic-line map returning (intended, W09 19→20 pattern).

## Deviations from the approved design (flagged, not silently changed)
1. 2.3: "Only the value term changes" is carried by the module heading, not a bottom line (no free height on the frozen Idea 01 slide).
2. 1.1: Stein citation shortened to "Stein's group, 2023–2026" to fit one line; the tidying column cites no paper by name.
3. 3.3: the two per-hour penalty zones sit below the axis (the reading bar occupies the space above).
4. 3.5: the "asks about / z_t or θ / a* ∈ {WAIT, MOVE}" note is stacked in three lines.
5. Cover keeps the template title "Homeostasis-at-home"; the deck title is the subtitle (skill rule).
6. 2.4 has no red outline and no closing line; the Idea 01 closing sentence is in the notes.

## Open for Ruby
- Gate A–C subjective review (narrative, storyboard, samples) and the density decision for 3.2 / 3.5 / 3.7.
- The VOI-form criterion on 3.5 presupposes a way to compare the pair (deferred policy rule); keep or revert to words.
- Mac check: Consolas, sketched outlines, Morph on 2→14→23, 5→6→7→8, 19→20.
