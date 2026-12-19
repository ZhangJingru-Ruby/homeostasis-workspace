# W13 Idea 01 module · QA and evidence receipt
2026-12-19 · Work · ruby-research-slides v0.3.1 · spec `../sessions/2026-12-19_spec_idea01-slides-v1.md` v1.0 · $0 · no subagent used for slides
- **Gates:** A–E run autonomously on Ruby's 2026-12-19 request.
- **Status:** EVIDENCE_READY. This is a draft module for Ruby's review: not frozen, and not a validated scientific claim.

## Deliverables (`weeks/W13_2026-12-21_refining-research-claims/slides/`)
| Artefact | Path |
|---|---|
| Module (editable, 7 physical slides) | `20261221 - Homeostasis 13.0 - ZJR - Idea01.pptx` (sha256 `9e654172…`) |
| Gate A narrative / selection | `…Idea01-narrative.md` · `…Idea01-selection.md` |
| Gate B storyboard | `…Idea01-storyboard.md` |
| Gate C samples (slides 1, 2a, 3) | `samples_idea01/` (deck, manifest, audit, render) |
| Manifest / inspector / audit | `…Idea01-manifest.json` · `…Idea01-inspect.json` · `…Idea01-audit.md` |
| Source register (equation receipts) | `2026-12-19_source-register-idea01.md` |
| Render | `render/20261221 - Homeostasis 13.0 - ZJR - Idea01/`: PDF, 7 PNGs, `contact-sheet.png`, `compare-w09-w12-vs-idea01.png`, receipt |
| Build | `build_idea01/build_idea01.py` (+ `--samples`) · `build_idea01/notes.md` · `build_idea01/compose_sheets.py` |

## Structure
- **4 logical / 7 physical slides:** 1 Existing Work → 2a Motivating Example + Morph control states 2b (no table setting), 2c (another household), 2d (unfinished reading) → 3 What We Do → 4 Type of Claim. No cover, by spec.
- **Titles:** spec titles verbatim (trailing full stops dropped). One line each, pastel blue `A8C4DA`. Slides 1 and 4 share a title.
- **Text:** English throughout. Native text, shapes and equations (DrawingML runs with sub/superscript baselines; preset brace shapes). No images.

## Checks
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` | **1 error, expected for a module:** "no 'limitations' or 'next' slide". This is a deck-level completeness rule for the merged W13 deck (see Lens 8). 0 slide-level errors. 1 warning (Lens 8 CONCERN, as declared). Samples deck (scope `sample`): exit 0 |
| OOXML `validate.py --original` | **PASS** |
| Leftover-template-text grep | **PASS** (no matches) |
| Fonts / floor / Morph / session colour | Consolas on all runs; no visible text < 12 pt (smallest 14 pt; sub/superscript runs keep their 24–26 pt size and sub-subscripts carry an explicit 18 pt; the renderer scales them down visually); Morph byObject 2 s on every slide; title colour = manifest |
| `audit_deck.py` (diagnostic) | 0 panels, 0 prose paragraphs, 0 small text, 0 overlaps. **Density above reference:** 43–62 visible words/slide (W09 max 46); 384 in total vs W09 293. Causes: frozen spec text (slides 1, 4), formal equations (slide 3), schematic labels as native text (slide 2) |
| Visual review (checklist 1–9) | All 7 PNGs at full size: no overflow, clipping or overlap. One dominant visual per slide. Red outline only on the changed decision (2b–2d). Comparison panels share one composition. Morph pairs change only the controlled element. The W09/W12 side-by-side sheet reads as the W12 language. Two defects fixed during review: the wrapped left description (s1) and the red outline crossing the condition text (2b–2d) |
| Equation accuracy vs sources | Patel Eq. 2, 5–6, §III-A3 and the GAP candidate text; Dhakal 2023 Eq. 3–4; AntTAMP §3.2. All verified against the arXiv PDF text (register P-1, P-2, D-1, D-2). Two renames are stated in the notes: V→V_goal, V*_A.P.→C_ant |
| Notes | All 7 slides. SAY 133 / 137 / 44 / 40 / 76 / 112 / 82 words (build states are short by design). LIMITS on every slide; SOURCES and IF ASKED on every message slide |

## Mentor Lens (spec-requested lenses first)
- **1 General case: CONCERN.** The example rests on one constructed household with stated assumptions: search costs equal, no retrieval within the horizon, all moves feasible. The notes say no universal ranking is implied. Real-world prevalence is [missing evidence].
- **2 Provenance: PASS.**
  - Paper text: s1, s3 row 1, register.
  - Interpretation: the GAP-style and task-cost decisions on s2.
  - Proposed: V_state and D_θ, the s2 Homeostasis decision, and s4.
  - Each is tagged visibly ((illustrative) / (proposed) / (hypothesis)) and in the notes.
- **3 Reconstruct/simulate: NA.** No planning world or simulation is shown.
- **6 Causal validity: PASS for framing.** The example is labelled illustrative, not an experiment. The s4 notes name the circular-evaluator risk and require independent preference evaluation.
- **7 Science relevance: PASS.** Slide 4 states one Type 2 claim against Patel / Dhakal.
- **8 Physical explanation: CONCERN.** The one-sentence mechanism is present ("same goals, different state occupancy": early vs late restoration, in the notes). However, the module has **no visible Potential Risk / limitations slide**. The strongest alternatives (recurring tidying goal; task-cost planner with resident search cost) are in the notes only. The merged W13 deck must carry them (backup or risk slide). Ruby decides.

## Flagged deviations and choices (nothing in the frozen narrative was changed silently)
1. **W12 module headings added:** Existing Work / Motivating Example / What We Do / Type of Claim, with tags (illustrative) / (proposed) / (hypothesis). The tags are required for Lens 2 and the inspector's claim labels.
2. **Trailing full stops dropped** from the titles (W12 titles carry none).
3. **Slide 2 additions beyond the spec text** (each one encodes a spec fact or provenance):
   - a context line ("Given: … / Control n: …");
   - panel descriptors (Patel & Chernova, 2026 / Dhakal et al., 2023 / proposed);
   - furniture labels and a "preferred" tag;
   - dashed plates for the later table setting;
   - a dashed blue slot for the preferred place;
   - control-state takeaways paraphrasing the spec's reveal outcomes.
4. **Control 3 veils the two task-driven panels** rather than drawing their decisions. Their behaviour depends on whether they model the resident's return, so drawing one would be an unsupported claim.
5. **Control 2 coincidence:** in household B, the Homeostasis decision coincides with the task-cost decision (sideboard). The notes say this is incidental.
6. **Slide 3 pair device:** "compared as a pair, not summed" with a brace, plus row labels "Goal achievement / State maintenance" mirroring the title. This prevents reading "added component" as a weighted sum (the checkpoint approves no scalar).
7. **Colour:** session blue was chosen for continuity with W12 Idea 1.

## Not verified (Ruby, PowerPoint on Mac)
- Morph playback for 2a→2b→2c→2d: book moves, slot moves and fades, veil fades in, red outline. **Morph and GIF playback were not verified in Microsoft PowerPoint.**
- **Consolas metrics:** the renders used DejaVu Sans Mono (≈ 9.5 % wider), so the fits are conservative. The two 42-character titles fit in DejaVu.
- **Glyph fallback:** Consolas may lack ∉, ∈, ℓ or ∫, and PowerPoint will substitute per glyph. LibreOffice used Noto Mono for ℓ.
- **Sub/superscript scaling:** baseline runs in PowerPoint vs LibreOffice. The sub-subscripts in Σ_{g_t∈G_c} (slide 1) are small; check legibility on the projector.
- **Rendering:** the rotated `rightBrace` underbraces and the sketched red outline (LibreOffice draws a plain outline).

## Unresolved issues for Ruby
- **Gate review:** Gates A–C subjective review is pending. That covers the narrative (questions for the advisors), the storyboard (control design, veil) and the sample look.
- **Lens 8:** decide whether W13 adds a Potential Risk / backup slide for Idea 01 (W12 had one per idea).
- **Density** is above the W09 reference. Possible trims, which would not touch frozen text:
  - drop the slide 2 descriptors (−7 words);
  - drop the module headings (−2 per slide);
  - label the furniture by drawing alone (−3 words).
