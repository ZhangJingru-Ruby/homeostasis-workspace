# Morph, media, manifest and QA

## Morph

- Create a Morph pair by duplicating the preceding slide (`Deck.duplicate` / `add_slide.py`). Keep the same native objects and shape names, and move, resize or recolour them instead of rebuilding them. Never rasterise a whole slide.
- Morph matches objects by identity. To pair objects that were not duplicated, give both the same name starting with `!!`. The inspector reports shared names per slide and warns when a `morph` slide shares none with its predecessor.
- **Build states** reveal one mechanism in steps. Keep the title, add or move one thing per state (W09 13–17), and declare `role: morph`, `build_of: <n>`. Stage incoming objects off-canvas so they slide in (W09 19). The audit excludes off-canvas and hidden objects from visible text.
- The source encodes `<p159:morph option="byObject"/>` inside `mc:AlternateContent`, with `p14:dur="2000"` and a fade fallback. Every template slide carries it, and duplicates inherit it. A deliberate exception needs `transition_exception`.
- Static inspection proves only the encoding and the continuity candidates. Only a PowerPoint Slide Show shows the interpolation.

## Media

**Real evidence.** Embed original GIF or image bytes (`Deck.add_media` + `draw.pic`), with the source path and SHA-256 under `evidence`. Never redraw experimental evidence or present a simulator-truth overlay as perception.

**Conversion keeps resolution and cadence.**
1. Use verified original media when it exists.
2. When a video must become a GIF, keep the source resolution and frame cadence where practical. For a long clip, trim first to the scientifically relevant segment.
3. If a GIF at the source rate and resolution is impractical, **embed the original MP4** (`draw.Deck.add_video`, Ruby 2026-12-05). It is embedded unchanged, click-to-play, one video per slide, with a poster frame that shows the subject. Its playback needs the Mac check. Reduce the frame rate only if Ruby asks for it, and then say so in the notes.
4. Never drop 30 fps simulation to 10 fps by default: rejected W11 v1 did exactly this for two clips.

**Record and inspect every conversion.** Write a `PROVENANCE.json` beside the media with:
- source path, source sha256, ffprobe of the source
- the segment used
- the exact command
- output resolution, frame count, per-frame delay and loop length
- playback speed, any temporal compression in the source, and event order (unchanged)

Then inspect the converted frames (contact sheet or full-size frames). Static renders never show playback quality, so say so.

**First frame and trims.** PDF exports and posters show only the first frame, so it must show the subject. To get there, trim to a contiguous run of source instants and keep source order. Do not splice around a gap. Record the dropped instants in `PROVENANCE.json` (`trim`). For example, the W11 V1 GIF was trimmed to moments 1–6 of 0–9, where the resident is at the counter.

**Slideshow sources.** Some sources are slideshows (V1 in W11: 10 stills held 3 s each). Verify that by frame differencing and convert them at the source hold time, not at a video frame rate.

**Cropping.** Prefer non-destructive `srcRect` crops, which stay editable in PowerPoint, over cutting the media. The inspector warns on every crop so a reviewer confirms nothing relevant is lost.

**GIF composition.** By default one GIF owns the content area and shares the slide only with a short title. A declared `media_annotation` (a one-line justification) also allows:
- an aligned grid of GIFs
- a caption
- per-panel numbers or labels
- arrows and the red outline

It does not allow tables, embedded chart objects or other pictures. Native drawn shapes (an axis, ticks, a timeline) count as annotation: a build state may shrink the GIF and add such a drawing (W09 6→7; approved example `slide13.xml`). The inspector warns above 40 annotation words (Ruby approved Gate C samples carrying up to 40), or when GIFs cover under 35 % of the canvas. W09 8 (2×3 GIF grid + one caption) and W09 7 (figure + two annotations) are the source patterns.

**Task-specific restrictions.** A deck request may forbid reusing previously generated PNG figures (W11 did). Follow it for that deck. It is not a permanent rule unless Ruby approves it as one.

## Manifest (v0.3)

Save `<deck stem>-manifest.json` beside the deck. The inspector checks it against the slides, and the audit uses it to compare the slides with the narrative.

```json
{
  "narrative": {"main_slide_budget": 20,
                "beats": [{"id": "recap", "slide_budget": 1}, {"id": "finding-x", "slide_budget": 2, "key": true}]},
  "slides": [
    {"number": 1, "role": "cover", "message": "Weekly research topic", "focal_points": 1},
    {"number": 2, "role": "recap", "visual": "map", "beat": "recap", "session": "built", "session_color": "F49BA1",
     "message": "Last week closed the perception loop; this week the human loop", "focal_points": 1},
    {"number": 3, "role": "gif", "visual": "demo", "beat": "finding-x", "session": "found", "session_color": "A8C4DA",
     "message": "Robot re-identifies the moved mug", "focal_points": 1, "claim_status": "verified",
     "info_source": ["real observation"], "media_annotation": "one caption names the replay",
     "evidence": ["weeks/<week>/experiments/<run>/demo.gif sha256:<hash>"]},
    {"number": 4, "role": "morph", "build_of": 3, "visual": "build", "beat": "finding-x", "session": "found",
     "session_color": "A8C4DA", "message": "Same clip, with the identity result", "focal_points": 2,
     "claim_status": "verified", "info_source": ["real observation"], "evidence": ["…/summary.csv"]},
    {"number": 5, "role": "next", "backup": false, "session": "next", "session_color": "A9D18E",
     "message": "Which resident behaviours make tidying worth interrupting?", "focal_points": 1}
  ],
  "mentor_lens": {"2": {"verdict": "PASS", "note": "…"}, "3": {"verdict": "NA", "note": "…"},
                  "7": {"verdict": "PASS", "note": "slide 5"}, "8": {"verdict": "CONCERN", "note": "…"}}
}
```

| Field | Applies to | Rule |
|---|---|---|
| `number`, `role`, `message`, `focal_points` | every row | as in v0.2. Roles are listed in [archetypes](archetypes.md). The message is one sentence; a warning flags more than one sentence or > 160 characters. `focal_points` is an integer 0–3, human-declared and cross-checked by the audit |
| `visual` | optional | one mechanism from the [visual grammar](scientific-visual-grammar.md); unknown values are warned |
| `beat` | optional | id of a `narrative.beats` entry; unknown ids are warned |
| `backup` | optional | `true` from the first backup slide on |
| `build_of` | optional | number of an earlier slide this state builds on |
| `media_annotation` | `gif` rows | one-line justification for annotation or a grid next to the GIF |
| `session`, `session_color`, `subsection`, `title_shape` | as in v0.2 | one colour per major session; the rendered title colour must match ±2 per channel |
| `claim_status`, `info_source`, `evidence` | finding, mechanism, evidence, gif, comparison | `verified` needs evidence; the two unproven statuses need a visible label; `info_source` uses the Lens 2 categories |
| `transition_exception`, `font_exception` | optional | reason; downgrades the error to a warning |
| `narrative` | deck, optional | `beats` (unique `id`, optional `slide_budget`, `key`), `main_slide_budget` |
| `scope` | deck, optional | `"sample"` for Gate C decks: science/limitations requirements become warnings |
| `mentor_lens` | deck, required | verdicts for lenses 2, 3, 7, 8. A BLOCKER fails the gate; a CONCERN becomes a handoff warning |

## Presentation audit (`audit_deck.py`)

Diagnostics only, never a gate:

```bash
python3 -I $RS/scripts/audit_deck.py deck.pptx --manifest deck-manifest.json --md deck-audit.md [--json deck-audit.json]
python3 -I $RS/scripts/audit_deck.py old-deck.pptx --manifest old-manifest.json --narrative overlay.json   # check an existing deck against an approved narrative
python3 -I $RS/scripts/audit_deck.py --calibrate <approved decks…> --out references/reference-profile.json
```

- **Per slide:**
  - visible words (notes, hidden and off-canvas text excluded) and words under 12 pt
  - text blocks and the longest block
  - prose paragraphs (≥ 20 words, not code/maths/ASCII diagrams)
  - text panels (filled or outlined shapes with ≥ 6 words) and labelled boxes (< 6 words)
  - big numbers, media area, GIF size / frames / fps / loop length
  - composition class, estimated salient objects
  - repeated layouts, overlapping content
  - declared vs actual role and focal points
- **Per deck:**
  - slides, messages, build states, dividers, backup
  - visible words per main slide and per message
  - share of evidence slides, position of the first evidence slide, composition mix
  - GIF loop seconds, notes words
  - attention per beat or session
  - beat order, missing beats, budgets and key-finding positions
- **Reference flags.**
  - A slide gets "above reference p95" or "beyond reference max", compared per measure with slides of Ruby's approved decks that have native text.
  - A deck is flagged when a total exceeds every reference deck.
  - Text pasted as images in older decks is not counted, so word references rest mostly on W09. Treat flags as prompts for review, never as limits.

## Visual review checklist (every rendered PNG at full size)

1. **Overflow, overlap, crop, contrast.** Fix any defect.
2. **Dominant focal point.** Within 2 seconds, can you tell what to look at? Is the red outline on the thing that matters?
3. **Visual effectiveness.** Does the visual show the relationship (where, when, what changes, who knows what), or is it text arranged in shapes?
4. **Spatial and temporal truth.** Are the order of regions, the time scale and the paths consistent with the configs and receipts?
5. **Hierarchy and readability.** Title, then dominant visual, then labels. Labels sit next to what they name. Nothing is under 12 pt: the inspector enforces this for native text, but text inside images (GIF labels, thumbnails) needs your eye.
10. **First frame.** In the PDF or poster, does each GIF or video show its subject?
6. **Whitespace.** Is there empty space, and does each element earn its area?
7. **Comparison consistency.** Do aligned conditions share one composition, with the varied element in the same place?
8. **Narrative transitions.** Does this slide follow from the previous one, and do its Morph pairs change only what should change?
9. **Against W09.** Put a side-by-side sheet of these renders next to W09 renders. Would Ruby recognise the deck as hers?

## Render on prpl-ws-0 (LibreOffice)

`bash scripts/render_deck.sh deck.pptx weeks/<week>/slides/render/<deck stem>/ [dpi]` writes the PDF, `slide-N.png` and `render-receipt.txt` (deck hash, renderer, embedded fonts).
- Times New Roman renders as Liberation Serif (metric-compatible).
- Consolas renders as DejaVu Sans Mono (0.602 em vs ~0.550 em), so text that fits here fits in PowerPoint, but wraps and line heights are approximate.
- Not shown: Morph interpolation, GIF animation (a PDF shows the first frame), and PowerPoint's sketched-line style (LibreOffice draws a plain outline).

## Render and playback on Ruby's Mac

1. Open in Microsoft PowerPoint for Mac and record the PowerPoint and macOS versions. A repair prompt is a failure.
2. Confirm Consolas and Times New Roman (no substitution), and that the sketched red outline is rendered.
3. Export every slide as PNG into the render folder. Inspect each at full size, or hand them back.
4. Slide Show, each Morph pair: the intended objects move smoothly over about 2 s, and unrelated objects do not jump.
5. Slide Show, each GIF: watch a full loop. Check the first, middle and final states, the timing against the source, and the crop.
6. Report pass or fail per item with slide numbers.

## Required handoff checks

| Check | Evidence | Automated? |
|---|---|---|
| Package, fonts, background, Morph and GIF encoding, session colours, claim labels, Lens declarations | `inspect_pptx.py --strict`, `validate.py --original` | yes |
| Leftover template text | `slide_text.py` grep | yes |
| Visible burden, panels, composition, media cadence, narrative placement vs reference and plan | `audit_deck.py` (diagnostic) | yes, interpreted by a human |
| Gate A narrative and selection; Gate B storyboard; Gate C samples | Ruby's review | no |
| Claims and provenance | storyboard / notes against receipts and media | no |
| Visual review checklist 1–9 | full-resolution PNGs + W09 comparison sheet | no |
| Exact typography; Morph motion; GIF loop | Ruby's Mac | no |

Report each check as **passed**, **failed** or **not run**. Unless Ruby has reported the Slide Show result, state: `Morph and GIF playback were not verified in Microsoft PowerPoint.`
