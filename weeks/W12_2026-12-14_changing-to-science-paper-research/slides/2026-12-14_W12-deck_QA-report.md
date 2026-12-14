# W12 deck · QA and implementation report
2026-12-14 · Work · ruby-research-slides v0.3.1 · Gates A–E run autonomously (Ruby pre-authorised) · no subagents · $0 · status: **draft for Ruby's review, not frozen**

## Deliverables (all in `weeks/W12_2026-12-14_changing-to-science-paper-research/slides/`)
| Artefact | Path |
|---|---|
| Deck (13 slides, editable) | `20261214 - Homeostasis 12.0 - ZJR.pptx` |
| Gate A narrative / selection | `…-narrative.md` · `…-selection.md` |
| Gate B storyboard | `…-storyboard.md` |
| Source register (verification) | `2026-12-14_source-register.md` |
| Manifest / inspector / audit | `…-manifest.json` · `…-inspect.json` · `…-audit.md` |
| Render (PDF, 13 PNG, contact sheet, W09 comparison, receipt) | `render/20261214 - Homeostasis 12.0 - ZJR/` |
| Gate C samples (deck slides 2, 7, 11, 12) | `samples/` (pptx, manifest, inspect, audit, render, `compare-w09-vs-samples.png`) |
| Build (re-runnable) | `build/build_w12.py` · `build/w12_notes.md` |

## Checks run
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` | **PASS**: 0 errors, 1 warning (Mentor Lens 8 CONCERN, declared deliberately; see below) |
| `office/validate.py` vs template | **PASS** ("All validations PASSED") |
| Leftover placeholder grep | **PASS** (0 matches) |
| Fonts | Consolas on slides 2–13, Times New Roman on the cover; 0 visible runs under 12 pt (14–40 pt used) |
| Transitions | Morph byObject 2000 ms on all 13 slides; named pairs 4→5 (`!!central phrase`) and 11→12 (`!!mode …`) |
| Title colours vs sessions | all match (pink 1–2 & 13, blue 3–5, orange 6–9, green 10–12) |
| `audit_deck.py` (diagnostic) | median 26 visible words/slide, 0 panels, 0 prose paragraphs, 0 small text. Flags are listed below |
| Full render + visual review | all 13 PNGs inspected: no clipping, overlap or awkward wrap. Titles fit on one line even with the wider DejaVu substitute |
| Claim verification | every literature statement in the notes maps to a register row with a section receipt |
| Speaker notes | present on all 13 slides; SAY 91–113 words each; SAY / MECHANISM / DETAIL / LIMITS / SOURCES / IF ASKED as applicable |

**Expected audit flags (not defects):**
- "no picture/chart/diagram" on 6 slides: Ruby's instruction is "NO visualizations".
- "text_blocks > p95": each line is its own native box so lines align and Morph can target them.
- Slide 2 has 55 words (the code block is the dominant visual) and slide 3 has 43 (the 8 required references). Both exceed the ~35 words/slide rule because of the content contract.
- Deck total is 358 visible words vs 293 for W09: W09 carried evidence as images; this deck has no figures.

## Not verified (needs Ruby, PowerPoint on the Mac)
- **Typography:** exact Consolas line breaks. The render used DejaVu Sans Mono, which is about 9.5 % wider, so fit is conservative.
- **Cover subtitle:** `normAutofit` behaviour in the subtitle.
- **Morph playback:** especially 4→5, where the text of a matched object changes (expect a crossfade), and 11→12, where three headings shrink into one row.
- **Notes formatting:** how the notes pane displays the formatting.

## Deviations from the content contract (smallest change; each flagged)
1. **Slide 2 objective**: changed to `maximize E[ΔV − ΔC]` with `# Δ: with robot − without robot`, and an L2 comment line `π_r(s, ξ)` was added. Reason: §II-A and §III-A3 of 2609.28910 score the robot by its net effect against the no-robot trajectory (register, correction 1).
2. **Cover**: the name and date from the classic cover are kept beside Ruby's text. "Three Candidate Research Directions" is set as a third title line.
3. **Two short visible qualifiers**: "Proposed human-response model" (slide 7) and "(current) / (proposed)" (slide 11), per guardrails C and F. A connector row and converging arrows on slide 12 make the 11→12 Morph read as "three modes → one question".
4. **Pink on slide 13**: per Ruby. The manifest groups slides 1–2 and 13 as one "Framing" session because the skill otherwise requires unique colours.
5. **Title box**: widened symmetrically (centre unchanged, 0.25 in margins, zero side insets) so 41–42 character titles stay on one line in the review render.
6. **Shape order**: on slides 5 and 7 the shape order was adjusted so the inspector detects the visible "Hypothesis"/"Proposed" labels. The inspector concatenates shape text without separators (`text_of`), a tooling quirk that was left unchanged. There is no visual effect.

## Design implementation
- **Style:** W09/W11 conventions throughout.
  - Template cover and canvas with the master background `#EBE8DF`.
  - Centred 36 pt bold session-coloured titles, numbered by part (1.–5.).
  - Transparent Consolas text at 18–24 pt; one large session-coloured emphasis phrase per slide at 28–40 pt; dark text otherwise.
  - Thin muted arrows and separators only. No cards, icons or images.
- **Continuity:**
  - Titles keep the same position within a section.
  - Slide 4's central phrase morphs into slide 5's claim.
  - Slide 11's three modes morph into slide 12's row.
  - Slide 13 reuses slide 11's typography and returns to pink.

## Mentor Lens (deck freeze gate)
- **Lens 2: PASS.** Provenance: paper and year are shown on the slides, with section receipts in the register. Proposed items are labelled.
- **Lens 3: NA.** No planning-world claims.
- **Lens 7: PASS.** Each idea names its Type 1/2 comparison.
- **Lens 8: CONCERN.** Limitations live in the notes per instruction. Two substantive risks are unresolved:
  - Slide 7 overlaps Patel's scripted point-of-need user.
  - Slide 8 carries circularity: an authored resident model favours a search-aware robot.

## Open scientific questions for the meeting
1. **Idea 2 novelty.** Patel's scripted user already reacts when an object is missing at the point of need. Is "encounter-conditioned" still a meaningful delta once search cost and delayed attribution are added, or does it reduce to Tom's seed (a)?
2. **Real data before the claim, or after?** Ideas 1 and 2 both need a realistic resident (Tom 12-11). Which comes first: choosing the claim, or the dataset search?
3. **Idea 3 objective.** With two outcomes (ΔE_H, M_h), what does "decision value" mean without a scalar?
