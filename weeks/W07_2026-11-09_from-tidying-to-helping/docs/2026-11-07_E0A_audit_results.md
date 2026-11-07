# E0-A Read-only Capability Audit — Results

**Date:** 2026-11-07 · **Status:** READ-ONLY, nothing executed, no files changed in any audited repo
**Deliverable:** plan.md §4 E0-A "reproducible readiness report"

## Provenance (every claim below belongs to one of these)

| Repo | Path | Commit | Date | What it is |
| --- | --- | --- | --- | --- |
| `kinder` (env library) | `code/kinder-upstream` | **3f57bb6** | 2026-10-21 | upstream env benchmark pkg `kindergarden`; **no planner code** |
| `kinder-baselines` (monorepo) | `code/kinder-baselines` | **0c13d8b** | 2026-10-21 | 11 packages; TAMP baselines live here |
| `kinder` (our fork) | `code/kindergarden-homeostasis-backup` | main **23001d4** / branch **ba37c7f** | 2026-08-21 | lagging ~2 months; `homeostasis-env-support` unmerged |
| `bilevel_planning` (external lib) | `code/bilevel-planning-src` | PyPI sdist **0.1.4** | 2026-06-11 | the actual SESAME search; **sdist extracted, not a git checkout** (no SHA/history); a stray nested `bilevel_planning-0.1.4/` dir remains inside |
| at-home repo | `code/homeostasis-at-home-backup` | main **e68754b** | — | our research layer |

**Method:** read-only inspection. "Verified" = read in code/config at the named commit. "Absent" = searched and found nothing; the search terms are stated. Nothing was executed or installed.

## 1. Where the TAMP code actually is

- **[verified] `kinder-bilevel-planning` does NOT contain the search.** It is a baseline *wrapper*. Every file imports from an external library: `from bilevel_planning.sesame import run_sesame`, `bilevel_planning.bilevel_planners.sesame_planner.SesamePlanner`, `bilevel_planning.abstract_plan_generators.heuristic_search_plan_generator.RelationalHeuristicSearchAbstractPlanGenerator`.
- **[verified] Therefore auditing "how TAMP works" requires a SECOND clone** of the `bilevel_planning` library (the "Sesame" planner, referenced as coming from a `prpl-mono` repo). We have not cloned it.
- **Two layers (verified):**
  - *Task/abstract:* relational A*/greedy-best-first over `GroundAtom`s; default `heuristic_name="hff"` (hFF) — `agent.py:36`, `experiments/conf/config.yaml:27`
  - *Motion/continuous:* refinement via `ParameterizedControllerTrajectorySampler` / `RelationalControllerGenerator`; local wrapper `logging_sampler.py:39`
- **Local search knobs only:** `max_abstract_plans`, `samples_per_step`, `max_skill_horizon`, `heuristic_name`, `planning_timeout` (`agent.py:28-38`). There is no local A* loop to cite.
- **Public entry point (verified, `src/kinder_bilevel_planning/agent.py`):**
  `BilevelPlanningAgent(env_models, seed, max_abstract_plans=10, samples_per_step=10, max_skill_horizon=100, heuristic_name="hff", planning_timeout=30.0)` → `.reset(obs, info)` plans once and caches → `.plan()` returns `[(state, action)]` → `.step()`/`.get_action()` pops.
  Model factory: `create_bilevel_planning_models(env_name, observation_space, executable_space, **kwargs) -> SesameModels`, dispatched in `env_models/__init__.py:18`.

## 2. Environment coverage — the advisor's step (a) DOES connect

**[verified] Shelf3D and PrplLab3D are both supported. The 2D-only concern was wrong.**

| Env | ID | Evidence |
| --- | --- | --- |
| KinematicShelf3D | `kinder/KinematicShelf3D-o1-v0` | `env_models/kinematic3d/shelf3d.py`; `conf/env/kinematic-shelf3d-o1.yaml`; `tests/env_models/geom3d/test_shelf3d.py:225` runs full `BilevelPlanningAgent` |
| PrplLab3D | `kinder/PrplLab3D-o1-v0` | `env_models/kinematic3d/prpl3d.py`; `conf/env/prpl3d-o1.yaml` |
| TidyBot Shelf3D (MuJoCo) | `kinder/Shelf3D-o1-v0` | `env_models/dynamic3d/tidybot3d_shelf3D.py`; `conf/env/shelf3d-o1.yaml`; test at `tests/env_models/dynamic3d/test_tidybot3d_shelf3d.py:32` |

Also wired: motion2d, obstruction2d, stickbutton2d, clutteredstorage2d, clutteredretrieval2d, dynobstruction2d, dynpushpullhook2d, base_motion3d, cylinder_shelf3d, transport3d, vega_motion3d, vega_pickplace3d, tidybot3d_base_motion, tidybot3d_sweep3D, tidybot3d_tossing3D.

## 3. The three findings that matter for our research

### 3.1 Nothing goes camera → planning [verified]
Searched `camera|image|rgb|depth|point_cloud|pixel|segment|mask|pose_estimation|SAM|CLIP|DINO|foundation|perception|tiptop` across all `kinder-*/src`. **TiPToP: 0 hits. CLIP/DINO/SAM: 0 hits. No segmentation, point-cloud, or pose-estimation module.**
Planning input is strictly `ObjectCentricState` — a hashable object→features dict, obtained by `observation_space.devectorize(o)` in every `env_models/*` `observation_to_state`.
Camera/image hits are all *rendering out* or unrelated: `kinder-blockly/executor.py`, `kinder-imitation-learning/dataset.py`, `kinder-models/teleop_utils.py`, `kinder-models/dynamic3d/utils.py:481`. `kinder-vlm-planning/agent.py:49` has `rgb_observation: bool` but is an LLM-planner baseline, not wired into `BilevelPlanningAgent`.
**Conclusion:** advisor's step (b) is not "improve perception" — the perception layer **does not exist at all**. There is also no non-object-centric planner-facing representation; continuous geometry exists only *inside* skill controllers.

### 3.2 No human / resident / preference model anywhere [verified]
Searched `human|person|resident|preference|intent|tidying|tidy|tidybot|put away|homeostasis` across `kinder-bilevel-planning/src` and `kinder-models/src`.
- Every hit is the robot name "TidyBot"/"tidybot3d" (class/env names).
- The **only** `human|person` hits repo-wide are in `kinder-pddlstream-planning/.../limbrepositioning3d/utils.py` (`HumanTorques`, `human_in_collision`, `--human-torque-limit`, "the person's range of motion") — a physical limb the robot manipulates in an assist task. **Not** a preference or intent model.
- `homeostasis` appears **nowhere** in the repo.
**Conclusion:** our research question is genuinely unoccupied. But it also means no existing human model to reuse — the "External Human Activity Layer" in plan.md §4 E1 must be built from scratch. This confirms plan.md's own judgment.

### 3.3 WHERE is not a decision variable in the existing planner [verified]
`kinder-models/.../kinematic3d/shelf3d/parameterized_skills.py:56-59` — the only continuous decision variables are:
- pick: `MOVE_TO_TARGET_DISTANCE_BOUNDS=(0.45,0.6)`, `MOVE_TO_TARGET_ROT_BOUNDS=(-pi/4,+pi/4)`
- place: `PLACE_X_OFFSET_BOUNDS=(-0.15,0.15)`, `PLACE_Y_OFFSET_BOUNDS=(-0.05,0.1)`

Placement *target* is a fixture/surface; offsets are sampled uniformly or fixed by calibration. There is **no semantic placement choice**.
**Interpretation [hypothesis]:** the advisor says "learn WHEN and WHERE". In the existing planner **WHERE is not a decision** — it is uniform geometric sampling on a surface. Our contribution may be precisely to make placement a decision inferred from public history. This is a candidate framing, not approved; it needs a check against our own problem formulation (W06 A4 doc).

## 4. Skill / operator model

Predicates are relational/object-centric; operators are `LiftedOperator`s with add/delete effects; skills are `LiftedSkill(Operator, LiftedParameterizedController)`.
- shelf3d (`env_models/kinematic3d/shelf3d.py`): predicates `OnFixture`, `OnGround`, `Holding`, `HandEmpty` (:87-94); operators `Pick` (:177), `Place` (:205); goal = all cubes `OnFixture` + `HandEmpty`; skills from `kinder_models.kinematic3d.shelf3d.parameterized_skills.create_lifted_controllers` (:435)
- prpl3d: same 4 predicates, same `Pick`/`Place` shape, goal to fixture (`env_models/kinematic3d/prpl3d.py:78-160`)
- vega_pickplace3d: `On`, `Holding`, `HandEmpty`, `NotHeld`

## 5. Mobile base and the pi-rotation question

**[verified] Base support is present and first-class in 3D envs:**
- Action layout `[base_x, base_y, base_rot, joint1..7, gripper]` — `kinder-models/.../kinematic3d/base_controllers.py:107,217,281`
- `BasePlaceController` (`base_controllers.py:40`); `step_toward_se2_waypoint` using `pybullet_helpers.geometry.SE2Pose` (`kinder-models/.../kinematic3d/utils.py:9-41`); `run_single_arm_mobile_base_motion_planning` (`shelf3d/parameterized_skills.py:35`)
- Dedicated envs: `BaseMotion3D` with operator `MoveBaseToTarget` (`env_models/kinematic3d/base_motion3d.py:120`); `tidybot3d_base_motion.py`
- Skill rotation is sampled but **bounded to ±45°**, not a full pi.
**Consequence:** Yixuan's "rotate base by pi" is **not** reachable through the skill layer; it needs direct env-level action issuing. That is a concrete, bounded engineering task (env layer supports it; skill layer does not expose it).

## 6. Stale-documentation traps (two found today)

1. **`docs/envs/Shelf3D.md`** (in `kinder-upstream`) advertises ids `kinder/Shelf3D-o1-v0` … `-o4/-o6/-o8-v0`; code registers `kinder/KinematicShelf3D-o{n}-v0` for n∈{1,2,3,5,10}. **Use `src/kinder/__init__.py` as ground truth.**
2. **`README_TIDYBOT_SKILLS.md`** (in `kinder-baselines`) describes `TidybotController`, `PickController`, `TidybotStateConverter`, `env_models/tidybot3d/`, `tidybot3d_utils.py`, `example_tidybot_usage.py` — **none of these exist at commit 0c13d8b**. Real ones are `env_models/dynamic3d/tidybot3d_*.py` and skills in `kinder-models/src/kinder_models/dynamic3d/`.

Impact: any Monday slide citing these docs unverified would be citing nonexistent APIs.

## 7. TidyBot / real robot

- `skill_demos/` holds exactly **2** committed pickles — `DynObstruction2D-o1-v0`, `DynPushPullHook2D-o5-v0` — both **2D**, consumed only by replay tests. **No 3D/TidyBot demo.**
- The only real-robot artifact is `restock_scene.py`: a calibrated real-lab CylinderShelf3D scene; its docstring says the robot-side consumer is `prpl-tidybot` (external) and the emitting planner is `alphatamp` (external). **No ROS/hardware driver, no real-robot interface in this repo** — everything simulates in PyBullet/MuJoCo.
- Nothing models a human's placement **preference**.

## 8. Other packages (monorepo map)

| Package | What it is | Relevant |
| --- | --- | --- |
| `kinder-bilevel-planning` | bilevel TAMP baselines wiring KinDER envs to external Sesame planner | **yes — step (a)** |
| `kinder-models` | model zoo of ground/lifted **skills** (controllers); hard dep of bilevel via `prpl_requirements.txt` | **yes — all skills live here** |
| `kinder-pddlstream-planning` | PDDLStream TAMP; 3 hand-written domains | partial (different approach) |
| `kinder-trajopt` | predictive-sampling MPC | partial (no TAMP) |
| `kinder-mbrl` / `kinder-rl` / `kinder-imitation-learning` | MBRL / PPO-SAC / Diffusion Policy+pi0.5 | no (need GPU/datasets) |
| `kinder-ds-policies` | scripted domain-specific policies | no |
| `kinder-vlm-planning` | VLM/LLM planner, GPT-5 API | no (**paid API**) |
| `kinder-reward-grounding` | reward-spec → MPC grounding | no |
| `kinder-blockly` | Svelte+Flask visual programming over KinDER skills | no |

**PDDLStream vs bilevel:** do not share code (pddlstream does not import `kinder_bilevel_planning`). PDDLStream covers only motion2d / packing3d / limbrepositioning3d — **no Shelf3D/PrplLab3D**. Its deps *are* declared: `pddlstream @ git+…@5919a844…` (a PRPL fork; **FastDownward is compiled during install, so `make` + a C++ toolchain are required**).

## 9. Runnability and cost

- All packages `requires-python = ">=3.10"` (reward-grounding `>=3.10,<3.13`). Root README: `uv run python scripts/install_all.py`; per-package `uv pip install -r prpl_requirements.txt` then `uv pip install -e ".[develop]"`.
- **bilevel-planning: CPU-only. No torch, no GPU, no server, no paid API.** Deps: numpy/matplotlib/pandas/hydra + `kindergarden`, `prpl_utils`, `relational_structs`, `tomsgeoms2d`, `pybullet_helpers`, `bilevel_planning`. Optional `prpl_kinematics[planning]` (OMPL) only for kinematic3d_v2.
- **No package declares a lab server.** GPU plausibly needed only for imitation-learning / mbrl / rl. **Paid API only for `kinder-vlm-planning` (GPT-5).**
- **Implication for us:** the TAMP path is locally runnable *in principle* — the blocker is our own machine's missing simulation stack (pybullet/mujoco), not cost or server access.

## 10. Minimal runnable slice

Only documented 3D-ish path is **2D**:
```bash
python examples/visualize_obstruction2d/generate_bundle.py     # calls run_sesame on kinder/Obstruction2D-o1-v0
python experiments/run_experiment.py env=obstruction2d-o0 seed=0
python experiments/run_experiment.py env=base_motion3d seed=0  # 3D base motion
```
**No README example shows a Shelf3D/PrplLab3D planner invocation.** The only 3D runs are Hydra env configs plus `tests/env_models/geom3d/test_shelf3d.py:225`, which constructs `BilevelPlanningAgent(..., max_abstract_plans=1, samples_per_step=1, planning_timeout=60.0, max_skill_horizon=500)` and calls `agent.reset(obs, info)`, skipping on failure. Notebook `notebooks/bilevel_planning.ipynb` uses Obstruction2D only.

## 11. Reusable evaluation harness

`kinder-bilevel-planning/experiments/` — Hydra (config `conf/config.yaml` + 38 env YAMLs, joblib launcher):
- `run_experiment.py` — builds `kinder.make(**env.make_kwargs, render_mode="rgb_array")`, optional `NoisyObservation`/`NoisyAction` wrappers, `RecordVideo`, `create_bilevel_planning_models`, `BilevelPlanningAgent`, loops `num_eval_episodes` (default 50), writes `results.csv` (success, steps, planning_time, execution_time, reward) + `config.yaml` into `logs/<date>/<time>/`
- `collect_demos_bilevel.py` — generates demos in the same pickle format as the env library's teleop collector
- `collect_demos_with_skills.py` — additionally logs per-skill `skill_info` (ground_operator, params, states, actions); produced the 2 committed 2D pickles; default `demo_dir=./skill_demos`
- `analyze_results.py`, `create_results_dataframe.py`, `gen_multi_run_stats.py`, `run_noisy_experiments.py`; shell wrappers `scripts/run_{obstruction2d,motion2d,stickbutton2d,clutteredstorage2d,dynobstruction2d,dynpushpullhook2d}.sh`
- **[verified] reusable and env-agnostic** (Hydra `env=` switch), already wired to 3D configs (shelf3d, prpl3d, base_motion3d, transport3d, sweep3d, tidybot3d_*). **But it evaluates plan success/time — not placement quality, not preference.** There is no preference metric anywhere.

## 12. Answers to plan.md §4 D3 acceptance questions

- **"What actually runs?"** The bilevel planner in this checkout runs on 15+ envs including `KinematicShelf3D-o1` and `PrplLab3D-o1`; verified via configs and one 3D test that constructs the agent. Nothing was executed by us.
- **"What world information does the baseline cheat with?"** Object-centric state, devectorized from the observation space. Full object identities, poses, and held/on-relations are supplied by the simulator. No perception.
- **"What is the next smallest perception/TAMP improvement?"** Not "improve" — build. §3.1: no camera→state path exists. Concrete minimum: perception front-end (segmentation + pose estimation) → state estimator producing `ObjectCentricState` → wire env reset/step to return camera obs (kinematic3d lacks `reset_with_images`/`step_with_images`; only dynamic3d implements them).
- **"How will human intent enter without leaking an oracle?"** Fully open. §3.2: no human model exists anywhere to adapt. Must be built; the public/private boundary is a design decision for D1, not something to inherit.

## 13. Verified absences (with search terms)

- `bilevel`/`bi-level`/`tamp`/`task-and-motion`/`pddl`/`planner`/`oracle`/`skill`/`predicate`/`refinement`/`gbfs`/`astar`/`operator` in `kinder-upstream`: only prose citations in env docs + a scene-config `predicate`/`sampler` parser in `dynamic3d`
- `find` for `*planner*`/`*bilevel*`/`*tamp*`/`*planning*` in `kinder-upstream`: zero matches
- `household_asset_spec` in `kinder-upstream`: zero matches (exists only on our `homeostasis-env-support`)
- TiPToP / segmentation / reconstruction / pose estimation / SAM / CLIP / DINO / grasp detection in both repos: zero
- `human`/`resident`/`preference`/`intent` as a model in `kinder-bilevel-planning` + `kinder-models`: zero
- `reset_with_images`/`step_with_images` on kinematic3d envs: not implemented (dynamic3d only)
- `kinder-bilevel-planning` vendored planner: none — external `bilevel_planning>=0.1.4`
- `env_models/tidybot3d/`, `TidybotController`, `tidybot3d_utils.py`, `example_tidybot_usage.py`: do not exist at 0c13d8b

## 14. Open items / not yet done

- [x] `bilevel_planning` 0.1.4 sdist downloaded and read (see section 15). Caveat: sdist, not git; no commit provenance.

## 15. `bilevel_planning` 0.1.4 (SESAME) audit — read-only, nothing executed

**Method:** subagent read `code/bilevel-planning-src`; I separately verified by grep the zero hits for partial observability and the README quote. Subagent line numbers in `utils.py` past ~200 are hand-counted (+/-2). pyperplan is not installed locally, so its heuristic registry was not inspected.

- **[verified] The problem class excludes our setting by contract.** `structs.py:55-62`: `PlanningProblem` docstring is "A deterministic, fully-observed, goal-based planning problem"; README:27-29 says the same. `transition_fn: Callable[[_X, _U], _X]` (structs.py:236) returns one next state, not a distribution; `state_abstractor: Callable[[_X], RelationalAbstractState]` takes one state, not a belief.
- **[verified] No belief / POMDP / information-gathering mechanism.** Zero hits for `partial observ|pomdp|belief|unobserv` in `src/` and README. `observation_space` and `observation_to_state` are required fields of `SesameModels` (structs.py:226-239) but are otherwise unused; tests pass the identity lambda. Only failure channel is `TransitionFailure`, which truncates a rollout and is not a probability.
- **[verified] Randomness is in controller-parameter proposals and A* tie-breaks, not environment dynamics.** `sample_parameters(x, rng)` (structs.py:110) is called on each refinement attempt. It is Monte-Carlo search over decisions followed by deterministic simulation.
- **[verified] SESAME loop.** `SesamePlanner.run` (sesame_planner.py:44-89): pull up to `max_abstract_plans` lazily generated abstract plans, refine each with `BacktrackingRefiner` (up to `samples_per_step` samples per abstract transition, backtracking on failure). Success means every abstract transition refined; the concrete goal check is not called (AbstractBFSPlanner does call it, abstract_bfs_planner.py:87). Incomplete by the authors' own README (:125, :162, :181).
- **[verified] Abstract search is in-library A\* with hFF from pyperplan.** `heuristic_search_plan_generator.py:70` docstring says it always runs A*; unit action costs; dedup on abstract action-plan tuples, not states. pyperplan supplies the heuristic only (utils.py:56-88); its search is never called. The abstract layer is classical STRIPS.
- **[verified, minor bug] `heuristic_name` is silently ignored.** It is stored (:168) but never read; the relational path hard-codes `'hff'` (:197-199). Do not report ablations over `heuristic_name` for this path.
- **[verified] Goal = conjunction of positive ground atoms** on the relational path (`RelationalAbstractGoal`, structs.py:91-103). No negation, disjunction, utility or expected value. "Resident is satisfied" is expressible only as a deterministic atom computed by the abstractor from the observed state.
- **[verified] No human / preference / second-agent modeling** (case-insensitive grep over src, README, examples, tests, docs for human|person|resident|preference|intent|reward|utility|adversar|pomdp|belief|unobserv|partial observ|stochastic). Caveat: `hidden` and `game` not conclusively cleared in tests/examples/docs by the subagent (my own grep covered src + README).
- **[verified] `SesameModels` contract (structs.py:229-251):** observation_space, state_space, action_space, transition_fn, types, predicates, observation_to_state, state_abstractor, goal_deriver, skills; optional ground_operators. Skills = `LiftedSkill(LiftedOperator, LiftedParameterizedController)`. Docs are type hints and docstrings only; README never mentions `SesameModels`/`run_sesame`.
- **[interpretation] Consequence for our problem.** The planner cannot natively hold hidden resident intent. Plugging it in means either (i) collapsing to a fully-observed deterministic problem by fixing an assumed resident model inside `transition_fn`/state, or (ii) replacing the abstract successor, goal and refinement layers with belief-space or outcome-branching versions. Refinement stitches one linear trajectory with no branching on observations.
- **[hypothesis, not approved] Two readings of Yixuan's step (b).** (b1) perception replaces privileged state and feeds an unchanged deterministic planner: uncertainty is dropped before planning. (b2) perception plus uncertainty propagation, with decisions made on a belief. Which one Yixuan means is **not established**; it is a question for Tom/Yixuan, not a conclusion. A plausible alternative architecture keeps SESAME unchanged as the physical executor and puts the WHEN/WHERE decision in a separate layer above it (consistent with plan.md E1 option A); this is untested.

## 16. Status after section 15

E0-A is complete as a static audit across 3 sources (kinder, kinder-baselines, bilevel_planning). Still not done: nothing executed, no sim stack locally, pro6000 unreachable, `../kindergarden` path mismatch unresolved.
- [ ] Nothing executed: no env built, no planner run, no episode. All findings are static reading.
- [ ] Local machine has no simulation stack (see TODO env findings).
- [ ] Whether `kinematic3d` envs can be constructed at all in this checkout without the `prpl_kinematics` extra is unverified.
- [ ] No check done on how `kinder-baselines` pins `kindergarden` version vs our fork.
