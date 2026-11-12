# E1c | Camera orientation and active viewpoint diagnosis | 2026-11-12

Scope: `kinder/KinematicShelf3D-o1-v0`, seeds 0/1/2, KinDER `3f57bb6`, kinder-baselines `0c13d8b`, Homeostasis input `1b8da22`. All images, actions, per-view evaluator geometry, calibration checks and SHA-256 hashes: [`experiments/E1c/manifest.json`](../experiments/E1c/manifest.json) and [`wrist_reposition_manifest.json`](../experiments/E1c/wrist_reposition_manifest.json). Raw robot-camera frames are separate from evaluator-only geometry.

## Source audit: intended versus executed orientation

| Camera | Intended/source mounting | Executed KinematicShelf3D mounting | Diagnosis |
|---|---|---|---|
| Base | `tidybot.xml:108`: parent `base_link`, pos `(0.2525,0,0.335)` m, Euler `(0,-π/4,-π/2)` rad, 640×360. Local MuJoCo 3.3.7 compiled quaternion is wxyz `(0.65328148,0.27059805,-0.27059805,-0.65328148)`. | `base_env.py:698-720`: SciPy `Rotation.from_euler('zyx', angles).as_quat()[[1,2,3,0]]`, then `multiply_poses`; PyBullet/SciPy receives xyzw. Executed local forward is `(0.7071,0,-0.7071)`. | [verified] Executed mount rotation matches compiled MJCF within `3.3e-10°` (quaternion sign ignored). The comment claiming SciPy output is wxyz is wrong, but this permutation **does not misorient the base camera** at this pinned configuration. Raw unpermuted SciPy `zyx` would differ by `163.16°`. |
| Wrist | `tidybot.xml:247`: parent `bracelet_link`, pos `(0,-0.05639,-0.058475)` m, quaternion wxyz `(0,0,0,1)`, 640×480. | `base_env.py:731-753`: parent `robot.arm.get_end_effector_pose()`, offset `(0,+0.04639,-0.108475)` m, executed mount xyzw approximately `(0,1,0,0)`, 640×360. | [verified] Local mounts and resolutions differ. [missing evidence] A verified `bracelet_link` ↔ PyBullet end-effector frame map and matched joint configuration; the local quaternion difference alone cannot establish a wrist orientation bug or equivalence. |

[verified, source] `pybullet_helpers.camera.capture_image()` uses local −Z forward, +Y up and vertical FOV. SciPy `as_quat()` defaults xyzw ([SciPy reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.as_quat.html)); MuJoCo uses default intrinsic `xyz` Euler sequence and camera −Z forward ([MuJoCo XML reference](https://mujoco.readthedocs.io/en/3.3.5/XMLreference.html)). The compiled MJCF result above is the decisive base comparison, rather than a guessed Euler convention.

## What the E1b marker test established

[verified] E1b placed a magenta sphere at a camera-local off-axis point transformed to world using the same hypothesized camera pose, then compared an independent RGB render with a pinhole projection. The 0.76–1.33 px reset residuals checked internal consistency of KinDER's **executed** pose, handedness, focal scaling and pixel mapping near that one point. E1c repeated the check at every yaw checkpoint (maximum 3.70 px) and during wrist pitch (maximum 4.27 px); all were under the predeclared 8 px threshold.

[interpretation] A common mounting error in both the pose calculation and renderer would pass this check. It does **not** verify XML alignment, wrist parent-frame equivalence, full-image calibration, physical camera calibration, depth, cube segmentation, shelf visibility, or metric object pose. The compiled MJCF comparison separately resolves the base mounting question.

## Actual-control yaw sweep and visibility

[verified] Each seed underwent 32 `env.step` base-yaw actions: four `+π/16` rad commands per 45° interval, through 0,45,…,315° and closure at 360°. Shelf3D's action limit is 0.2 rad per step; `π/16≈0.19635` is within it. Achieved wrapped yaw matched checkpoints within 1e−3 rad; full-turn closure was about `1.75e−7` rad. Base x/y and privileged cube/shelf **positions** stayed fixed within the evaluator's 1e−5 m checks; the yaw-sweep script did not check object orientations. These controls did not teleport the robot. The [base/wrist grids for seed 0](../experiments/E1c/grid_base_seed0.png), [seed 1](../experiments/E1c/grid_base_seed1.png), and [seed 2](../experiments/E1c/grid_base_seed2.png) have corresponding `grid_wrist_seed*.png` and full-resolution raw PNGs.

Visibility method: visual review of unmodified RGB frames, supported by an **offline-only** fixed red threshold (`R>130`, `R>1.5G`, `R>1.5B`) inside privileged cube-projection bounds. Pixel counts are approximate visible color footprint, not a deployable detector or proof of full shape/pose recovery. Projected cuboid bounds are not measured visible masks.

| Seed | Best base target view | Wrist target view | Shelf in yaw-only views |
|---|---|---|---|
| 0 | 315°: 2,661 threshold pixels, bbox x393–499/y158–258, fully in frame. 270° has 3,092 pixels but left clipping. | 315°: 1,760 pixels, x374–445/y59–127, fully in frame. | Not recognized; offline shelf anchor outside every sampled frame. |
| 1 | 90°: 1,690 pixels, x305–362/y31–68, fully in frame. | No target pixels in oracle ROI at sampled yaw. | Same. |
| 2 | 225°: 1,578 pixels, x320–400/y108–159, fully in frame. | 180°: 1,793 pixels, x30–67/y88–153, fully in frame; 225° clips at top. | Same. |

[interpretation] **Sparse active observation was a real E1b confounder:** only sampling 0 and π missed useful target images in all three seeds. Initial yaw/FOV is the dominant reason for the reset-view failure, not a base camera convention bug. A fixed yaw across seeds is insufficient; this sweep used fixed predeclared checkpoints and privileged geometry only to evaluate them, so no deployable view-selection policy was tested.

## One wrist repositioning feasibility check

[verified] A bounded seed-0 probe first reached yaw 45° with four base actions, then applied nine `+0.15` rad actions to zero-based arm joint 5 via `env.step`. All nine joint changes were achieved, with no cube/shelf pose drift. Wrist optical-axis z changed from −0.993 to −0.099. The first shelf-layer center moved from projected y−1439 to y247, and [the real wrist grid](../experiments/E1c/grid_wrist_reposition.png) shows the brown multi-layer fixture from steps 6–9. Source `shelf3d.py:42-53,144-154` places a dark-wood 4-layer shelf at `(2,2.4,0.02)` m. A temporary evaluator-only magenta sphere placed just above its first layer appears inside that fixture in both [overview](../experiments/E1c/overview_shelf_identity_marker_offline.png) and [wrist](../experiments/E1c/wrist_shelf_identity_marker_offline.png) images; it is absent from the ordinary RGB. This confirms fixture identity, and several shelf surfaces/openings are visually distinguishable at steps 8–9. No metric legal-placement polygon was estimated.

## Competing causes and E2 gate

| Candidate cause | E1c evidence | Assessment |
|---|---|---|
| Camera Euler/quaternion convention | Compiled MJCF base rotation matches KinDER executed rotation; wrist parent-frame mapping unresolved. | [verified] Not the base reset-view cause. [missing evidence] Wrist intent alignment. |
| Initial FOV | Target enters base view after yaw in all three seeds; shelf remains absent in yaw-only frames. | [verified] Explains much of reset-view failure. |
| Insufficient active observation | 0/π missed target; 45° checkpoints reveal it. Wrist joint control reveals task shelf in one seed. | [verified] Important, but only a diagnostic sweep and one shelf probe; active policy untested. |

**E2 recommendation: CONDITIONAL.** [verified] Robot controls can produce target RGB views for seeds 0/1/2 and a shelf RGB view in one seed, so the earlier blanket fixed-view NO-GO does not apply to these active observations. [missing evidence] A camera-only rule to select and register views, matched-seed shelf visibility, metric robot pose and object/shelf depth or size priors, and any estimated-state/TAMP result. Keep E2 paused until Ruby approves an explicit active-observation and metric-prior contract; do not treat this diagnostic as a GO or a scientific formulation change.
