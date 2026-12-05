---
name: ruby-research-slides
description: Plans and builds Ruby-style weekly research PowerPoint decks (Homeostasis-at-home, weekly PRPL meetings) narrative-first. It selects the story from a content brief, storyboards dominant scientific visuals, gets 2-3 sample slides reviewed before the full deck, and builds from an editable source-derived template with session colors, Morph, real evidence, two-layer speaker notes, a presentation-quality audit, and a Mentor Lens release gate. Use for any Homeostasis-at-home or weekly meeting deck by Jingru Zhang (Ruby); for these decks it takes precedence over the generic pptx and slide-talk-builder skills and uses pptx only for low-level OOXML mechanics.
---

# Ruby Research Slides v0.3.1

**Select the story. Show the evidence. Explain the mechanism. Let motion guide attention.**

A deck is not a record of everything Ruby knows or did. Optimise for what the advisors understand in the meeting, not for the number of facts, slides or passed checks.

## Precedence

1. Ruby's explicit instructions and her agreed narrative for this deck. A content brief is a knowledge source, not a slide list.
2. This file and `CONTEXT/MENTOR_LENS.md` §C–D.
3. Ruby's approved decks, W09 first ([design language](references/design-language.md)). If this skill conflicts with them, name the discrepancy instead of silently choosing.
4. The generic `pptx` skill, for OOXML mechanics only.

## Paths

| Name | Path |
|---|---|
| `RS` | `.claude/skills/ruby-research-slides` |
| `PPTX` | `.claude/skills/pptx` (Anthropic skill pinned at `c82f95b`; if missing: `bash $RS/scripts/install_pptx_skill.sh`) |
| `PY` | `$PPTX/.venv/bin/python` |
| Drawing + template helpers | `$RS/scripts/draw.py` (native shapes with Ruby defaults; unpack / duplicate / title / media / video / notes / save) |
| Approved examples | `$RS/assets/ruby-examples.pptx`: the template plus 4 slides Ruby approved at Gate C (2026-12-05), as `slide10.xml` spatial comparison, `slide11.xml` information flow on the physical layout, `slide12.xml` GIF crops + big numbers, `slide13.xml` timeline (Morph from 12). Built by `scripts/build_examples.py`; render them before reuse |
| Render | `bash $RS/scripts/render_deck.sh deck.pptx <out_dir>` on prpl-ws-0 (LibreOffice 24.2.7) or Ruby's Mac |
| Deck | `weeks/<week>/slides/YYYYMMDD - Homeostasis <N>.0 - ZJR.pptx` with `<stem>-narrative.md`, `<stem>-storyboard.md`, `<stem>-manifest.json` beside it |

## Workflow: five gates

Default mode is collaborative. **Stop after Gates A, B and C** and wait for Ruby. If Ruby explicitly authorises autonomous generation, still produce every gate's artefact and run every check, then report them together. Automated checks never replace Ruby's review of subjective design.

**Gate A — Narrative and selection.** Read [narrative planning](references/narrative-planning.md). Write `<stem>-narrative.md`:
- audience and what they already know
- beats in order, key findings marked
- what the audience should leave with
- questions for the advisors
- budget (messages, slides, minutes)
- sorting of the material into essential / visible evidence / notes / backup / **omitted** (full table in `<stem>-selection.md`)
- open choices for Ruby

Deliver it, then stop.

**Gate B — Visual storyboard.** Read the [scientific visual grammar](references/scientific-visual-grammar.md), the [design language](references/design-language.md) and the [archetypes](references/archetypes.md). Write `<stem>-storyboard.md` with one row per slide:
- the communication objective
- the dominant visual and its `visual` mechanism
- the essential visible content (labels and numbers only)
- the supporting evidence (file)
- how the slide links to its neighbours

Mark Morph build states as builds, not as new messages. Leave the technical explanation for the notes. Deliver, then stop.

**Gate C — Representative samples.** Build 2–3 slides that pose different visual challenges (for example a behavioural mechanism, an information flow, and an experimental finding). Where a challenge matches an approved example, start from its geometry and vocabulary. Render them and inspect every PNG. Run `audit_deck.py` and compose a side-by-side sheet against W09 renders. Report what is uncertain, then stop.

**Gate D — Full deck.** Build in the visual language Ruby approved at Gate C:
1. Use template editing only (below).
2. Write the notes per [speaker notes](references/speaker-notes.md).
3. Embed media per the [Morph/media/QA guide](references/morph-media-qa.md).

**Gate E — Final QA.** Run all of these:
- the structural gate
- the presentation audit, against the reference profile and the narrative
- the full-resolution render and its visual review checklist
- claim verification against the receipts
- Mentor Lens verdicts 2, 3, 7, 8

Report verified structure separately from unverified playback and subjective quality.

## Building (template editing, never from scratch)

```bash
$PY - <<EOF   # unquoted: the shell expands \$RS, \$PPTX, \$PY
import sys; sys.path.insert(0, "$RS/scripts"); import draw as d
deck = d.Deck("$RS/assets/ruby-template.pptx", "/tmp/unpacked", "$PPTX", "$PY")
parts = ["slide3.xml"]; parts.append(deck.duplicate("slide3.xml", parts[-1]))   # structure first
deck.order(parts)                        # keep/reorder slides (slide1 = cover, slide9 = divider, slide3 = canvas)
deck.set_title(parts[0], "1.3 Where does the resident look first?", d.SESSION["pink"])
deck.add_shapes(parts[0], [d.person("!!resident", 0.6, 2.4), d.text("label", 1.5, 1.3, 9, .4, "...")])
rid = deck.add_media(parts[1], "path/original.gif", "original.gif"); deck.add_shapes(parts[1], [d.pic("!!clip", rid, 0.6, 1.4, 12.1, 5.4)])
deck.add_notes(parts[0], "SAY: ...\n\nSOURCES: ...")
deck.save("deck.pptx")
EOF
```

Template parts: `slide1.xml` cover (replace subtitle and date only), `slide9.xml` session divider, `slide3.xml` canvas with a full-width title. Never use pptxgenjs or python-pptx to generate slides. For a worked example, see `weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/build_samples.py`. That script built the approved examples, and its functions are the reusable vocabulary.

**Reusing an approved example.** Open `$RS/assets/ruby-examples.pptx` with `d.Deck` and keep the example part in `deck.order(...)`. Replace every text, number and medium, then call `deck.adopt_example(part)`. Example slides carry a hidden `EXAMPLE` marker, and the inspector rejects any deck that still has one.

**Video.** `deck.add_video(part, "clip.mp4", "poster.png", "clip.mp4", x, y, w, h)` embeds the original MP4 unchanged, click-to-play, with one video per slide. Choose a poster frame that shows the subject.

## Non-negotiable rules

1. **Narrative before slides.** Every main slide serves a beat of the approved narrative. The omitted list is mandatory.
2. **Omit before splitting.** Work in order: remove, move to notes, consolidate into one visual, move to backup, reveal with Morph, and only then add a slide for a genuinely distinct objective. There is no fixed slide limit. Justify any excess over the reference range (W09: 20 slides, ~14 messages, ~300 native words). More slides are never an achievement.
3. **One communication objective per slide.** Morph build states reveal one mechanism in steps. They are not new messages.
4. **Show the mechanism.** Choose the visual by the relationship to show: space, physical process, time, comparison, information, quantity. Never use text-box-driven design: no panel grids, no paragraphs in boxes, no equal-rectangle flowcharts, no decorative cards.
5. **Two layers.** The visible slide carries the objective, the dominant visual, short labels, the key number and any qualification without which it would mislead. Put such a qualification in a label or the title. Do not add a footer qualifier line (Ruby, 2026-12-05). Routine caveats go in the notes (LIMITS) and are said aloud. Everything else goes in the notes.
6. **Real evidence first.** Never fabricate results, citations, screenshots or media. Embed the original bytes and keep the source resolution and cadence. If a GIF would have to drop frames or resolution, embed the original MP4 instead (Ruby, 2026-12-05). The first frame is what PDFs and posters show, so it must show the subject. Trim to a contiguous run of source instants rather than splicing. Record every conversion and trim (source, settings, speed, temporal compression), then inspect the result.
7. **Media dominates its slide.** A GIF or video owns the content area. A short annotation or an aligned grid is allowed when declared with `media_annotation` and justified.
8. **Morph by default.** 2 s byObject. Declare exceptions as `transition_exception`.
9. **Design tokens.**
   - Consolas body text; Times New Roman cover.
   - `#EBE8DF` background.
   - One session colour per major session. Pastels only for titles and big numbers.
   - Red `C00000` sketched outline as the single focal pointer.
   - **No visible native text under 12 pt** (Ruby, 2026-12-05; none of her decks goes below it). The inspector rejects it. Text inside images is judged at visual review.
10. **Editability.** Native text and shapes. Original media may remain embedded.
11. **Visual QA is mandatory, and compliance is not quality.** A passing inspector or audit never shows that a slide communicates well.
12. **Playback is unverified until Ruby tests it.** Mark Morph, GIF and video playback in Microsoft PowerPoint as not run until she reports.

## Gates and what they show

```bash
python3 -I $RS/scripts/inspect_pptx.py deck.pptx --manifest deck-manifest.json --strict      # structure, tokens, provenance, Lens
$PY $PPTX/scripts/office/validate.py deck.pptx --original $RS/assets/ruby-template.pptx        # OOXML
$PY $PPTX/scripts/slide_text.py deck.pptx | grep -iE "Session title|Finding title|Weekly research topic|YYYY-MM-DD|lorem|TODO|\[insert"   # must print nothing
python3 -I $RS/scripts/audit_deck.py deck.pptx --manifest deck-manifest.json --md deck-audit.md # presentation-quality diagnostics
bash $RS/scripts/render_deck.sh deck.pptx weeks/<week>/slides/render/<stem>/                   # then inspect every PNG
```

- `inspect_pptx.py` (blocking): package, canvas, background, effective fonts, the 12 pt floor, Morph encoding, GIF/video composition and aspect, leftover example markers, title colour vs session, claim labels, `info_source`, narrative beats, Mentor Lens verdicts.
- `audit_deck.py` (diagnostic, never blocking). It measures what the slides actually show and compares it with `references/reference-profile.json`, calibrated on Ruby's decks:
  - visible words (notes excluded), small text, text blocks, prose paragraphs, text panels, labelled boxes
  - media area and GIF frame rate
  - composition class, repeated layouts, duplicated content, build states
  - estimated salient objects vs declared focal points
  - beat placement and budgets

None of these judge legibility, focal hierarchy, scientific truth or visual effectiveness. Those come from the rendered PNGs, the storyboard review and Ruby. The handoff checklist is in the [QA guide](references/morph-media-qa.md).
