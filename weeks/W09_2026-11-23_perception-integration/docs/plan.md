# W09 | Perception Integration — From a Robot That Looks to a Robot That Acts
Working plan · drafted 2026-11-17 · target meeting Mon 2026-11-23 (ASSUMED) · supersedes W08 `docs/plan_tiptop.md` (kept as history)
Status: **APPROVED by Ruby 2026-11-17 — D1–D6 as recommended (D2 = detector bake-off).** Execution per phase via `/spec` + "go". Thresholds remain PROPOSED until frozen before held-out.

## 0. North star and how this week maps to it

- **Tom (W07):** real robot that puts objects away *when* and *where* a human wants; now focus on engineering, in sim as close as possible to the real robot.
- **Yixuan (W07) route:** (1) understand KinDER TAMP → (2) drop the object-centric assumption: partial base/wrist views, rotate base by π, build a map with **TiPToP perception tools**, then evaluate **KinDER's and TiPToP's TAMP planners** on that map → (3) replace the solver with coding agents only if it is the bottleneck. Start in Shelf3D, then move to PrplLab3D.
- **This week's slice of step (2):** close the loop *camera → perceived planning model → KinDER planner → execution in KinDER*, judged by the env's own success check. Fill the KinDER column of the planner comparison and scope the TiPToP/cuTAMP column honestly.

Evaluation design (fixes W08 P4, which changed two variables at once):

| state source \ planner | KinDER bilevel (PyBullet MP, Kinova) | TiPToP cuTAMP (cuRobo) |
|---|---|---|
| privileged ObjectCentricState | **W09 M2** (reproduce W07 E0-B on ws-0) | needs embodiment port (deferred) |
| perceived (scan + TiPToP perception) | **W09 M4 headline** | needs embodiment port (deferred) |

## 1. What the 2026-11-17 audits changed (why plan_tiptop.md needed revision)

Source: two read-only subagent audits this session (KinDER-side, TiPToP-side); spot-checked `kinder/envs/kinematic3d/shelf3d.py:36-56`.

| # | plan_tiptop assumption | Audit finding | Consequence |
|---|---|---|---|
| A1 | Compute = pro6000 / Mac | prpl-ws-0 RTX 5090; TiPToP pixi lock: torch 2.7.1 cu129, cuda-toolkit+nvcc 12.9 via pixi [verified pins]; no TORCH_CUDA_ARCH_LIST set | Install on ws-0; build cuRobo with `TORCH_CUDA_ARCH_LIST=12.0`. sm_120 support [interpretation, not run] |
| A2 | Map KinDER arm to an existing `robot.type` | KinDER = **TidyBot base + Kinova Gen3 7-DoF + Robotiq** (`base_env.py:61`, `pybullet_helpers/robots/tidybot.py`) [verified]. TiPToP supports only fr3/panda/ur5; adding one needs URDF + collision spheres + cuTAMP robot module + tiptop edits (`docs/adding-new-embodiment.md`) [verified] | Mapping to `fr3` would give silently wrong kinematics → **not allowed**. cuTAMP column = real porting effort, not this week's critical path |
| A3 | Depth from PyBullet buffer, easy | Physics + render = PyBullet only; `capture_image` **discards depth** (`pybullet_helpers/camera.py`) [verified]; homeostasis is RGB-only | We must re-render RGB-D in our adapter with identical view/projection matrices and linearize z-buffer (near 0.1, far 100). Needs validation vs GT |
| A4 | Single best view suffices | TiPToP uses one hand-camera frame, no multi-view fusion [verified]. E1b: no single reset view frames cube **and** shelf | Single-view TiPToP cannot ground "cube → shelf". **World-frame multi-view fusion is required**, and it is exactly Yixuan's "rotate by π, build a map" — not deferrable |
| A5 | TiPToP scene model fits Shelf3D | TiPToP = RANSAC table plane + convex-hull objects [verified]. Shelf3D: 4 layers, spacing 0.254 m, success = cube above first layer [verified] | Convex hull of a shelf is a solid box → layer placement unrepresentable. Need an explicit **shelf/fixture model** (D3) |
| A6 | tiptop-h5 output gives Rerun log + executable plan | No `.rrd` saved (viewer spawn only); plan JSON = Franka joint trajectories [verified] | Write our own Rerun logging (`rr.save`). A Franka plan cannot execute in KinDER |
| A7 | deps installable | M2T2 and FoundationStereo cloned from **private** `williamshen-nz/*-private` repos [verified URLs]; example H5 lives in external `droid-sim-evals` repo; Gemini model is `gemini-robotics-er-1.6-preview` (not 1.5), 1 call/run, **no bypass flag** [verified] | Ask Tom/Yixuan for access or use public NVlabs/M2T2 [unverified that it is drop-in]. FoundationStereo not needed (sim depth). Gemini = paid external API → D2 |
| A8 | — | PrplLab3D-o1/o2 exists with bilevel models (cubes floor → countertop, lab URDF), no shelf [verified] | Realistic-background option without editing KinDER (D5) |

## 2. Architecture for this week (proposed)

```
KinDER Shelf3D-o1 (PyBullet, Tidybot-Kinova)          [kinder, read-only]
  │ env.step(base yaw sweep, 0→π, N views, ONE episode)
  ▼
homeostasis adapter: RGB + linear depth + intrinsics + cam pose      [homeostasis, py3.11 venv]
  (pose only from E1d-B whitelisted simulated proprioception + FK)
  │ writes per-view TiPToP-format H5 (rgb, depth, K, pos_w, quat_w_ros, q_init)
  ▼
TiPToP perception-only runner: pluggable detector (OpenAI | local OWLv2/G-DINO | Gemini-ER) → SAM-2 masks   [our script, tiptop pixi env py3.12]
  │ per-view boxes, labels, masks (no cuRobo/cuTAMP/M2T2 needed)
  ▼
homeostasis fusion: lift masks with depth → world-frame clouds → associate across views
  → cube pose/extent, shelf pose + layer heights  →  SceneEstimate
  │
  ├─► estimated Shelf3DObjectCentricState (robot fields from proprioception only)
  │     → KinDER bilevel planner → actions → execute in the SAME env → env success   [kinder-baselines, read-only]
  └─► offline evaluator (oracle poses, evaluator-only)   +   Rerun .rrd logging
```
Two Python envs joined by files (H5/NPZ/JSON), so TiPToP's pixi env and our venv never mix. Perception path does **not** depend on the cuRobo/Blackwell build risk.

## 3. Phases, deliverables, acceptance (thresholds are PROPOSED; freeze before held-out)

### P0 — Unblock (Tue–Wed, parallel)
- [ ] **P0-a TiPToP env on ws-0** (background): `pixi install`; import torch/SAM-2 on GPU (sm_120 check). Separately attempt cuRobo/cuTAMP build with `TORCH_CUDA_ARCH_LIST=12.0`. *Accept:* SAM-2 runs one image on GPU. cuRobo build = pass/fail recorded, **not** blocking.
- [ ] **P0-b Headless RGB-D render**: confirm `ER_BULLET_HARDWARE_OPENGL` works under `p.DIRECT` on ws-0 (fallback TinyRenderer); re-render base/wrist RGB-D. *Accept:* our RGB equals KinDER `render_base_camera` RGB (pixel-identical or documented diff); back-projected depth on GT cube faces median error ≤ 5 mm.
- [ ] **P0-c Privileged baseline on ws-0**: run KinDER bilevel planner on Shelf3D-o1 seeds 0–2 with privileged state; save overview-camera video. *Accept:* reproduces W07 E0-B outcome on seed 0.
- [ ] **P0-d Access requests** (Ruby, in progress): Gemini key; M2T2-private / droid-sim-evals example H5. OpenAI key available via env var for D2 bake-off. Neither blocks P0–P1.
- *Stop/Go:* if P0-b fails → no perception path this week; fall back to presenting W08 + audit + plan. If P0-c fails → planner/env issue is itself the finding (Yixuan step 3 signal).

### P1 — Online π-scan + fused map (Wed–Thu) — **must-have visualization**
- [ ] Single-episode scan: base yaw sweep 0→π in N=8 steps (+ optional wrist pitch view), each step via `env.step` only; log RGB-D + whitelisted proprioception. Replaces W08's separate-reset static scans.
- [ ] Per-view TiPToP-format H5 writer + loader round-trip test (`tiptop_offline.load_h5_observation` semantics reproduced in a unit test without the pixi env).
- [ ] World-frame fused point cloud; Rerun `.rrd` with camera frustums, per-view images, fused cloud, GT boxes (evaluator layer, toggleable).
- *Accept:* cube GT box contains ≥ 90% of cube-mask points (using oracle masks for this geometry check only); `.rrd` + screenshots + scan GIF archived.

### P2 — TiPToP perception → planning model (Thu–Fri)
- [ ] Perception-only runner per view with instruction "put the red cube on the shelf": pluggable detector (D2) → TiPToP `sam2_segment_objects`; output format identical to TiPToP's `(bboxes, grounded_atoms)` + masks; log detector id/version, latency, cost per call.
- [ ] Detector bake-off on dev seeds 0–2 (D2); freeze choice + record it in a method-freeze note before held-out.
- [ ] Fusion: mask-lift, cross-view association by label + 3D overlap; cube = box fit (center, yaw, extent); shelf = per D3.
- [ ] Leakage test: perturb oracle cube pose in the evaluator-only channel → estimate unchanged; estimator imports no oracle fields.
- *Accept (dev seeds 0–2, then frozen held-out):* report cube center error, yaw error, first-layer height error, detection rate. Proposed targets: median center ≤ 20 mm, layer height ≤ 10 mm. Missing targets is reported, not tuned away.

### P3 — Perceived state → KinDER planner → execution (Fri–Sat) — **headline**
- [ ] Build `Shelf3DObjectCentricState` via `create_state_from_dict` from estimates + proprioception only; pass estimated shelf geometry via `Shelf3DEnvConfig` override. First verify whether the shelf pose in state overrides the config pose (audit: unconfirmed).
- [ ] Plan with KinDER bilevel planner; execute in the same env; success from env's own check.
- *Accept:* matched held-out seeds, privileged vs perceived: success k/N, planning time, steps, failure category (perception / planning / execution). N = 10, seeds **10–19** declared now; seeds 3–5 are no longer pristine.

### P4 — Stretch (only if P3 done)
- [ ] S1 TiPToP native smoke on its example H5 (needs droid-sim-evals + M2T2 + cuRobo) → shows the full TiPToP stack runs on ws-0.
- [ ] S2 Same perception pipeline on PrplLab3D-o1 (realistic background, countertop = single support surface, bilevel models exist).
- [ ] S3 cuTAMP column scoping doc: Kinova port effort estimate vs alternatives (D4).

### Deferred
cuTAMP on Kinova; agentic TAMP replacement (Yixuan step 3, only with evidence planner is limiting); online replanning/closed-loop re-perception; WHEN/WHERE science; human model.

## 4. Decisions needed from Ruby (recommendation first)

| ID | Decision | Options | Recommendation |
|---|---|---|---|
| D1 | Sim ground-truth depth admissible? | (a) yes, labeled idealized sensor like simulated proprioception (b) noisy depth model (c) stereo via FoundationStereo | **(a)**, label clearly; noise ablation later. Real robot will have RGB-D/stereo |
| D2 | Detector behind TiPToP's `detect_and_translate` seam (`perception_wrapper.py:34` → `(bboxes, grounded_atoms)`; SAM-2 consumes bboxes only) | Pluggable detector, implemented in **our** runner (no TiPToP patch): (i) OpenAI VLM (Ruby's key; paid) (ii) local open-vocab detector, e.g. OWLv2 / Grounding DINO (free, frozen weights, reproducible) + LLM/rule goal atoms (iii) Gemini-ER 1.6-preview = original TiPToP (added when Ruby obtains key) | **Matched bake-off on dev seeds 0–2** (same views, same prompt, same SAM-2): box IoU vs evaluator-projected oracle boxes, label + atom correctness, latency, cost. OpenAI cap ≤ $2 for bake-off (~24 images), Gemini same cap once key exists. **Freeze the chosen detector before held-out.** If not Gemini, every slide/table says "TiPToP pipeline, detector replaced by X". Keys read from env vars only, never logged/committed |
| D3 | Shelf model | (a) known-fixture prior: dims from config, estimate pose only (b) estimate pose + layer heights from fused cloud (horizontal-plane RANSAC in shelf mask) | **(b) time-boxed to 1 day, fall back to (a)** with explicit "geometry prior" label |
| D4 | TiPToP planner column | (a) defer, scope only (b) port Kinova Gen3 to cuTAMP now (c) check whether KinDER can run a Franka robot via config | **(a)** this week; decide (b)/(c) with Yixuan at meeting |
| D5 | Environment | Shelf3D only vs + PrplLab3D | **Shelf3D first**, PrplLab3D as S2 |
| D6 | Scan protocol | ~~yaw sweep 0→π, N=8, base camera~~ (P0: shelf 0/30 views, cube 1/10) → **REVISED 2026-11-17 (Ruby approved):** one episode: (i) base-camera 2π sweep for floor objects; (ii) wrist look-up pose + 2π sweep for far fixtures; (iii) after first shelf estimate, approach via KinDER base motion planner using estimated pose only, then re-scan | (i)+(ii) in P1; (iii) in P2 once a detector exists. Checkpoints frozen before held-out |

## 5. Meeting deliverables (W08 meeting was skipped → this covers W08 + W09, ~15 min)

Visualizations (each tied to a real run, SHA + seed in caption):
- V1 pipeline diagram with privilege boundary and repo ownership (update `Homeostasis_V0_Architecture.svg`).
- V2 scan GIF (base camera) + overview-camera GIF of the robot rotating.
- V3 Rerun 3D: fused cloud + camera frustums + estimated vs GT boxes/shelf layers (`.rrd` + screenshots; live demo if possible).
- V4 per-view TiPToP detections/masks grid.
- V5 side-by-side execution videos: privileged vs perceived, same seed.
- V6 results table (2×2 with filled column) + error plot; failure-mode list.

Slide outline (~10): vision & where this slice sits → W08 camera/proprioception contract (E1d-B) → W08 custom E2 negative held-out result and lesson → TiPToP audit: what transfers / what doesn't (A2, A4, A5) → our pipeline → V2/V3 demo → V5 demo → V6 results → limitations (sim depth, idealized pose, static scene, Kinova vs Franka) → next steps + asks (M2T2 access, embodiment choice, Gemini budget, PrplLab3D/real robot platform).

Fallback story if P2/P3 slip: W08 contract + negative result + audit-driven redesign + P1 fused map + privileged execution video. Still shows real progress; no claim beyond what ran.

## 6. Ground rules
No edits to `code/kindergarden`, `code/kinder-baselines`, `references/tiptop` (our runner imports TiPToP, never patches it). New code in `code/homeostasis` under new identifiers; W08 E2 artifacts stay frozen. Every visualization from a saved run; evaluator-only oracle data never enters estimator code. Paid API only after D2. Execution via `/spec` per phase.
