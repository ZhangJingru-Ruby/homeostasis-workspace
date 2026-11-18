# Spec P2b — detector bake-off (plan D2) · 2026-11-17 · APPROVED (Ruby "go" 2026-11-17)
**Answers:** Q1 "put the book on the shelf"; Q2 `gpt-5.5-2026-04-23`; Q3 no GDINO arm; Q4 gates as proposed.
**Price table (pre-registered), from developers.openai.com/api/docs/pricing on 2026-11-17:** gpt-5.5 standard ≤272K context: input $5.00/M, cached input $0.50/M, output $30.00/M. Cost per call = usage.input × 5e-6 + usage.output (incl. reasoning) × 3e-5, using the `usage` the API returns. Image tokenization is not documented on that page, so the probe measures it.
Plan: `docs/plan.md` P2 + D2. Scan protocol is fixed: `W09-P2-D6r2` (c_mid3_k16). Execution follows the CLAUDE.md subagent policy: all coding and test runs happen in the main thread; long runs go to background bash in the main thread; no subagents unless Ruby says so.

## Question and why it matters
Which detector, placed behind TiPToP's `detect_and_translate` seam, gives per-view boxes and masks good enough for 3D fusion of the cube (and shelf) from our scan views? The choice is frozen before held-out seeds 10–19. Gemini-ER (TiPToP's original) is unavailable (no key), so every result is labeled "TiPToP pipeline, detector replaced by X".
- [hypothesis] OWLv2 handles a single salient, textured object on a plain floor. Its weak points are likely small/far cubes (~1000 px at r 1.4 m) and calibrating the score threshold. Smoke-test top "book" scores were large 0.05 and base 0.16, so a fixed threshold is not model-transferable.
- [hypothesis] A general VLM gets labels and the goal right, but its 0–1000 `box_2d` is less precise than Gemini-ER's because that format is Gemini-native. This test measures it with TiPToP's prompt used verbatim (a drop-in test) and no prompt tuning.
- [interpretation] **Per-view goal translation is ill-posed for scans.** TiPToP assumes one tabletop image containing both the target and the destination; in our scans the cube (r ≤ 1.41 m) and the shelf (~3.1 m) are rarely in the same view. P2b therefore scores detection per view and logs atoms only. Map-level grounding (instruction → on(X, Y) bound through cross-view association) is designed in P2c.

## Arms (matched: same images, same instruction, same 800-px-wide resize as TiPToP, same SAM-2 checkpoint, same label sanitization)
| arm | model / version | box source | goal atoms | threshold |
|---|---|---|---|---|
| A1 OpenAI VLM | **pinned dated snapshot**, default `gpt-5.5-2026-04-23` (Q2); lowest reasoning setting (matches TiPToP `thinking_budget=0`); image detail high | TiPToP `detect_and_translate.txt` verbatim, parsed with TiPToP `_parse_response` | from the response | none |
| A2 OWLv2-L | `google/owlv2-large-patch14-ensemble` @95e2693 | queries = nouns of the instruction by fixed template `put the {X} on the {Y}` → [X, Y]; top-1 box per query after NMS 0.3 | rule on(X, Y) | τ_L, calibrated (below) |
| A3 OWLv2-B | `google/owlv2-base-patch16-ensemble` @cfd3195 | same as A2 | same | τ_B, calibrated |
| (A4 Gemini-ER) | `gemini-robotics-er-1.6-preview` | TiPToP native | native | — |

A4 is added under this same protocol only if a key arrives before the freeze; its cap is also $2. Instruction (Q1): **"put the book on the shelf"**. The asset renders as a book, so the plan's "red cube" wording is wrong.

## Data (all dev; seeds 3–19 untouched; evaluator oracle stored separately and never read by the runner)
- **N (natural):** seeds 0–2, one fresh D6r2 scan each. Detect on 64 unique images per seed (S1b/S2 base views duplicate S1, as verified in P2a) → 192 images. Per-view oracle cube/shelf masks are saved in `evaluator/`.
- **S (stress), evaluator-placed cube in the seed-0 scene, yaw 0:**
  - Rings r ∈ {0.32, 0.6, 0.9} × 8 azimuths, plus 4 corners (±0.97, ±0.97) and 4 edge midpoints (±0.97, 0) / (0, ±0.97): 32 placements.
  - An infeasible cell (env base-collision check) is moved to the nearest feasible point along its ray.
  - Per placement, keep the 2 views with the most oracle cube pixels (64 images). Also keep 2 views per C placement with 0 cube px, for calibration negatives (local arms only).
  - Split, position-disjoint:
    - **C (calibration):** odd azimuths of each ring, corners (+,+) and (−,−), edge midpoints ±x.
    - **E (evaluation):** everything else.
- Labels:
  - cube-positive view: oracle cube ≥ 200 visible px; cube-negative: 0 px; 1–199 px: ambiguous, reported separately.
  - shelf-positive view: ≥ 500 px.
  - GT boxes are modal (tight box of visible oracle pixels).
- **Label classes, fixed now before any call:**
  - cube ⇐ the label contains one of {book, box, block, cube, brick, package, carton};
  - shelf ⇐ the label contains one of {shelf, shelves, shelving, bookcase, bookshelf, rack}.
  - Raw labels are always logged.

## Metrics (per arm; Wilson 95% CIs)
- Primary: **label-matched cube recall@IoU≥0.5** on E-positive views (N ∪ S_E), stratified by GT px (200–1500 / 1500–4000 / >4000) and by camera.
- Episode level: share of the 3 natural episodes and of the S_E placements with ≥1 (and ≥2) TP views.
- False positives: share of cube-negative views with any cube-class box. Parse/transport failure rate.
- After SAM-2 (TP views only): mask IoU vs oracle; **3D precision** = share of depth-lifted mask points within 1 cm of the GT cube box. This is what fusion consumes.
- Shelf: label-matched recall@0.5 on shelf-positive views (shelf n_eff = 1, caveat).
- Atoms: logged; correctness scored only on views where cube and shelf are co-visible (count reported).
- Cost: latency and $ per call, extrapolated to $/episode.
- [interpretation] With ~80 E-positives, CI half-width is about ±0.08, so arm differences under ~0.1 are not resolvable. That is why the ranking below uses a predeclared preference.

## Calibration (local arms only)
τ_L and τ_B are each the argmax of cube F1 on **C only**: positives are C's cube-positive views, negatives are other views of C placements with 0 cube px. Grid 0.01–0.50, step 0.01. Each τ is frozen before any E or N result is computed. One τ per model for both queries.

## Selection rule (predeclared; gate values PROPOSED, Q4)
- **Gates:**
  - G1 primary recall ≥ 0.80.
  - G2 3/3 natural episodes and ≥ 90% of S_E placements have ≥1 TP view.
  - G3 cube FP view rate ≤ 5%.
  - G4 shelf detected in ≥1 shelf-positive view in each natural episode.
  - G5 VLM parse/transport failures ≤ 2%.
- **Rank among passing arms:**
  1. Prefer a local arm if its primary recall is within 0.05 of the best passing arm (reproducibility/cost prior).
  2. Higher recall in the 200–1500 px stratum.
  3. Higher 3D precision.
  4. Lower latency.
- **If no arm passes:** report and STOP. No tuning beyond the τ calibration above. Ruby chooses among Gemini key, a prompt variant (new spec), or relying on approach + re-scan.

## Steps
0. **Pre-registration commit** (spec + synonym lists + gates + price table) before any detector call; record the hash.
1. Capture N and S (homeostasis venv; ~10 min).
2. `src/homeostasis/perception/detect.py` (pixi env):
   - `Detector.detect(rgb, instruction) -> (bboxes[box_2d 0–1000, label], atoms, meta)`.
   - OpenAI client with `default_headers={"Accept-Encoding": "gzip, deflate"}`. Pixi brotli 1.1.0 breaks httpx2's decoder; verified 2026-11-17.
   - The OWLv2 decode is the verified pad-to-square version.
   - Raw responses, model id/revision and prompt SHA256 are logged; the key is read from env only and never logged.
3. Local arms on C → freeze τ → run on N + S_E (also on all S views, as a secondary result).
4. **OpenAI cost probe (needs this spec's go):**
   - 1 call → measured tokens × price table → projected total.
   - If projected > $2, STOP and ask.
   - Otherwise run N + S (256 calls), async with ≤ 4 in flight, with a hard stop at a cumulative $2.
5. SAM-2 (TiPToP `sam2_segment_objects`) on TP boxes for all arms, then lift and compute metrics.
6. Evaluate → select → `experiments/P2b/REPORT.md` plus the V4 meeting grid (per-view boxes/masks for each arm) → **draft** `docs/2026-11-YY_method_freeze_detector.md`. The freeze becomes effective only on Ruby's OK.
- Tests:
  - box conversions (0–1000 ↔ px under resize and pad);
  - synonym matcher;
  - cost cap stops;
  - `detect.py` has no oracle tokens;
  - TiPToP prompt is used byte-identically (hash).

## Amendment C′ (Ruby "go with C′" 2026-11-17, after the 3-arm result; pre-registered before any Gemini call)
- `gemini-robotics-er-1.6-preview` is retired: `models.get` returns 404 NOT_FOUND [verified 2026-11-17]. A4 therefore runs **`gemini-robotics-er-2-preview`**, the successor. It is a preview alias with no dated snapshot, so it may drift; record `model_version` from each response. Every result is labeled "TiPToP pipeline, detector = Gemini-ER-2-preview (ER-1.6 retired)".
- The call follows TiPToP `detect_and_translate`: contents [image (800-px resize), prompt], `temperature=None`, `thinking_budget=0`. If ER-2 rejects budget 0, use the lowest accepted budget and record it.
- Price (aistudio.google.com/docs/pricing, 2026-11-17, paid Standard tier, valid until 2026-12-31): input $1.00/M, output **including thinking** $5.00/M. Cost = prompt_tokens × 1e-6 + (candidates + thoughts tokens) × 5e-6. Same process as OpenAI: 1-call probe → projection → hard cap $2.
- Same 256 images, metrics, gates and selection rule. The matched set is unchanged: the images every arm processed.

## Out of scope (→ P2c)
Cross-view association and 3D box fit, shelf layers (D3), map-level goal grounding, approach + re-scan, leakage perturbation test.

## Questions for Ruby (recommendation first)
- **Q1** Instruction: **"put the book on the shelf"** / "put the box on the shelf".
- **Q2** OpenAI model:
  - **`gpt-5.5-2026-04-23`** (newest dated snapshot, reproducible);
  - or `gpt-6.1-sol` (newest, undated alias that may drift).
  - One OpenAI arm only. Cap $2.
- **Q3** Add `grounding-dino-tiny` (already cached) as arm A5: **no**. It is weak, adds another τ, and adds selection noise; revisit if both OWLv2 arms fail.
- **Q4** Gate values G1–G5 as proposed?
