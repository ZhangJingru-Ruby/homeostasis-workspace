# RECON REPORT — reconstruct and simulate (stretch, Phase III) | 2026-12-02 08:05–08:40 EST | overnight delegation, $0
Spec `sessions/2026-12-02_spec_recon-planning-slice.md` (v1.0 + addenda v1.1, v1.2, each written before its runs). Code: slice `homeostasis w11-integration @ 5cb91d2` `experiments/w11/recon/recon_move.py`; loop `w11-sg-loop @ 62c172e` (`+recon`) and `@ 66638f2` (`sg_full`): `experiments/w11/recon/{loop_recon.py, sg_objects.py}` + additive runner hooks.
**Planner input in reconstructed mode.**
- Robot fields: own proprioception.
- Cube poses: **perceived** (A4 background-depth clusters over 4 robot views, then W09 `fit_cube` against declared support planes).
- Shelf pose and cube size: **declared priors** (default `Shelf3DEnvConfig`, W09 D3a).
- MOVE target: **by role** (the instance on DESK_FLOOR).
- Calibration before tick 0: empty-scene depth per view (declared step, cubes off-stage).
## 1. One-MOVE slice (`recon_results.json`, 20 MOVEs) [verified]
- Reconstructed = privileged on **10/10 paired planner seeds**: 9 full-MOVE each; seed 7 `collision_reverted` in both (planner/executor, not perception).
- Estimate error (evaluator-only): cube1 (target, DESK_FLOOR, 3 views) 1.3 mm; cube0 (L3, 2 views) 2.1 mm.
- **One perception sample:** fixed placements and deterministic rendering give identical estimates across seeds. Perception variance is **not** sampled.
- Debugging on seed 0 found one bug (support plane ignored x/y → +13.5 mm z → no plan). Fixed before seeds 1–9.
## 2. Reconstructed planning for every MOVE in the household loop (`loop_runs/`, `loop_summary.json`; 36 runs, 0 errors) [verified]
- 9 H0 cases × {Immediate, History-v0} × {vf, sg_human} + `recon` vs the matched privileged-planning runs.
- **Executed MOVEs: 30/30 full-MOVE.** History problems 0.
- **Reconstruction refused 54/84 attempts**, always "3 instances ≠ 2 known objects" with the resident standing next to the cube (the body adds a small cluster). The robot then WAITs.
- Consequence: History-v0 (already waits while the human is at the desk) gives the same moves as privileged (18/18 same move ticks). Immediate is delayed until the resident leaves:
  - Pause-visible: skips the harmful t3 MOVE (3/3 cases);
  - Pause-away: still MOVEs on the PARKED object at t4;
  - linger ℓ3: never MOVEs.
  Outcomes equal to privileged in 22/36 runs.
- [interpretation] **Perception failure acts as an implicit human-presence gate.** Less harm here is a confound, not reasoning about the human (lens 6). It would not survive a better detector.
## 3. Fully sensor-grounded loop `sg_full+recon` (`sgfull_runs/`, `sgfull_summary.json`; 18 runs, 0 errors) [verified]
- Human = A5 detector; objects = A4 instances with tracker labels (T1, T2) and declared regions; planning = reconstructed. No simulator truth enters the robot's loop except declared priors and the calibration background.
- **Same move ticks and same outcome vectors as `sg_human+recon` (objects vf) in 18/18 runs:** the sensor-derived object channel changed no decision on this subset.
- **15/15 MOVEs full-MOVE**; evaluator-side role check (object physically on DESK_FLOOR = role slot) 15/15; history problems 0; A4 translation mismatches 0.
- Identity survives the resident's hand-off: the held cube disappears (merged with the body) and reappears on DESK_FLOOR under the same label T2 (appearance re-identification after the gap).
- Same outcome as the privileged vf runs in 11/18; the 7 differences are the human-adjacent refusal of §2, not object perception.
- Scope: Unaware only; G1 contenders only (E1 policies hard-code `cube1`); 9 dev cases, env seed 0.
## Limits
Idealized depth, static room, two cubes on slots; the shelf is a prior, not perceived; the object count is a declared prior (used for the consistency check); target by role assumes one object on DESK_FLOOR.
**Mentor Lens.** 1 **CONCERN** (one perception sample in the slice; slots; static room) · 2 **PASS** (every cube pose field overwritten; target by role; truth only in the evaluator and the role check) · **3 PASS at slice scope / CONCERN in the loop** (the human-adjacent refusal) · 4 **CONCERN** (count-consistency refusal is detect-and-wait, not resolution) · 5 **PASS** (4 fixed views per MOVE) · 6 **CONCERN**: apparent harm reduction from a perception failure · 8 **PASS** ("the robot plans the move in the world it saw, and refuses when what it sees doesn't add up").
