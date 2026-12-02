# G1 SHAs and environment | recorded 2026-12-01 ~22:45 EST (prpl-ws-0)

| repo | branch | SHA | dirty |
|---|---|---|---|
| code/homeostasis | w11-human-loop | base `e16a42c` (G0) → G1 commits `548a68e` (package + config g1_v1 frozen before the first rollout), `20dd6c8` (GIF captions), **`d6c65dd`** (viz, test isolation; all final evidence) | 0 tracked changes; local commits, not pushed (push at `/end`) |
| code/homeostasis_s2 | w09-s2-cutamp | `d30fa12` | 0 |
| code/kindergarden | HEAD | `3f57bb6` | 0 |
| code/kinder-baselines | HEAD | `0c13d8b` | 0 |
| references/tiptop | HEAD | `d8f5afd` | 0 |

Python 3.11.17 (`code/homeostasis/.venv`): bilevel_planning 0.1.4 · gymnasium 1.4.0 · imageio 2.38.2 · kinder_bilevel_planning 0.1.0 · kinder_models 0.1.0 · kindergarden 0.2.5 · matplotlib 3.11.2 · numpy 1.26.4 · pillow 13.0.0 · pybullet_helpers 0.1.2 · relational_structs 0.0.1 · scipy 1.14.0 (pybullet as in G0/SHAS.md). Unchanged from G0.

Evidence provenance by SHA: **every G1 evidence file was (re)produced at `d6c65dd`** — T3 `obs_poses/`, F1 `f1/`, `persistence/`, `g0_completion_reannotation.json`, rollout matrix + diagnostics, `regression/post`, `regression/g0_rerun`, `viz/`. Earlier runs (T3 before the guard fix; matrix at `20dd6c8`, kept as `rollouts/index_matrix_20dd6c8.json`) are identical to the `d6c65dd` runs (timing fields excluded). `regression/pre` at `e16a42c`.
