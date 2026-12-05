# Morph, media, and QA

## Morph

- Create a Morph pair by duplicating the preceding slide (`add_slide.py`). Keep the same native objects and shape names; move, resize, or recolor them instead of rebuilding them. Do not rasterize the whole slide.
- Morph matches objects by identity across the two slides. To pair objects that were not duplicated, give both the same name starting with `!!` (PowerPoint's Morph naming convention). The inspector reports `shared_names_with_previous` per slide and warns when a `morph` slide shares no names with the previous one.
- The source encodes `<p159:morph option="byObject"/>` inside `mc:AlternateContent`, with `p14:dur="2000"` and a fade fallback. The template carries this on every slide, and duplicates inherit it. A slide that deliberately differs needs `transition_exception` in the manifest.
- Static inspection proves only the encoding and continuity candidates. Only a PowerPoint Slide Show shows the interpolation.

## GIF and media

- Embed the original GIF bytes. A still screenshot is not a substitute. Record source path and SHA-256 under `evidence`.
- Mechanics: add a `p:pic` whose `a:blip r:embed` points to a slide relationship of type `.../relationships/image` targeting `../media/<name>.gif`. The template's `[Content_Types].xml` already has `Default Extension="gif"`.
- The GIF slide has one brief title and one large GIF; interpretation goes on the next slide. Set `a:ext` to the GIF's own aspect ratio. The inspector rejects more than 2% distortion, rejects any additional object (table, chart, shape, group, second text box), warns when the GIF covers under 35% of the canvas, and warns on `srcRect` cropping.

## Manifest (v0.2)

Save `<deck stem>-manifest.json` beside each delivered deck. It declares what OOXML cannot show; the inspector checks it against the slides.

```json
{
  "slides": [
    {"number": 1, "role": "cover", "message": "Weekly research topic", "focal_points": 1},
    {"number": 2, "role": "section", "session": "perception", "session_color": "F49BA1",
     "message": "Perception", "focal_points": 1},
    {"number": 3, "role": "finding", "session": "perception", "subsection": "detector", "session_color": "F49BA1",
     "message": "Detector error fell from X to Y on the held-out split", "focal_points": 2,
     "claim_status": "verified", "info_source": ["real observation"],
     "evidence": ["weeks/<week>/experiments/<run>/summary.csv"]},
    {"number": 4, "role": "gif", "session": "perception", "session_color": "F49BA1",
     "message": "Robot re-identifies the moved mug", "focal_points": 1,
     "claim_status": "verified", "info_source": ["real observation"],
     "evidence": ["weeks/<week>/experiments/<run>/demo.gif sha256:<hash>"]},
    {"number": 5, "role": "science", "session": "outlook", "session_color": "A8C4DA",
     "message": "Which resident behaviors make tidying worth interrupting?", "focal_points": 1},
    {"number": 6, "role": "limitations", "session": "outlook", "session_color": "A8C4DA",
     "message": "Identity tracking is detected-only under full occlusion", "focal_points": 2}
  ],
  "mentor_lens": {
    "2": {"verdict": "PASS", "note": "every figure labelled by information source"},
    "3": {"verdict": "NA", "note": "no planning-world claims this week"},
    "7": {"verdict": "PASS", "note": "slide 5"},
    "8": {"verdict": "CONCERN", "note": "slide 6 next step lacks a cost estimate"}
  }
}
```

| Field | Applies to | Rule |
|---|---|---|
| `number` | every row | 1-based, equals deck order |
| `role` | every row | one of the roles in [archetypes](archetypes.md) |
| `message` | every row | one sentence; a warning flags multi-sentence or > 160 characters (Lens 8) |
| `focal_points` | every row | integer 0–3, human-assessed |
| `session`, `session_color` | non-cover rows (warning if absent) | `session` is the *major* session; `RRGGBB`; one color per session, never shared between sessions; the rendered title color must match within ±2 per channel |
| `subsection` | optional | needs `session`; inherits its color; one parent only |
| `title_shape` | optional | title shape name, when the heuristic (title placeholder, else topmost text ≥ 28 pt) picks the wrong shape |
| `claim_status` | finding / evidence / comparison / gif | `verified`, `interpretation`, `hypothesis`, `missing evidence`; `verified` needs `evidence`; the last two need a visible label on the slide |
| `info_source` | finding / evidence / comparison / gif | Lens 2: `real observation`, `estimated belief`, `declared prior`, `simulator truth` (string or list) |
| `evidence` | required for gif and verified; warning otherwise | traceable paths/URLs; add a hash for media |
| `transition_exception` | optional | reason; downgrades a missing or different Morph to a warning |
| `font_exception` | optional | reason; downgrades non-Consolas (non-Times-New-Roman on the cover) text on that slide to a warning |
| `mentor_lens` | deck, required | verdicts for lenses 2, 3, 7, 8 (`PASS`, `CONCERN`, `BLOCKER`, `NA`); a BLOCKER fails the gate, a CONCERN becomes a warning for the handoff |

Deck-level: at least one `science` row and at least one `limitations` or `next` row.

Inspector approximations: inherited fonts resolve through shape list styles, master title/body styles, presentation defaults, and the theme, but not through layout-placeholder overrides; colors resolve `srgbClr`, `schemeClr`, and `sysClr` with `lumMod`/`lumOff`, and any other transform is reported as unresolved.

## Render on prpl-ws-0 (LibreOffice)

`bash scripts/render_deck.sh deck.pptx weeks/<week>/slides/render/<deck stem>/` writes the PDF, `slide-N.png` at 150 dpi, and `render-receipt.txt` (deck hash, renderer version, embedded fonts). Inspect every PNG at full size.

Fidelity:

- **Cover:** Times New Roman → Liberation Serif, which matches its metrics.
- **Body:** Consolas → DejaVu Sans Mono, 0.602 em vs about 0.550 em per character. Text that fits here fits in PowerPoint, but wrap points and line heights differ.
- **Not shown:** Morph and GIF animation; a PDF shows one static frame.

A failure here is real; a pass leaves exact typography to the Mac.

## Render and playback on Ruby's Mac

1. Open the deck in Microsoft PowerPoint for Mac; record PowerPoint and macOS versions. A repair prompt is a failure.
2. Confirm the body text renders in Consolas and the cover in Times New Roman (no substitution).
3. Export every slide as PNG into `weeks/<week>/slides/render/<deck stem>/`; inspect each at full size for overflow, overlap, crop, and contrast, or hand the folder back for inspection.
4. Slide Show, each Morph pair: the intended objects move smoothly over about 2 s, unrelated objects do not jump, text stays readable.
5. Slide Show, each GIF slide: wait through a full loop; check first, middle, and final states, scale, crop, and timing.
6. Report pass/fail per item with slide numbers.

## Required handoff checks

| Check | Evidence | Automated? |
|---|---|---|
| Package, fonts, background, Morph and GIF encoding, session colors | `inspect_pptx.py --strict` and `validate.py --original` | yes |
| Leftover template text | `slide_text.py` grep | yes |
| Claims and source provenance | storyboard against raw data and media | no |
| One message and three focal points | slide-by-slide review | no |
| Mentor Lens 2, 3, 7, 8 | manifest verdicts (presence and no BLOCKER enforced) | partly |
| Text fit, crop, contrast, overlap | `render_deck.sh` PNGs + receipt on prpl-ws-0 (conservative width); Mac PNGs for exact typography | no |
| Morph motion and GIF loop | Microsoft PowerPoint Slide Show on the Mac | no |

Report each check as **passed**, **failed**, or **not run**. If playback has not been tested, state: `Morph and GIF playback were not verified in Microsoft PowerPoint.`
