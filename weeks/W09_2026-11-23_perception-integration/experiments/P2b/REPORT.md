# P2b detector bake-off · REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p2b-detector-bakeoff.md`, pre-registered at workspace `ccb9bf2`; amendment C′ (Gemini-ER-2) at `beb7707`, both before any call of the arm concerned. Code: `code/homeostasis` `w09-perception` (`perception/detect.py`, `experiments/w09/p2b_{capture,detect,metrics}.py`). Instruction: "put the book on the shelf". Scan `W09-P2-D6r2`. Dev only (seeds 0–2 plus evaluator-placed cubes in the seed-0 scene); seeds 3–19 untouched. Spend: OpenAI **$1.992** (cap $2, 8 calls cut), Gemini **$0.520** (cap $2). Tests 43/43.

**Outcome:**
- **Round 1** (3 arms, Gemini key not yet available): no arm passed all gates → STOP.
- **Round 2** (amendment C′, Ruby "go"): **Gemini-ER-2-preview passes every gate and is selected by the predeclared rule.** The freeze is DRAFT until Ruby OKs it (`../../docs/2026-11-17_method_freeze_detector.md`).

## Data
- **N:** 3 × 64 unique images: 29 cube-positive (≥200 px), 163 negative, 9 shelf-positive.
- **S:** 32 placements (6 near-ring ones moved out to r 0.33–0.40 by the feasibility rule).
  - C: 32 positive + 32 negative images.
  - E: 32 positive images, each ≥1428 px.
- [verified] **0 views show cube and shelf together.**

## Results — matched set (248 images every arm processed; the OpenAI cap cut 8 calls). Wilson 95% CIs.
| arm | cube recall@0.5 (n=57) | 200–1500 px | cube FP views (n=163) | N ep. ≥1 TP | S_E plc ≥1 TP | shelf ep. | TP box IoU med | mask IoU | 3D prec ≤1 cm | latency | $ total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Gemini-ER-2-preview** (thinking 0) | **0.98** [0.91, 1.00] | 4/5 | **0.018** [0.01, 0.05] | 3/3 (≥2 TP: 3/3) | **14/14** (≥2: 14/14) | 3/3 | 0.98 | 0.99 | 1.00 | 1.49 s | 0.52 |
| OWLv2-L (τ 0.01) | 0.81 [0.69, 0.89] | 4/5 | 0.037 [0.02, 0.08] | 3/3 | 12/14 = 0.86 ✗ | 3/3 | — | 0.99 | 1.00 | 0.16 s | 0 |
| OWLv2-B (τ 0.01) | 0.77 ✗ | 4/5 | 0.092 ✗ | 3/3 | 0.79 ✗ | 3/3 | — | 0.99 | 1.00 | 0.05 s | 0 |
| gpt-5.5-2026-04-23 (effort none) | 0.16 ✗ | 0/5 | 0.38 ✗ | 2/3 ✗ | 0.21 ✗ | 3/3 | 0.14 (all) | 0.76 | 1.00 | 1.97 s | 1.99 |

- Gates: G1 recall ≥ 0.80 · G2 N 3/3 and S_E ≥ 0.90 · G3 FP ≤ 0.05 · G4 shelf · G5 failures ≤ 0.02.
- VLM failures: 0/256 for Gemini, 0/248 for OpenAI.
- Gemini on all images (secondary): 60/61 recall, 16/16 S_E placements, C 32/32.
- The selection rule's local-arm preference did not apply because no local arm passed.

## Diagnostics
- **Gemini** [verified]:
  - Its single miss is the same 219-px edge view that every arm missed: right location, but the box is too large (IoU 0.22).
  - The 3 FP views are **whole-image "book" + "shelf" boxes** on empty-floor views (pose 06 base in seeds 0 and 1, pose 01 wrist in seed 2).
  - All 256 calls returned the same `model_version`.
- **gpt-5.5**: it recognizes the object (`red_book` on 50/57 positives) but localizes poorly (median IoU 0.14).
  - Our box conversion is not the cause: the TiPToP convention scores best of the 4 tested.
  - It hallucinates "book"/"shelf" on empty floor (FP 38%). Not viable as a drop-in replacement.
- **OWLv2-L**:
  - 9 of its 12 misses are correct boxes (IoU 0.84–0.98) scoring just under τ.
  - τ = 0.01 was pinned at the lower edge of the pre-registered grid (boundary-limited calibration).
- **Shelf false positives** (not gated; this is a P2c requirement):

  | arm | views with a shelf-class box but no shelf in view | shelf recall |
  |---|---|---|
  | Gemini | 34/247 | 9/9 |
  | OWLv2-L | 199/279 | 6/9 |
  | gpt-5.5 | 139/239 | 6/9 |

  These boxes are mostly in wrist views on the robot gripper or base, or are whole-image boxes.
- **Per-view goal atoms are unreliable** [verified]: Gemini emits `holding(book)` 11 times for a "put … on" task, and `on(book, shelf)` in views without a shelf. Goal grounding must happen at the map level (P2c).
- Given a correct box, SAM-2 plus idealized depth is near perfect (mask IoU 0.99, 3D precision 1.00). **Remaining risk sits in false positives, not segmentation.**

## Caveats
- The 163 negatives are largely duplicates (the scene differs across seeds only in the cube), so the effective n is smaller and the FP CI is optimistic.
- Small strata: 200–1500 px n = 5, S_E placements n = 14.
- `gemini-robotics-er-2-preview` is a preview alias with no dated snapshot, so it may drift. It is **not** the ER-1.6 model in the TiPToP paper, which is retired (404).
- The API dependency costs about $0.13 per 64-view episode at current prices (input doubles on 2027-01-01).
- Data: idealized sim render, a single asset (book texture), a static scene.

## Files
`metrics.json` · `results/` (owl_*.json, tau.json, {openai,gemini}/*.json raw responses, *_ledger.jsonl, *_config.json, per_image_*.json, sam_masks.npz) · `viz/V4_detections_grid.png` · `index.json` · `manifest.json` (data/ 611 files, 62 MB, SHA256; gitignored).
