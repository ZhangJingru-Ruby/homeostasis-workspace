# Homeostasis Engineering Architecture v0
Date: 2026-11-11 | Status: **APPROVED v0 design** (F1, W08 plan/README); partially implemented as of 2026-11-13. Historical proposal below is not evidence that E2–E5 are complete or that V1 is approved.
Current evidence/status: [`CONTEXT/ARCHITECTURE.md`](../../../CONTEXT/ARCHITECTURE.md); implemented contracts: [`code/homeostasis/docs/interfaces.md`](../../../code/homeostasis/docs/interfaces.md); W08 modes: [`experiment_modes.md`](experiment_modes.md).
Working focus: W08 camera observation → estimated scene → existing KinDER TAMP → execution.
Reference: W07 E0-A code audit, E0-B single Shelf3D-o1 successful run, W08 perception-first working direction. PR-F1 is **on hold** pending safe archive of local uncommitted diff.

## 1. Durable ownership: do not modify dependencies for application features
| Codebase | Owns | Change policy |
|---|---|---|
| NEW private `homeostasis` system repo (proposed name) | Integration/application code, adapters, inference, high-level decisions, experiments, tests | The **one active application codebase**; new features start here |
| PRPL `kindergarden` | Simulation, camera/rendering, physics, robot state/actions | Pin upstream commit; read-only except a separately justified minimal upstream PR |
| PRPL `kinder-baselines` | Existing task models, TAMP skills, planners/baselines | Pin commit, read-only; wrap external APIs instead of patching |
| External `bilevel_planning` | SESAME solver implementation | Pin dependency; no reimplementation without evidence of a solver bottleneck |
| `homeostasis-workspace` | Scientific truth, approved specs, evidence manifests, meetings, slides | Not the application code repo; Work owns canonical indexes |
| `*-backup` | Old Homeostasis/KinDER sources and history | Preserve; not a foundation for W08; do not delete until uncommitted patches and ignored artifacts verified |

**Design invariant:** changing from KinDER simulation to a real robot, or switching TAMP implementation, should change adapters rather than the Homeostasis problem / policy definition. This is an architectural aspiration, **not yet demonstrated**.

## 2. Minimal vertical pipeline and information boundaries
```text
KinDER camera / realistic robot sensing
    ↓ [ObservedFrame: pixels/depth where available + intrinsics/extrinsics + timestamp/frame]
Perception adapter
    ↓ [SceneEstimate: observed objects/surfaces, positions, confidence, missing/unknown]
World / history (only observed/estimated information)
    ↓ [TaskGoal: fixed evaluation goal in W08; learned WHEN/WHERE later]
TAMP adapter → existing KinDER/Sesame planner → execution adapter
    ↓ [ExecutionTrace: planned vs actual actions, status, timing, failures]
Next sensor observation → feedback loop

OFFLINE ONLY: simulator ObjectCentricState / true poses / hidden resident intent
           → evaluator, oracle reference, error attribution; NEVER into deployable perception/policy
```

W08 may use a *known task goal* to isolate perception and manipulation. Goal provision is explicitly labeled and must not be claimed as inferred human preference. Robot proprioception and known calibration may be allowed if a real robot could have them; simulator-only state must be identified and excluded from non-oracle inputs. Any unavailable sensor modality must be reported, not silently synthesized from ground truth.

## 3. Conceptual contracts (validate signatures against actual APIs before coding)
- `EnvironmentAdapter`: reset(seed), acquire_sensor_observation(), apply_low_level_action(action), access run status/render; only this adapter imports KinDER environment specifics.
- `ObservedFrame`: image/depth (if real), camera ID, intrinsics, camera-to-robot/world transform **with source**, timestamp, frame conventions; no hidden object poses.
- `SceneEstimator`: causal `estimate(observations, prior_public_history) -> SceneEstimate`, includes object/region estimate, uncertainty and unknowns. No privileged access.
- `TaskGoal`: externally specified target for W08's test task; eventually supplied by `HomeostasisPolicy` as WAIT/MOVE(o, placement).
- `TAMPAdapter`: map estimated world + robot state + externally specified goal into planner-specific representation; return planning outcome or explicit conversion failure. Do **not** promise any estimated pose automatically satisfies KinDER's required state features.
- `ExecutionAdapter`: execute legal low-level controls, capture actual observation and diagnostic trace; no teleport masquerading as manipulation.
- `Evaluator`: compare oracle reference vs estimate using identical scenes/seed/task; permitted to read private simulator state in a distinct offline evaluation path.
- `HomeostasisPolicy` and `ResidentModel`: **future contracts only**. Do not create placeholder directories, implementations or learned claims in W08.

All public/estimated/privileged provenance must survive through serialized experiment records. Specify units (metres, radians, seconds), coordinate frames, object IDs, uncertainties, and seed/config in each run. Missing geometry is represented as unknown, not as ground truth.

## 4. Narrow first code shape (no framework scaffolding beyond actual use)
```text
homeostasis/                 # proposed NEW private Git repository
  README.md
  pyproject.toml
  src/homeostasis/
    adapters/kinder.py       # env/sensor bridge
    adapters/tamp.py         # existing baseline bridge
    perception/              # only the estimator actually implemented in W08
    core/types.py            # shared observational contracts only
  experiments/w08/           # reproducible runner, plots, real PNG/GIF outputs
  tests/                     # contract, leakage and integration smoke tests
```
Do not add `decision/`, `resident/`, `world_model/`, `robot/` packages until an experiment needs them; their ownership is conceptual for now. Keep output files out of source tree and Git where large; workspace weekly experiments hold small summaries/manifests with references, not duplicate all artifacts.

## 5. Build and version discipline
- Single mainline and short-lived branches in NEW `homeostasis` repo; no ad-hoc feature edits inside KinDER/baselines.
- Pin KinDER/baselines and planner dependency by exact commits/versions; use a lockfile or explicit reproducible installation manifest. Keep editable local paths controlled and report actual `module.__file__` to catch wrong-source imports.
- Keep upstream checkouts clean. If an upstream patch is unavoidable: reproduce failing minimal case, test a downstream wrapper first, then scope an independent PR. Never hide permanent monkey patches, `sys.path` injection, silent dependency overrides, or mutated site-packages.
- GitHub backup is not a backup for uncommitted/untracked/ignored files. Before moving projects, archive PR-F1 diff and relevant outputs independently; verify recovery path. Never delete old branches on the basis of a passing test.
- Commit only code and small reproducibility manifests. Exclude secrets, raw private resident traces, large frame outputs, local virtual environments and personal absolute paths.

## 6. Minimum integration validation (reuse W07; do NOT repeat broad readiness audit)
1. Read W07 E0-A/E0-B receipts; run a narrow import/HEAD/source-path check plus one small existing task smoke if needed. Current last-known versions: kinder `3f57bb6`, kinder-baselines `0c13d8b`, planning library 0.1.4; these are not claims about the new local checkout.
2. Capture ONE real robot-view/camera frame with provenance. Confirm whether RGB, depth, base and wrist views genuinely exist in selected environment; do not assume RGB-D.
3. One-object, one-surface `ObservedFrame → SceneEstimate` test, including explicit unobserved outputs.
4. One `SceneEstimate → TAMP` attempt and matched oracle-state reference, same seed, task and settings. Record perception error, planning success/failure, manipulation success/failure, planning and execution timings separately.
5. Stop if the real camera signal or estimator-to-planner contract is unavailable; report obstacle and real frames rather than building a full new sensor framework.

## 7. Weekly presentation is a first-class output
Produce: truthful pipeline architecture diagram (solid implemented vs dashed planned); camera grid/visibility and estimate overlay from simulator frames; matched oracle vs observed TAMP attempt with trace/logs (or documented blocker); 5–6 slide advisor deck. Any diagram/video must distinguish actual KinDER runs from illustrative or scripted visuals. Reuse scientific plans only for context; no human benefit/preference results are claimed by this W08 bridge.

## 8. Decisions awaiting approval / escalation
- Choose NEW private repo name and hosted location, then create only after explicit Ruby approval / bounded implementation spec.
- Decide if the current one-object scene needs any opt-in KinDER geometry; default is NO, use stock Shelf3D.
- Hold PR-F1; its uncommitted diff and feature branch must be preserved before switching work contexts. Opening an upstream PR is not a W08 dependency.
- Separate future `HomeostasisPolicy` vs goal-conditioned TAMP is intentional; whether explicit activity modeling is required remains open.
- This document does not change the canonical Problem Formulation, research metrics or approved decisions. Work will update `STATE.md` / `DECISIONS.md` / week README after formal approval.
