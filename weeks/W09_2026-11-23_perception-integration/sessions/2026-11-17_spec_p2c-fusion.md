# Spec P2c — detections → 3D perceived scene (plan P2 fusion, D3, D6-iii) · 2026-11-17 · APPROVED (Ruby "go" 2026-11-17)
**Answers:** Q1 (a) known-fixture model, recorded in DECISIONS; (b) only if time remains after P2c (a) + P3. Q2 yes (cap $1.50). Q3 rule-based. Q4 estimate extents. Q5 targets as proposed.
Inputs are frozen: scan `W09-P2-D6r2`; detector Gemini-ER-2-preview (`docs/2026-11-17_method_freeze_detector.md`). Coding happens in the main thread per CLAUDE.md. Dev only (seeds 0–2 plus stress placements); held-out 10–19 run in P3 with the P2c method frozen.

## Question
From one D6r2 scan (64 unique RGB-D views), the frozen detector, SAM-2 and whitelisted proprioception, can we build the planning inputs P3 needs with no oracle access?
- **cube:** pose (x, y, z, quat) and half extents.
- **shelf:** pose, plus the geometry the planner gets through a config override.
- **goal:** on(cube, shelf).

What P3 consumes [verified, `shelf3d.py`, `object_types.py`]:
- State: cuboid {pose 7, grasp_active, object_type, half_extent ×3} and fixture {pose 7}.
- Shelf dims and layers live in `Shelf3DEnvConfig`.
- Env success: cube z ≥ shelf_z + spacing − 0.05 = 0.224 m with the gripper closed, computed from the **config** pose, so the evaluation stays independent of our estimate.

Known risks from P2b [verified]:
- Shelf-class false positives in 34/247 views (gripper, base, whole-image boxes).
- 3 whole-image "book" false positives.
- Per-view goal atoms unreliable (`holding(book)` ×11).
- Cube and shelf never appear together in one view.

## Method (estimator side: `src/homeostasis/perception/scene.py`; no oracle tokens)
1. **Detections:** frozen Gemini on the 64 unique images of each scan, cached by RGB sha256. P2b already holds results for seeds 0–2; a re-capture must reproduce identical image hashes, otherwise those images are re-called within the cap.
2. **Lift:** SAM-2 mask per box → minus the P1 robot self-mask → depth backprojection.
   - Floor plane by RANSAC on the fused map; points within 1 cm of the floor are dropped from object masks, since mask bleed lands there.
   - Keep the largest DBSCAN cluster (eps 2 cm).
3. **Label normalization:** head noun = last `_` token with digits stripped ("red_book" → "book").
4. **Association across views:** same head noun, and 3D centroid distance < 0.15 m or voxel overlap > 0. Merge greedily in view order.
5. **3D false-positive filter (predeclared, no instance-specific sizes):** keep a hypothesis only if
   - (i) ≥2 supporting views (D6r2 guarantees ≥2 views at ≥200 px everywhere in the spawn region);
   - (ii) a movable has max extent ≤ 0.30 m (generic graspable bound) and a fixture has max extent ≤ 2.5 m;
   - (iii) ≤20% of its mask pixels are self-mask.
6. **Goal grounding at map level:**
   - Majority vote of per-view atoms over (predicate, head nouns).
   - Bind each head noun to the surviving hypothesis with the most supporting views. Ties go to more points.
7. **Cube estimate:** fused points → top face (points ≥ max z − 1 cm) → minimum-area rectangle gives center xy, yaw (mod π, long axis) and x/y extents; z extent = top height − floor plane; center z = half the height. **Extents are estimated, not taken from the config** (Q4).
8. **Shelf (D3, Q1):**
   - **(a)**, the default to be frozen: known-fixture model. Dims come from the config. Shelf boxes from `create_pybullet_shelf` geometry are fit to the fused shelf points by ICP, initialized with the centroid plus PCA yaw over 4 yaw hypotheses; the best is kept. Output: pose, with layers following from the model.
   - **(b)**, time-boxed to 1 day and reported as secondary: layer heights from z-histogram peaks of near-horizontal-normal shelf points; dims from point extents.
9. **Approach + re-scan (D6-iii, rule-based, Q3):** implemented only if the far-scan shelf estimate misses the shelf targets below on dev. Otherwise it is recorded as unnecessary for Shelf3D.
10. **Output:** `PerceivedScene` JSON with objects {label, head noun, pose, half extents, support views, n points}, shelf {pose, geometry source a|b, layer z}, goal atoms, and provenance (detector `model_version`, prompt sha, code SHA, scan protocol).

## Dev data
- **N:** seeds 0–2, full D6r2 re-capture including self-masks and proprioception. Gemini is cached, $0.
- **Stress (Q2):** 8 evaluator-placed cube positions in the seed-0 scene, all **new** (not P2b's), each a full scan with Gemini on 64 images:
  - 4 at the corners region r 1.30–1.41 m;
  - 2 near the robot at r 0.33–0.40 m;
  - 2 at mid range r 0.7 m.
  - ≈512 calls, about $1.0 at P2b's measured $0.002/call. Hard cap $1.50.

## Evaluation (evaluator side `experiments/w09/p2c_eval.py`; dev; targets PROPOSED, Q5)
| quantity | target |
|---|---|
| cube found as a map object | 3/3 N and ≥ 7/8 stress |
| cube center error | median ≤ 20 mm, max ≤ 40 mm |
| cube yaw error (mod π) | ≤ 10° |
| cube extent error | ≤ 10 mm per axis |
| shelf position error | ≤ 20 mm |
| shelf yaw error | ≤ 3° |
| layer-1 top z error | ≤ 10 mm |
| phantom movables / phantom fixtures after the filter | 0 per episode |
| goal grounding = on(true cube object, true shelf object) | all episodes |

- **Leakage:** the estimator is re-run with the evaluator directory removed and must give byte-identical output. Static check: no oracle tokens in `scene.py` or `detect.py`.
- The plan's ablation for the meeting slide: the same metrics **without** the 3D filter (step 5) and with per-view atoms instead of the vote (step 6). This shows what each component buys.
- **Targets missed → report and STOP.** No tuning on held-out. Dev tuning of eps, thresholds and similar is allowed but logged, and frozen in `docs/YYYY-MM-DD_method_freeze_p2c.md` before P3.

## Deliverables
- `scene.py` with unit tests (lift/backprojection round trip, head-noun rule, association, filter, min-area-rect yaw, ICP on synthetic shelf points).
- `p2c_run.py` and `p2c_eval.py`.
- `experiments/P2c/REPORT.md`.
- **V3 meeting visuals:** Rerun `.rrd` (fused cloud, frustums, estimated vs GT boxes, shelf model) plus PNG screenshots.
- `PerceivedScene` JSONs for P3.

## Questions for Ruby (recommendation first)
- **Q1 Shelf geometry:**
  - **(a)** known-fixture prior (dims from the config, pose estimated), labeled "known furniture model". (b) is attempted and reported as secondary;
  - or require (b).
- **Q2 Stress dev scans** with Gemini, ≈$1.0, cap $1.50: **yes** (only 3 natural cubes otherwise) / no.
- **Q3 Approach + re-scan:** **build only if the far-scan shelf estimate misses its targets** / build it regardless (it is also a meeting demo).
- **Q4 Cube extents:** **estimate from points** / use the config `block_half_extents`.
- **Q5** Targets in the table as proposed?
