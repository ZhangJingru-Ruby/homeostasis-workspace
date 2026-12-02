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
