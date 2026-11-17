# STATE as of 2026-11-17 (W08 meeting skipped; W09 perception-integration started on new workstation)

## Canonical formulation (unchanged)
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED, commitments, future needs hidden. Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_*/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
- Unresolved: WHEN/WHERE placement; b1 (perception into unchanged planner) vs b2 (uncertainty into decisions); 4-vector vs ONE cost metric (Greg); Kitchen vs Entryway. W07 human-effort/preference-burden metrics are PROPOSED.

## Scientific evidence (synthetic, not real-user validation)
- [verified] W06 Exp W v2: Wait60 SR 94.1/84.5/84.0% vs privileged release-aware 99.9/99.7/99.8%; loss = PREEMPTED 270/743/773.
- [verified] W06 Pure Agent 100-case probe: 98 valid, $1.3633; PublicGap75 SR < Wait60 (one weak rule, not proof of no public signal).
- [hypothesis] Public history carries calibrated info enabling better-than-fixed-wait intervention (untested).

## Engineering evidence
- [verified] W07 E0-A: SESAME fully observed; TAMP input is privileged ObjectCentricState, no camera→state path, no human/preference model. W07 E0-B: Shelf3D-o1 seed 0 outcome A, planning 41.6s, 210 steps; not perception validation.
- [verified] W08 F0–F3: PR-F1 patches archived; Architecture v0 approved 2026-11-11; homeostasis private repo created (base 445ab10); pinned kindergarden 3f57bb6 and kinder-baselines 0c13d8b; F3 smoke 4/4.
- [verified] W08 E0 (2026-11-12): three local editable packages installed in homeostasis venv via uv; seeded Shelf3D-o1 reset and actual observation→state conversion succeed; 4/4 smoke tests. Fresh clone still needs manual editable installs.
- [verified] W08 E1b: pinned KinDER base/wrist renderer intrinsics and world extrinsics derived, one-point marker projection checked (<8 px), RGB only. At reset across seeds 0/1/2, target absent or clipped; 0/π endpoints insufficient. See W08 E1b receipt/report.
- [verified] W08 E1c: compiled MJCF base camera rotation matches executed KinDER rotation despite incorrect SciPy quaternion comment; wrist XML↔PyBullet parent-frame mapping unresolved. Actual `env.step` yaw sweep yields full base target views in all 3 seeds; seed-0 wrist joint pitch reveals the task shelf. Code commit `bb11441`; W08 E1c receipt/report and image manifests.
- [verified] W08 E1d Stage A: public KinDER reset/step returns one vector mixing exact robot base/joints with cube/shelf oracle pose; no separate public proprioception channel found. RGB-only ObservedFrame has null cam_to_world; see W08 E1d audit.
- [verified] W08 E1d-B: bounded Route A contract whitelists base x/y/yaw + seven arm joints as idealized `simulated_proprioception`; 28 other vector fields were inert in leakage tests. Independent robot-only FK matched evaluator camera poses within 8.94e-8 m / 2.98e-7 rad over 108 checkpoints. Actual fixed scans across seeds 0–2 reveal fully framed cube and first placement shelf layer; 120 PNG hashes and source hashes checked. App commit `ebd1cd5`; see E1d-B receipt/manifest.
- [verified] W08 E2-MVP offline static-scene experiment: inference whitelist, deterministic RGB cube detector plus benchmark ground-plane ray, shelf appearance detector, real overlays, evaluator-only oracle scoring. Ten targeted/smoke tests independently passed. Dev cube errors seeds 0–2: 17.3/19.4/6.6 mm. Predeclared held-out seeds 3–5: cube detected 2/3, errors 44.4/35.4 mm when returned; seed 3 missed at frozen red-area threshold. Shelf appearance 3/3 but first legal layer metric center/normal unknown 3/3. Orientation and uncertainty calibration unknown.
- [interpretation] E2 is a reviewed partial/negative result: full acceptance unmet; NO-GO for full E3 TAMP adapter on this estimate. Yaw and wrist scans combine separate resets of a static scene, not continuous online sensing. Original metrics/artifacts remain frozen; see W08 `docs/2026-11-12_E2_independent_evidence_review.md` and `sessions/2026-11-13_research_pre_tiptop_freeze.md`.

## W08 direction and constraints

- [verified] Application baseline frozen at `homeostasis@4b35cf353de3fef216b02b6441e637199c41e978`; E1/E2 evidence and custom E2 heuristic retained. E2 remains unchecked; E3–E5 not done.
- [verified] Ruby approved TiPToP-first engineering priority on 2026-11-13, aligned with Yixuan's W07 suggestion. Custom E2 expansion/E2b and Known-Fixture E3 diagnostic paused; no specific integration method, dependency install, depth source, TAMP replacement, or scientific-formulation change approved. See W08 freeze checkpoint and `docs/plan.md`.
- PR-F1 remains PAUSED. [missing evidence] working_diff_backup.patch origin unclear; preserve ba37c7f until clarified.
- pro6000 was unreachable as of 2026-11-08; server-only commits ebf0709f and 64263de8 missing.
- [verified] W08 meeting 2026-11-16 did NOT happen (skipped due to workstation blockage); no advisor feedback on W08 E1/E2/TiPToP plan yet. W08 results carry into the next meeting.

## TiPToP audit (2026-11-13)

- [verified] TiPToP repo cloned to `references/tiptop` (upstream commit d8f5afd, MIT, arXiv 2603.09971). Modular: FoundationStereo (depth) + Gemini Robotics-ER 1.5 (detection/goal grounding) + SAM-2 (segmentation) + M2T2 (grasps) → cuTAMP (GPU TAMP, cuRobo motion) → joint-impedance execution. Offline H5 entry (`tiptop-h5`) is the integration seam; expects rgb, depth, intrinsic_matrix, pos_w, quat_w_ros [w,x,y,z], q_init.
- [verified] Sim-only path can skip ZED SDK + FoundationStereo (use sim depth). Still required on a CUDA machine: pixi, cuRobo, cuTAMP, M2T2 server, `GOOGLE_API_KEY`. Local Mac cannot run these; prpl-ws-0 (below) is a CUDA candidate.
- [missing evidence] KinDER arm URDF vs Franka/FR3 kinematics in cuRobo; pro6000 reachability (was unreachable 2026-11-08); cuTAMP/cuRobo install on prpl-ws-0 (RTX 5090 / Blackwell support untested).

## Compute (2026-11-17)

- [verified] New PRPL workstation `prpl-ws-0` (user robin): Ubuntu 24.04, RTX 5090 32 GB, driver 580 / CUDA 13.0, 24 CPU, 62 GB RAM, ~2.4 TB free; pixi present, no `nvcc`. Workspace at `~/Ruby/homeostasis-workspace`, GitHub SSH as ZhangJingru-Ruby.
- [verified] Fresh clone there: `code/homeostasis@4b35cf3`, `kindergarden@3f57bb6`, `kinder-baselines@0c13d8b`, `references/tiptop@d8f5afd`, all clean. Python 3.11 `.venv` via uv + the three E0 editable installs; 104 packages compatible; imports resolve to local `code/` paths; `pytest` 10/10 passed. No TiPToP deps installed yet.
- [interpretation] Risks: robot-type mismatch, mobile base not in TiPToP workspace (fix base at scan pose), multi-view aggregation not native (pick best single view first).

## Next gate

- Current week: `weeks/W09_2026-11-23_perception-integration/` (work resumes on prpl-ws-0; next meeting ASSUMED Mon 2026-11-23).

- [proposed] Execute Phase 0 of `docs/plan_tiptop.md`: P0-A read kinder-bilevel-planning, P0-B confirm KinDER robot type, P0-C check pro6000 + install TiPToP deps, P0-D smoke-test `tiptop-h5` on the provided example H5. No integration code until Phase 0 passes. Monday target: Rerun visualization of TiPToP perception on a KinDER Shelf3D-o1 scene (Phase 3-B).

## Pointers
- Architecture maintenance: `CONTEXT/ARCHITECTURE.md` (module/status map) → `code/homeostasis/docs/interfaces.md` (implemented contracts) and W08 `docs/experiment_modes.md` (mode-specific gates). V1 not approved.
- W08: weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/README.md; E1/E2 receipts and independent E2 review in sessions/docs; RGB manifests in experiments/E1dB, E2_dev, E2_holdout.
- Code: code/homeostasis (separate private repo); pinned code/kindergarden and code/kinder-baselines remain read-only dependencies.
