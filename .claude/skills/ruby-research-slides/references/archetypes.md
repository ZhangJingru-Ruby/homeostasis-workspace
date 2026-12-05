# Slide archetypes

Choose the simplest archetype that carries the message. These are arrangements, not mandatory decoration. The `role` column is the manifest value.

| Archetype | `role` | Content | Focal budget |
|---|---|---|---|
| Cover | `cover` | Source composition: project name, one-line topic, author/date | title group |
| Session divider | `section` | One large Consolas section label in the session color | one |
| Single finding | `finding` | Short takeaway title and one result/evidence object | two |
| Evidence hero | `evidence` | One large original figure or clip frame plus a small identifying label | two |
| GIF hero | `gif` | One original GIF owning the content area; a brief title only | one |
| Comparison | `comparison` | Two aligned original conditions with a shared concise takeaway | three |
| Morph sequence | `morph` | Duplicate of the previous slide with the same named objects moved or changed | one to three per state |
| Science thread | `science` | The Homeostasis question this week's work lets us ask, or the mechanism in one physical/behavioral sentence (Mentor Lens 7, 8) | one to two |
| Limitations | `limitations` | Supported / detected-only / unsupported failure modes; what the evidence does not show (Lens 4, 8) | two to three |
| Next step | `next` | One concrete next step and the evidence that motivates it (Lens 8) | two to three |

Every deck needs at least one `science` slide and at least one `limitations` or `next` slide (`CONTEXT/MENTOR_LENS.md` §D, before presentation freeze). The inspector rejects decks without them.

Treat a tightly related chart or figure as one focal point. A title usually supplies context rather than a separate focal point, but an oversized headline or KPI may itself become one. Do not game the count by grouping unrelated items. If a GIF needs a paragraph of explanation, use the next slide.

## Storyboard row

`slide` · `session` (/ `subsection`) · `message` (one sentence) · `role` · `focal points` · `evidence file/source` · `claim_status` · `info_source` · `continuity from prior slide`

- `claim_status` uses the project tags: `verified`, `interpretation`, `hypothesis`, `missing evidence`. A `verified` claim needs a traceable evidence file.
- `info_source` uses Mentor Lens 2 categories: `real observation`, `estimated belief`, `declared prior`, `simulator truth`. A simulator-truth figure must not be presented as perception.
- A `hypothesis` or `missing evidence` slide carries a visible label (Hypothesis / Plan / Proposed / Open question / Not yet tested), never the look of a result.
