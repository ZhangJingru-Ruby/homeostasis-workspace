# W09 Plan 2.0 — Harden the perception-to-action system (revised 2026-11-18)

Window: Wed 2026-11-18 → Fri 2026-11-20; Sat–Sun reserved for meeting materials. **Next meeting 2026-11-23 is ASSUMED, not confirmed.**
Supersedes the former P4 stretch schedule in `docs/plan.md` while preserving the completed P0–P3 baseline.

**Decision/status boundary**
- **APPROVED in Ruby's 2026-11-18 discussion:** E1 (planner tolerance), S1 (single pipeline entry), E2 (shelf variation), E3 (depth perturbation) as workstreams. Actual code edits, executions and paid calls still require bounded `/spec` + `go` under `CONTEXT/WORKFLOW.md`.
- **APPROVED FOR PLAN REVISION, NOT YET FOR EXECUTION:** prioritize a **Kinova-native cuTAMP feasibility gate (S2)** instead of treating a Franka plan-only comparison as the requested result. This plan specifies the audit and branching criteria; the feasibility spike / code port needs its own `/spec` and `go`.
- **PROPOSED, needs explicit spec approval:** E2's additional shelf-z variant and exact revised arm matrix; any D3(b) implementation, paid expansion, cuTAMP port or agent-generated replacement.
- **NOT APPROVED / NOT CLAIMED:** a successful cuTAMP solve, Kinova embodiment integration, a matched two-planner execution comparison, or a scientific result about human preferences.
- Primary sources: `experiments/P3/REPORT.md`, `sessions/2026-11-17_spec_p4-d3b-shelf-geometry.md`, W07 `meeting/Discussions_this_week_in_Slack.md`, `sessions/2026-11-18_plan2-review.md`. Code lives separately in `code/homeostasis`; verify live SHA before execution. Work alone maintains STATE / DECISIONS / week README.

## 1. Starting point and engineering objective

**[verified from P3, 2026-11-17]** Same Shelf3D robot/environment, scan `W09-P2-D6r2` → Gemini-ER-2-preview + SAM-2 → P2c v1.1 `SceneEstimate` (cube estimated; shelf **known geometry + estimated pose + front rule**, D3a) → KinDER bilevel TAMP (+D1 runtime place-height patch) → execution. Held-out seeds 10–19: R1 privileged **10/10**, R2 perceived **10/10**; original pre-registered **R2f v1.0 + unpatched 0/10**, all no plan. P3 has V5 paired MP4 and V6 results PNG, but no frozen GIF version yet.

**[verified limitations]** One fixed shelf across seeds (**shelf effective n=1**), idealized simulator depth and proprioception, static scene, one book-textured object, open-loop execution after scanning, furniture dimensions provided as a prior. The original R2f and repaired R2 differ in **both** perception/front-rule and planner patch; 0→10 is an honest historical failure-to-repair story, **not** a controlled single-factor ablation. Neither cuTAMP solve nor execution on our robot is established.

**Friday engineering target:** “It works, where it breaks, and why” backed by actual run artifacts; greater robustness across furniture configurations, reproducible architecture and a clean demonstration. This is a realistic step toward eventual TidyBot/Kinova and embodied-human use, not a W09 claim to have learned the household WHEN/WHERE policy.

| Gap | Question | Investigation |
|---|---|---|
| G1 | Can the pipeline tolerate shelf changes, not only cube changes? | E2 |
| G2 | Does a perturbation to idealized depth break reconstruction or action? | E3 |
| G3 | What *planner-facing* geometry errors matter? | E1 |
| G4 | Can one invocation reproduce the frozen pipeline and preserve provenance? | S1 |
| G5 | Can **TiPToP/cuTAMP use our Kinova robot**, rather than a different embodiment? | S2 → gated integration |

**Frozen through all measurement experiments:** D6r2 scan, detector/prompt, P2c v1.1/D3a and D1 planner patch unless a separately approved branch is explicitly labeled. No modification to `code/kindergarden`, `code/kinder-baselines` or `references/tiptop`; maintain the public-inference / private-evaluator boundary.

## 2. Work items and acceptance criteria

### S2 — Kinova-native cuTAMP feasibility (G5) · Wed, first-priority discovery

**Question:** Is there a credible path from our perceived Shelf3D state to **an executed manipulation by the same TidyBot + Kinova Gen3**? Do **not** substitute “Franka plans on a similar scene” for this requirement.

Background: W07 Yixuan suggested comparing KinDER and TiPToP planners on a perceived map, and considering coding agents **if the TAMP solver itself becomes a bottleneck**. Work's 2026-11-18 source audit reported only `franka`, `franka_robotiq`, `ur5` modules in the pinned TiPToP fork and a separate IsaacLab/Franka evaluation setup. This is evidence of a **missing adapter in the inspected fork**, not proof that cuTAMP fundamentally cannot solve Kinova tasks. The original cuTAMP project has demonstrated Kinova manipulation, but **port feasibility for our pinned versions remains unverified**.

**Audit first (no source changes):**
1. Record pinned TiPToP/cuTAMP/cuRobo versions, actual installation paths and current solver APIs. Distinguish import success (P0) from **a successful planning solve** (not yet tested).
2. Inventory reusable Kinova Gen3 URDF/joint mapping, end-effector/tool frame, grasp sampler or heuristic substitute, robot/gripper collision geometry, cuRobo configuration and joint trajectory output. Check whether M2T2 is truly mandatory for Shelf3D or optional.
3. Trace `SceneEstimate` → cuTAMP objects/obstacles/goal/grasp candidates, without evaluator/oracle fields. Check support for shelf obstacles and necessary collision safety margins.
4. Trace task decomposition: TidyBot base navigation/approach, Kinova pick, carry, place and KinDER action execution. Identify what can be **shared** from KinDER and what must be newly implemented.
5. Record exact missing APIs, expected effort, blocking dependencies and a **minimal same-robot acceptance test**. Do not claim a G0 solve merely because `import cutamp` passed.

**Optional bounded smoke (separate `/spec` + `go`):** execute one isolated solver instance on available assets, then (only if possible) load the Kinova model and solve one collision-checked local grasp/place motion. Scratch code only in `code/homeostasis`; never alter upstream.

**S2 decision memo (required Wednesday):** a table of G0 solver / G1 Kinova FK-IK-collision / G2 perceived-scene binding / G3 KinDER action execution / G4 matched benchmark; each marked PASS / FAIL / NOT TESTED with commands and logs. Explicitly list 2–3 paths and cost/effort. Decision categories:
- **GREEN:** verified G0 and credible G1–G3 near-term path → propose a small Kinova-local integration spec for Friday (needs Ruby `go`).
- **YELLOW:** cuTAMP core works but robot/base/action adaptation is larger than this week → retain as W10+ engineering, ask Yixuan to help select embodiment and execution interface.
- **RED:** blockers to a credible Kinova execution path within bounded effort → pause cuTAMP port; **evaluate**, do not automatically implement, a coding-agent-generated solver/plan approach for the *same* robot and task. Separate solver limitations from embodiment/interface limitations.

**Non-goal:** using fixed-base Franka plan-found curves as a fair comparison to mobile TidyBot/Kinova. A Franka sandbox may help debug cuTAMP in S2 but is **diagnostic only** and not V9.

### E1 — KinDER planner tolerance map (G3) · Wed · $0

- True env shelf remains fixed; perturb the planner-facing shelf configuration **one parameter at a time** using privileged state and patched KinDER bilevel, dev seeds 0–2.
- `z, spacing s, board thickness h`: δ ∈ ±{1,2,3,5,10} mm; `w,d,x,y`: ±{10,20,50} mm; support width ±5 mm. Include δ=0 control.
- Record **plan found, env execution success, failure reason, planning time, actual shelf geometry, injected error**. Failure of plan-found and failure during execution must be shown separately.
- Output **V6b**: per-parameter ±δ feasibility/success heatmap. Distinguish observed stable ranges from interpolation beyond tested values; 3/3 seeds is a probe, not a statistical confidence guarantee.
- **D3(b) decision gate:** do **not** use a blanket “spacing/thickness tolerance ≥3 mm” threshold. Compare each parameter's measured tolerance with **that same parameter's achievable estimation error** on dev scan data. The existing ~3–4 mm *pose* error is not an estimate of board spacing/thickness error. E1 may justify only a **small D3(b) dev pilot**; full integration requires its own evidence and approval. Failure may instead motivate a planner-interface fix or closer re-scan.
- Note: E1 evaluates **KinDER**, not cuTAMP. Do not extrapolate these tolerances to cuTAMP without a working same-robot port.

### Viz safety pack · Wed · preserve existing evidence

- Export existing P3 **V5** side-by-side MP4 (seeds 10/14) to GIF and keep the MP4 master, run manifest and SHA. Keep **V6** PNG. Do not defer preservation until the system is “perfect.”
- Regenerate **V2c** map-progress GIF from frozen D6r2 (P1 version is an older scan protocol). Export **V3** Rerun screenshots.
- Build **V5b** two explanatory *static* figures from dev evidence: shelf-height mismatch and yaw-π front/approach mismatch; label any diagram elements as explanatory reconstruction. R2f produced “No plan,” so no invented bad-execution footage.

### S1 — Single reproducible entry point (G4) · Wed–Thu

- Implement `run_episode(EpisodeConfig)` as a thin orchestration wrapper around frozen scan, detector (live/cached), fusion, scene/state, planner, execution and evaluator. Configurable paths, seeds, shelf variant, noise settings and arm/mode; preserve stage artifacts.
- Keep inference and oracle scoring separate. Detect invalid source/manifest/checkout mismatches; no hidden evaluator fields in public scene.
- **Acceptance:** dev 0–2 R1/R2 action sha256 match saved P3 patched runs in a deterministic replay; tests still green. If exact bytes differ because of verified nondeterminism, report differences and validate trajectory equivalence/termination explicitly, not a silent relaxation.
- Update `code/homeostasis/docs/interfaces.md` with actual interface signatures; **Work** updates `CONTEXT/ARCHITECTURE.md` and draws **V1**, distinguishing executed vs proposed system paths. Do not pre-build the embodied-human model.

### E2 — Shelf variation with controlled baselines (G1) · Thu · fresh Gemini, cap $2 pending spec/go

- Frozen original set V: six shelf configurations × two new seeds 30–41 (different shelf x/y, spacing, thickness; yaw 0). Capture once under D6r2; enforce a predeclared shelf visibility gate and report out-of-coverage cases rather than silently removing them.
- **Proposed seventh variant:** shelf z +30 mm on two new unused seeds; only after confirming physically feasible Shelf3D configuration, coverage and paid-call budget. Its purpose is specifically to exercise D1 at a *nondefault shelf z*; the original six variants do not.
- Reuse **the same captured scan and detections** for each arm. Compare:
  - **R1:** privileged state, **correct** variant dimensions, same D1-patched KinDER planner.
  - **R2-correct-prior:** perceived pose/front, **correct known** variant dimensions supplied as a declared furniture-model prior. This isolates perception/localization under a known-model assumption.
  - **R2-wrong-prior:** perceived pose/front but **default dimensions** even when the actual shelf differs. This is deliberately wrong-model **ablation**, not the primary perceived baseline.
  - **R2f historical failure:** frozen v1.0 scene + unpatched planner, optional diagnostic only; changes multiple factors versus R2. Never treat as a controlled D1- or D2-only ablation.
  - **R2b D3(b):** optional and only after dev estimator freeze and a separate go; evaluate on cached V *once*, without looking at V ground truth while developing.
- Separate D2 front-yaw evaluation: **propose** a bounded dev-only symmetry/approach diagnostic; yaw=0 V cannot establish general yaw robustness, since KinDER's world-frame approach is currently limited. Do not claim D2 independently verified by V alone.
- **Metrics:** per-variant / per-arm plan found, executed success, geometry errors (and whether dimensions were prior-supplied), failure mode, paired seeds; effective independent shelf configurations reported explicitly. Output **V8** results and real execution GIF from a noteworthy successful or failed run. No tuning on V after inspection.
- Predeclare exact variants, seeds, budget and status for the seventh config in the spec before paying for Gemini. The ≤$2 figure is a **cap to validate**, not a guaranteed estimate.

### E3 — Synthetic depth perturbation study (G2) · Thu · $0 API

- Use held-out 10–19 cached RGB, detections and SAM-2 masks. Perturb **depth only**, then rerun P2c → state → KinDER plan + execution; freeze random seeds.
- δ: Gaussian σ ∈ {0,1,2,5,10,20} mm; depth-scaled variant σ=k·z² with declared k and units. Maintain invalid-depth mask and near/far clipping logic; report bias or clipping artifacts separately.
- Output **V7**: cube/shelf/layer geometry error and **plan-found AND task-success** vs noise, plus failure labels.
- **Interpretation boundary:** parameterized independent noise is not a calibrated physical RGB-D model. This cannot validate real-sensor deployment or test structured bias, missing depth, camera-extrinsic drift or localization error. It measures robustness to the *specified perturbations*, not all reality.
- If time short: retain frozen σ=0/2/10 mm subset and say so.

### Friday optional branch — evidence-dependent, not two full integrations

Priority after core E1/S1/E2/E3 artifacts:
1. **S2 GREEN + Ruby go:** bounded same-robot **Kinova-local cuTAMP prototype**. Reuse existing KinDER **base navigation** and require cuTAMP to output a Kinova grasp/place **trajectory that actually executes** in the same Shelf3D env. Mark results **Hybrid cuTAMP + KinDER navigation**, never “full independent mobile TAMP.”
2. **S2 YELLOW/RED:** no Franka-only V9. If E1 and dev scan estimates justify it and Ruby approves, run limited D3(b) estimator pilot; otherwise use Friday for interface hardening, visualizations and reproducibility.
3. **No forced success:** report NOT TESTED/FAIL and hard blockers if integration fails; do not substitute another embodiment for the user's actual robot.

**Comparable two-planner V9 only after gate:** both arms share the **same KinDER TidyBot+Kinova robot, task, perceived scene, goals, evaluation and navigation baseline**. First compare the *local manipulation stage* if one uses a shared KinDER base approach; label which segments are shared vs independently planned. Metrics: matched-seed **plan-found, executed success, planning latency, execution time, failure categories**. Save actual side-by-side video/GIF when both execute; a “No plan” case is a diagnostic still/trace, not a fabricated failure-execution GIF. If V9 remains unverified by meeting, show **S2 feasibility memo and missing link**, not a misleading two-planner chart.

## 3. Execution order and stop rules

| When | Priority | Output / gate |
|---|---|---|
| **Wed 11/18** | **S2 audit** (no upstream changes; bounded smoke only via go) + **E1** | Kinova feasibility memo G0–G4; V6b; empirical D3(b) question |
| Wed | **Viz safety pack**, S1 start | Preserve V5 MP4/GIF, V6, V2c, V3, V5b |
| **Thu 11/19** | Finish **S1** regression; then **E2 revised**, **E3** | Tested entry point; V8 with correct-/wrong-prior separation; V7 |
| **Fri 11/20** | Ruby-go branch: Kinova-local prototype **or** small D3(b) pilot / engineering buffer | Only evidence-backed claims, no forced cuTAMP comparison |
| Fri | Freeze reports, run logs, manifests, figures and provenance | Meeting-ready evidence receipt |
| **Sat–Sun** | Deck from real runs | W08 negative result → W09 system → failure insight → robustness + blockers |

**If schedule slips:** cut full D3(b) first; reduce E3 to the predeclared 3-noise subset; defer Friday cuTAMP prototype if G0/G1/scene interface not passed. Protect **E1, S1 regression, E2 primary comparisons, P3 evidence preservation and S2 decision memo**. Avoid committing to two integrations plus a deck simultaneously.

**Stop immediately** if a proposed run needs oracle object/fixture fields as inference input, unapproved paid calls, an unreviewed upstream patch, nonreproducible changed dependencies, or incompatible robot/action semantics. Record failure rather than disguising it as model performance.

## 4. Visualization checklist (meeting-facing)

| ID | Claim | Status / exact evidence | Priority |
|---|---|---|---|
| **V1** | Actual module boundaries, public/private information, executed vs proposed adapters | S1 + Work architecture update; pending | Essential |
| **V2 / V2c** | Active scanning makes floor object and distant shelf observable; map grows across D6r2 | D6r2 acceptance GIFs exist; map-growth GIF currently only older P1, regenerate | Essential |
| **V3 / V4** | Camera detections/masks → spatial `SceneEstimate` | P2c topdown/3D `.rrd` and P2b detection grid exist | Supporting |
| **V5** | Same-seed privileged vs perceived **actual execution**, no oracle inference | P3 heldout `V5_seed10_R1_vs_R2.mp4`, `seed14`; convert to GIF | Essential |
| **V5b** | Shelf-z and yaw/front failure mechanisms | Dev-based annotated static explanation; pending | Essential |
| **V6** | P3 10/10 vs 10/10; R2f 0/10 with different frozen versions; shelf n_eff=1 | `P3/heldout/viz/V6_results.png` exists, retain original | Essential |
| **V6b** | KinDER parameter-dependent tolerance | E1 heatmap; pending | Essential |
| **V7** | Robustness under **synthetic depth perturbations** | E3 error + plan-found + task-success curves; pending | Supporting |
| **V8** | Generalization across shelf configs; correct model vs wrong model | E2 matched results, real clips; pending | Essential |
| **V9** | Same-robot, matched planner comparison if integration truly runs | **Conditional**, after S2 and Kinova execution; otherwise feasibility memo, explicitly “not yet comparable” | Conditional |

For every visual: actual source run, seed/config, code SHA, known-model vs estimated-geometry distinction, whether privileged is evaluator-only, and any missing stage. Keep original MP4 beside GIF; no schematic presented as empirical footage.

## 5. Evidence discipline and decision ownership

- Original P3 held-out 10–19 remains frozen. E2 new configurations/seeds are declared before evaluation; no adapting method on test variants. D3(b) development must be dev-only, then frozen before cached V evaluation.
- S2 source review ≠ solver solve. Benchmarks must report robot embodiment, task scope, simulator, what navigation is shared, grasp source, and whether actions actually executed.
- Every experiment records git HEAD of `homeostasis` and pinned upstream repos, exact configs/seeds, commands/logs, failures, resource/API cost, artifacts and SHA256 manifests where applicable. Re-runs following crash must be logged, not overwritten.
- `/spec` defines accepted edits, expected commands, stop rules and rollback. `go` authorizes execution. An update to this document **does not authorize** paid calls or code modifications.
- Only Work updates `CONTEXT/STATE.md`, `CONTEXT/DECISIONS.md`, `CONTEXT/TIMELINE.md` and the weekly README, after reviewing this revision and Ruby's explicit decisions. Do not promote S2 outcomes or Friday branch to APPROVED without evidence and Ruby approval.

## 6. Unresolved confirmations

1. Exact E2 arm matrix and whether a 7th shelf-z variant is approved (with its budget and seed reservation); default plan is **6 configurations** until approved.
2. Whether the isolated G0 solve smoke and a Kinova-local prototype are explicitly authorized; default S2 is **audit/memo only**.
3. After E1, whether to do an estimated-geometry D3(b) pilot, based on **matched parameter tolerance/error**, not a single 3 mm gate.
4. Meeting date Mon 2026-11-23 remains **unconfirmed**.
