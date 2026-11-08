# 2026-11-08 · E0-B: KinematicShelf3D-o1 local smoke test

**Goal:** bounded engineering check — can the unmodified KinDER bilevel baseline build and run one episode of `kinder/KinematicShelf3D-o1-v0` on this Mac? PR-readiness review of `homeostasis-env-support` was requested in parallel, then scoped out by Ruby.

**Discussed:** env isolation (uv venv outside all repos); Hydra defaults vs test-style config; dependency gate before install; what counts as a valid receipt (A success / B planner failure / C env or render error / D install failure); whether the PR branch affects Shelf3D.

**Decided:** Shelf3D smoke test only, no PR work (Ruby). venv at `~/.venvs/e0b-kinder`; config = `conf/config.yaml` defaults + `kinematic-shelf3d-o1.yaml`; PyPI downloads only, no paid API.

**Produced:**

- Result: **A (task success)**. planning 41.6 s / 60 s budget, exec 1.17 s, 210/500 steps, reward −210, terminated, 10 frames, no render errors.
- Env: CPython 3.11.15 arm64; kinder-upstream 3f57bb6, bilevel-planning 0.1.4 sdist, kinder-models + kinder-bilevel-planning 0c13d8b; 99 pkgs.
- Paths: `experiments/E0B/run_e0b.py`; `experiments/E0B/runs/2026-11-08_seed0/` (versions, config, logs, result.json, frames, git before/after); spec `sessions/2026-11-08_spec_E0B_kinematicshelf3d_o1_smoke.md`.
- Runner bugs found (not baseline): missing `kinder.register_all_environments()`; `AgentFailure` derives from `BaseException` so `except Exception` in existing tests would miss it; artifacts initialled written outside the run dir.
- [verified] No source modified: both repos clean before/after; sdist tree hash moved only from editable-install `.egg-info`.

**Open / next:**
- [hypothesis] planning time on 1 object (41.6 s) leaves little headroom for larger scenes; treat timeout as an explicit variable before multi-seed runs.
- PR line closed for now; branch `homeostasis-env-support` untouched.
- No scientific claim: one seed, no preference/belief, nothing about b1 vs b2.
