# Homeostasis Architecture Contract

Updated: 2026-11-19 (W09 final sprint; `w09-final` @ `55dfc58`) | Status: maintained architecture map, **not** an approved architecture version ("architecture V1" remains unapproved; the W09 figure called **viz V1** is only a pipeline diagram)
Source snapshot: `code/homeostasis@340fc48` (branch `w09-perception`); pinned `kindergarden@3f57bb6`, `kinder-baselines@0c13d8b` (both clean, read-only), `bilevel_planning==0.1.4`. Re-check SHAs before execution. Interfaces are documented in module docstrings: `pipeline/config.py`, `pipeline/episode.py`, `eval/kinder_probe.py`, `perception/*.py` (the earlier link to `docs/interfaces.md` was dangling: no such file).

## Ownership and data flow (W09 closed loop)

| Component | Responsibility | Current state |
|---|---|---|
| KinDER Shelf3D (pinned, read-only) | Env, kinematic sim, robot control, RGB-D render; executes plans | [verified] Used unmodified; D1 is a **runtime** patch of one place-skill method. |
| `adapters/kinder*` | RGB-D frames, whitelisted proprioception, robot self-mask | [verified] P1–P3. |
| `perception/scan.py` | Active scan protocol `W09-P2-D6r2` (base sweep + wrist look-up) | [verified] Frozen; S1 A3: live scan reproduces cached actions and all 64 view arrays byte for byte. |
| `perception/detect.py` + pixi `p2c_detect.py` | Gemini-ER-2-preview boxes + SAM-2 masks (paid API) | [verified] Frozen (P2b); P3 held-out fresh calls. |
| `perception/scene.py` | P2c v1.1 scene: cube box fit, shelf = D3a known dims + ICP + front rule | [verified] Frozen; S1 A1: recomputed scenes identical to P3 caches. |
| `perception/perceived_state.py` | Perceived scene → planner obs (robot fields only from the obs) + planner config | [verified] P3, S1. |
| `planning/kinder_patch.py` (D1) | Place height follows the believed shelf z | [verified] Moved from `experiments/w09/p3_planner_patch.py` in S1, unchanged (patched sha equal). |
| kinder-baselines bilevel planner (SESAME) | Plans from obs + `Shelf3DEnvConfig` | [verified] P3 R1/R2; E1 maps its tolerance. |
| `pipeline/` (`EpisodeConfig`, `run_episode`) | One composable episode; E1/E2/E3 hooks as config fields | [verified] S1 A1–A4 (65-run regression, E1 parity, live scan); E2/E3 hooks smoke-tested only. |
| `eval/kinder_probe.py` | Evaluator-only: reverted steps, release gap, on_top, clean | [verified] Reproduces E1 events/reverts (S1 A2). |
| `eval/manipulation_contract.py` (MC-v1) | Evaluator-only strict contract: grasp/carry/release/on-target (support proxy)/penetration/arm-floor proxy/reverts → strict_clean; planner-agnostic | [verified] 15 tests; E1 cases reproduced; P3 regression 65/65 byte-identical (`experiments/F/A_contract`). |
| `planning/place_refinement.py` (GDR) | Execution-layer guarded-descent release on the robot's own grasp state (+ optional D1 + raise patch) | [verified] Held-out 30/70 → 65–66/70 strict (`experiments/F/B_place`); off by default. Kinematic-sim proxy of contact-triggered release. |
| TiPToP / cuTAMP planner | Second planner (Kinova-local manipulation; navigation shared with KinDER) | [verified at hybrid scope] cuTAMP v0.0.6 + cuRobo Kinova through a 6-patch runtime shim (`experiments/w09/s2/`, upstream untouched): pick at KinDER base A, held-start place on board 2 at B, executed in KinDER. Native margins need GDR to meet KinDER's 5 mm release band (`experiments/F`). |
| Household homeostasis policy | WHEN/WHERE to intervene from public history | [proposed] Science paused (W07). |

Validated path at this scope: KinDER RGB-D (idealized depth) + idealized proprioception → D6r2 scan → Gemini + SAM-2 (cached or fresh) → P2c v1.1 scene → perceived obs/config → KinDER bilevel planner (+D1) → open-loop execution in the same sim. Held-out 10/10 (P3), reproduced byte for byte by `run_episode` (S1). Scope limits: one static scene, one object, the default shelf (shelf n_eff = 1), known shelf dims (D3a).

## Permission boundary

- [verified] Estimator inputs: base/wrist RGB-D; ten whitelisted robot fields; camera poses from robot-only FK; the D3a shelf-dimension prior; detector outputs on RGB. A token test (`tests/test_pipeline_s1.py`) checks that the estimator stages (`scene_stage`, `load_inputs`, `add_depth_noise`, `detect_stage`, `shelf_prior`, `planner_belief`) contain no oracle access.
- [verified] Evaluator-only: simulator object/fixture poses, oracle masks, `gt.json`, `true_post_scan_obs.npy`, `eval/kinder_probe.py`, and the `planner_belief_vs_truth` log. They are written next to estimator files but never read by the estimator stages.
- [interpretation] Privileged arms (R0/R1/R1u) and `planner_dims="true"` deliberately cross this boundary; they are references, not perception results.
- [missing evidence] Depth noise robustness (E3), shelf variation (E2), any real-robot sensor path, closed-loop re-planning.

## Mode matrix and figure rule

| Mode | Inputs → output | Status |
|---|---|---|
| R1 privileged after scan | obs → planner → execution | [verified] P3, S1. |
| R2 perceived after scan | scan → detect → scene → planner (+D1) → execution | [verified] Held-out 10/10; place-height margin to the KinDER release limit 0.4–2.4 mm (S1 H6). |
| E1 belief perturbation | `planner_belief_delta_mm` | [verified] E1/E1b; one-sided ~4.5 mm place-height window. |
| E2 shelf variation / E3 depth noise | `env_overrides` / `depth_noise` | [dashed] Implemented, smoke only. |
| Live detection inside `run_episode` | pixi subprocess wrapper (paid) | [dashed] Command unit-tested; never executed from the pipeline. |
| Two-planner comparison (hybrid, shared nav) | `experiments/w09/f_c_run.py` + `f_c_kinder.py` | [verified] held-out 10–19, privileged + perceived, n = 10 per cell, shelf n_eff = 1 (`experiments/F/D_compare`). |
| Homeostasis policy | — | [dotted] Proposed. |

Figures use **solid** edges for paths validated at the stated scope, **dashed** for paths implemented without integration validation, **dotted** for future design. Caption each figure with source SHA, evidence scope and missing links. The current figure is `weeks/W09_2026-11-23_perception-integration/experiments/S1/viz/V1_pipeline.png`.

## Incremental maintenance gate

1. Before changing a mode, record the application HEAD, the pinned dependency SHAs and the approved spec/decision. A changed SHA invalidates a stale compatibility claim until checked.
2. Document types, provenance, failure behavior and tests in module docstrings next to the code. Keep this page at module/data-flow level.
3. Freeze configs and seeds before a comparison. Every new experiment is an `EpisodeConfig` (no new runner scripts), with evaluator-only inputs kept separate.
4. Run the leakage/token tests and the narrowest integration smoke that crosses the changed boundary. For pipeline changes, re-run the S1 regression (`run_episode.py --preset P3`, `s1_check.py`): byte-identical action sha256 is required.
5. Promote an edge dotted → dashed only with code evidence, and dashed → solid only with an execution receipt at the claimed scope. Structural changes need Ruby's approval; append only approved decisions to `DECISIONS.md`.

## W11 proposed extension (2026-12-01, PROPOSED — approved plan, nothing implemented; see `weeks/W11_2026-12-07_closing-the-human-loop/docs/detailed_plan.md` §6)
Status legend: all rows **dotted** (design) until G0/G1 evidence promotes them. Branch to be created: `w11-human-loop` from `w09-final @ 55dfc58`. Pinned deps unchanged until G0.1 re-check.
| Component | Responsibility | Reads | Must never read |
|---|---|---|---|
| EnvAdapter / SceneBinding | Shelf3D+ execution, sensors, capability declaration; Zones (resident) vs Placements (object) ↔ geometry | execution world, declared geometry priors | — |
| ResidentBehavior / ResidentExecutor / HumanEmbodiment | exogenous intentions + resident decisions; feasibility and actual outcomes of resident actions (access, search, corrective relocation, self-cleanup, interruption); visible kinematic avatar | private resident state, resident memory, permitted human observations; executor reads execution world for feasibility | robot belief; correctness labels of robot actions |
| Observer (privileged / visibility-filtered / sensor-grounded) → WorldTracker | public observations; persistent instance ids, poses, timestamps, visibility, uncertainty (`ambiguous` allowed) | RGB-D, whitelisted proprioception, priors; sim truth only in the two flagged diagnostic modes | hidden resident state, sim instance ids |
| HouseholdPolicy | WAIT / MOVE(o, ℓ) from PublicHistory | PublicHistory only | all private fields |
| PlanningSceneBuilder → ManipulationExecutor (W09 planner + D1 + GDR, pre-execution glance, cancel/replan) | reconstructed planning world from belief + D3a prior; targeted execution and scoped failure handling | belief, priors, robot state | truth |
| Evaluator | A4 outcome vector + human-effort diagnostics + E4 diagnostic reruns; tier label (T0 sanity / T1 abstract / T2 visibility-filtered embodied / T3 sensor-grounded embodied) | everything | — |
Tick order (turn-based v1): resident.step → observer.observe → tracker.update → policy.act → [MOVE: builder.build → executor.run, resident paused → observer.observe] → evaluator.record. Figures must show execution state, public observations, priors, belief, planning sim, evaluator-only data and the execution→observation feedback edge. W09 validated path stays the regression reference (S1 byte-identity with all W11 layers off).

## W11 implemented status (2026-12-02, overnight sprint under Ruby's delegation; receipts in `weeks/W11_*/experiments/*/REPORT.md`)
App: `homeostasis w11-integration` (= `w11-e0-frozen 14dd32f` + `w11-a5` + A6/A4/E1/E2/E3/RECON code), dev branch `w11-sg-loop` (in-loop reconstructed planning). W09 package, G0/G1 code untouched (`git diff w11-g1-frozen -- src experiments/w11/{g0,g1}` empty).
| Component | Status | Scope of the receipt |
|---|---|---|
| ResidentBehavior / Executor / Embodiment (E0 subclasses; 5 families; awareness unaware / witnessed / informed) | **solid** | E0 582 + 56 runs; real A4 evaluate() 1794/1794 |
| Observer vf (objects + human; privileged gating + sim identity) | **solid** (labelled privileged) | all main runs |
| Observer `sg_human` (A5 detector on robot RGB-D, FK cameras) | **solid** for the human channel | A5 Stage 3: 54/54 = vf nominal; occluder/decoy stress |
| ScheduledObserver (1 pose/tick) + A6 WorldTracker + pre-MOVE glance | **solid** at A6 scope | A6 124 runs; identity still vf |
| A4 instance tracker (background depth + fusion + ambiguity sets) | **dashed** (not in the loop) | structural suite, seeds 0–2 |
| HouseholdPolicy (G1 contenders, E1 A–E, BeliefDwell) | **solid** | E1 dev 806 + held-out |
| PlanningSceneBuilder (perceived cube poses + declared shelf/cube priors, target by role) | **solid** for one MOVE (RECON slice 10/10 = privileged; one perception sample); in-loop `+recon` **dashed** until its receipt | `experiments/RECON/` |
| MOVE planning in all main runs | **privileged** (true obs vector) | — |
| EvaluatorE0 (A4 vector + effort components, no scalar) | **solid** | crosscheck + hand traces |
Not implemented: S-Two-Object (per-object commitments, prioritisation, cross-object attribution; audit in `E0/multi_object_audit.md`), B5 resource interruption (judged not meaningful under 15-min turn-based ticks), object channel from sensors inside the loop.

## W11 Phase II status (2026-12-03, autonomous sprint under Ruby's approved plan D1–D11; receipt `weeks/W11_*/experiments/P2/REPORT.md`)
App `homeostasis w11-learner-ready` (tag `w11-p2-2026-12-03 = 3adbec2`), package `experiments/w11/p2/hh2`; frozen W11 code untouched. Contract: `weeks/W11_*/docs/2026-12-03_phase2_engineering_plan.md` §2.
| Component | Status | Scope of the receipt |
|---|---|---|
| HouseholdProfile ×4 / ActivityProgram (Reading, Interrupted Cooking) / ResidentController + HumanExecutor + TimeModel | **solid** | T1 + T2 Shelf3D+ + T2-prpl; 22 tests |
| WorldPort: SymbolicWorld · ShelfWorld (o5) · PrplWorld (o2) | **solid** at stated capabilities | guard 0 violations; embodied = symbolic on matched runs |
| PublicHistory v2 typed events · HouseholdBelief + BeliefStore (reference counts) | **solid** (T1, T2) | isolation test; calibrated T1 = T2 in 12/12 episodes |
| Policies Never/Immediate/WaitK/BeliefRef (+ ProbeMove probe, OracleRelease privileged) | **solid** | WAIT/MOVE only; INFORM/ASK interface-only (dotted) |
| EffortBurdenMeter (W07 eq. 1–5) beside frozen A4 | **solid** (simulated seconds, uncalibrated) | hand tests; 80 matched scenarios per policy |
| Observation in hh2: vf (Shelf3D+), privileged (PrplLab3D), sensor-grounded | vf **solid**; prpl privileged; sg **dotted** in hh2 (W11 sg loop = reference) | — |
| Planning in hh2 runs | **privileged** | RECON slice remains the perceived-world reference |
| PrplLab3D countertop-sourced manipulation | **unsupported** | G1-A: 0/18 strict after 2 repairs |

## W11 Phase III status (2026-12-03, autonomous sprint under Ruby's GO WP1–WP5; receipts `weeks/W11_*/experiments/P3/WP*/REPORT.md`)
App `homeostasis w11-p3` (from `w11-learner-ready @ d4f7574`); frozen code paths (`src`, g0/g1/e0/a4–a6/e1–e4/recon) unchanged; p2-v1 defaults reproduce G3_v2/G4_v2.
| Component | Status | Scope of the receipt |
|---|---|---|
| PrplLab3D CounterPick skill (geometry-derived front approach, top-down collision-checked approach, lift/retreat, execution-consistent plan validation) | **solid** (privileged planning) | planner matrix 30/30 strict + 9/9 refusals; hh2 countertop loop 28/28 strict |
| `PrplCounterWorld` + `prpl_lab3d_p3_counter` binding (workspace = real countertop) | **solid** (privileged obs + planning) | 36/36 runs |
| Observer T3-sg (A5 human + A4 depth clusters, S0-seeded identity, 5-state incl. ambiguous, positive-evidence absence) | **solid** at WP3 scope (Shelf3D+) | 405 epochs, 0 wrong identities / 642 reports |
| Reconstructed planning input (NaN-built: proprioception + declared priors + perceived poses; ledger; refusal) + local look | **solid** at WP3 scope | 6/6 strict MOVEs; truth-perturbation test |
| RECON `perceived_obs` (copy of the true vector + overwrite) | **superseded** for hh2 (leaks unperceived objects' truth); kept for Phase I reproducibility | audit WP3 §1 |
| IntervalLedger v1 (WHEN evidence contract) beside the frozen reference accumulator | **solid** (hand tests + frozen-history replay) | WP4 |
| Post-MOVE observation | default none (p2-v1, docstring fixed); `p2-v1+pmo` opt-in | WP4 |
| HD video (record-then-render, EGL in a separate process) | **solid** | WP2 |
| Sequential-activity scenario (`cooking_seq`) | **candidate** extension (not approved benchmark) | WP5 |
Unsupported: counter→floor, cabinets/drawers, held-object inference in T3-sg, PrplLab3D sensor tier, real robot.

## W11 Phase IV status (2026-12-04, autonomous sprint under Ruby's GO D1–D8; receipts `weeks/W11_*/experiments/P4/WP*/REPORT.md`; EVIDENCE_READY, not reviewed)
App `homeostasis w11-p4-observation-interaction` (from `w11-p3 @ 0c0f478`, tag `w11-p3-2026-12-03`); frozen code paths (`src`, g0/g1/e0/a4–a6/e1–e4/recon/p3) unchanged; hh2 changes additive with p2-v1 defaults byte-identical (G4_v2, G3_v2).
| Component | Status | Scope of the receipt |
|---|---|---|
| `hh2/perception_core.py` (env-independent: A5 + A4, S0-seeded identity, continuity v2 = A4 tick rule ≤ 90 s + seed rule + appearance/competitor consistency; one call = one capture instant) | **solid** at WP1/WP2 scope | replay matrix + live loop; v1 superseded (wrong identities in replay) |
| `hh2/prpl_sensor.py` (PrplLab3D encoding/FK, external corner + P_back rig, local look NN-margin, NaN-built planning vector + ledger, occupancy exclude / conservative, `PrplSensorCounterWorld`) | **solid** with distinguishable objects; fails closed with lookalikes | WP2 7/7 strict, controls, truth perturbation |
| Resident options (`search_model` memory_first default / context_v1; memory provenance; `witness_rule`; access-chain `meta`; carried memory/zone) + `tea` program + generic `draw_intentions` branch | **solid** (default byte-identical) | WP3 |
| `hh2/feedback.py` fb-v1 (resident-side generator, typed `resident_feedback` events, `FeedbackEvidence`) | **candidate protocol** | WP4 |
| `hh2/deployment.py` dep-v1 (7+7 days, persistent world/memory/belief, observation-phase MOVE guard, end-of-day tail) + `run_episode` options (`setup_world`, `resident_kw`, `feedback`, `move_guard`, `stream_seed`, `prev_obs`) | **solid** at T1; short embodied check | WP5 |
| Kitchen binding `prpl_kitchen_p4` + households v1.1; SIDE_COUNTER region over the unchanged upstream Place | **candidate**; SIDE_COUNTER placed 7/7, strict 5/7 | WP1/WP6 |
| Observation configs O0–O4 + timestamp-aware acquisition REPLAY (`p4/obs_study.py`) | **solid as a replay study** (not concurrent simulation) | WP1 |
| Evaluator probes (`p4/probes.py`, tier diagnostic_probe) | diagnostic only | WP6 |
