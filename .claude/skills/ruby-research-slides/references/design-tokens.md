# Design tokens and provenance

Source: `20261123 - Homeostasis 9.0- ZJR.pptx` (20 slides). The bundled template is a reduced derivative that retains the editable cover and the source's slide master/Morph encoding. It excludes original experimental media and slide evidence.

| Token | Value | Source observation |
|---|---|---|
| Canvas | 13.333 × 7.5 in, 16:9 | `p:sldSz` 12192000 × 6858000 EMU |
| Background | `#EBE8DF` | slide master solid fill |
| Cover font | Times New Roman | slide 1 explicit runs |
| Body font | Consolas | slides 2–20 explicit runs |
| Main title size | 36 pt typical | source title runs |
| Morph | byObject, 2000 ms | `mc:AlternateContent`/`p159:morph`, with fade fallback |
| Source pink | `#F49BA1` | explicit RGB on pink titles |
| Source blue | `#A8C4DA` | explicit RGB on blue titles |
| Orange | Theme Accent 2 `#ED7D31` with source tint | title runs in robustness section |
| Green | Theme Accent 6 `#70AD47` with source tint | title runs in planner section |

Use the exact source pink and blue when those sessions are chosen. Orange/green are theme-driven in the source, so preserve their existing XML when reusing a source-derived title, or choose and document a fixed rendered RGB after inspecting it in PowerPoint. Do not present an inferred rendered RGB as extracted fact. Assign each *major* session a distinct color in the new deck; the source reused pink for opening/closing sections, while this skill follows the user's newer uniqueness rule. Keep the background fixed. Use black/dark text for explanations.

The source itself is a reference, not a compliance fixture. Some original slides are denser than the rules now permit and some contain GIFs alongside explanatory content. Apply the approved rules to new work even where they tighten the original deck.

The local LibreOffice QA render substitutes Consolas because that font is not installed in this environment. The template's OOXML still specifies Consolas; verify actual typography in Microsoft PowerPoint on a machine with Consolas available.

Original deck SHA-256 is recorded in `assets/provenance.json`. The template retains only the cover and two sanitized editable layouts; it is not a copy of the full source deck.
