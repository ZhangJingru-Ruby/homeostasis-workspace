# Homeostasis 6.2 → 6.3: change log and QA

Input: `Slides10-13_Deliverables/20261102 - Homeostasis 6.2 - ZJR.pptx` (unchanged, md5 b2ac9a00…).
Output: `20261102 - Homeostasis 6.3 - ZJR.pptx` (13 slides), plus a PDF and `previews/`.
The deck was edited in place with python-pptx/lxml (`build_scripts/build.py`). It was not rebuilt from images, and every element is still a native, editable shape.

## Change log
| Slide | Change |
|---|---|
| All (P2–P13) | Removed the coloured, soft-edged title bars: no fill, empty effect list, title text aligned to the 0.60" content margin, and a thin 0.75 pt neutral rule underneath. Titles use Times New Roman. |
| P1 | Subtitle is now *when and where should a household robot intervene?* in lowercase italic Times, muted grey. Name and date are unchanged. |
| P3 | Layout kept. Added σ_t(o) with the caption "PARKED vs RELEASED? / HELD often visible" and a caption under θ_h(o). The header now reads H_t = (y_{0:t}, a_{0:t−1}) and y_t = (x_t, p_t, c_t, E_t, F_t). Symbols sit above the four categories: x_t, p_t, c_t, E_t, F_t (+ optional feedback), and a_{0:t−1}. Action and metrics are unchanged. |
| P7 | Only the emphasis changed. Baselines are large, bold and coloured (68.8% / 105.7 and 94.4% / 3.31). Privileged references are smaller, regular weight and grey (94.4% / 8.6 and 99.9% / 0.00). Every number stays in its original box, which the build asserts. Labels gained BASELINE / PRIVILEGED REF. tags: Frequency placement + Wait60, True preferred placement with the same timer, Fixed 60-min wait + true WHERE, and Release-aware* + true WHERE. |
| P8 | Added an "Observed behaviors" block with three bullets: Quiet scenes WAIT 14/20; Multiple candidates (deadline cases → 6 focus / 7 other MOVEs, 7 WAITs); Resident memory. The case box now says "98 valid". The title is split into the main title plus an italic subtitle. The BOOK/MUG case is unchanged. |
| P9 | New slide, **The Potential of Homeostasis**, with three sections: Joint WHERE & WHEN, Testbed for Intervention Consequences, and Multiple Perspectives / Open Solutions. The bottom line reads "ONE CHALLENGE · ONE BENCHMARK · MULTIPLE PERSPECTIVES" with a "not yet implemented or validated" disclaimer. The old per-slide background override was removed. |
| P10, P11 | Only the titles were cleaned. The transition sentences in the notes were updated to fit the new order. |
| P12 | New slide, **What Makes This Problem Nontrivial?**, built in the old P9 pillar style. It covers Meaningful Uncertainty, Decision-Relevant Evidence and Consequential Actions, each with a "What we want" box. It shows no experimental statistics. |
| P13 | **Some Open Questions**, with three questions: Q1 Problem Novelty, Q2 Observability, Q3 Benchmark Validity. It replaces the old two-question slide and its "immediate next step" box; that step is now an optional line in the notes. |
| Notes | Rewritten for P1, P3, P7, P8, P9, P12 and P13. Transitions were adjusted on P10 and P11. Notes on P2, P4, P5 and P6 are unchanged. |

## QA actually performed
- **Rendering:** every slide was rendered through Microsoft PowerPoint (AppleScript → PDF → Ghostscript PNG) and inspected, with two rounds of fixes. These fixed σ-caption crowding, bullet hanging indents, vertical balance on P8, P12 and P13, a redundant P13 footer, and the P9 background mismatch.
- **Unchanged slides:** below the title area, P2, P4, P5, P6, P10 and P11 render pixel-identical to 6.2 (0 differing pixels).
- **Media:** `image1.png` (book) and `image2.gif` (KinDER replay) are byte-identical to 6.2 (md5 checked).
- **Package:** zip integrity passes, every XML part parses, and PowerPoint opens and exports the file. I did not watch for a repair prompt directly because UI access is unavailable, but the open and export ran under scripting without errors.
- **Slide count:** 13 slides, in the requested order.
- **Titles:** all titles have no fill and no effects.
- **P8 figures:** recounted from `Agent Result/case_outcomes_PRIVATE.jsonl`: 100 cases, 98 valid, 53 MOVE, 47 RELEASED→θ, 5 PARKED and 1 elsewhere. Quiet cells give 14/20 WAIT. Deadline cells give 6 focus, 7 other and 7 WAIT.
- **P7 values:** the build script asserts each value is still in its original text box.

## Known limitations
- **Fonts:** JetBrains Mono is not installed on this machine, so body text stays in **Consolas**, the first fallback, which is what 6.0–6.2 used. Setting JetBrains Mono without the font installed would make PowerPoint substitute an unpredictable font. Math symbols use Times New Roman italics.
- **Unverified items:**
  - GIF playback in slideshow mode was not checked; only the embedded file was verified.
  - The "Resident memory" bullet (θ_h(o) ≠ ε_t(o)) comes from your brief. The JSONL only distinguishes PARKED moves (5); it has no remembered-place field, so I could not recount that bullet.
