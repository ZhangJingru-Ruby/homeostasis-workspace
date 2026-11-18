# Spec P3 — perceived scene → KinDER bilevel planner → execution (W09 headline) · 2026-11-17 · APPROVED (Ruby "go" 2026-11-17)
**Answers:** Q1 held-out uses fresh Gemini calls (no cache), cap $2; Q2 R0 included; Q3 "R2 within 1/10 of R1" is an expectation, not a gate.
Plan P3. Frozen upstream: scan `W09-P2-D6r2`; detector (`docs/2026-11-17_method_freeze_detector.md`); P2c (`docs/2026-11-17_method_freeze_p2c.md`, `homeostasis@2b0d8cb`). Gemini spend for held-out is approved by Ruby (2026-11-17); cap $2. Coding in the main thread.

## Question and hypothesis
On matched held-out seeds, does planning from the **perceived** scene (camera scan + frozen perception, no oracle) succeed as often as planning from the **privileged** object-centric state, starting from the same post-scan robot state?
- [hypothesis] Yes, within 1/10, because P2c dev errors are about 2–4 mm (idealized sensing).
- If they differ, the failure category tells us where: perception, planning or execution.
- A null difference is a legitimate result here, and **an upper bound** given idealized depth and pose.

## Facts the design rests on [verified 2026-11-17]
- `BilevelPlanningAgent` plans once in `reset(obs)` and `step()` pops actions, so execution is **open-loop** and `update()` cannot leak true state into the plan (`agent.py:56-70`).
- The planner's internal sim takes the **shelf pose from `Shelf3DEnvConfig.shelf_pose`**: `_set_object_states` sets cube poses only (`shelf3d.py:196-204`). The perceived shelf pose therefore goes in through `create_bilevel_planning_models(..., config=Shelf3DEnvConfig(shelf_pose=est))` **and** into the state's shelf features.
- Cuboid `object_type` = −1.0 is a source constant (`base_env.py:906`).
- Env success = `goal_reached` (cube z ≥ 0.224 m and gripper closed) is computed from the **true** config, independent of our estimate.
- Scans are deterministic: re-captures were byte-identical in P2c.

## Arms (each a fresh env, agent seed = env seed, P0 `AGENT_KWARGS` unchanged: hff, 10 abstract plans, 3 samples/step, 60 s timeout; ≤ 500 execution steps)
| arm | start state | planner input |
|---|---|---|
| R0 privileged-from-reset (P0 protocol, reference) | env reset | true obs |
| **R1 privileged-after-scan** | reset → replay the D6r2 scan actions | true obs |
| **R2 perceived-after-scan** | same as R1 | obs with cube features ← P2c estimate (pose, half extents, grasp_active 0, object_type −1) and shelf features ← estimate; robot features ← proprioception (unchanged); planner config `shelf_pose` ← estimate (other dims unchanged, D3a) |

Primary comparison: **R1 vs R2**, matched start state. R0 shows whether the post-scan arm configuration affects planning.

## Pipeline per seed
- **A (venv):** reset → D6r2 scan with a recording adapter. Save:
  - estimator files: views, self-masks, proprioception, the action list;
  - evaluator files: masks and gt.json, as in P2c.
- **B (pixi):** frozen detector → SAM-2 on all boxes.
  - **Held-out: fresh Gemini calls, no cache.** Held-out detector draws should be independent of dev. The freeze permits the cache but does not require it.
  - Dev dry run: cache allowed ($0).
- **C (venv):** `estimate_scene` (frozen).
  - Then for each arm: fresh env → reset → replay the actions. **Assert** post-replay proprioception == A's, and not terminated.
  - Build the planner input, plan, execute, record. Also record videos and the plan length.

## Leakage controls
1. The R2 obs builder takes (true obs, scene.json) and may copy **only** robot features from the true obs.
   - Unit test: perturb the true cube and shelf features → R2 obs unchanged.
   - Unit test: R2 obs differs from the true obs only in cube and shelf features.
2. The estimator never reads evaluator files (P2c test) and runs before any arm.
3. Static no-oracle check on the new `perceived_state.py`.

## Metrics and failure categories (predeclared)
- Per arm: success k/10 (env `terminated`); planning time; executed steps; plan found.
- Per R2 seed: P2c errors (cube center/yaw/extent, shelf pose, layer-1), phantoms, grounding.
- Each R2 run gets exactly one **category**:
  - **perception** — goal or cube/shelf missing, or cube error > 20 mm, shelf error > 20 mm, or layer error > 10 mm;
  - **planning** — `agent.reset` raised or timed out;
  - **execution** — a plan was found but the env did not terminate within the plan and 500 steps;
  - **success**.
  - An R2 failure on a seed where R1 also failed is reported as "shared". Only R2-only failures are attributed to the perception chain.
- Report the matched 2×2 (R1 vs R2 success/failure) with an exact McNemar p-value. [interpretation] With N = 10 this is descriptive; it cannot establish equivalence.

## Protocol discipline
1. **Dev dry run** on seeds 0–2 (all arms, cached detections) to debug the pipeline. Bugs may be fixed only here.
2. **Held-out 10–19, run once**, after a commit that records the code SHA.
   - If held-out exposes a pipeline bug (a crash, not a wrong estimate), report that run as is, fix, re-run, and report both with a disclosure.
   - No P2c parameter changes after seeing held-out.
3. Cost: ~640 fresh Gemini calls ≈ $1.3; hard cap $2. If the cap stops calls, the affected seeds are reported as "not run", never imputed.

## Deliverables
- `src/homeostasis/perception/perceived_state.py` (obs builder and config override) with tests.
- `experiments/w09/p3_run.py` (phases A–C).
- `experiments/P3/REPORT.md` with the results table (V6) and failure list.
- **V5:** side-by-side execution videos R1 | R2 for 2–3 seeds, plus the overview MP4.
- An updated 2×2 table: the {privileged, perceived} × KinDER column is filled; the cuTAMP column is scoped (D4, deferred).

## Questions for Ruby
- **Q1** Held-out detection: **fresh calls** (independent of dev, ≈ $1.3) / allow the P2b/P2c cache (≈ $0.02, but negative views would reuse dev draws).
- **Q2** Include **R0** (privileged from reset) as a reference arm: **yes** (planner only, no cost) / no.
- **Q3** The hypothesis "R2 within 1/10 of R1" is a predeclared expectation, not a gate. OK?

## Amendment (Ruby "D1 yes, D2 yes, held-out as proposed", 2026-11-17, after the dev dry run, before any held-out run)
- **Dev finding:** R2 failed planning on 3/3 dev seeds, R1 succeeded on 3/3. Two causes, both invisible to the P2c offline metrics:
  1. **[verified]** KinDER `GroundPlaceController.step` uses an absolute place z that ignores the shelf pose z, with ~1–2 mm tolerance. Perceived shelf z +3 mm ⇒ no plan.
  2. **[verified]** The shelf is geometrically symmetric under yaw + π, but the planner's approach pose uses the shelf frame; the estimate yaw = −π put the approach behind the shelf.
- **D1:** runtime patch `experiments/w09/p3_planner_patch.py`: place z += (target shelf z − 0.02). It is identity for the default shelf (dev: R1 and R1u plan sha256 identical) and is applied to R0, R1 and R2.
- **D2:** P2c v1.1 front rule (freeze note updated).
- **Held-out arms:** R0, R1, R2 (patched, v1.1) = primary; **R1u** (unpatched privileged, checks the patch identity); **R2f** (frozen P2c v1.0, unpatched = the pre-registered pipeline, reported as is).
- Dev with both fixes: R2 3/3 (steps 207/210/185 vs R1 208/210/185); R2f 0/3 planning.
- Code for held-out: `homeostasis@e1b10db`. Runs go to `runs_v2/`.
