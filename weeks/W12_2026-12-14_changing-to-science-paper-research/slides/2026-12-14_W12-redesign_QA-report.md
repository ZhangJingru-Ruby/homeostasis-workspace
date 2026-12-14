# W12 redesigned deck · QA and implementation report
2026-12-14 · Work · ruby-research-slides v0.3.1 · Gates A–E run autonomously (Ruby pre-authorised) · no subagents · $0 · original deck untouched · status: **draft for Ruby's review, not frozen**

## Deliverables (`weeks/W12_2026-12-14_changing-to-science-paper-research/slides/`)
| Artefact | Path |
|---|---|
| Deck (20 slides, editable) | `20261214 - Homeostasis 12.0 - ZJR - redesigned.pptx` |
| Narrative / selection / storyboard | `…redesigned-narrative.md` · `…redesigned-selection.md` · `…redesigned-storyboard.md` |
| Literature verification | `2026-12-14_source-register-redesign.md` (new refs) + `2026-12-14_source-register.md` (reused refs) |
| Manifest / inspector / audit | `…redesigned-manifest.json` · `…redesigned-inspect.json` · `…redesigned-audit.md` |
| Render | `render/20261214 - Homeostasis 12.0 - ZJR - redesigned/`: PDF, 20 PNGs, contact sheet, `compare-w09-vs-redesigned.png` |
| Gate C samples (slides 3, 11, 13, 14) | `samples_redesign/` |
| Build | `build_redesign/build_redesigned.py` · `build_redesign/notes.md` |

## Structure (acceptance)
- **20/20 slides** in Ruby's order. Parts 2–4 follow Overview → Existing Work → What We Do → Our Claim → Potential Risk; Part 3 has two Existing Work slides.
- **One claim per idea:** Idea 1 Type 2 · Idea 2 Type 1 · Idea 3 Type 2.
- **Part titles** are verbatim and identical within each Part (same text, line break, geometry and colour; one element per slide). Module headings are centred at y 1.95 in the Part's dark text colour.
- **Bold references:** Tom's Lines 1–3 (Patel 2023, Patel & Chernova 2026, Zhang 2026, SLaTe-PRO); other references are regular.

## Checks
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` | **PASS**: 0 errors, 0 warnings |
| OOXML validate | **PASS** |
| Leftover text grep | **PASS** (0) |
| Fonts / floor / Morph | Consolas 2–20, Times New Roman cover; no visible text under 14 pt; Morph byObject 2000 ms on all 20 slides |
| Audit (diagnostic) | median 30 visible words/slide; 0 panels, 0 prose paragraphs, 0 small text; "layout repeats" on 10 slides = the intended recurring module grammar |
| Visual review | all 20 PNGs inspected; no clipping or overlap; Part titles wrap identically |
| Notes | all 20 slides; SAY 62–101 words; MECHANISM / DETAIL / EXPERIMENT / LIMITS / SOURCES / IF ASKED as required |
| Mentor Lens | 2 PASS · 3 NA · 7 PASS · 8 PASS (each idea ends with its strongest counterargument and a critical test) |

**Above the ~35 words/slide target:** slide 3 only (48 words, the pseudo-code block). The deck total is 568 visible words vs 293 for W09. Part titles repeat on every slide by Ruby's rule, and there are no figures.

## Literature corrections and additions
1. **Kolb et al. 2026 is closer prior art than the handoff implies.**
   - What it does: it infers a person's object-location beliefs (stale after unobserved moves) and notifies them about activity-relevant divergences.
   - Notes for slides 11 and 14: Idea 2's delta must be cost prediction and WAIT/MOVE decisions, not belief tracking.
2. **Ernst et al. 2026:** lab machine tending with no humans. **Greigarn 2019:** simulation only. Both are stated in the slide 16 notes.
3. **Mangin et al.:** the journal volume is 2021 (vol. 8); published 2022-02-14. The deck's "2022" is the publication date.
4. **Unverified links:** the PMC links for Nikolaidis and Greigarn were blocked by a captcha. Both papers' identities were verified via the IJRR and IEEE Access records.
5. **No visible change to the requested claim types or text**, except the items under Deviations below.

## Deviations (flagged)
1. **Provenance tags** next to "What We Do": "(W07 formulation)" on slide 6, "(proposed)" on slides 12 and 17. Without them the slides read as implemented.
2. **Slide 3 additions:** a muted `# Δ: with robot − without robot` line and a "Simplified from Patel & Chernova (2026)" label. The contract requires the no-robot difference and the simplification to be clear.
3. **Slide 20:** pink title, declared as a "Framing" session with Part 1 (a bookend; the handoff gave no colour).
4. **Inspector workaround:** on the claim slides, the "Hypothesis" label follows its sentence in shape order. This is the known inspector quirk (`text_of` has no separators) and has no visual effect.

## Not verified (Ruby, Mac PowerPoint)
- **Consolas line breaks:** the render used DejaVu Sans Mono, which is ~9.5 % wider. The two-line Part titles fit in both fonts.
- **Unicode subscripts on slide 3:** `s₀ a₀ʳ a₀ʰ s₁` may fall back to another font if Consolas lacks U+02B0/U+02B3.
- **Playback:** Morph between same-Part slides should hold the title still; verify that in Slide Show.
- **Cover autofit.**

## For Ruby
- **Titles kept verbatim:** "…to Household Homeo" and "…Human-cost-driven Proactive" read as truncated. I did not change them.
- **Handoff text not in the repo:** your redesign handoff exists only in the chat. The storyboard and this report capture its rules. Say the word if you want the full text saved next to `Slides Instruction.md`.
