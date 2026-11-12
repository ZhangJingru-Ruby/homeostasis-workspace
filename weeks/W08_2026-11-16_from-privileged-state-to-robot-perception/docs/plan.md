# W08 | From Privileged State to Robot Perception

Working checklist · 2026-11-11 · Target report: Nov 16 (meeting date assumed)
Architecture proposal: [engineering_architecture_v0.md](engineering_architecture_v0.md). Earlier long W08 plan is background, not the active checklist.

## Foundation

- [X] F0 Archive and verify uncommitted PR-F1 patch; pause upstream PR; preserve old branches/backups.
- [X] F1 Review and approve repo ownership, module boundaries and data-provenance contract.
- [X] F2 Create one clean private Homeostasis code repo after explicit go; pin official KinDER/TAMP dependencies.
- [X] F3 Add minimal package, one experiment entrypoint, and import/source-path smoke test.

## W08 Vertical Slice

- [X] E0 Reuse W07 baseline evidence; narrow local integration and seeded reset verified 2026-11-12.
- [X] E1 Capture camera frames, calibration and visibility information. E1b fixed views are NO-GO; E1c active yaw reveals target in seeds 0–2, making E2 CONDITIONAL on active-view and metric-prior evidence.
- [ ] E2 Implement minimal camera observation → estimated object/surface state. Paused at E1d robot-pose input/prior decision gate; no estimator started.
- [ ] E3 Bridge estimated scene → existing TAMP; isolate privileged reference data.
- [ ] E4 Attempt one real manipulation; record steps, failures, timing and actual scene result.
- [ ] E5 Compare matched privileged vs estimated inputs; diagnose failure modes.
- [ ] E6 Optional: PrplLab3D portability spike only if core path stable.

## Reporting

- [ ] V0 Draw implemented/proposed pipeline and explicit privilege boundary.
- [ ] V1 Export real camera-view grid, estimation overlay and trace/rollout visualization.
- [ ] V2 Prepare 5–6 advisor slides, source-linked evidence, limits and discussion questions.

## Optional / Deferred

- [ ] O0 Optional visible resident smoke test only after E3/E4; no human-benefit claims.

## Code Review Follow-ups

- [X] R1 Isolate private KinDER camera hook; ordinary acquisition returns base/wrist only; offline evaluator holds overview/oracle access.
- [X] R2 Verify simulator camera calibration and target visibility before metric scene estimation (E1b); one-point projection check passed, visibility insufficient.
- [ ] R3 Wire the E1 runner into the main pipeline later; document reproducible editable dependency installs.
