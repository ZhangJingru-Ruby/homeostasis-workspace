# E3 depth-noise ablation · REPORT · 2026-11-18 · prpl-ws-0
Spec `../../sessions/2026-11-18_spec_e3.md` (pre-registered at workspace `91a0d65`; execution delegated). Code: homeostasis `0064111` (`run_episode` `depth_noise` hook). 150 episodes (held-out 10–19, arm R2), $0, 134 s, 0 env errors.
Commands: `run_episode.py --out E3/runs --config E3/e3_configs.json` → `e3_check.py --x experiments`.
## Results [verified] (`results.json`, `viz/V7_depth_noise.png`; median |belief − truth| in mm)
| noise | n | clean | official | release refused | not clean | no plan | shelf z | cube hx | cube cx | Δz |
|---|---|---|---|---|---|---|---|---|---|---|
| iid 0 | 10 | 10 | 10 | 0 | 0 | 0 | 3.15 | 0.41 | 0.50 | 3.30 |
| iid 1 mm | 20 | 11 | 11 | 9 | 0 | 0 | 3.15 | 1.79 | 0.60 | 4.65 |
| iid 2 mm | 20 | 4 | 4 | 16 | 0 | 0 | 3.15 | 3.36 | 0.95 | 6.81 |
| iid 5 mm | 20 | 5 | 5 | 15 | 0 | 0 | 3.17 | 6.90 | 3.34 | 12.8 |
| iid 10 mm | 20 | 2 | 6 | 10 | 7 | 1 | 3.42 | 9.76 | 12.9 | 24.0 |
| iid 20 mm | 20 | 0 | 0 | 0 | 0 | 20 | 4.99 | 14.7 | 28.9 | 44.6 |
| k·z², k 1.5 | 20 | 13 | 13 | 7 | 0 | 0 | 3.44 | 1.34 | 0.71 | 4.19 |
| k·z², k 3.0 | 20 | 0 | 0 | 20 | 0 | 0 | 4.93 | 2.44 | 0.94 | 7.24 |
- **P-E3-0 confirmed:** σ = 0 reproduces the P3/S1 R2 plan sha256 on 10/10 seeds.
- **P-E3-model, outcome level: 117/121** determinate episodes match (8 undetermined, 21 no plan). The 4 mismatches are all at iid 10 mm, where cube errors exceed 10 mm.
- **P-E3-model, gap level: falsified.** Only 27/45 clean successes are within ±0.15 mm of g0 + Δz (max 1.38 mm). [interpretation, POST-HOC] The residual correlates with the cube **yaw** error (r = +0.75, range −2.7° to +0.8°; P3 had ≤ 0.2°). A plausible mechanism: the yaw error at grasp becomes a tilt when the book is stood up.
- **P-E3-trend:**
  - The clean rate drops below 10/10 already at σ = 1 mm (11/20). The pre-registered "non-increasing" fails once: 4/20 at 2 mm vs 5/20 at 5 mm, within binomial noise.
  - Shelf z error ≪ σ: confirmed. It stays at its +3.15 mm bias up to σ = 5 mm and reaches 5.0 at 20 mm.
  - Cube terms dominate: confirmed. hx dominates at σ ≤ 5 mm, cx at σ ≥ 10 mm.
## Interpretation
- [verified from code] The cube xy extents come from min/max of the points in the fitted frame (`perception/scene.py:179`). [interpretation] Noise pushes the extremal points outward, so hx inflates and the book is placed too high. This is why the dominant failure at σ ≤ 5 mm is **release refused**, not collision.
- [interpretation] Multi-view fusion does average the shelf (thousands of board points). The loop is nevertheless fragile at σ ≈ 1–2 mm, because two estimator biases already consume the ~4.5 mm one-sided window: shelf z +3.15 mm and the extremal-extent cube fit. The answer to the plan question "does fusion average noise below the E1 tolerance?" is: **for the shelf yes, for the cube extent no**.
- W10 candidates (not decided):
  - percentile cube extents and shelf-z bias removal (perception);
  - place-on-contact (planner, removes the window altogether).
## Caveats
- Parametric noise on depth only: no RGB noise, exact proprioception, cached detections (RGB unchanged).
- 1–2 noise draws per seed; the k·z² values are not a calibrated sensor model.
## Files
`e3_configs.json`, `runs/<level>[_n<k>]_seed<N>/` (result.json, scene.json), `results.json`, `viz/V7_depth_noise.png`, `CODE_SHA`, `run_log.txt`.
