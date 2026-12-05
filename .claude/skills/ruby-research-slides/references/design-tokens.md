# Design tokens and provenance

Source: `weeks/W09_2026-11-23_perception-integration/slides/20261123 - Homeostasis 9.0- ZJR.pptx` (20 slides; SHA-256 in `assets/provenance.json`). `scripts/build_template.py` rebuilds the bundled template byte-for-byte from it. The template keeps the editable cover, one session divider, one finding canvas, the source slide master, and the Morph encoding. It contains no experimental media, notes, thumbnail, or text from dropped slides; a build-time leak scan enforces this.

| Token | Value | Source observation |
|---|---|---|
| Canvas | 13.333 × 7.5 in, 16:9 | `p:sldSz` 12192000 × 6858000 EMU |
| Background | `#EBE8DF` | slide master solid fill |
| Cover font | Times New Roman | slide 1 explicit runs |
| Body font | Consolas | slides 2–20 explicit runs. The source theme fonts were 等线; the template theme now uses Consolas, so unformatted text inherits it |
| Title | 36 pt bold | source title runs |
| Morph | byObject, 2000 ms, fade fallback | `mc:AlternateContent`/`p159:morph` on all 20 source slides |

## Session palette

| Session color | sRGB | Derivation |
|---|---|---|
| Pink | `F49BA1` | explicit RGB in the source (7 title runs) |
| Blue | `A8C4DA` | explicit RGB in the source (12 title runs) |
| Orange | `F4B183` | source: theme accent2 `ED7D31` with lumMod 60000 / lumOff 40000 (5 runs); computed with the OOXML HSL transform |
| Green | `A9D18E` | source: theme accent6 `70AD47` with the same transform (16 runs); computed |

Write session colors as explicit `<a:srgbClr>` on title runs; the inspector compares the rendered title color with the manifest's `session_color` (theme colors with lumMod/lumOff also resolve). The two computed values should be PowerPoint's "Lighter 40%" swatches, but nobody has compared them on the Mac yet; record that check here once done.

Give each *major* session a distinct color; subsections inherit their parent's color. The source reused pink for its opening and closing sections, but this skill follows the newer uniqueness rule. For more than four sessions, choose an additional color and record it in this table.

These pastels have low contrast on `#EBE8DF`: 1.71 (pink), 1.48 (blue), 1.50 (orange), and 1.41 (green), against WCAG's 3:1 minimum for large text. They are the approved style for large bold titles only; never use them for body text or small labels. Explanatory text stays black or dark.

## Template geometry

| Part | Title box | Capacity at 36 pt bold Consolas |
|---|---|---|
| `slide9.xml` session divider | centered, 9.71 in wide, top at 3.40 in | ≈ 34 characters per line |
| `slide3.xml` finding canvas | 12.33 in wide (0.5 in margins), top at 0.48 in | ≈ 44 characters per line |

Capacity is (box width − 0.2 in insets) ÷ (0.55 em Consolas advance × 36 pt). Title boxes auto-grow downward (`spAutoFit`), so keep titles to one line or check the render for collisions with content.

## Notes

The source deck is a reference, not a compliance fixture. Some original slides are denser than the rules now permit, and some place GIFs beside explanatory content. Apply the approved rules to new work even where they tighten the original deck.

Consolas is not installed on prpl-ws-0. Its LibreOffice renders use DejaVu Sans Mono (about 9.5% wider) and Liberation Serif (metric-compatible with Times New Roman). Exact typography is verified only in Microsoft PowerPoint on Ruby's Mac.
