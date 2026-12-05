# v0.1 validation record

Date: 2026-12-05 (Asia/Shanghai)

| Check | Result |
|---|---|
| Original PPTX ZIP/XML and relationship inspection | Passed: 20 slide parts, 20 source-style 2-second Morph definitions, 3 embedded GIF files, 16:9 canvas, `#EBE8DF` master background, Times New Roman cover, Consolas body |
| Source-derived template | Passed: 3 slides in cover/section/finding order; editable source cover; no media or notes slides; no experimental text found in XML scan |
| Template static inspector | Passed: zero errors or warnings |
| Inspector damage tests | Passed: detects changed Morph duration, changed master background, over-budget focal count, and reused major-session color |
| Template opening and static visual QA | Passed: LibreOffice exported all 3 slides to PDF; full-slide renders inspected for composition, legibility, overlap, and cropping |
| Claude Code installation | Not run; package only |
| Official Anthropic PPTX schema validator | Not run; its code is not bundled here |
| Microsoft PowerPoint Morph/GIF playback | Not run; no PowerPoint slide-show test was performed |

LibreOffice substituted for the unavailable Consolas font in the QA render. The PPTX XML explicitly names Consolas. Font appearance, Morph interpolation, and GIF playback require verification in Microsoft PowerPoint on the target system before a research deck is presented.
