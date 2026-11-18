# Spec P4 — D3(b): perceive the shelf geometry instead of assuming it · 2026-11-17 · DRAFT, waiting for Ruby "go"
Follows P3. Frozen: scan `W09-P2-D6r2`, detector Gemini-ER-2-preview, P2c v1.1 (D3a), planner patch D1. Coding in the main thread. Time-box: **1 working day**. The meeting deck has priority if this overruns.

## Question and why it matters
- In P3 the shelf's dimensions and layer heights came from the config (D3a, a "known furniture model"). Only its pose was perceived.
- On PrplLab3D or a real robot the furniture model is unknown. Can the geometry the planner needs (board thickness h, layer spacing s, number of layers n, width w, depth d, support width) plus the pose be estimated from the scan well enough for the **closed loop** to succeed?
- P3 showed that "well enough" is set by the planner, not by us: shelf z needs ~1–2 mm. So this spec measures the planner's tolerance first.
- [hypothesis] The place height is 2(s + h) + h/2 + const, so errors in s and h are amplified about 2× and the tolerance on s is below 1 mm.
- [hypothesis] At about 3 m the z-buffer depth error on the shelf is about 2.6 mm (P2a). Single-point noise is larger than that tolerance, so **averaging over many board points** is the only route to it, and it may fail. Either result is informative.

## Facts [verified 2026-11-17]
- The real env accepts `kinder.make(ENV_ID, config=Shelf3DEnvConfig(shelf_pose=..., shelf_spacing=...))`, and the obs reflects it.
- The KinDER place skill hard-codes a world-frame approach (−y offset, fixed rpy), so **shelf yaw ≠ 0 is out of scope** (a planner limitation, noted).
- The planner places on layer index 2, so n ≥ 3 is required.

## Part A — planner tolerance sweep (privileged state, dev seeds 0–2, D1-patched planner, $0)
- The real env keeps the true shelf. The planner config perturbs **one** parameter by δ, and we record plan found and env success.
- Values:
  - shelf z, s, h: δ ∈ {±1, ±2, ±3, ±5, ±10} mm;
  - w, d: δ ∈ {±10, ±20, ±50} mm;
  - support width: δ ∈ {±5} mm;
  - shelf x/y: δ ∈ {±10, ±20, ±50} mm.
- Output: per-parameter tolerance = the largest |δ| with 3/3 success on both signs. This is the accuracy spec for D3(b).

## Part B — D3(b) estimator (`scene.py::fit_shelf_geometry`; develop on dev seeds 0–2 only)
- **Generic structural prior only:** a gravity-aligned rectilinear shelf made of N equal horizontal boards plus 2 vertical side panels. No dimensions are given.
1. **Frame:** footprint yaw from the minimum-area rectangle of the shelf points' xy, plus the v1.1 front rule.
2. **Boards:** points away from the side panels (|x_local| < w/2 − 3 cm). A z-histogram (1 mm bins) gives each board's top and bottom; boards = peak pairs.
   - h = median(top − bottom);
   - s = median gap between consecutive boards (bottom of k+1 minus top of k);
   - n = number of boards; shelf z = the bottom board's center.
3. **Panels:** the x extents give w (inner faces) and the support width; the y extent gives d; the xy center gives the position.
- **Output:** a `ShelfModel` with the estimated dims and pose. Report each estimate's error against the truth **and against its Part A tolerance**.
- **Freeze** in `docs/YYYY-MM-DD_method_freeze_d3b.md` before Part C's variation set is run.

## Part C — closed loop (P3 harness; arms R1 privileged, R2a = P2c v1.1/D3a, **R2b = D3b**)
1. **Dev seeds 0–2**, default shelf, cached detections, $0.
2. **New shelf-variation set V**, evaluator-generated, **seeds 30–41**: never used before, and seeds 3–9 stay untouched. This is the **first test where the shelf varies**: it gives the shelf n_eff > 1 and is the independent check of D1/D2 that P3 lacked.
   - V = 6 shelf configs × 2 seeds, all yaw 0:
     - default dims at (1.7, 2.4) and at (2.3, 2.4);
     - spacing 0.22 and 0.29 at the default pose;
     - thickness 0.019;
     - (spacing 0.29 + position (2.3, 2.4)).
   - R1 plans with the **true** variant config. R2a uses default dims, which are **wrong** for the spacing/thickness variants by design; that shows the cost of the prior. R2b uses its estimates.
   - **Fresh Gemini calls** (a moved shelf changes the images); estimated ≤ $1.5, **cap $2**.
   - Pre-check: the scan sees the shelf in each variant (oracle shelf px ≥ 500 in ≥ 2 views). If not, that variant is reported as "out of scan coverage" and not run.
3. **Metrics:** success k/N per arm; R2b failure category (perception = any geometry error beyond its Part A tolerance / planning / execution); matched comparisons R1–R2b and R2a–R2b.

## Discipline
- D3(b) is developed and tuned on dev only. V is run **once** after the freeze, and a crash is handled as in P3 (report, fix, re-run, disclose).
- No changes to the detector, P2c v1.1 or D1.

## Questions for Ruby (recommendation first)
- **Q1** Build the shelf-variation set V, with ≈ 12 episodes and fresh Gemini calls (cap $2): **yes** (it fixes shelf n_eff = 1 and validates D1/D2) / no (dev only).
- **Q2** Are the V configs as listed OK (no yaw variants, because of the planner's world-frame approach)?
- **Q3** Approach + re-scan stays **out of scope** (W10) even if the far-scan geometry misses tolerance; we report the gap instead. Agree?
