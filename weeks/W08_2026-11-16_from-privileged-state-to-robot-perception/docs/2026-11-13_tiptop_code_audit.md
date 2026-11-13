# TiPToP Code Audit
**Date:** 2026-11-13  
**Repo:** `references/tiptop` (commit `d8f5afd`, shallow clone of `github.com/tiptop-robot/tiptop`)  
**Purpose:** Understand architecture and integration surface for KinDER/Shelf3D-o1 compatibility.

---

## 1. What TiPToP is

**Paper:** "TiPToP: A Modular Open-Vocabulary Robot Manipulation System That Plans" (arXiv 2603.09971)  
**Authors:** MIT LIS (Shen, Kumar, et al.) + UPenn (Hu, Jayaraman, et al.)  
**Core claim:** Zero robot-data TAMP system; perception → cuTAMP → execution from raw pixels + NL command.  
**Result (real world + IsaacLab sim):** 59.4% success vs π₀.₅-DROID 33.3% over 165 trials.

---

## 2. Architecture

```
RGB + NL instruction
        │
        ▼
  PERCEPTION (async)
  ├─ FoundationStereo  → depth map (HTTP microservice, requires CUDA)
  ├─ Gemini Robotics-ER 1.5  → object bboxes + grounded goal atoms (On/Holding/Near)
  ├─ SAM-2  → per-object masks (local or HTTP)
  └─ M2T2  → 6-DoF grasps from point cloud (HTTP microservice, requires CUDA)
        │
        ▼ (scene: object meshes via convex hull or RecGen, table cuboid via RANSAC)
  PLANNING
  └─ cuTAMP (GPU-parallelized TAMP; external dep, not in pyproject.toml)
       uses cuRobo for motion planning and IK
        │
        ▼
  EXECUTION
  └─ bamboo-franka-controller (Franka FR3/Panda, joint impedance)
     or UR5 via ur_rtde
```

**Package layout (`tiptop/`):**
| File/Dir | Role |
|---|---|
| `tiptop_run.py` | Live robot loop (828 lines); core `run_perception()` + `async_entrypoint()` |
| `tiptop_offline.py` | Offline H5 and rerun paths; `run_tiptop()` is the main callable |
| `tiptop_websocket_server.py` | Sim integration: sim sends obs over websocket, gets trajectory back |
| `perception_wrapper.py` | `detect_and_segment()` (Gemini+SAM2) + `predict_depth_and_grasps()` (FoundationStereo+M2T2) |
| `planning.py` | `build_tamp_config()` + `run_planning()` wrappers around cuTAMP |
| `motion_planning.py` | `build_curobo_solvers()`, `go_to_capture()` |
| `workspace.py` | Static collision cuboids per robot type (fr3, ur5) |
| `perception/segmentation.py` | `segment_table_with_ransac()`, `segment_pointcloud_by_masks()` |
| `perception/shape_completion.py` | Convex hull object mesh reconstruction |
| `config/tiptop.yml` | Robot type, camera serials, perception service URLs, hyperparams |

---

## 3. Observation interface (key to our integration)

The offline entry point `tiptop_offline.load_h5_observation()` accepts an H5 file with:

| Field | Shape/Type | Meaning |
|---|---|---|
| `rgb` | `(H, W, 3)` uint8 | RGB frame |
| `depth` | `(H, W)` float32 (m) | Depth map |
| `intrinsic_matrix` | `(3, 3)` float32 | Camera intrinsics K |
| `pos_w` | `(3,)` float32 | Camera position in world frame |
| `quat_w_ros` | `(4,)` float32 `[w,x,y,z]` | Camera orientation |
| `q_init` | `(7,)` float32 | Initial joint positions |

This is the **seam**: if we provide this H5 from KinDER, TiPToP runs fully offline. No robot hardware needed.

The `Frame` dataclass (`perception/cameras/frame.py`) holds `rgb, depth, intrinsics`; `Observation` adds `world_from_cam` (4×4) and `q_init`.

---

## 4. Robot support

Supported `robot.type` values in `workspace.py` / `config/tiptop.yml`:
- `fr3_robotiq`, `fr3`, `panda`, `panda_robotiq` → all use FR3 workspace cuboids
- `ur5` → UR5 workspace cuboids

cuTAMP/cuRobo identify the robot by this string. KinDER's 7-DOF arm needs to be mapped to one of these. **[missing evidence]** Whether KinDER's arm kinematics match Franka exactly is unknown — requires checking KinDER URDF.

---

## 5. Simulation integration path (droid-sim-evals / IsaacLab)

TiPToP's native sim uses `droid-sim-evals` (IsaacLab, Ubuntu 22.04 only).  
Two modes:
- **Websocket:** sim connects live → TiPToP server responds with trajectory JSON
- **Offline H5:** sim saves obs to H5 → `tiptop-h5` processes → trajectory JSON → sim replays

We will adapt the **Offline H5** mode with KinDER obs instead of IsaacLab obs.

---

## 6. External dependencies (installation cost)

| Dep | Where | Notes |
|---|---|---|
| `pixi` | env manager | Replaces conda/pip; must install first |
| `cuRobo` | `install/install-curobo.sh` | CUDA required; GPU server or local if CUDA |
| `cuTAMP` | `install/install-cutamp.sh` | External, not on PyPI; private repo |
| `M2T2` | Private clone `M2T2/` | Separate conda env `tiptop-m2t2`; weights from HuggingFace |
| `FoundationStereo` | Private clone | Separate conda env; **not required for sim** (use sim depth) |
| `ZED SDK` | `install/install-zed.sh` | Real robot only; skip for sim |
| `Gemini API` | env var `GOOGLE_API_KEY` | Required; has cost per call |
| `SAM-2` | pip git dep | Installed via pyproject.toml; local mode OK |

**For simulation-only use:** ZED SDK and FoundationStereo can be skipped. M2T2 + cuRobo + cuTAMP + Gemini API are required.

---

## 7. Key risks for our integration

| Risk | Severity | Mitigation |
|---|---|---|
| KinDER arm ≠ Franka kinematics in cuRobo | High | Check URDF; worst case override with custom URDF |
| Depth not available in KinDER obs | Medium | PyBullet `getCameraImage` returns depth buffer; extract without modifying kinder |
| Mobile base not modeled in TiPToP workspace | Medium | Fix base at scan pose; treat scan as pre-TAMP step |
| pro6000 unreachable (CUDA needed for cuTAMP/cuRobo/M2T2) | High | Check server status; local Mac cannot run these |
| Gemini API cost per planning call | Low | Budget ~$0.01–0.05/call; acceptable for dev |
| Multi-view aggregation not native to TiPToP | Medium | Run per-view or pick best single view; map merge is out of scope initially |
| cuTAMP is a private/external dep | Medium | Install script provided; may require Princeton VPN or MIT auth |
