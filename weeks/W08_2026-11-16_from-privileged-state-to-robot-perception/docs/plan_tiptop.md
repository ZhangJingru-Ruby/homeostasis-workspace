# TiPToP Integration Plan
**Created:** 2026-11-13  
**Goal:** Follow Yixuan's W07 engineering route — replace KinDER's privileged-state TAMP with a perception-first pipeline built on TiPToP, without modifying kinder or kinder-baselines code.  
**Monday gate:** At least one Rerun visualization showing TiPToP perception output on a KinDER Shelf3D-o1 scene.

---

## Context: Yixuan's three steps

1. Understand how TAMP works in KinDER (`kinder-baselines/kinder-bilevel-planning`).
2. Remove the object-centric assumption: robot starts with wrist+base camera views, rotates base by π to scan, then uses TiPToP perception to build a TAMP model. Evaluate KinDER and TiPToP planners on the resulting map.
3. If the TAMP solver is the bottleneck, replace it using coding agents (reference: agenticgentamp.github.io).

---

## Constraints (hard)

- No changes to `code/kindergarden` or `code/kinder-baselines` code. Read them, don't touch them.
- All new code lives in `code/homeostasis` or a new sub-package there.
- Code ownership must be clear: TiPToP code stays in `references/tiptop`; adapter code is ours.
- Monday needs at least one visualizable checkpoint, not just passing tests.

---

## Phase 0 — Environment audit and blockers
*Prerequisite for everything. Do before writing integration code.*

- [ ] **P0-A: Read KinDER bilevel planner.**  
  Read `code/kinder-baselines/kinder-bilevel-planning/` (key files: planner entry, state representation, action schema). Write a 1-page summary: what state format does it accept, what does it output, what assumptions does it make (privileged oracle pose? known object meshes?).  
  *Why:* We need to know what TiPToP must replace or augment.

- [ ] **P0-B: Confirm KinDER robot model.**  
  Check KinDER's URDF/MJCF for the arm. Answer: Panda, FR3, or other? This determines which `robot.type` to use in `tiptop.yml` (fr3_robotiq / panda).  
  *Why:* cuRobo/cuTAMP will silently produce wrong kinematics if the robot type is wrong.

- [ ] **P0-C: Check pro6000 GPU and install TiPToP deps.**  
  Confirm pro6000 is reachable (try `ssh prpl-pro6000`). If reachable: install pixi + run `pixi install` + `install-curobo.sh` + `install-cutamp.sh` + M2T2 server. Set `GOOGLE_API_KEY`.  
  *Why:* cuRobo, cuTAMP, and M2T2 all require CUDA; local Mac cannot run them.

- [ ] **P0-D: Smoke-test TiPToP offline on the provided example H5.**  
  Run `tiptop-h5 --h5-path droid-sim-evals/tiptop_assets/tiptop_scene1_obs.h5 --task-instruction "..."` on pro6000. Confirm it completes without errors and produces `tiptop_plan.json`.  
  *Why:* Establishes a known-good baseline before we touch any inputs.

---

## Phase 1 — KinDER → TiPToP H5 adapter
*Write the seam. No kinder/kinder-baselines changes.*

TiPToP's offline entrypoint (`tiptop-h5`) reads an H5 file with these fields:

| Field | Shape | Notes |
|---|---|---|
| `rgb` | (H, W, 3) uint8 | From KinDER base camera |
| `depth` | (H, W) float32 (m) | From PyBullet depth buffer (convert from normalized) |
| `intrinsic_matrix` | (3, 3) float32 | From KinDER camera params |
| `pos_w` | (3,) float32 | Camera position in world frame |
| `quat_w_ros` | (4,) float32 [w,x,y,z] | Camera orientation in world frame |
| `q_init` | (7,) float32 | Arm joint positions |

- [ ] **P1-A: Write `kinder_obs_to_h5.py`** in `code/homeostasis/`.  
  Takes a KinDER `ObservedFrame` + `simulated_proprioception` (from the E1d-B whitelist: base x/y/yaw + 7 arm joints) and writes the H5. Use FK from E1d-B to derive `pos_w` and `quat_w_ros` from base pose + arm joints + fixed camera extrinsic.  
  Input: a saved KinDER obs (can be an existing E2 PNG from experiments/E2_dev); output: `kinder_obs.h5`.

- [ ] **P1-B: Validate the H5 by loading it back** through `tiptop_offline.load_h5_observation()`.  
  Check: `world_from_cam` looks sane (camera above table, pointing down), depth range is 0.1–3.0 m, RGB matches what we see in E1d-B manifests.

- [ ] **P1-C: Write acceptance test** `tests/test_kinder_to_h5.py` in homeostasis.  
  Asserts output H5 fields exist, shapes are correct, no NaN in depth. Does not require pro6000.

---

## Phase 2 — Base rotation scan
*Yixuan's concrete starting point: rotate base by π to gather environmental information.*

- [ ] **P2-A: Implement scan procedure** `kinder_scan.py`.  
  Given a KinDER env instance, step base yaw from 0 to π (or -π/2 to +π/2 around the shelf) in N steps (N=8 as default). At each step call `env.step()`, capture RGB+depth+pose, write to individual H5s or a multi-view bundle.  
  Constraint: read-only use of kinder API (no subclassing, no monkey-patching).

- [ ] **P2-B: View selection heuristic.**  
  Pick the single best view to feed TiPToP: highest fraction of valid depth pixels in the shelf region (use the existing shelf appearance detector from E2 as a rough ROI). Keep it simple — this is an engineering proxy, not a scientific claim.  
  *Why:* TiPToP's offline H5 path expects one view. Multi-view aggregation is deferred.

- [ ] **P2-C: Visualize scan sweep** using Rerun.  
  Log each scan frame as `world/scan/frame_{i}` with RGB + pointcloud. This is the first Monday visualization node — shows the robot "looking around" and what it sees.

---

## Phase 3 — TiPToP perception on KinDER obs
*Run TiPToP's full perception stack on the best-view H5. Monday target.*

- [ ] **P3-A: Run `tiptop-h5`** on the best-view H5 from P2-B with a task instruction like `"place the cube on the shelf"`.  
  On pro6000. Record: Gemini detections (how many objects found, correct labels?), M2T2 grasps (how many per object?), convex-hull mesh quality.

- [ ] **P3-B: Rerun visualization checkpoint.**  
  TiPToP produces a Rerun log by default. Inspect it: object meshes visible? Table plane detected? Grasps attached to the cube?  
  Save a screenshot + the `tiptop_outputs/` folder as the evidence receipt.  
  *This is the Monday presentation node — show the visualization.*

- [ ] **P3-C: Record failure modes.**  
  Document any perception failures (Gemini misses cube, depth issues, shelf not segmented). These are the diagnostic findings to report to Yixuan.

---

## Phase 4 — TAMP planner comparison
*Evaluate KinDER's cuTAMP vs TiPToP's cuTAMP on the perceived scene.*

- [ ] **P4-A: Check if TiPToP's cuTAMP finds a plan.**  
  From the Phase 3 run: did `tiptop_plan.json` get written? If yes, what plan (pick cube → place on shelf)? Planning time?

- [ ] **P4-B: Compare with KinDER's bilevel planner on the same scene.**  
  Run KinDER's planner (from P0-A understanding) on the same Shelf3D-o1 scene with privileged state. Record: success, planning time.  
  *Why:* Establishes the oracle upper bound. TiPToP's planner running on estimated state should be worse; quantify the gap.

- [ ] **P4-C: Write comparison table** (2 rows: TiPToP/estimated-state vs KinDER/privileged-state) with: plan found (Y/N), planning time, any execution feasibility signal.  
  Tag as [verified] only if both runs complete; [hypothesis] otherwise.

---

## Phase 5 — Pluggable architecture checkpoint
*Before declaring Phase 4 done, verify the code is clean and attributable.*

- [ ] **P5-A: Architecture diagram update.**  
  Update `CONTEXT/ARCHITECTURE.md` to show the new data flow: KinDER obs → kinder_obs_to_h5 adapter → TiPToP offline pipeline → trajectory JSON.  
  Mark each box with its source repo (kinder, tiptop, homeostasis).

- [ ] **P5-B: Confirm no kinder/kinder-baselines modifications.**  
  `git diff` in both repos should be clean.

- [ ] **P5-C: Write session note and update STATE.md, DECISIONS.md, week README.**  
  Run `/end` to commit.

---

## Deferred (not this week)

- Multi-view aggregation / map building (beyond single best view)
- Online/replanning during execution
- KinDER wrist camera integration (base camera first; wrist adds complexity)
- agenticgenTAMP TAMP solver replacement (Phase 5 in Yixuan's route; only if cuTAMP is the bottleneck)
- Scientific evaluation of When/Where hypothesis (separate from engineering track)

---

## Monday reporting checklist

- [ ] One Rerun screenshot showing TiPToP perception output on Shelf3D-o1 (Phase 3-B)
- [ ] One Rerun screenshot showing base scan sweep (Phase 2-C)
- [ ] Table: perception result summary (objects detected, grasps per object)
- [ ] Table: planner comparison (Phase 4-C) — even if only one row is filled in
- [ ] Clear statement of blockers found (P0 audit)
