# Spec · A5 Stage 3 integration (`sg_human`) · v1.0 · 2026-12-02 (EST) · IN_EXECUTION under overnight delegation
Parent: `2026-12-01_spec_a5-sensor-human-observation.md` (approved; task 6–7). E0 is frozen (`w11-e0-frozen = 14dd32f`), so the E0-scenario checks apply.
**Question.** Does the human-observation signal used by policies survive the switch from vf (privileged gating) to the frozen A5 detector on robot RGB-D, and how do detector limits (occlusion, a human-shaped decoy) propagate into WAIT/MOVE decisions?
**Code.** `homeostasis w11-integration` (worktree `code/homeostasis_int_worktree`) = `w11-e0-frozen` + merge `w11-a5` + `e818fe6`. New: `experiments/w11/a5/sg_observer.py` (`SGHumanObserver(Observer)`: human channel = `human_detector.aggregate` over the 4 robot views per tick, K/T from FK; object channel = parent vf path; mode label `human:sensor_grounded|objects:visibility_filtered`), `stage3_analyze.py`, `tests/test_a5_sg_observer.py`. Additive E0-runner hooks: mode string `<observer>[+<scene>]`; scene = static visual-only bodies with declared A5 geometry (`decoy_shelfside` = white capsule at the SHELF_SIDE zone pose; `occluder_desk` = brown panel at 0.15 of DESK→S2-6-wrist-camera). Defaults reproduce E0.
## Runs (output `weeks/W11_*/experiments/A5/integration/runs/`)
- `sg_compat`: G1 compat cases (g1_v1 draws, seeds 0–2) × {Never, Immediate, History-v0} × sg_human = 27.
- `sg_subset`: 9 declared H0 E0 cases (S-Finish c2; linger c4 ℓ1/ℓ3; Pause-visible p2c4, p4c2, p4c4; Pause-away p4c2; Away-Release s1c2, s3c4) × 3 policies × sg_human = 27.
- `sg_stress`: same 9 cases × History-v0 × {vf, sg_human} × {occluder_desk, decoy_shelfside} = 36.
- Regression: E0 `compat` block rerun on w11-integration (30) → identical to frozen `E0/runs` excluding timing.
## Predeclared expectations
- Nominal: object channel identical to vf (all runs, until any action divergence); human agreement with vf high (A5 nominal recall 80/80); decision differences only where human values differ.
- occluder_desk: DESK becomes `unobserved` (occluded) in sg and loses detections in vf as well (same scene); History-v0 treats unobserved as absent → earlier MOVEs in Pause-visible → harmful. decoy_shelfside: sg reports a resident at SHELF_SIDE (A5 FP); History-v0 reads only DESK → no decision change expected.
## Acceptance
A1 leakage tests pass (static + human channel never reads truth); A5 mode label in every observation; object channel identical to vf; agreement table; A6 regression identical + pytest green (W09 S1 / G0 not rerun: `git diff w11-g1-frozen..HEAD -- src experiments/w11/{g0,g1}` is empty — declared deviation); A7 V-A5f (decision-effect figure).
## Mentor Lens (pre)
Assumptions: proxy-specific detector (exact-grey gate), 2 fixed poses, static visual-only stress bodies, AWAY off-camera. Provenance: human = robot RGB-D + FK + declared zones + frozen params; objects = vf; planning privileged. Stress: occlusion, decoy. Relevance: E1 condition D on a sensor tier; perception→belief→decision error propagation. Simpler alternative: keep vf only (rejected: Tom's "how will you observe the human"). Not claimed: general human detection, sensor-grounded planning.
## Stop
Any privileged input reaching the human channel; object channel ≠ vf on nominal runs; regression differs; detector retuning (forbidden).
