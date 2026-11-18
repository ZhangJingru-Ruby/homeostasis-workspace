# E1c cube-center belief · REPORT · 2026-11-18 · prpl-ws-0
Pre-registered amendment in `../../sessions/2026-11-18_spec_e1-tolerance-map.md` (workspace `2d3b799`). Code: homeostasis `2451eb9` (`run_episode`, arm R1 + D1, obs `cube0.pose_*` += δ). 57 runs (dev seeds 0–2), 0 crashes, $0, 33 s.
Command: `run_episode.py --out E1c/runs --preset E1 --cache-root P3/dev --seeds 0 1 2 --cells cx±{1,2,3} cy±{1,2,3} cz±{1,2,3} z+3_cx+3`.

## Results [verified] (`results.json`; g0 = 0.444 / 0.450 / 0.445 mm per seed)
| cells | official | clean | release gap | reverts |
|---|---|---|---|---|
| cx −1 / −2 / −3 | 3/3 each | 3/3 each | g0 + 1.000 / 2.000 / 3.000 (residual 0.000) | 0 |
| cx +1 / +2 / +3 | 3/3 each | **0/3** each | 1.16 / 0.16 / 2.09 (collision-revert regime) | 1 / 1 / 2 |
| cy ±1..3 | 3/3 | 3/3 | g0 (residual 0.000) | 0 |
| cz ±1..3 | 3/3 | 3/3 | g0 (residual ≤ 0.001) | 0 |
| z +3, cx +3 (compensation) | 3/3 | 3/3 | g0 − 0.009 | 0 |
- **H7 confirmed:** cx enters the release gap with gain −1. A positive belief error collides with the board, exactly like z −1..−3 in E1 (gaps 1.15 / 0.14 / 2.05, reverts 1 / 1 / 2). Compensation holds.
- **H8 confirmed:** cy and cz do not enter the gap (|Δ| ≤ 0.001 mm over ±3 mm). No grasp-side failure from cz.
- ⇒ The S1 post-hoc finding is now prospectively confirmed. Model for E2/E3: **release gap = g0 + δz + 2δs + 2.5δh + δhx − δcx** (z, s, h shelf belief; hx, cx cube belief; δ = belief − truth). It holds exactly in the no-collision regime; clean success requires 0 ≤ Δz < 5 − g0.
- [interpretation] The mechanism is consistent with the book being grasped lying flat and placed standing on its x extent (the place formula's `half_x` term). It was not verified visually.
## Caveats
- Dev seeds only; one shelf; R1 + D1. Perception errors in cx also shift the place xy; that effect is not measured here (cy is null for the gap).
