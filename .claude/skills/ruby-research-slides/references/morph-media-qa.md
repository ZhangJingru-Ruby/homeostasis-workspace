# Morph, media, and QA

## Morph

- Duplicate the preceding slide to create a Morph pair. Keep the same native objects and stable shape names/IDs when possible; move, resize, or change emphasis instead of rebuilding them. Do not rasterize the whole slide.
- The original deck encodes `<p159:morph option="byObject"/>` inside `mc:AlternateContent`, with `p14:dur="2000"` and a fade fallback. Preserve or create this structure. Other viewers may use the fallback.
- Static inspection can confirm the transition XML, timing, and object continuity candidates. Only a PowerPoint slide show can establish the actual visual interpolation.
- Preview each adjacent pair in PowerPoint Slide Show. Check that the intended object moves smoothly, unrelated objects do not jump, the transition lasts about 2 seconds, and text remains readable.

## GIF and media

- Embed the original GIF bytes. A still screenshot is not a substitute. Track its source and hash.
- The GIF slide has one brief title and one large GIF in the content area. Move interpretation, labels, and conclusions to the next slide. Preserve aspect ratio and avoid cropping scientifically relevant frames.
- In PowerPoint Slide Show, wait for the loop and inspect the first, middle, and final visible states. Confirm playback, scale, cropping, and timing. PDF and LibreOffice previews prove only static appearance.

## Manifest

Save a JSON file beside each delivered deck. The validator uses it for declarations that OOXML cannot infer:

```json
{
  "slides": [
    {"number": 1, "role": "cover", "message": "Weekly research topic", "focal_points": 1},
    {"number": 2, "role": "section", "session": "perception", "session_color": "F49BA1", "message": "Perception", "focal_points": 1},
    {"number": 3, "role": "finding", "session": "perception", "session_color": "F49BA1", "message": "Detector error improved", "focal_points": 2, "evidence": ["raw/experiment-01.csv"]}
  ]
}
```

`role` may be `cover`, `section`, `finding`, `evidence`, `gif`, `comparison`, `morph`, or `next`. Different major session names must have different `session_color` values; repeated slides within a session must keep the same value. `message` is one concise sentence or label. `evidence` lists traceable files/URLs for empirical claims. `focal_points` is a human-assessed count, checked for the limit. For a GIF slide, set `role: "gif"` and supply its original media source under `evidence`.

## Required handoff checks

| Check | Evidence | Can be automated? |
|---|---|---|
| Package/relationships/font/background/Morph/GIF encoding | `inspect_pptx.py` report and official PPTX validator | partly |
| Claims and source provenance | storyboard against raw data and media | no |
| One message and three focal points | slide-by-slide visual review | no |
| Text fit, crop, contrast, overlap | full-resolution render of every slide | no |
| Morph motion and GIF loop | actual Microsoft PowerPoint Slide Show | no |

Report each check as **passed**, **failed**, or **not run**. If PowerPoint is unavailable, say: `Morph and GIF playback were not verified in Microsoft PowerPoint.`
