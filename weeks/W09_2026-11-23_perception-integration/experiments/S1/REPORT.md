# S1 single entry point `run_episode(EpisodeConfig)` · REPORT · 2026-11-18 · prpl-ws-0
Spec `../../sessions/2026-11-18_spec_s1.md` (approved; H6 pre-registered at workspace `48cb715`). Runs at homeostasis `340fc48` (`CODE_SHA`); later commits add only the checker and the diagram. $0, no API calls, PRPL repos clean at `3f57bb6` / `0c13d8b`.

## What was built
- `src/homeostasis/pipeline/{config,episode}.py`: `EpisodeConfig` (arm defaults, JSON round-trip, config hash) and `run_episode`, composed of scan / detect / scene / state / plan+execute / evaluate stages that reuse the frozen modules unchanged.
- Hooks: E1 `planner_belief_delta_mm`, E2 `env_overrides` + `planner_dims`, E3 `depth_noise`. Live detection is a pixi subprocess wrapper that raises `PermissionError` unless `allow_paid`.
- `src/homeostasis/eval/kinder_probe.py`: evaluator-only reverts, events, release gap, on_top, clean.
- D1 moved to `src/homeostasis/planning/kinder_patch.py`; `p3_planner_patch.py` re-exports it. Old scripts are otherwise unchanged.
- CLI `experiments/w09/run_episode.py`; checker `s1_check.py`; diagram `s1_v1_diagram.py`; `CONTEXT/ARCHITECTURE.md` rewritten for W09.

## Commands
`run_episode.py --preset P3 --cache-root P3/{dev,heldout} --seeds …` → `regression/` · `--preset E1 --cells ctrl z+5 z-3 s-10 hx-3 y-50 --seeds 0` → `e1_parity/` · `--config smoke_configs.json` → `smoke/` · `s1_check.py` → `results.json` · `s1_v1_diagram.py` → `viz/V1_pipeline.png`.

## Acceptance [verified]
- **A1 65/65.** Dev 0–2 + held-out 10–19 × {R0, R1, R2, R1u, R2f} match P3 `runs_v2` / `runs_v3` on outcome, plan sha256, steps and D1 `patched_sha256`. Recomputed R2/R2f scenes equal the cached scenes exactly (max diff 0.0).
- **A2** E1 parity, 6/6 cells: sha, outcome, reverts and events identical.
- **A3** Live D6r2 scan, dev seed 0: actions and all 64 view npz arrays byte-equal to the cache. The R1 and R2 (cached detections, RGB digest check) episodes after the live scan have P3-identical sha.
- **A4** `depth_noise` None vs σ = 0: scene diff 0.0, same sha. The σ = 2 mm smoke and the `env_overrides` spacing-0.29 R1 live-scan smoke both ran end to end.
- **A5** D1 patched sha unchanged; the token test passes for the estimator stages. **A6** pytest 157/157 (+20). **A7** ARCHITECTURE.md and V1 done.

## H6 (pre-registered; `results.json["H6"]`)
- [verified] R1 = R1u release gap 0.443–0.451 mm, 0 reverts: g0 as predicted.
- [verified] **R2 gap 2.62–4.60 mm, only 4/13 inside the predicted [3.7, 4.3] → H6 as stated is falsified.** All 13 R2 runs have 0 reverts, are on_top and clean.
  - **Margin to the 5 mm release limit: 0.40–2.38 mm** (min 0.40 dev seed 2, 0.62 held-out seed 11).
  - The residual vs the shelf + hx model: mean −0.30, sd 0.61, range −1.16 to +0.78 mm. This is the measured cube-pose channel.
- **[interpretation, POST-HOC, n = 13]** The residual tracks the perceived cube **center-x** error almost exactly: residual = −0.03 − 0.99·δcx (r = −1.00). Adding −δcx leaves max |error| 0.08 mm.
  - Plausible mechanism: the book is grasped lying flat and placed standing on its x extent, so a grasp offset along x becomes a height offset.
  - Not pre-registered; it needs its own test, e.g. an E1-style δcx belief cell, predicted gain −1.
  - Correlations with cy (r = −0.25) and cz (r = −0.76) are weaker. cz's range is narrow (−2.0 to −1.6 mm), so its r is likely confounded with cx.

## Smoke observations (single episodes; not results)
- σ = 2 mm iid depth noise, R2 dev seed 0: **failed** (execution, 50 reverted steps, cube never released). This is a warning for E3, not an E3 result.
- Spacing 0.29, R1 privileged: success, clean, but **g0 = 1.28 mm** (vs 0.44 on the default shelf). g0 depends on the shelf geometry, so E2 windows must use a per-config g0.

## Deviations
- The run-log arm counts are unreliable: pybullet stdout interleaves with the print lines. All checks read `result.json` instead.
- One script edit failed and was re-applied, and the docs link `docs/interfaces.md` was dangling (no such file); neither affects results.
- The live-detection path was not executed (by design).
## Files
`regression/{dev,heldout}/seed*_*/` (result.json, scene.json) · `e1_parity/` · `smoke/` (live-scan `data/` gitignored, in `manifest.json`) · `smoke_configs.json` · `results.json` · `viz/V1_pipeline.png` · `run_log_*.txt` · `CODE_SHA`.
