# P2c perceived scene · REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p2c-fusion.md`, pre-registered at workspace `50f785b`. Answers: Q1 D3(a) known furniture model (recorded in DECISIONS); Q2 stress yes; Q3 rule-based; Q4 estimate extents; Q5 targets OK. Code: `homeostasis` `w09-perception` @ `2b0d8cb` (`perception/scene.py`, `experiments/w09/p2c_*.py`). Frozen inputs: scan `W09-P2-D6r2`, detector Gemini-ER-2-preview. Dev only: seeds 0–2 plus 8 new evaluator-placed cubes in the seed-0 scene; seeds 3–19 untouched. Gemini spend **$0.136** (cap $1.50). Tests 51/51.

**Outcome: every predeclared target passes on all 11 dev scans. The shelf targets are met from the far scan, so by the Q3 rule approach + re-scan was not built.**

## Commands
`.venv`: `p2c_capture.py --out P2c` (32 s) → pixi: `p2c_detect.py --root P2c` (51 s) → `.venv`: `p2c_run.py --root P2c` → `p2c_eval.py --root P2c` → `p2c_viz.py png|rrd`.

## Results (`metrics.json`, `scene.json`)
| quantity | result over 11 scans | target |
|---|---|---|
| cube found as a map object | N 3/3, stress 8/8 | 3/3, ≥ 7/8 |
| cube center error | median 2.1 mm, max 2.2 mm | ≤ 20 / ≤ 40 mm |
| cube yaw error (mod π) | max 0.5° | ≤ 10° |
| cube half-extent error | max 2.4 mm (z; the x/y error is ≤ 0.7 mm) | ≤ 10 mm |
| shelf position / yaw error | 3.7 mm / 0.0° | ≤ 20 mm / ≤ 3° |
| layer-1 top z error | 3.1 mm | ≤ 10 mm |
| phantom objects after the filter | 0 | 0 |
| goal grounding on(book, shelf) bound to the true cube and shelf | 11/11 | all |

- [verified] **Leakage**: S_corner_a re-run from a copy holding only `views/`, `detections.json` and `sam_masks.npz` (no evaluator) gives byte-identical `scene*.json`. A static no-oracle-token test covers `scene.py` and `detect.py`.
- [verified] **Gemini caching**: the N images are byte-identical to P2b's, so 642 of 704 images reuse a P2b response keyed by RGB sha256. Only 62 calls were new.
  - [interpretation] For an identical input this is equivalent to one draw of the same model. It does mean N carries **no new detector randomness** relative to P2b.

## Ablations (dev; the predeclared ablation plus one post hoc, marked)
| variant | surviving hypotheses (11 scans) | phantoms | max shelf error | grounding |
|---|---|---|---|---|
| full pipeline | 22 | 0 | 3.7 mm | 11/11 |
| no 3D filter (predeclared) | 22 | 0 | 3.7 mm | 11/11 |
| no lift cleanup (self-mask + floor band) — *post hoc* | — | 0 | 3.7 mm | 11/11 |
| **neither** — *post hoc* | 70 | **48** | **3.2 m / 61°** | **5/11** |

- [verified] The predeclared ablation shows no effect because the lift cleanup had already removed every false-positive mask before association: gripper/base "shelf" boxes fall inside the self-mask, and whole-image boxes produce floor-only masks.
- [interpretation] With both defenses removed, phantom "shelf" hypotheses cluster on the robot and steal the shelf binding in 6/11 scans. **Two independent defenses, each sufficient on dev.** See `viz/V3_ablation_hypotheses.png`.
- Per-view atoms vs map-level vote: 130/145 views (90%) carry an all-correct atom set, while the vote is correct in 11/11 scans.

## Deviations from the spec (dev-time, logged)
1. "DBSCAN eps 2 cm" is implemented as 26-connected components on 2 cm voxels (same intent, no sklearn).
2. The goal vote is computed *before* the filter, because the filter needs the movable/fixture roles. The vote uses atoms only, no geometry.
3. A robustness fix: `min_area_rect` falls back to a joggled hull and then a PCA box for degenerate point sets. A unit test exposed it; the dev outputs are unchanged.
4. Ablation switches (`use_self_mask`, `use_floor_band`, default on) were added after the first result.

**No parameter was tuned:** all `SceneParams` are the spec defaults.

## Caveats (say these on the slide)
- **Idealized sensing**: noise-free sim depth (D1), exact proprioception, a static scene, one asset. Millimetre errors are an upper bound on what is achievable, not a real-robot prediction.
- **Shelf n_eff = 1**: same shelf and same views in all 11 scans, so the shelf numbers are a single measurement.
- **Shelf geometry is a prior** (D3a, "known furniture model"). Only its pose is perceived. This does not transfer to PrplLab3D or the real robot; (b) comes later if time allows.
- **Cube yaw was tested only at 0°**: Shelf3D never samples yaw, so yaw robustness is untested.
- A systematic +2 mm cube height and +3 mm shelf z offset [interpretation: floor/render bias]. It is below the targets and was not chased.
- [hypothesis] Given these errors, perception should not be the limiting factor in P3; the expected failures, if any, are in planning and execution.

## Files
`metrics.json` · `index.json` · `viz/V3_topdown_estimates.png`, `viz/V3_ablation_hypotheses.png`, `viz/{N_seed0,S_corner_a}_scene.rrd` (gitignored, in the manifest) · `results/gemini_ledger.jsonl` · `data/<unit>/{views,evaluator,detections.json,sam_masks.npz,scene*.json,fused_1cm.npz}` (gitignored; `manifest.json` has 2202 files with SHA256).
