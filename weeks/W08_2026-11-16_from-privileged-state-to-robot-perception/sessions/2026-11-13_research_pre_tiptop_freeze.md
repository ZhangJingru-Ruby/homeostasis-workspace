# W08 Research Freeze | Before TiPToP Integration | 2026-11-13

**Status:** REVIEWED evidence frozen; **APPROVED** engineering priority pivot to TiPToP-first (Ruby, 2026-11-13 research discussion). No T0/T1 implementation, dependency installation, alternate depth input, TAMP replacement, or scientific-formulation change is authorized by this checkpoint.

## 1. Scope and immutable source identifiers

- Application: [ZhangJingru-Ruby/homeostasis @ 4b35cf353de3fef216b02b6441e637199c41e978](https://github.com/ZhangJingru-Ruby/homeostasis/commit/4b35cf353de3fef216b02b6441e637199c41e978).
- Workspace **pre-freeze evidence baseline**: [ZhangJingru-Ruby/homeostasis-workspace @ ee8467e86af4a03197cdd344d318803e79d815cd](https://github.com/ZhangJingru-Ruby/homeostasis-workspace/commit/ee8467e86af4a03197cdd344d318803e79d815cd). This checkpoint itself necessarily creates a later workspace commit.
- Read-only dependencies: KinDER 3f57bb6e07f89f8701e6b86410c773860ea9db2d; kinder-baselines 0c13d8bb70d7edbb605db166dbfc82d1c2a432fd; bilevel_planning==0.1.4 per W08 E0 receipt.
- Official TiPToP upstream **source-audit reference only**, not installed or integrated: tiptop-robot/tiptop d8f5afdaa94a7432220c3042f9f80be5ab45aae8 (inspected 2026-11-13).
- GitHub remote branch HEADs were read and matched the two pre-freeze SHAs above. Remote commits and archived workspace PNGs/manifests are preserved; **local working-tree cleanliness, ignored/untracked files, complete local backups, and any Git tag were not independently verified or created by this checkpoint**. Do not interpret a frozen SHA as a complete local backup.

## 2. Scientific objective remains unchanged

[verified] Canonical Homeostasis question: infer household-specific WHEN/WHERE preferences from public observations and interactions, deciding WAIT versus MOVE without disrupting unfinished human activities. Preferred placements and PARKED/RELEASED status are not privileged inputs for the actual robot. Current evaluation vector is SR_G, Mess, AccessFailures, Moves; no approved scalar or new human-effort metric. See [current STATE](../../../CONTEXT/STATE.md) and W06 [A4 simplified formulation](../../W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md).

[verified] W06 synthetic WHEN probes remain evidence about the simplified benchmark, **not** a real human study. The engineering-first Shelf3D work is a prerequisite for a robot-realistic demonstration, not a validated Homeostasis WHEN/WHERE solution.

## 3. Frozen evidence ledger (do not overwrite or re-label)

| Stage | Reviewed result | Evidence |
|---|---|---|
| W07 reference | One privileged-state Shelf3D-o1 seed-0 successful run (41.6 s planning, 210 steps), not camera-grounded | W07 sessions/2026-11-08_session_E0B_shelf3d_smoke.md |
| W08 F0-F3 / E0 | Separate Homeostasis repo, pinned upstream dependencies, local env reset and TAMP state-conversion smoke | W08 sessions/2026-11-12_E0_E1_execution_receipt.md |
| E1, E1b, E1c | Real KinDER base/wrist RGB; static views insufficient; actual yaw/wrist motion exposes objects and shelf | E1b/E1c receipts; experiments/E1, E1b, E1c |
| E1d-B | Approved simulated-proprioception whitelist; 28 non-whitelisted fields inert in tests; camera FK vs simulator within 8.94e-8 m and 2.98e-7 rad across 108 checkpoints; cube + first shelf layer visible in seeds 0-2 | [E1d-B receipt](2026-11-12_E1dB_simulated_proprioception_visibility_receipt.md); experiments/E1dB |
| E2 MVP | Deterministic custom red-component + ground-ray RGB baseline; development cube errors 17.3/19.4/6.6 mm (seeds 0-2). Predeclared held-out seeds 3-5: detection 2/3; 44.4 and 35.4 mm errors when returned; missing seed-3 excluded from mean. Shelf appearance detected 3/3 but **placement-layer metric center/normal unknown 3/3**. Orientation/uncertainty unvalidated. | [method freeze](2026-11-12_E2_method_freeze_before_heldout.md), [execution receipt](2026-11-12_E2_heldout_execution_receipt.md), [independent review](../docs/2026-11-12_E2_independent_evidence_review.md), experiments/E2_dev and E2_holdout |
| E3-E5 | **NOT DONE**: no estimated-state TAMP adapter, matched planning/execution, or perception-grounded manipulation | W08 docs/plan.md |

[verified] E2 data loader enforces inference-only RGB, whitelisted robot base/joints and known camera calibration/dimensions; oracle masks, object/fixture pose and overview are evaluator-only. Ten targeted/smoke tests were independently rerun and passed, **not** ten perception successes. Dataset uses yaw and wrist scans from distinct resets of the *same static scene*; online same-episode sensing is not demonstrated. The robot base localization is idealized simulated proprioception, not measured real odometry.

## 4. Frozen code/interfaces worth reusing

Application files at frozen 4b35cf3:
- `src/homeostasis/adapters/kinder.py`: KinDER base/wrist camera and action adapter; private-render and oracle methods kept evaluator-only.
- `src/homeostasis/adapters/kinder_proprioception.py`: named-field robot whitelist, camera intrinsics/extrinsics, standalone robot FK, `InferencePayload` with provenance; no non-robot oracle poses.
- `src/homeostasis/perception/e1db_scan.py`: validated immutable offline scan with image hash and pose-source checks; separate-reset caveat.
- `src/homeostasis/perception/e2_rgb.py`: **FROZEN WEAK BASELINE**, not a TiPToP implementation and not a validated scene reconstruction.
- `src/homeostasis/core/types.py`: `ObservedFrame`, `ObjectEstimate`, `PlacementSurfaceEstimate`, `SceneEstimate` (shelf unknown supported).
- `experiments/w08/run_e2_offline_evaluation.py`, `tests/test_e2_rgb_boundary.py`, `tests/test_kinder_proprioception.py`: evaluation/contract tests and oracle-isolation checks.

Current implemented boundary:
```text
KinDER base/wrist RGB + whitelisted simulated robot proprioception + declared calibration/dimensions
  -> E1d-B immutable offline scan (two reset branches, same static scene)
  -> custom E2 RGB heuristic -> partial SceneEstimate
  -> offline oracle evaluator (separate privilege boundary)
No SceneEstimate -> SESAME adapter; no TiPToP use; no real manipulation from estimated scene.
```

Do not delete, rewrite, or retune these frozen artifacts in place. A new method must have a new identifier and a newly predeclared held-out evaluation split; avoid reusing seeds 3-5 as pristine tests after inspection.

## 5. Direction correction: advisor source versus approved choice

**[verified advisor source]** W07 [original Slack discussion](../../W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md): Tom prioritized making a real robot that learns WHEN/WHERE; Yixuan suggested (1) understand KinDER TAMP, (2) eliminate baseline's object-centric assumption using wrist/base partial views, (3) **build upon TiPToP perception tools** and mobile-base rotation, construct a map and compare KinDER vs TiPToP TAMP, and (4) replace solver only if it is shown to be limiting. He also suggested eventual PrplLab3D transfer. Previous W08 work did (1) and part of (2) but did **not** use TiPToP. This omission triggered the pivot.

**[approved by Ruby, 2026-11-13]** Engineering priority is TiPToP-first, with existing E1/E2 capture and evaluation assets retained. The custom E2 heuristic, the proposed E2b tweak and Known-Fixture E3 diagnostic are **PAUSED**, not rejected or deleted. A future comparison must fairly align scene/goal/robot assumptions.

**[not approved / missing evidence]** No decision yet on stereo/depth source, admissibility of simulator ground-truth depth, TiPToP service/API/model costs, exact runtime GPU host, whether to change simulation setup, how to support Shelf3D's multiple support surfaces, mobile TidyBot cuTAMP embodiment, new perception or planner implementation, or whether an actual native TiPToP run passes. Do not promote an unrun audit/smoke or advisor suggestion into a verified integration.

## 6. Transition gate and documentation ownership

- **Next proposed task:** source-first TiPToP compatibility audit and bounded native smoke: exact `Frame`/`Observation` inputs, RGB/depth/calibration, FoundationStereo/SAM-2/M2T2/Gemini dependencies and costs, geometry/surface model, Shelf3D multi-layer limitation, TidyBot embodiment and solver assumptions. Full install, paid API, changes to upstream, or T2/T3 implementation require explicit scoped authorization.
- **Single-source-of-truth rule:** keep app code in Homeostasis, scientific evidence here; do not modify KinDER, kinder-baselines or TiPToP upstream as part of the freeze. Do not start E2b / M0-M2 / E3 in parallel.
- **Work-owned canonical sync required:** Work should read this checkpoint, append the **approved pivot** to `CONTEXT/DECISIONS.md` with source, update `CONTEXT/STATE.md` and W08 README as short pointers/status, and update `CONTEXT/TIMELINE.md` only if due. Under approved SOP v2.0, ChatGPT may create this session, but Work alone maintains those canonical indexes. Record the freeze checkpoint commit and preserve the historical E2 negative result. No new architecture V1 approval is implied.
- **Presentation:** actual E1 RGB/grids and E2 failed/partial overlays may be shown with correct status and original SHA. New TiPToP pipeline/GIF claims require real execution. W08 meeting date 2026-11-16 is still assumed, not confirmed.

This note is a **logical research/evidence freeze** at precise Git SHAs, not a Git tag or a verification of local/untracked backup completeness.
