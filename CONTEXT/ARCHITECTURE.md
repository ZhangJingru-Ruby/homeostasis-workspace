# Homeostasis Architecture Contract

Updated: 2026-11-13 | Status: maintained architecture map, **not** V1 approval
Source snapshot: `code/homeostasis@4b35cf353de3fef216b02b6441e637199c41e978`; pinned `kindergarden@3f57bb6`, `kinder-baselines@0c13d8b`, `bilevel_planning==0.1.4`. The code checkout and upstream SHAs must be checked again before execution. Detailed implemented interfaces live with the application in [`code/homeostasis/docs/interfaces.md`](../code/homeostasis/docs/interfaces.md); W08 experiment assumptions and gates live in [`experiment_modes.md`](../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/docs/experiment_modes.md).

## Ownership and data flow

| Component | Responsibility | Current state |
|---|---|---|
| KinDER (pinned, read-only) | Shelf3D environment, physics, robot controls and RGB rendering | [verified] Seeded reset, step and camera acquisition exercised in E0/E1. |
| Homeostasis KinDER adapter | Acquire base/wrist RGB; extract only approved robot fields from mixed simulator vector | [verified] Implemented; private camera hook is version-sensitive. |
| Homeostasis scan/calibration | Robot-only FK and declared geometry priors; load fixed yaw/wrist RGB scans with hash checks | [verified] E1d-B bounded validation; noise-free `simulated_proprioception`, separate reset branches. |
| Homeostasis E2 estimator | RGB red-component cube position and shelf appearance; return explicit unknowns | [verified] Offline held-out evaluation, partial/negative; no shelf metric surface or orientation. |
| Existing kinder-baselines / SESAME TAMP | Privileged-state benchmark planner | [verified] W07 E0-B single baseline run; [missing evidence] estimated-state compatibility. |
| Homeostasis TAMP/execution adapters | Convert an estimated scene and fixed goal, execute and log outcomes | [proposed] No implementation in snapshot. |
| Homeostasis policy/resident model | Decide WHEN/WHERE from public household history | [proposed] Future design; scientific formulation remains separate. |
| Workspace | Approvals, experiment assumptions, evidence and research interpretation | [verified] W08 records and frozen baseline indexed in STATE. |

Current bounded path: KinDER RGB + whitelisted idealized robot state + declared dimensions → fixed offline scan → E2 `SceneEstimate` with unknown placement geometry → evaluator-only oracle comparison. The estimated scene does **not** currently enter TAMP. The W07 TAMP baseline consumes privileged `ObjectCentricState` on a separate path. These paths must not be drawn as a validated end-to-end perception-to-manipulation pipeline.

## Permission boundary

- [verified] Inference inputs at this snapshot: base/wrist RGB; ten named robot fields (base x/y/yaw and seven arm joints); camera calibration derived by pinned robot-only FK; declared task geometry; a benchmark ground-plane prior. The E2 loader validates RGB hashes and recalculates camera poses. See application contracts and W08 E1d-B/E2 receipts.
- [verified] Simulator object/fixture poses, oracle masks, overview renders and outcome labels are evaluator-only. The public KinDER vector mixes robot and oracle fields; access to that vector is confined to the extraction boundary. Mutation tests cover this bounded implementation, not arbitrary future integrations.
- [interpretation] `simulated_proprioception` is an idealized simulator localization assumption. The current static-scene yaw and wrist scans combine separate resets; they are not continuous online robot sensing.
- [missing evidence] A real-robot sensor/calibration path, complete metric fixture estimate, uncertainty calibration, estimated-state TAMP input, and manipulation outcome.

## Mode matrix and figure rule

| Mode | Inputs → output | Status |
|---|---|---|
| Privileged Shelf3D reference | Oracle state → existing SESAME/KinDER planner → actions | [verified] W07 E0-B one task, not perception evidence. |
| E1d-B sensing gate | RGB + robot-only FK + declared dimensions → hashed fixed scan | [verified] Bounded seeds 0–2 and held-out scan provenance; no metric perception claim. |
| E2 offline RGB | Fixed scan → incomplete `SceneEstimate` → separate oracle scoring | [verified] Partial/negative held-out result; E2 acceptance unmet. |
| Estimated-state TAMP and execution | Complete estimated scene + fixed task goal → planning/execution trace | [proposed] E3–E5 paused. |
| TiPToP integration | Modality and planner interface to be established by source audit | [proposed] Priority approved; method and execution scope undecided. |
| Household homeostasis policy | Public history → WAIT or MOVE | [proposed] Future research, not W08 implementation. |

Architecture figures use **solid** edges only for paths exercised and validated at the stated scope, **dashed** for implemented paths without the claimed integration validation, and **dotted** for future design. Caption each figure with source SHA, evidence scope, and any missing link. See the W08 [Mermaid figure](../weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/docs/Homeostasis_V0_Architecture.mmd).

## Incremental maintenance gate

1. Before changing a mode, record the application HEAD, pinned dependency SHAs, installed module source paths and the relevant approved spec/decision. A changed SHA invalidates a stale compatibility claim until checked.
2. Update exact types, data provenance, failure behavior, compatibility limits and tests in the **code repo's** `docs/interfaces.md` alongside code. Keep this workspace page at module/data-flow level; do not duplicate signature catalogs here.
3. Put mode-specific config, matched-seed comparison, metrics and artifact rules in the week's `experiment_modes.md` (or its successor). Freeze configs/seeds before comparison; separate inference from evaluator-only inputs.
4. Run contract/leakage tests, SHA/source-path checks and the narrowest integration smoke that crosses the changed boundary. Escalate to a targeted API review when KinDER, baselines, solver, camera schema or other major dependency versions change. No full KinDER audit is required for an unchanged pin and unchanged interface.
5. Advance an edge from dotted → dashed only with code evidence, and dashed → solid only with an execution receipt at the claimed scope. Record negative results and unknowns. Structural changes need Ruby's approval; append only approved decisions to `DECISIONS.md`. Work maintains `STATE.md` as a short pointer.

Architecture v0 was approved on 2026-11-11 per W08 plan/README and is partially implemented. Its original proposal wording is historical; this map tracks current evidence. A V1 architecture is **not approved**. On V1 approval, Work should reconcile the v0 document, this map, figures and indexes in one reviewable change rather than leave conflicting status labels.
