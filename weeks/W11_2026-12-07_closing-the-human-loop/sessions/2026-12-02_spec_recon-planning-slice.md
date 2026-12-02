# Spec · Reconstructed planning world, one-MOVE vertical slice (stretch, Phase III) · v1.0 · 2026-12-02 (EST) · overnight delegation
**Question (Lens 3, Yixuan "reconstruct and simulate").** Can the W11 MOVE be planned in a world built from the robot's own RGB-D plus declared priors, instead of the simulator's true state, and still execute correctly in the true world?
**Code** `homeostasis w11-integration experiments/w11/recon/recon_move.py`. Planner observation vector:
- robot fields: own proprioception;
- cube poses: **perceived** — A4 background-depth clusters fused over views, then W09 `fit_cube` against **declared** support planes (floor z = 0; shelf boards only inside the declared shelf footprint);
- shelf pose and cube size: **declared priors** (default `Shelf3DEnvConfig`, as W09 D3a);
- target by **role** (the cube on DESK_FLOOR; no simulator ids).
Execution is open loop in the true env; MC-v1 scores it. Paired privileged run per seed. Scene: H0 (cube0 L3, cube1 DESK_FLOOR → L4), resident AWAY.
**Honest timing.** Seed 0 was used to develop the slice. One bug was found there by diagnostic: support-plane selection ignored x/y and put a floor cube on the lowest shelf board, giving +13.5 mm z and no plan. It was fixed (`SHELF_FOOTPRINT_M` = 0.5 m, declared). Seeds 1–9 are evaluated once after the fix, with no further changes.
**Acceptance.** Report plan-found / completion / placement / full-MOVE for reconstructed vs privileged, and estimate errors (evaluator-only). Success is not required: a failure is a reported limitation.
**Not claimed.** Integration into the household loop (beliefs from A6/A4 over time), perceived shelf (it is a prior), noisy depth, resident present near the cube, yawed cubes, any shelf-sourced pick.
**Mentor Lens (pre).** 1: two cubes on slots, static room, idealized depth. 2: cube poses perceived; fixture and object model declared; identity by role. 3: this is the lens. 5: four fixed views, no active scan. Stop: any simulator pose or id entering the planner obs (checked: every cube pose field is overwritten).

## Addendum v1.1 (08:25 EST, before the in-loop runs): reconstructed planning inside the household loop
Code `homeostasis w11-sg-loop @ 62c172e` (dev worktree, branched from w11-integration `5cb91d2`). Mode flag `+recon`:
- Before tick 0 (declared calibration): empty-scene depth at the 4 recon view poses (cubes off-stage, resident AWAY).
- At every MOVE: visit the views → A4 clusters → fit_cube → perceived obs → plan. If the instance count ≠ the declared number of household objects, or nothing is on DESK_FLOOR, the MOVE becomes WAIT (logged).
- Runs: 9 H0 E0-subset cases × {Immediate, History-v0} × {vf+recon, sg_human+recon} = 36 (`experiments/RECON/loop_runs/`), compared with the matched vf and sg_human nominal runs (privileged planning).
- Smoke (S-Finish c2, Immediate): tick 3 → 3 instances, the resident next to the cube adds a cluster → WAIT; tick 4 → MOVE from the perceived world, full-MOVE.
Slice result already in (`RECON/recon_results.json`): reconstructed = privileged on 10/10 paired seeds (9 full-MOVE; seed 7 `collision_reverted` in both). **One perception sample**: deterministic scene, fixed placements, identical estimate errors 1.3 / 2.1 mm.

## Addendum v1.2 (08:32 EST, before the sg_full runs): fully sensor-grounded loop `sg_full+recon`
Code `w11-sg-loop` (`experiments/w11/recon/sg_objects.py`). Human = A5 detector; objects = A4 instances from the same 2 observation poses, identity = tracker labels (every tick treated as an unwatched gap), placement = declared region of the 3D centroid; planning = `+recon`. The robot's MOVE target (a tracker label) maps to the role slot (the DESK_FLOOR instance). Evaluator-side (truth) check: is the object physically on DESK_FLOOR the one in the role slot? Unaware only (awareness models key on object names). Runs: 9 H0 cases × {Immediate, History-v0} = 18 → `RECON/sgfull_runs/`.
In-loop `+recon` result (36 runs, before this addendum): 30/30 executed MOVEs full-MOVE; reconstruction refused 54/84 attempts, always "3 instances ≠ 2" with the resident next to the cube. Immediate+recon therefore skips the harmful t3 MOVE in Pause-visible (resident present) but still MOVEs early in Pause-away. **The perception failure acts as an implicit human-presence gate (confound, not reasoning).**
