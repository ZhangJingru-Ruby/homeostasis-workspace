---
name: ruby-research-slides
description: Creates or edits Ruby-style weekly research PowerPoint decks (Homeostasis-at-home, weekly PRPL meetings) from an editable source-derived template, with sparse evidence-led slides, session colors, Morph, and a Mentor Lens release gate. Use for any Homeostasis-at-home or weekly meeting deck by Jingru Zhang (Ruby); for these decks it takes precedence over the generic pptx and slide-talk-builder skills and uses pptx only for low-level OOXML mechanics.
---

# Ruby Research Slides v0.2

More slides, fewer distractions. Show the evidence. Let motion guide attention.

Precedence: the rules below and `CONTEXT/MENTOR_LENS.md` override the design advice of the generic `pptx` skill and of `slide-talk-builder`. Use `pptx` only for OOXML mechanics (duplicate, clean, validate, extract text).

## Paths

| Name | Path |
|---|---|
| `RS` | `.claude/skills/ruby-research-slides` |
| `PPTX` | `.claude/skills/pptx` — Anthropic skill pinned at `c82f95b`; if missing: `bash $RS/scripts/install_pptx_skill.sh` |
| `PY` | `$PPTX/.venv/bin/python` (python-pptx, lxml, defusedxml, Pillow) |
| Render | `bash $RS/scripts/render_deck.sh deck.pptx <out_dir>` on a render host: prpl-ws-0 (apt `libreoffice-impress` 24.2.7; on a host without sudo, `bash $RS/scripts/install_render_host.sh`) or Ruby's Mac (PowerPoint) |
| Deck | `weeks/<current week>/slides/YYYYMMDD - Homeostasis <N>.0 - ZJR.pptx` (meeting date; N = week number), with `<stem>-manifest.json` and `<stem>-storyboard.md` beside it |

## Workflow

1. Read [design tokens](references/design-tokens.md), [archetypes](references/archetypes.md), and `CONTEXT/MENTOR_LENS.md` §C–D ("Before presentation freeze"). Gather weekly notes, original figures/GIFs, measurements, and their provenance.
2. Storyboard before construction: one row per slide with the manifest fields from the [QA guide](references/morph-media-qa.md) (message, session and color, archetype/role, focal points, evidence, `claim_status`, `info_source`, Morph continuity). Include at least one science-thread slide and one limitations or next-step slide. A claim without evidence is a hypothesis or plan, and the slide says so visibly.
3. Build by **template editing**, never from scratch. Do all structural work (duplicate, reorder, delete) before editing content:
   ```bash
   $PY -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall('unpacked')" $RS/assets/ruby-template.pptx
   $PY $PPTX/scripts/add_slide.py unpacked/ slide3.xml --after slide3.xml   # prints the new slide part
   # reorder/delete: edit <p:sldIdLst> in unpacked/ppt/presentation.xml, then
   $PY $PPTX/scripts/clean.py unpacked/
   # edit unpacked/ppt/slides/slideN.xml (exact string edits or defusedxml.minidom; never round-trip through ElementTree)
   (cd unpacked && rm -f ../deck.pptx && zip -qXrDy ../deck.pptx .)
   ```
   Template parts: `slide1.xml` cover (replace subtitle and date only), `slide9.xml` session divider, `slide3.xml` finding canvas with a full-width title. Do not generate slides with pptxgenjs or python-pptx: python-pptx cannot duplicate slides and `text_frame.text = ...` drops run formatting. Consult `$PPTX/SKILL.md` only for its sections "Editing existing decks and templates" and "QA".
4. Content: native editable text, shapes, and charts where practical. Embed the original image/GIF bytes as `p:pic` with a slide relationship (`Default Extension="gif"` already exists in the template's content types); never redraw experimental evidence or invent results. Give every session title run an explicit `<a:srgbClr>` from the palette. For a Morph pair, duplicate the previous slide and move or resize the same named objects.
5. Static release gate on the workstation; all three must pass:
   ```bash
   python3 -I $RS/scripts/inspect_pptx.py deck.pptx --manifest deck-manifest.json --strict
   $PY $PPTX/scripts/office/validate.py deck.pptx --original $RS/assets/ruby-template.pptx
   $PY $PPTX/scripts/slide_text.py deck.pptx | grep -iE "Session title|Finding title|Weekly research topic|YYYY-MM-DD|lorem|TODO|\[insert"   # must print nothing
   ```
6. Render on prpl-ws-0: `bash $RS/scripts/render_deck.sh deck.pptx weeks/<week>/slides/render/<stem>/`, then open every `slide-N.png` at full resolution with fresh eyes and check overflow first, then overlap, crop, and contrast. Fix, then rerun steps 5–6. The receipt records the font substitution: Consolas becomes DejaVu Sans Mono, about 9.5% wider. Text that fits here fits in PowerPoint, but line breaks and heights are approximate.
7. Exact typography and Morph/GIF playback happen in Microsoft PowerPoint on Ruby's Mac, using the Slide Show checklist in the [QA guide](references/morph-media-qa.md). Until Ruby reports back, mark them **not run**.
8. Handoff:
   - the check table from the QA guide (passed / failed / not run);
   - the render receipt;
   - every unresolved inspector warning;
   - the Mentor Lens verdicts for lenses 2, 3, 7, and 8;
   - unless Ruby has reported the Slide Show result, the sentence `Morph and GIF playback were not verified in Microsoft PowerPoint.`

## Non-negotiable rules

1. **Three focal points maximum per slide.** Split any slide that exceeds the budget.
2. **One core message per slide.** Separate unrelated findings.
3. **GIF owns the content area.** Only a short title may share the slide; put the explanation on the following slide.
4. **Morph by default.** 2-second byObject Morph, as in the source. Declare any exception as `transition_exception` with a reason.
5. **Consolas for body text.** Change it only for a reason declared as `font_exception`.
6. **Times New Roman on the cover.** Reuse the source cover composition.
7. **Fixed `#EBE8DF` background** throughout the deck.
8. **A different color for each major session.** Subsections inherit their parent session color.
9. **No generic corporate cards.** Avoid purposeless shadows, icons, gradients, and panel grids.
10. **No total slide limit.** Add slides to reduce density.
11. **Real experimental material first.** Never generate or fabricate research evidence, results, citations, or screenshots.
12. **Editability first.** Keep text and drawn elements native; original GIFs and experimental media may remain embedded media.
13. **Visual QA is mandatory.** A successfully written PPTX is not sufficient.
14. **Verify Morph and GIF playback in PowerPoint.** Mark playback unverified until Ruby has tested it there.

## What the gate shows

`inspect_pptx.py` checks package integrity, canvas, backgrounds, effective fonts per text run, Morph encoding, GIF-hero composition and aspect ratio, rendered title color against the declared session color, claim labels, and the deck-level Mentor Lens declarations. It cannot judge scientific truth, focal grouping, legibility, or animation quality; those stay with the storyboard review, the rendered PNGs, and Ruby's Slide Show check.
