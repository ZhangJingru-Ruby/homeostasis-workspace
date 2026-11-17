# P2b detector bake-off · REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p2b-detector-bakeoff.md`, pre-registered at workspace `ccb9bf2` before any detector call. Code: `code/homeostasis` `w09-perception` (`perception/detect.py`, `experiments/w09/p2b_{capture,detect,metrics}.py`). Instruction: "put the book on the shelf". Scan protocol `W09-P2-D6r2`. Dev only: seeds 0–2 plus evaluator-placed cubes in the seed-0 scene; seeds 3–19 untouched. OpenAI spend **$1.992 of the $2 cap**. Tests 43/43.

**Outcome: no arm passes all predeclared gates, so per the spec we STOP and Ruby decides. Nothing is frozen.**

## Commands (pixi python unless noted)
`.venv: p2b_capture.py --out P2b` → `p2b_detect.py owl` → `calibrate` (τ frozen in `results/tau.json`) → `openai --probe` → `openai` → `sam` → `evaluate` → `viz`.

## Data
- **N:** 3 × 64 unique images: 29 cube-positive (≥200 px), 163 negative, 0 ambiguous, 9 shelf-positive.
- **S:** 32 placements; 6 near-ring placements were moved out to r 0.33–0.40 by the feasibility rule.
  - C: 16 placements, 32 positive + 32 negative images.
  - E: 16 placements, 32 positive images, each ≥ 1428 px.
- [verified] **0 views show cube and shelf together**, so per-view goal atoms cannot be scored here.

## Results — matched set (248 images every arm processed; the OpenAI cap stopped 8 calls: 4 C + 4 E, the 2 placements edge(0, ±0.97)). Rates with Wilson 95% CIs.
| arm | cube recall@0.5 (E∪N, n=57) | 200–1500 px | FP view rate (n=163) | N episodes ≥1 TP | S_E placements ≥1 TP | shelf episodes | mask IoU | 3D prec ≤1 cm | latency | $ |
|---|---|---|---|---|---|---|---|---|---|---|
| OWLv2-L (τ 0.01) | **0.81** [0.69, 0.89] | 4/5 | **0.037** [0.02, 0.08] | 3/3 | 12/14 = **0.86** [0.60, 0.96] | 3/3 | 0.99 | 1.00 | 0.16 s | 0 |
| OWLv2-B (τ 0.01) | 0.77 [0.65, 0.86] | 4/5 | 0.092 [0.06, 0.15] | 3/3 | 0.79 | 3/3 | 0.99 | 1.00 | 0.05 s | 0 |
| OpenAI `gpt-5.5-2026-04-23` (effort none) | 0.16 [0.09, 0.27] | 0/5 | 0.38 [0.31, 0.46] | 2/3 | 0.21 | 3/3 | 0.76 | 1.00 | 1.97 s | 1.99 |

- Gates G1 recall ≥ 0.80 · G2 N 3/3 and S_E ≥ 0.90 · G3 FP ≤ 0.05 · G4 shelf · G5 failures ≤ 0.02:
  - OWLv2-L passes G1, G3, G4, G5 and **fails G2 (0.86 < 0.90)**.
  - OWLv2-B fails G1, G2, G3.
  - OpenAI fails G1, G2, G3.
- On all images (secondary), OWLv2-L recalls 49/61 and finds the cube at 14/16 S_E placements; OWLv2-B recalls 46/61 at 13/16.
- OpenAI parse/transport failures: 0/248.

## Diagnostics (explain the outcome; they do not change the predeclared metrics)
- **OpenAI is a semantic success but a localization failure** [verified].
  - It labels the cube `red_book` in 50/57 positive views, but the median cube-class IoU is 0.14.
  - Our box conversion is not the cause: the TiPToP convention [ymin, xmin, ymax, xmax]/1000 scores best of four tested conventions (0.16 vs 0.00–0.04).
  - It hallucinates on empty-floor views (`book` ×29, `shelf` ×28, `white_book` ×21 among the 163 negatives).
  - [interpretation] The instruction primes it to "find" a book and a shelf. As a drop-in for Gemini-ER `box_2d`, gpt-5.5 is not viable here.
- **Most OWLv2-L misses are threshold misses with correct boxes** [verified].
  - 9 of 12 misses have a top-1 IoU of 0.84–0.98, but scores of 0.0047–0.0097, just under τ = 0.01.
  - τ sits on the **lower edge of the pre-registered grid** (F1 rises monotonically as τ falls: 0.48 at τ 0.10, 0.75 at 0.02, 0.83 at 0.01), so the calibration was boundary-limited.
  - Only one S_E placement, ring0.90_az180, is a true localization miss (IoU 0.01 in both views).
- **The OWLv2-L false positives are 2 view poses repeated in all 3 seeds** (scores 0.010–0.011). One is a full-image "book" box on a floor view.
  - [interpretation] Because the scene differs across seeds only in the cube, the 163 negatives are largely duplicates: the effective n is much smaller and the FP CI is optimistic.
- **OWLv2 labels the robot gripper and base as "shelf" in wrist views.** These can be removed with the existing robot self-mask (P1).
- **Given a correct box, SAM-2 plus idealized depth is near perfect**: mask IoU 0.99 and 3D precision 1.00. [interpretation] The bottleneck is box recall and false positives, not segmentation.
- **Underpowered strata**: 200–1500 px has n = 5, and S_E placements n = 14. The CIs are wide, and OWLv2-L vs OWLv2-B is not resolved on recall.

## Options for Ruby (recommendation first)
- **A (rec): amendment P2b-v2, local arms only, $0.**
  - Pre-register a τ grid extended down to 0.001 (log-spaced), still calibrated on C only.
  - Evaluate on a **fresh** set E2: new placements at azimuths offset 22.5° plus new radii, never used. Fresh data controls the forking-paths risk, since the grid extension was motivated by seeing E/N misses.
  - Gates unchanged.
- **B: move the gate to the 3D level (P2c).** Freeze OWLv2-L at a low per-view τ and require multi-view and geometric consistency in fusion (cube-size prior, robot self-mask), so single-view FPs such as the full-image box are rejected. [interpretation] This is the systems-level target the pipeline actually needs. A and B combine.
- **C: get a Gemini-ER key** (TiPToP original, box-trained) and run it under the same protocol with a $2 cap, for the "original vs replaced" comparison at the meeting.
- D: accept OWLv2-L now with G2 failure documented. Not recommended: it moves the goalposts.

## Files
`metrics.json` (matched and all-image summaries, selection) · `results/` (owl_*.json, tau.json, openai/*.json raw responses, openai_ledger.jsonl, per_image_*.json, sam_masks.npz) · `viz/V4_detections_grid.png` (meeting V4) · `index.json` · `manifest.json` (data/, 611 files, 62 MB, SHA256; gitignored).
