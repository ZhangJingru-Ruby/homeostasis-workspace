---
name: ruby-research-slides
description: Creates or edits Ruby-style weekly research PowerPoint decks with an editable source-derived template, sparse evidence-led slides, section colors, and Morph. Use when preparing Jingru Zhang's Homeostasis-at-home research slides or adapting that presentation style.
---

# Ruby Research Slides v0.1

More slides, fewer distractions. Show the evidence. Let motion guide attention.

## Start

1. Read [design tokens](references/design-tokens.md) and [slide archetypes](references/archetypes.md). Use `assets/ruby-template.pptx` as the starting point; duplicate its blank section and finding slides before adding content. Keep the cover composition and replace its editable subtitle/date only.
2. Read the official [Anthropic PPTX skill](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) for general OOXML and rendering mechanics. Its generic layout suggestions do not override the rules below. If its tools are unavailable, use equivalent PPTX methods and report the substitution.
3. Gather weekly notes, source figures, clips, measurements, and provenance. Draft a storyboard before slide construction: one message, at most three visual focal points, evidence source, archetype, session color, and intended Morph continuity for each slide.
4. Build with native editable PowerPoint text/shapes/charts where practical. Reuse the original image/GIF as media; never redraw experimental evidence as an invented result. Use the [Morph and media guide](references/morph-media-qa.md) when motion or GIFs appear.
5. Run the validator, render every slide, inspect the full-resolution render, fix visible problems, then perform the PowerPoint playback checklist. Report each check as passed, failed, or not run. Do not claim playback was verified from OOXML or LibreOffice alone.

## Non-negotiable rules

1. **Three focal points maximum per slide.** Split any slide that exceeds the budget.
2. **One core message per slide.** Separate unrelated findings.
3. **GIF owns the content area.** Put the explanation on a following slide; a short title may remain.
4. **Morph by default.** Preserve object continuity and use the source's 2-second transition unless a specific slide needs another treatment.
5. **Consolas for body text.** Change it only for a documented reason.
6. **Times New Roman on the cover.** Reuse the source cover composition.
7. **Fixed `#EBE8DF` background** throughout the deck.
8. **A different color for each major session.** Subsections inherit their parent session color.
9. **No generic corporate cards.** Avoid purposeless shadows, icons, gradients, and panel grids.
10. **No total slide limit.** Add slides to reduce density.
11. **Real experimental material first.** Never generate or fabricate research evidence, results, citations, or screenshots.
12. **Editability first.** Keep text and drawn elements native; original GIFs and experimental media may remain embedded media.
13. **Visual QA is mandatory.** A successfully written PPTX is not sufficient.
14. **Verify Morph and GIF playback in PowerPoint.** Explicitly mark playback unverified until actually tested there.

## Release gate

Run `python3 scripts/inspect_pptx.py deck.pptx --manifest deck-manifest.json --strict` using the manifest format in [QA guide](references/morph-media-qa.md). Use the official PPTX skill's schema validator when available, with `--original assets/ruby-template.pptx` for template-derived decks. Inspect slide renders at presentation size. Record any unresolved exceptions and the playback status in the handoff. The local utility checks structure and declarations; it cannot judge scientific truth, focal grouping, text legibility, or animation quality.
