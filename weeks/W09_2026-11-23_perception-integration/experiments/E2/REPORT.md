# E2 shelf-variation set V · REPORT · 2026-11-18 · prpl-ws-0
Spec `../../sessions/2026-11-18_spec_e2.md` (pre-registered at workspace `2c4a93a`; execution delegated by Ruby). Code: homeostasis `0064111` (`run_episode`). Gemini: **896 fresh calls, $1.765** (cap $2.00; overall delegated cap $10), 3 parse errors (text refusals). 14 never-used seeds (30–43), one run per arm.
Commands: `run_episode.py --config e2_scan_configs.json --scan-only` → `p2c_detect.py --root E2 --no-cache --cap 2.0` (pixi) → `run_episode.py --config e2_configs_R1.json` / `e2_configs_R2.json` → `e2_check.py`. Coverage pre-check passed 14/14 (`coverage_precheck.json`).
## Results [verified] (`results.json`, `viz/V8_shelf_variation.png`; ✓ = clean success, C = collision reverts, R = release refused, P = no plan)
| config | R1 privileged | R2a perceived (D3a dims, D1) | R2f frozen v1.0 |
|---|---|---|---|
| V1 pose (1.7, 2.4) | ✓ ✓ | ✓ ✓ | P P |
| V2 pose (2.3, 2.4) | ✓ ✓ | ✓ ✓ | P P |
| V3 spacing 0.22 | P P | P R | P P |
| V4 spacing 0.29 | ✓ ✓ | C (official success) · R | P P |
| V5 thickness 0.019 | ✓ ✓ | ✓ ✓ | P P |
| V6 spacing 0.29 + (2.3, 2.4) | ✓ P | C (official success, cube 13.9 mm **below** the board top) · R | P P |
| V7 shelf z +30 mm | C C (official success) | ✓ ✓ | P P |
- **P-model (primary): 13/13 determinate per-episode predictions match.** Clean-success gaps match g0 + Δz within 0.026 mm. (Undetermined/no-plan: V3 s34 no plan.)
  - Deviation: the checker first scored "release refused after 36/83 collision reverts" as a mismatch for predicted "not clean". The pre-registered rule counts any non-clean outcome; fixed before reporting.
- **P-R1 falsified:** 11/14 official, 9/14 clean.
  - V3 (spacing 0.22) and V6 s41: the frozen KinDER planner times out (60 s). Diagnosis (`diag_spacing/`): spacing 0.22 fails 2/2, 0.23–0.24 seed-dependent and slow (9–21 s), 0.254 takes 0.6 s ⇒ a **planner feasibility boundary**, not a pipeline bug.
  - V7: success, but 1 reverted step in the place approach (both seeds).
  - The stop condition (> 2 R1 failures) triggered; continuing was decided under delegated authority (DECISIONS).
- **P-R2a:**
  - **Pose variants V1, V2, V7: 6/6 clean** (D1 + D2 generalize to shelf position and z +30 mm), but gaps are 3.96–4.67 mm, i.e. **margins 0.33–1.04 mm** to the 5 mm limit.
  - Wrong spacing (V3, V4, V6): 0/6 clean, as predicted. Two of them are official "successes" that are not physical (C).
  - **V5 thickness: 2/2 clean, contrary to the dims-only P-R2a prediction but as P-model predicts:** the D3a ICP shifted the shelf z by +15 mm, which cancels the −15.75 mm thickness term (layer-2 top error −0.77 mm).
- **P-R2f confirmed, 0/14:** 6 "No plan" and 8 `AssertionError` raised inside the planner during planning (not investigated; v1.0 yaw −π belief).
## Perception [verified] (`results.json["perception"]`)
- Correct dims (V1, V2, V5-xy, V7): shelf dx +1.6 to +1.9 mm, |dy| ≤ 0.9 mm, yaw ≤ 0.08°, **shelf z +3.18 to +3.27 mm on every pose**. This is the same bias as P3 (+3.15), so it is a property of the estimator, not of one pose.
- Wrong dims: the ICP z shift is −35 mm (s 0.22), +43 mm (s 0.29), +15 mm (h 0.019). Cube center ≤ 1.2 mm, hx +0.0 to +0.7 mm.
## Interpretation
- [interpretation] Closed loop beyond the default shelf (G1): pose changes are handled, n = 6 episodes. The binding constraint is the KinDER place window. Of its ~4.5 mm, about 3.2 mm are consumed by a systematic shelf-z bias, so every R2a success sits within ~1 mm of release refusal.
- [interpretation] The D3a prior fails for spacing errors and only accidentally survives thickness errors. The release-gap model predicts both, because it uses the logged belief errors.
- Missing evidence: n = 2 per config; idealized depth (see E3); planner timeouts at tight spacing would need longer planning or a different place skill (W10).
## Files
`e2_V.json`, `e2_*configs.json`, `coverage_precheck.json`, `runs/<V>_seed<N>_<arm>/` (result.json, scene.json), `diag_spacing/`, `results/gemini_ledger.jsonl`, `viz/V8_*.{png,gif}` (GIF re-runs sha-identical), `video/` (MP4 gitignored), `data/` (gitignored; `manifest.json`).
