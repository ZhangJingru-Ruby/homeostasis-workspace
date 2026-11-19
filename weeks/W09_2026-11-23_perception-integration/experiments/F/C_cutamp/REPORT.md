# Phase C — cuTAMP-Kinova Shelf3D layer-2 placement · REPORT · 2026-11-19 · prpl-ws-0
Spec `../../../sessions/2026-11-19_spec_final-sprint.md` (Phase C; amendments v1.2/v1.3 for the frozen method). Code: homeostasis `w09-final`: `experiments/w09/f_c_kinder.py` (KinDER side), `s2/cutamp_shelf.py` (cuTAMP side, pixi), `f_c_run.py` (orchestrator, frozen `METHOD`), diagnostics `s2/diag_grasp_ik.py`, `s2/diag_place_gap.py`. Upstream (kindergarden, kinder-baselines, tiptop/cuTAMP/cuRobo) unmodified. $0 (local RTX 5090 + CPU).

**Label:** HYBRID cuTAMP-Kinova manipulation + SHARED KinDER navigation. Same TidyBot + Kinova Gen3 + Robotiq, same KinDER Shelf3D env, target = board link 2 (enclosed layer).

## Pipeline (as executed)
1. **nav-1:** the KinDER bilevel plan's own navigation actions to its pick base A (replayed unchanged).
2. **P1 (cuTAMP pick at A):**
   - goal `Holding(cube0)`;
   - 6 provided grasps through cuTAMP's official M2T2 grasp interface: top-down, pads on the ±y faces;
   - planner floor lowered 15 mm.
3. **nav-2:** KinDER's base motion planner (`run_single_arm_mobile_base_motion_planning`, seed 0, belief geometry), holding the cube, to B = the KinDER plan's base pose at its release.
4. **P2 (cuTAMP place at B from a held start):** goal `On(cube0, shelf_board_2) ∧ HandEmpty`. The held grasp comes from the robot's own `grasp_tf` field.
5. **Execution:** KinDER executes every frozen trajectory waypoint. A step is flagged as a silent revert if the achieved joints differ from the commanded ones (> 1e-5 rad). Scored with MC-v1.
- **Runtime shim** (6 patches, our code only):
  - 1–3 (S2): registry entry, validate wrapper, injected IK/MotionGen;
  - 4–6 (new, held start): initial `Holding`/`HoldingWithGrasp`, pre-bound grasp particle, attach the held object at the motion-solver start.

## Gates (dev seed 0, privileged) [verified]
| gate | result | evidence |
|---|---|---|
| C2 insertion (F2/F3) | **PASS with the standing object frame** | See the C2 breakdown below. |
| C1 placement offset (F6) | **PASS on privileged dev, NOT robust** | `diag_place_gap.json`: cuTAMP's cube spheres protrude **5.0 mm** below the box ⇒ planned true gap 5.979 = executed 5.979 mm ⇒ release refused (run #1 `dev_seed0_R1/exec_full`, kept); no support tolerance can fix it. Symmetric compensation (shrink the planner cube 2 × 5.0 mm): dev privileged 3/3 strict (`D_compare/devval_v13`), but perceived 0/3 (top margin lost → board-3 collision under the +3 mm shelf bias). Bottom-only compensation: privileged 1/3 (box edges graze board 2's front edge). **Frozen method (v1.5): native margins + execution-layer GDR0**: dev 6/6 strict (`D_compare/devval_v15`). |
| C3 base relocation (F1) | **PASS** | Held-start shim + nav-2: A/B reached with 0.0 error; nav-2 planning 0.75 s; grasp_tf robot field = evaluator ee_from_obj exactly. |
| C4 execution | **PASS: MC-v1 strict_clean** | `dev_seed0_R1_c1/`: grasp, carry, release on board 2, gap 3.302 mm, 0 reverts, no penetration, arm floor proxy −3.7 mm; 498 env steps; cuTAMP P1 6.0 s + P2 7.8 s. |

**C2 insertion (F2/F3):**
- Only board 2 is a goal surface.
- `placement_check="aabb"` gave 0 satisfying at every grasp. Cause: cuTAMP builds a Cuboid surface's AABB from two transformed corners (upstream TODO), which is wrong for a board rotated 90° in the arm frame. Fixed with the config value `"obb"`.
- Stock top-down grasps (θ 0/15°) cannot insert into the 241 mm opening: 0 satisfying (`diag/`; H-C2a confirmed).
- Pitched grasps:
  - θ 45–90° insert at B;
  - but at A collision-aware IK fails for θ ≥ 45° (`p1/diag_grasp_ik_A.json`; P1 124 satisfying, 0/124 approach IK);
  - so no single pitch works at both ends (fix #1 FAILED, kept).
- Fix #2: re-parameterise the cube's resting frame as **standing** (as KinDER's own place skill does). The top-down pick then becomes a horizontal insertion. Place 6/6 grasps plan; P1 978 satisfying.

**C1 placement offset (F6):**
- `diag_place_gap.json`: cuTAMP's cube spheres protrude **5.0 mm** below the box, so the planned true gap 5.979 = executed 5.979 mm and the release is refused (run #1 `dev_seed0_R1/exec_full`, kept). No support tolerance can fix this.
- Fix tried on dev seed 0: shrink the planner cube's vertical extent by 2 × 5.0 mm (excess becomes 0.0 mm). This gave the Level-2 run (`dev_seed0_R1_c1`, strict, gap 3.30 mm).
- It is **not** the frozen method: dev validation showed it to be fragile (row above). The frozen v1.5 method keeps native margins and uses GDR0.
- S2's 6.1–7.4 mm floor gaps are this same 5 mm plus z_offset.

## Findings
- [verified] The F6 mismatch is a **collision-geometry convention** (5 mm sphere padding + z_offset 1–10 mm), not a solver error; execution reproduced cuTAMP's planned pose to 0.001 mm. S2's 6.1–7.4 mm floor gaps = the same 5 mm + z_offset.
- [verified, dev n = 3 per variant] **Margin vs release-band trade-off:** removing cuTAMP's collision margin to meet KinDER's 5 mm release band turns release failures into collision failures (symmetric: perceived top collision; bottom-only: edge grazing). Keeping the margins and making contact at execution (GDR0, the Phase B controller) succeeded on all dev episodes. [interpretation] This mirrors real-robot practice: TAMP places above the surface, and a guarded move makes contact.
- [verified] cuTAMP's grasp/placement model is **4-DoF upright** (no in-hand re-orientation). Enclosed-layer insertion of a lying book therefore depends on how the object's resting frame is declared, which is a task-specification input KinDER's hand-written skill hard-codes.
- [verified] cuTAMP needs a **collision-free initial scene**. The perceived cube is believed 4.1 mm into the floor (perception bias), which made every pick fail at the final retract (dev R2 seed 0, v1.2) until the planner floor margin was widened. KinDER's planner has no floor and never sees this.
- [verified] Without a cap, cuTAMP's motion refinement ran 985 × 0.47 s = 466 s. `max_motion_refine_attempts` = 25 enforces the planning budget.
- [interpretation] cuTAMP's kinematic tolerance (pos_err ≤ 5 mm) lets the refined place pose differ from the particle (+0.3 mm over the 3 mm support tolerance on dev seed 0).

## Not established
- Generality beyond the evaluated scenes (see `../D_compare/REPORT.md`).
- Whole-body planning: navigation is shared, so cuTAMP never plans the base.
- Real-robot contact behaviour.
