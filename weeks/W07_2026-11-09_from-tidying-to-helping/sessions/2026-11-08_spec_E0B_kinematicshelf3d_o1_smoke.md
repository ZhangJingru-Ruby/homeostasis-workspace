# Spec: E0-B KinematicShelf3D-o1 single-episode TAMP smoke test (v0.1, DRAFT, awaiting go)

Date: 2026-11-08 | Status: proposed, NOT approved | Type: engineering smoke test, no scientific claim

## 1. Purpose and non-goals
Purpose: obtain ONE recorded, reproducible outcome (success/failure, errors, config, frames) of the existing KinDER bilevel baseline on `kinder/KinematicShelf3D-o1-v0` on this Mac. It answers only: does the unmodified baseline install and run locally?
Non-goals: no planner edits or replacement, no paid API, no merge, no broad dependency refactor, no perception/belief/preference, no multi-seed statistics, no touching `homeostasis-env-support` or the at-home repo. It says nothing about WHEN/WHERE or b1 vs b2.

## 2. Pinned inputs (read-only inventory, 2026-11-08)
- [verified] kinder-upstream @ 3f57bb6: kindergarden 0.2.5, python >=3.10,<3.13, pins pymunk==7.1.0, mujoco~=3.3.0, pybullet-arm64>=3.2.8.
- [verified] kinder-baselines @ 0c13d8b: kinder_bilevel_planning 0.1.0 needs kindergarden>=0.2.4, bilevel_planning>=0.1.4, prpl_utils>=0.0.7, pybullet_helpers>=0.1.2, hydra-core, hydra-joblib-launcher. kinder_models 0.1.0 needs kindergarden>=0.2.4, bilevel_planning>=0.1.2.
- [verified] bilevel-planning-src = extracted PyPI sdist 0.1.4 with NO own .git. `git rev-parse` there returns the workspace commit 30ea712, which is not a planner version. Identify it by version + file-tree hash instead.
- [verified] Python: uv cpython 3.11.15 aarch64 available; system python 3.9.6 is unusable. uv 0.11.17. No existing venv.
- [verified] Existing test (kinder-bilevel-planning/tests/env_models/geom3d/test_shelf3d.py:225) uses o2 with max_abstract_plans=1, samples_per_step=1. Hydra yaml `kinematic-shelf3d-o1.yaml` exists (num_objects 1, max_eval_steps 500, max_skill_horizon 1000). So there is no existing run evidence for o1 under any config.
- [missing evidence] wheel availability of pybullet-arm64, mujoco 3.3.x, pymunk 7.1.0 for cp311 on this macOS; pyperplan version pulled by bilevel_planning; whether rgb_array rendering works headless on this Mac.

## 3. Environment isolation
- venv outside all repos and outside workspace git: `uv venv --python 3.11 ~/.venvs/e0b-kinder`.
- Editable installs from existing local clones, in this order, no extras: kinder-upstream, bilevel-planning-src, kinder-baselines/kinder-models, kinder-baselines/kinder-bilevel-planning. Add `pytest<9.1` only if the existing test is run.
- Step 0 gate: `uv pip install --dry-run` resolution first. If it needs a changed pin, an unpublished package, or a source edit: STOP and report.
- `git status` + HEAD of each clone recorded before and after; must be identical (no source modified).
- Network use = PyPI package download only. No API keys in the run environment (unset OPENAI_*/ANTHROPIC_* for the process).

## 4. Task and frozen config
Runner script written outside the repos: `weeks/W07_.../experiments/E0B/run_e0b.py` (public API only, ~60 lines).
- env: `kinder.make('kinder/KinematicShelf3D-o1-v0', render_mode='rgb_array')`; models: `create_bilevel_planning_models('shelf3d', obs_space, action_space, num_objects=1)`.
- agent: `BilevelPlanningAgent(seed=0, max_abstract_plans=10, samples_per_step=3, max_skill_horizon=1000, heuristic_name='hff', planning_timeout=60.0)` = conf/config.yaml defaults + the o1 yaml. max_eval_steps=500. `env.reset(seed=0)`.
- Loop mirrors the existing test: agent.reset(obs, info), then step / env.step / update. Re-verify method names in agent.py before running.
- config.json is written BEFORE the run. One episode, one seed, one attempt. Planner failure or timeout is recorded as the outcome: no retry, no tuning.

## 5. Recording (runs/2026-11-08_seed0/)
versions.txt (python, platform, uv pip freeze, git SHAs, sdist tree hash), config.json, run.log (stdout+stderr), result.json (success, terminated/truncated, steps, reward, planning_time, exec_time, exception type + traceback, abstract plan operators if exposed), frames/ (PNG at reset, every 25 steps, final; if render fails keep the exact error, no workaround), git-status before/after.

## 6. Acceptance and stop/go
- Engineering pass = env builds, agent.reset either returns a plan or fails with a recorded error, and all files in section 5 exist. This is NOT task success.
- Outcome classes, all valid receipts: A task success; B planner failure/timeout; C env or render error; D install failure.
- Stop immediately if: source edit needed, pin change needed, API key needed, planning exceeds 60 s, or total wall clock exceeds 15 min.
- Anything beyond this (second config, more seeds, Linux server run) needs a separate approved spec.

## 7. Decisions needed from ZJR before go
1. venv at `~/.venvs/e0b-kinder` (recommended) or inside the week folder?
2. Primary config = Hydra defaults (recommended; closest to the baseline entry point) vs the test-style config (1 plan, 1 sample)?
3. Approve PyPI downloads for the dependency install (no paid API involved)?

## 8. Parallel track
Read-only PR-readiness review of `homeostasis-env-support` is delegated to a subagent; its report is returned separately and is not part of this spec's execution.
