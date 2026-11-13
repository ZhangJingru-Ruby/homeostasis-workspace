# W08 | From Privileged State to Robot Perception

Working checklist · 2026-11-11 · Target report: Nov 16 (meeting date assumed)
Approved Architecture v0: [engineering_architecture_v0.md](engineering_architecture_v0.md). Current implementation/evidence status: [architecture contract](../../../CONTEXT/ARCHITECTURE.md) and [experiment modes](experiment_modes.md). Earlier long W08 plan is background, not the active checklist.

## Foundation

- [X] F0 Archive and verify uncommitted PR-F1 patch; pause upstream PR; preserve old branches/backups.
- [X] F1 Review and approve repo ownership, module boundaries and data-provenance contract.
- [X] F2 Create one clean private Homeostasis code repo after explicit go; pin official KinDER/TAMP dependencies.
- [X] F3 Add minimal package, one experiment entrypoint, and import/source-path smoke test.

## W08 Vertical Slice

- [X] E0 Reuse W07 baseline evidence; narrow local integration and seeded reset verified 2026-11-12.
- [X] E1 Capture camera frames, calibration and visibility information. E1d-B fixed active scans reveal cube and first placement shelf layer in seeds 0–2; robot-only camera contract passed bounded leakage/transform checks. GO to attempt offline E2, with no metric reconstruction yet validated.
- [ ] E2 Implement minimal camera observation → estimated object/surface state. E2-MVP offline experiment reviewed 2026-11-12: held-out cube detection 2/3 with 0.0444/0.0354 m errors; shelf appearance detected but first-layer metric pose unknown. Full E2 acceptance is not met; see `2026-11-12_E2_independent_evidence_review.md`.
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

## 2026-11-13 Pre-TiPToP Freeze (approved priority pivot)

- **Frozen baseline:** Homeostasis `4b35cf3`; workspace evidence `ee8467e` (pre-freeze SHA). See [reviewed freeze checkpoint](../sessions/2026-11-13_research_pre_tiptop_freeze.md).
- **Evidence status unchanged:** E0/E1 verified; E2 partial/negative and unchecked; E3-E5 not implemented. Do not relabel previous errors or overwrite held-out outputs.
- **PAUSED, not completed:** custom RGB heuristic expansion / E2b, Known-Fixture E3 diagnostic (M0-M2), full E3-E5 until TiPToP feasibility has been reviewed.
- **APPROVED direction:** TiPToP-first integration aligned with Yixuan's W07 Slack suggestion, preserving reusable KinDER camera/proprioception/leakage/evaluation artifacts. No new TiPToP execution claim.
- **PROPOSED next gate:** T0 inspect official TiPToP source, modality/dependency/scene/TAMP compatibility; T1 only a bounded native smoke under an explicitly approved execution scope. Depth source, heavy installs, external services, Shelf3D extension and robot embodiment remain undecided.
- **Canonical sync:** Work updates `CONTEXT/DECISIONS.md`, `CONTEXT/STATE.md`, W08 README (and TIMELINE when appropriate) from the freeze checkpoint per SOP. No checkboxes changed solely due to this documentation freeze.
