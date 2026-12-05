# ruby-research-slides v0.3: W11 draft v1 failure diagnosis, style recovery, evaluation

Written for: Ruby (design review before any W11 rebuild). Status: **v0.3 implemented, Gate C samples rendered, awaiting Ruby's design verdict.** W11 is not rebuilt, and nothing here is REVIEWED.

## 1. Diagnosis of draft v1

Sources:
- the v0.2 skill (tag `ruby-research-slides-v0.2`)
- the v1 build (`slides/draft_v1_build/build_deck.py`, `deck_lib.py`), storyboard, manifest and notes
- the v1 brief (46 KB; summarised by a subagent per the large-file policy)
- Ruby's rejection and the redesign request (session transcript)
- LibreOffice renders of every slide, and `audit_deck.py` (`.claude/skills/ruby-research-slides/evals/real-decks/`)

**Measured** [verified]:
- 52 slides (46 main, 41 messages, 3 dividers)
- 4,178 native visible words plus 243 title words, against W09's 293 + titles
- 101.9 words per message, against at most 20.9 in any approved deck
- 70 text panels, 103 labelled boxes and 30 prose paragraphs, against 0 / 0 / 0 in every approved deck
- 28 % of words under 12 pt (median 12.5 pt, against W09's 18 pt)
- evidence on 14 % of content slides, against at least 88 %
- the "built" beats take 20 of 46 slides; the observation finding first appears at 0.70 of the deck
- G1/G2 GIFs are 10 fps at 1600 px from 30 fps 1080p sources

**What failed, and why**

| | Item | Origin |
|---|---|---|
| Followed | tokens, session colours, 2 s Morph on all slides, template canvas, GIF-hero composition, claim labels / info_source / evidence on every row, science + limitations slides, Lens verdicts, numbers checked against receipts, playback reported as unverified | skill + agent |
| Violated | rule 9 (no panel grids or cards): 70 panels; rule 1 (three focal points): declared 2, but 22 slides show 4–7 salient objects; rule 13 (visual QA): done on the agent's own PIL preview of its shape model (`deck_lib.render_previews`), overflow only, because the LibreOffice host was installed later that evening | agent execution, allowed by weak QA criteria |
| Technically satisfied, purpose missed | "one message per slide" produced 41 messages with no budget. "No total slide limit; add slides to reduce density" produced 46 slides that were still about 100 words each. "GIF owns the slide; explain on the next slide" added S5 and S25. "Storyboard before construction" produced a claims/evidence table with no visual concept, never reviewed. The inspector validated declared `focal_points` and message length, so false declarations passed | **skill specification** |
| Brief-driven | about 20 imperative "Explain/Show" subsections read as a slide list; a single-pass "create the first draft now"; native redraw of 14 figure types with PNG reuse banned; material qualifications kept visible; MP4 → GIF with no frame-rate rule | task prompt |
| Agent's own choices | `deck_lib.box()` defaults to a filled panel; grey provenance footers on every slide; 12.5 pt text; 10 fps conversion; W09 never visually compared, although the skill named it the source | execution |
| Missing in the skill | no narrative or selection stage, no message budget, no review gate before a full build, no visual grammar, QA criteria covering defects only, and a design-tokens note that wrongly called W09 "denser than the rules now permit" | **skill specification** |

**Conclusion** [interpretation]. The dominant cause is the specification. The skill turned "more slides" into the cure for density, gave no stage for choosing content, and accepted self-declared quality. The brief's topic structure and the agent's box-drawing library amplified this. The template's narrow vocabulary was not a cause: every v1 content slide used the title-only canvas, and the boxes came from the build library. Draft v2 (pending review) fixed the density but kept the box vocabulary: 52 labelled boxes, 15 of 23 content slides box-diagram or text, evidence share 0.17.

## 2. Ruby's style (summary; details in `references/design-language.md`)

I rendered and inspected W01–W05, W07 and W09. Recurring principles, with source slides cited in the reference:
- a recap map with a red outline that moves at the end (bookend)
- numbered sections in the titles, rare dividers
- one dominant visual with text on the background and no panels
- real evidence on at least 88 % of slides
- big-number findings (72/32 pt)
- Morph builds with a constant title and off-canvas staging
- the red sketched pointer
- light monospace trees for mechanisms
- a concrete example before abstraction
- aligned comparisons
- engineering framed by a question
- closing with options and next steps
- telegraphic text

Personal choices (stickers, cat, 👉) and superseded ones (header bars) are listed as not to be imitated. Formulation decks (W04, W07) are legitimately denser than progress decks. W09 left out roughly a third of its workstreams.

## 3. v0.3 (changelog in the skill `README.md`)

Gates A–E, stopping after A, B and C. Omit-before-split. Message budget derived from reference decks. Two-layer notes. Visual grammar with anti-patterns. A declared annotated-GIF composition. Media cadence rules. `audit_deck.py`, `draw.py`, inspector v0.3. The v0.2 template is unchanged, and v0.2 is tagged.

## 4. Evaluation

- **Regression:** self_test 50/50; template `--strict` clean; e2e smoke passed; template rebuild byte-identical.
- **A:** reference profile calibrated on 7 decks (caveat: text inside images is not counted, so word references rest on W09).
- **B:** v1 flagged on 6 of 8 known failures, 1 partly (repetition), 1 needs a human (style).
- **C:** `slides/v03_samples/2026-12-05_evalC_w11-gateA-gateB.md` gives 15 messages, about 20 slides with 4 builds, an explicit omitted list, and Ruby's beats in order. It was self-evaluated.
- **D:** 4 samples in `slides/v03_samples/`. Gates are clean apart from intended warnings. Renders are inspected, and `render/compare_w09_vs_samples.png` puts them next to W09.

## 5. Uncertain until Ruby reviews the samples

1. Does the recurring kitchen strip (slides 1, 2 and the proposed bounded-kitchen slide) read as Ruby's visual language, or as a new house style?
2. Native schematics instead of W09's imported figures: right for mechanisms?
3. **Density.** Median 38.5 words per slide, above W09's p95. Some of that is labels W09 kept inside images; some is real. Trim further?
4. The grey qualifier line at the bottom of every sample is a new pattern; W09 used captions only where needed. Keep it, or move qualifiers into labels?
5. In the V1 GIF the first frame (the static export) has no resident at the counter. Keep the source order (current), trim to the instants with the resident, or use a still?
6. Rendering of the PowerPoint sketched outline, Consolas widths, Morph 3 → 4 and the GIF loop on the Mac: not run.

## 6. Decisions for Ruby

1. Approve or adjust the v0.3 gates and the default stop after A, B and C.
2. Verdict on the sample visual language (points 1–5 above).
3. Should "no visible text under 12 pt" (the observed floor) become a stated rule? Should the samples' 14–18 pt labels become the default?
4. **Media.** Allow MP4 embedding when GIF size forces frame-rate loss? Note that W09's own GIFs ran at 8–10 fps; their source rate is unknown.
5. **Template.** Add the approved samples as example layout slides (rebuild with leak scan; v0.2 tag kept)? Recommendation: only after your verdict.
6. **Calibration.** Install tesseract OCR (needs sudo) so text inside images counts? Recommendation: optional; W09 is enough for now.
7. Run Evaluation C independently with a fresh agent that gets only the skill and the brief (subagent policy: your call)?
8. After the above: rebuild W11 with v0.3, starting from Gate A (Evaluation C is a draft for it).

## 7. Ruby's verdict and follow-up (2026-12-05, v0.3.1)

| §6 item | Ruby | Done [verified unless tagged] |
|---|---|---|
| 1 gates | approved | unchanged |
| 2 visual language | strip yes, native schematics yes, do not trim, drop the qualifier line | qualifier lines removed (content already in notes LIMITS; "counts = captures with the resident present" added to EXPERIMENT); verdict recorded in `references/design-language.md` |
| 2 GIF first frame | trim | V1 GIF = moments 1–6 (6 × 3 s, 1920×1080, 0 px > 40 vs source stills); crop bottom 1063 → 1061 px to drop footer text; slides 3–4 re-rendered, resident visible in the first frame |
| 3 12 pt floor | yes | inspector error on visible native text < 12 pt (audit's size inheritance; off-canvas exempt): 0 slides in all 7 approved decks and v2, 40 slides in v1 |
| 4 MP4 | yes | `draw.Deck.add_video` (python-pptx `add_movie` structure, original bytes, poster, click-to-play); inspector: video = animated evidence, poster aspect, timing node; test deck `slides/v03_samples/2026-12-05_v03-video-embed-test.pptx` validates and renders its poster. **Playback not run** |
| 5 template examples | yes | `assets/ruby-examples.pptx` = template + the 4 approved slides, deterministic `build_examples.py`, `EXAMPLE` marker rejected by the inspector; base template byte-identical (`a66c3b38…`) |
| 6 OCR | no | not installed |
| 7 independent Eval C | yes | fresh agent: 18 messages / 23 main slides / 4 builds / 8 backup, omitted list (21), beats in order, no panels. But it grows past W09 (+4 messages, ~455 words), and its gate document is 47 KB instead of one page; contaminated by sample-family names in `archetypes.md`. 7 of 10 ambiguities it found are fixed; 3 are open for Ruby. See `evals/real-decks/README.md` §C |
| 8 W11 rebuild | not yet | not started |

Regression: self_test 60/60 checks; template `--strict` 0/0; e2e smoke passed; template rebuild from W09 byte-identical; examples rebuild byte-identical; samples inspector 0 errors, `validate.py` passed. Microsoft PowerPoint (Mac): Morph, GIF and video playback, sketched outline, Consolas: **not run**.
