# E1 KinDER planner tolerance map · REPORT · 2026-11-18 · prpl-ws-0
Spec: `../../sessions/2026-11-18_spec_e1-tolerance-map.md`, approved (Q1 R1, Q2 yes, Q3 yes); grid and predictions pre-registered at workspace `4c93f06`. Code: `homeostasis` `w09-perception` harness `3c997ba`, summary `e1_summarize.py` (committed after the runs; it only reads them). 180 runs (A1 171 + A2 9), 0 crashes, 0 env errors, $0, run time ~100 s + 5 s.
**E1b amendment** (cube half extents; pre-registered at workspace `81b3bc8`, harness `24e9e0c`): 57 runs plus a 3-run ctrl regression. The ctrl regression is identical to A1 except for timing fields. 0 crashes.

## Headline (dev seeds 0–2; real env = true default shelf and cube; only the planner's belief is perturbed)
| parameter | tol− / tol+ (official) | **T official** | **T clean** (no reverted step) | note |
|---|---|---|---|---|
| shelf z | 5 / 3 mm | **3 mm** | **0** | every −δ collides with the board |
| spacing s | 3 / 2 mm | **2 mm** | **0** | gain 2 on place height |
| thickness h | 3 / 1 mm | **1 mm** | **0** | gain 2.5 on place height |
| x, y, w, d | ≥ 50 / ≥ 50 mm | ≥ 50 mm | ≥ 50 mm | y −50: post-hoc "on top" fails in seed 0 (see H3) |
| support width | ≥ 5 / ≥ 5 mm | ≥ 5 mm | ≥ 5 mm | |
| cube half-x (vertical; E1b) | ≥ 3 / ≥ 3 mm | ≥ 3 mm | **0** | gain 1 on place height; every −δ collides |
| cube half-y, half-z (E1b) | ≥ 3 / ≥ 3 mm | ≥ 3 mm | ≥ 3 mm | no effect on the release gap |

- **D3(b) gate** (approved rule: go iff T(s) ≥ 3 and T(h) ≥ 3 mm): T(s) = 2, T(h) = 1 ⇒ **no-go by the rule**. Under "clean" both are 0. **Ruby accepted the no-go on 2026-11-18**: D3(b) goes to the W10 option list.
- Figures: `viz/V6b_tolerance_heatmap.png` (all cells), `viz/V6c_dz_collapse.png` (H1 mechanism).

## Mechanism
- [verified] Nominal release gap at δ = 0: **g0 = 0.44–0.45 mm** (cube bottom above the true layer-2 top). The episode terminates at the release step.
- [verified] **H1 holds wherever no collision occurs.**
  - In 30 no-collision runs with Δz ≥ 0, the measured gap = g0 + Δz, where Δz = δz + 2δs + 2.5δh. Max residual 0.012 mm.
  - The same Δz from different parameters gives the **identical** gap seed by seed (s−1 ≡ z−2, s+1 ≡ z+2, h−2 ≡ z−5: difference 0.000 mm).
  - **A2: 9/9 success, 0 reverts, gap = g0**, although each factor alone fails (z−10 1/3, s+5 0/3, z+10 0/3). Seeds 0 and 2 have plans byte-identical to the control.
  - Determinate H1 predictions: **20/21 match**. The one mismatch is s−5 vs z−10 (Δz = −10: 2/3 vs 1/3), inside the collision regime, where the planner's own (different) collision geometry changes its plan.
- [verified] **H2 asymmetry.**
  - **+ side:** failure = release refused once the gap exceeds 5 mm (`min_placement_dist`). Δz = +4 gives 3/3 (gap 4.43); Δz ≥ +5 gives 0/3. Bound Δ+ = 5 − g0 ≈ 4.56 mm.
  - **− side:** every run with Δz < 0 has ≥ 1 reverted motion step: the planned path enters the true board. "Success" happens because the colliding step is reverted, the cube stops above the board, and release is allowed within 5 mm.
  - At larger − errors KinDER also counts releases that are **not on top of the board**:
    - s−10 seed 0: gap −6.1 mm, cube center 157 mm in front of the shelf center (front edge at 127 mm);
    - h−5 seed 1: gap −37 mm;
    - h−10 seed 0: gap −7.2 mm.
    - These are evaluator AABB logs. [interpretation] The cube is touching the board's front face (within 5 mm), and `goal_reached` only checks cube z > 0.224 m. A real book would fall. The final video frame did not resolve this visually.
- [verified] **H3:** x, y, w, d, support give 3/3 with 0 reverts over ±50 mm (±5 mm for support).
  - Post-hoc: in y−50 seed 0 the cube center is 128.3 mm in front of the shelf center, 1.3 mm past the front edge, so it would tip.
  - [interpretation] The physical y tolerance = the margin of the sampled place offset: seed-dependent, ≥ 20 mm here.
  - w and d perturbations changed seed 1's sampled place pose (the planner's collision geometry differs), still 3/3.

- [verified] **E1b, H4 and H5 confirmed as pre-registered.**
  - **H4:** hx enters with gain +1. The gap = g0 + δhx, and hx−k gives the identical gap and reverts as z−k on every seed. The compensation cell (z −3, hx +3) is clean 3/3 with gap = g0.
  - **H5:** hy and hz leave the gap at g0 on every seed, clean 3/3 over ±3 mm. They only change the sampled plan (steps 184–211).
  - Determinate H1 + H4 predictions: **28/29 match**; the one mismatch is still s−5, in the collision regime. No-collision residual: max 0.012 mm over 42 runs.
  - ⇒ The book stands on its x extent, and the grasp (cube pose × fixed `GRASP_TRANSFORM_TO_OBJECT`) has no size term.

## Interpretation
- [interpretation] **The vertical budget is one shared, one-sided window on the place height.**
  - Clean: **0 ≤ δz + 2δs + 2.5δh + δhx < ~4.5 mm** (δhx from E1b). Below 0 the path hits the board (KinDER masks this by reverting the step); at ≥ 4.56 mm the release is refused.
  - Per parameter, if the others are exact: z ∈ [0, 4.5), s ∈ [0, 2.2), h ∈ [0, 1.8) mm.
  - The per-parameter T values are not independent budgets: z, s, h and the cube's vertical half extent share one Δz budget.
- [verified + interpretation] **This re-reads P3, counting the shelf term only.**
  - P3 held-out perceived shelf z = 0.0231 on all 10 seeds (true 0.02; one estimate, shelf n_eff = 1), so the shelf contribution is Δz = +3.1 mm, giving a gap ≈ 3.5 mm.
  - On that term alone, R2's 10/10 sits ~1.4 mm from the release-refused boundary.
  - **Adding E1b's hx term** (P3 perceived hx error +0.1 to +0.7 mm per seed): measured-channel Δz = +3.3 to +3.8 mm, so the predicted gap is 3.7–4.3 mm. **The margin to the 5 mm limit is ~0.7–1.3 mm**, on dev and held-out alike.
  - [hypothesis, contradicted] One channel is untested: the perceived cube **center** z error (−1.6 to −2.0 mm). If it entered the place height as −δcz through a shifted grasp, the predicted Δz would be +5.0 to +5.8 mm, and R2 would have been release-refused. The observed result is 10/10, so this channel does not act that way. Its real effect is [missing evidence]. The direct measurement is an instrumented R2 re-run on the cached P3 scenes ($0; see S1).
- [interpretation] **The window is set by KinDER conventions, not physics** (5 mm release rule, collision revert, no gravity).
  - On a real robot, too high = a drop (more tolerant); too low = a collision (worse than in KinDER).
  - So the KinDER-official − side (z −5 mm) is an artifact. Clean is the physically relevant number on that side.
- [interpretation] The official KinDER success has a loophole: release near any surface plus a z threshold. Reporting only official success would overstate robustness.

## Implications (D3(b) no-go and the clean/on-top metrics decided by Ruby 2026-11-18; the rest are proposals)
- **D3(b): no-go accepted → W10 option list.** The finding to report is the one-sided ~4.5 mm place-height window and its cause: an absolute layer-height place target plus the 5 mm release rule. W10 options:
  - (a) planner-side: descend until contact or support, then release. This removes the − side collision and the + side refusal; arguably the right fix.
  - (b) perception-side bias: aim Δz at +2 mm, giving a symmetric ±2.2 mm window. Cheap, but a hack.
  - (c) a D3(b) geometry estimate needing |δz + 2δs + 2.5δh − 2| < ~2 mm. E3 tells whether that is reachable under depth noise.
- **E3:** judge the perceived shelf against the Δz window [0, 4.5) mm, not against "3 mm"; report the Δz distribution vs σ.
- **E2/E3:** **clean** and **on-top** are pre-registered next to official success (decided). Predictions for R2a with default dims [hypothesis]:
  - spacing 0.22: δs = +34 mm, Δz ≈ +68 mm ⇒ release refused, 0/2;
  - spacing 0.29: δs = −36 mm, Δz ≈ −72 mm ⇒ collision regime, not clean;
  - thickness 0.019: δh = −6.3 mm, Δz ≈ −16 mm ⇒ collision regime, not clean; the official outcome is unpredictable (cf. h−5 2/3, h−10 1/3).
- **S1:** make the release gap, reverted-step count and on-top check standard outputs of `run_episode`, so that E2/E3 (and a P3 R2 re-run at $0 on cached scenes) measure the real margin, including cube-size error.
- **Gap closed by E1b** (cube size). Still open: the effect of cube **pose** error (center z, x/y, yaw) on the grasp offset, and through it on the place height. Recommended: measure it directly (instrumented P3 R2 re-run) rather than add more cells.
- **Deck:** V6b plus V6c show "the planner, not perception, sets the accuracy spec", with a mechanistic model and a falsification test (A2).

## Validity (spec acceptance)
1. [verified] δ = 0 control reproduces P3 dev `runs_v2` R1: plan sha256 `8fe33a4f…` / `7e168c7f…` / `05fa1589…`, steps 208 / 210 / 185. The control passes an explicit default config, so this also shows that passing a config equal to the default is identity.
2. [verified] All 180 runs: real env config == default (asserted); scan replay matches the stored true obs; the planner-belief diff is logged per run and unit-tested (exactly the intended field).
3. [verified] pytest 137/137 (59 existing + 78 E1/E1b).
4. [verified] Determinism: 6 cells re-run with video (seed 0: ctrl, z+5, z−3, s−10, y−50, z−10_s+5) have the same plan sha, outcome, steps, reverts and events.
5. **Post-hoc, labelled:**
   - the "on-top / supported" metric (cube center inside the true board footprint, −0.5 ≤ gap ≤ 5 mm), added after A1 showed releases in front of the board;
   - the choice of the 6 video cells.
   - The pre-registered grid, predictions and metrics are unchanged.

## Caveats
- Dev seeds 0–2 only (N = 3 per cell), one shelf configuration, privileged state, open-loop execution, KinDER kinematic conventions.
- Boundaries are known only to grid resolution (e.g. the z+ boundary lies between 3 and 5 mm; 4.56 mm is the mechanistic value from g0).
- Seed-to-seed variation comes from the planner's sampled place offsets. Lateral margins are therefore seed-dependent and not a property of the shelf.

## Files
`runs/<cell>_seed<k>/result.json` (180) · `results.json` (cells, tolerances under official / clean / supported, H1 verdict, acceptance) · `viz/V6b_tolerance_heatmap.png` · `viz/V6c_dz_collapse.png` · `video/<cell>_seed0/overview_base_wrist.mp4` (6, gitignored, in `manifest.json`) · `run_log_{A1,A2,video}.txt` · `CODE_SHA` (A1/A2 `3c997ba`, E1b `24e9e0c`) · `run_log_E1b.txt`.
