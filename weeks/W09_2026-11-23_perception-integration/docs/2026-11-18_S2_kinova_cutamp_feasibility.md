# S2 — Kinova-native cuTAMP feasibility: audit memo (2026-11-18)

Scope: plan2.0 §2 S2 **audit only**. No source changes, no GPU solve, no paid calls. Every gate below was assessed from **source reading**, not from running anything. Evidence logs: `experiments/S2/versions.log`, `experiments/S2/urdf_joint_diff.log` (script `experiments/S2/urdf_joint_diff.py`).

Pinned versions [verified, `versions.log`]: tiptop `d8f5afd` (v0.3.0) · cuTAMP `e206ab8` (v0.0.6, matches `REQUIRED_CUTAMP_VERSION`) · cuRobo `b5fad1d` (williamshen-nz fork, `nvidia_curobo 0.0.post1.dev67`) · torch 2.7.1 · warp 1.12.0 · kindergarden `3f57bb6` · kinder-baselines `0c13d8b` · pybullet_helpers 0.1.2 · homeostasis `3c997ba`. All clean.

> **Update 2026-11-18 (after this memo):** the gates have since been tested; see `experiments/S2/smoke/REPORT.md` and `experiments/S2/g3/REPORT.md`.
> - PASS: G0′ (README demo), G1 (Kinova FK/IK/shim), G2-lite v1.2 (pick-and-place motion plans 3/3) and G3 (pick + carry executed in KinDER 3/3).
> - Release fails, for two reasons: Shelf3D surfaces = {shelf}, and new finding F6 (cuTAMP places 6–7 mm above the surface vs KinDER's 5 mm).
> - The table in §2 below is the pre-test audit, kept unchanged.

## 1. Verdict

**Not decidable from the audit: G0 is NOT TESTED, and the plan's GREEN rule requires a verified G0.** The audit found **no RED-level blocker.** The robot model, the scene format and the action interface all line up. However, there are three design problems (base motion, placement geometry, goal semantics). Together they make a *matched* V9 comparison larger than a Friday job. [interpretation]

Working estimate: **YELLOW, leaning GREEN for a limited "Kinova-local pick" demo only.** The estimate rests on reading the code and is not validated. A bounded G0+G1 smoke (~3 h, $0) would settle it (§6).

## 2. Gate table

| Gate | Status | Evidence (source-level unless noted) | What is still missing |
|---|---|---|---|
| **G0** cuTAMP solve on ws-0 | **NOT TESTED** | P0: cuRobo built for sm_120 (`curobolib/*.so` present) and `import curobo, cutamp` works. No MotionGen run and no cuTAMP solve has ever been done. | `pixi run cutamp-demo --env book_shelf --robot panda --disable_visualizer` (Franka, diagnostic only, not V9) |
| **G1** Kinova FK / IK / collision in cuRobo | **NOT TESTED**; credible | cuRobo ships `configs/robot/kinova_gen3.yml` + `assets/robot/kinova/kinova_gen3_7dof.urdf`, which include Robotiq 2F-85 collision links. [verified] Its joint chain matches KinDER's `tidybot-kinova` (`pybullet_helpers` `kortex_description/gen3_7dof.urdf`): `joint_1..7` origin/axis, `tool_frame_joint`, `end_effector` and `gripper_base_joint` are all **identical** (`urdf_joint_diff.log`). Joint limits are compatible: J1/3/5/7 are continuous (±inf) in KinDER and ±6 rad in cuRobo; J2/4/6 are identical. | cuTAMP `RobotContainer` inputs: gripper spheres (n×4, tool frame), `tool_from_ee`, `q_home`, and `extra_collision_spheres.attached_object` in the yml (absent from `kinova_gen3.yml`; `get_motion_gen` writes that key). Registration: §4 F5. Then FK parity with pybullet (target ≤1 mm / 0.1°) and IK convergence. |
| **G2** perceived scene → cuTAMP problem | **NOT TESTED**; mapping identified | P2c `scene.json` (shelf pose + D3a dims, cube pose + half extents) maps onto `TAMPEnvironment(movables=[cube Cuboid], statics=[floor, 4 boards, 2 side supports], Surface=[floor, target board])` with goal `{On(cube, board_k), HandEmpty}`. It uses public fields only, and the robot base pose comes from proprioception. | Quaternion order: the scene stores `quat_xyzw`, cuRobo poses are `[x,y,z,qw,qx,qy,qz]` (`unit_quat=[1,0,0,0]`). Frame: cuTAMP plans in the robot `base_link` frame. Base handling: §4 F1. |
| **G3** execution in KinDER | **NOT TESTED**; interface identified | KinDER action = `[Δx, Δy, Δθ, Δq1..7, grip]`, clipped to `max_action_mag` = **0.2** in Shelf3D. The kinematic step only checks the endpoint for collisions (`max_collision_check_step=None`), and a colliding step is **silently reverted**. Grasp = EE marker box (half extents 0.01/0.01/0.035 at the tool frame) overlapping exactly one object on close. Place = held object within 5 mm of a surface on open. | Trajectory → ≤0.2 rad/step resampler; a per-step achieved-vs-commanded check (abort on a silent revert); gripper events at segment boundaries; cuRobo sphere model vs pybullet exact geometry (a plan cuRobo calls valid can still be reverted). |
| **G4** matched benchmark | **NOT TESTED** | Blocked on G0–G3 and on F1–F3. | — |

## 3. What the planners assume

- cuTAMP has **no Kinova, mobile-base or TidyBot code** in v0.0.6 [verified, grep]. The registry has `panda`, `fr3_franka`, `panda_robotiq`, `fr3_robotiq` and `ur5`, all fixed-base. The core is robot-agnostic apart from **three dispatch points**: `config.validate_tamp_config` (hard whitelist), `robots.robot_to_fns` (container loader), and `TAMPWorld.get_motion_gen` (dispatch by name). `ik_solver` and `motion_gen` **can be injected** through `run_cutamp(...)` [verified]. TiPToP's own `docs/adding-new-embodiment.md` documents the official route, which is to edit `robots/__init__.py` and `config.py`.
- M2T2 is **optional** [verified]: `m2t2_grasps=False` by default, with analytic `grasp_4dof_sampler` (top-down + yaw) and `grasp_6dof_sampler` (Cuboid only, "very simple … written for the bookshelf domain") as fallbacks.
- Full trajectories need `curobo_plan=True` (`enable_traj` is "not supported"). Pick/place approach offsets run along the tool axis (−0.05 m).

## 4. Findings that change the plan

- **F1 — The base must move between pick and place.** [verified] The Shelf3D default `shelf_pose = (2.0, 2.4, 0.02)`; the `specific_range` branch is evaluated at class-definition time and is always False. The cube spawns near the origin. cuTAMP's initial state is always `HandEmpty` (`get_initial_state`), so you cannot hand it a "place, already holding" sub-problem without an upstream change. Options:
  - **W (whole-body):** add virtual base joints (x, y prismatic; θ revolute), plus the TidyBot base collision model and the arm at `base_to_arm = (0.1199, 0, 0.3948)`, as one 10-DoF cuRobo robot. cuRobo already uses this pattern (`franka_mobile.yml` → `franka_panda_mobile_xy_tz.urdf`). KinDER's base action is a holonomic SE2 delta, so the mapping is native. cuTAMP then plans pick *and* place jointly. Risks [hypothesis]: particle/IK initialisation over a ~3 m base range; MotionGen over long base motions; asymmetric collision checking, since KinDER's `check_base_collisions=False` by default.
  - **H (hybrid):** KinDER navigates; cuTAMP solves **Pick only** (goal `Holding`); KinDER navigates while holding; then **cuRobo MotionGen** (not cuTAMP) places. This must be labelled "cuTAMP-pick + cuRobo-place + KinDER-nav". It is weaker than plan2.0's "Hybrid cuTAMP + KinDER navigation" wording implies.
- **F2 — Placement geometry.** [verified] KinDER places onto **board index 2** (an enclosed layer) by **horizontal front insertion**: EE `rpy=(−π/2, π, 0)`, pre-place 0.1 m in −y, base fixed at a world-frame offset. Board-to-board spacing is 0.254 m, so with the cube 0.05 m tall there is ~0.20 m above the cube. [interpretation, unmeasured] cuTAMP's default 4-DoF top-down grasp would put the Robotiq and the Kinova wrist above the cube, which likely exceeds that clearance. The run would then need `grasp_dof=6`, whose sampler is minimal, or it would pick the open top board.
- **F3 — The goal check is a confounder.** [verified] `Shelf3D.goal_reached` checks only that the gripper is open and that cube z ≥ shelf_z + spacing − 0.05 (≈0.224 m). Placing the cube on the **open top board (z≈0.82 m)** also counts as success, and that is an easier sub-task than KinDER's layer-2 insertion. Any V9 must pin the goal surface (`On(cube, board_2)`) and report which layer the cube ended on.
- **F4 — An unsourced claim in plan2.0.** "The original cuTAMP project has demonstrated Kinova manipulation" — **[missing evidence]**. Kinova appears nowhere in pinned cuTAMP code, README or docs, and the README's cross-embodiment example is Panda ↔ UR5. cuRobo (a separate project) ships a Kinova config. Keep this claim off the slides until it has a citation.
- **F5 — Upstream boundary (decision needed).** Kinova registration means either (a) a **runtime shim** in `code/homeostasis`, or (b) a **local cuTAMP fork branch** that follows the official docs route.
  - (a) adds `robot_to_fns["kinova_gen3"]`, replaces `validate_tamp_config` in `cutamp.algorithm` (it is imported by name there), and injects `ik_solver`/`motion_gen`. It edits no upstream files but is fragile across versions.
  - (b) is clean, but it is an upstream modification that plan2.0 forbids without approval.

## 5. Effort (interpretation, not measured)

| Piece | Path W | Path H |
|---|---|---|
| Kinova container + registration shim + yml (attached_object, spheres, tool_from_ee) | 0.5–1 d (+ virtual-base URDF/yml, base spheres) | 0.5 d |
| Scene binding (`scene.json` → `TAMPEnvironment`, frames, quaternions) | 2–4 h | 2–4 h |
| KinDER executor (resample, revert detection, gripper events) | 3–5 h | 3–5 h (+ nav hand-off) |
| Making the enclosed-layer insertion feasible (F2) | unknown: 6-DoF grasp tuning or a new grasp sampler | same |
| **Total to the first same-robot executed episode** | **~2–3 d** | **~1.5–2 d** |

So a matched V9 by Friday is **not realistic** [interpretation]. A limited "Kinova-local cuTAMP pick executes in KinDER" demo may be reachable on Friday if the smoke passes.

## 6. Recommendation and proposed next spec (needs Ruby's `go`)

**Recommend: approve a bounded smoke `S2-smoke` (≤3 h, $0, GPU only, scratch code).** The goal is to settle G0/G1 today or tomorrow before any Friday commitment.

1. **G0:** `cutamp-demo --env book_shelf --robot panda --disable_visualizer` (stock code) → plan found, plus timing. Franka is **diagnostic only**.
2. **G1:** Build a Kinova `RobotContainer` through the runtime shim, F5(a). Then:
   - FK parity: cuRobo vs pybullet `tool_frame` on 20 random configs (≤1 mm / 0.1°);
   - IK: 20 reachable poses;
   - `q_home` = KinDER `initial_joints` is self-collision-free.
3. **(Only if 1–2 pass)** G2-lite: privileged dev seed 0, fixed base at KinDER's pick base pose, **Pick-only** cuTAMP plan found. No execution.

Stop rules:
- Any upstream file edit is needed → stop.
- The CUDA/warp kernels fail → record a FAIL.
- Never relabel a Franka result as Kinova.

Run in a **separate worktree/branch** (`w09-s2-cutamp`): another session is committing E1 on `w09-perception` right now (`3c997ba`, 04:45).

Outcome rules:
- G0 + G1 pass → GREEN for a Friday **Kinova-local pick** demo only.
- G0 passes, G1 fails → YELLOW (W10+, ask Yixuan about embodiment and execution interface).
- G0 fails → RED for this week.

Decisions for Ruby:
- (i) Run S2-smoke?
- (ii) F5: runtime shim (recommended for the smoke) or local fork?
- (iii) If GREEN later: Path W (cleaner science, more risk) or Path H (faster, weaker label)?
- (iv) Accept that F3 rules out any V9 that does not pin the goal layer?
