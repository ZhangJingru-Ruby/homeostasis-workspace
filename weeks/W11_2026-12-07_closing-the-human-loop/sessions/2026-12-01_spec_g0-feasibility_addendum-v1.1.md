# Spec addendum v1.1: G0 feasibility — review amendments | 2026-12-01 (local EST; = 2026-12-02 CST)
Amends `2026-12-01_spec_g0-feasibility.md` (v1.0). Source: ChatGPT scientific review relayed by Ruby, Ruby "go" for G0 in the Work session 2026-12-01 ~21:20 EST. Everything in v1.0 stays in force unless changed here. Scope, stop conditions, $0 budget unchanged. **No automatic progression to G1.**

## A1. Targeted manipulation verification (applies to G0.3, G0.4, G0.6, and the A2 fallback)
Every embodied MOVE(o, ℓ) is scored by five checks, logged per run in `capabilities.json`:
| ID | Check | Method (privileged diagnostic) | Pass |
|---|---|---|---|
| A1a | **Grasp identity** | object attached to the gripper after Pick (sim grasp state / attachment), cross-checked by which object rises with the EE | held id == o |
| A1b | **Destination specificity** | final pose of o inside the geometric region of the *requested* ℓ (layer-k z-band + shelf footprint, or declared DESK floor box); OnFixture alone is insufficient | inside region(ℓ) and not inside any other declared region |
| A1c | **Non-target trajectory monitoring** | pose of every non-target object sampled at every env step of execution; report max translation / max rotation over the whole trajectory, not only at the end | max Δxyz ≤ 5 mm and max Δrot ≤ 2° throughout |
| A1d | **State continuity across MOVEs** | pose snapshot at end of MOVE k vs start of MOVE k+1 (same env instance, no reset) | all object poses equal within 1e-6 m; no re-sampling |
| A1e | **MC-v1 validity per destination** | read `eval/manipulation_contract` and state which MC-v1 criteria are layer-specific; for each new destination either show MC-v1 is parameterised by the target region or define `MC-v1-dest(ℓ)` explicitly and label results with it | no silent reuse of a layer-specific criterion |
A strict success for selective MOVE = A1a ∧ A1b ∧ A1c ∧ (MC-v1 or MC-v1-dest(ℓ)) strict. Thresholds above are proposals of this addendum [interpretation]; report raw values so they can be re-thresholded.

## A2. Fallback ladder (replaces the single "WHERE goes abstract" stop in v1.0 step 3)
1. G0.3 selective multi-object MOVE fails after the goal-builder retry → run the **existing W09 single-object path** (`num_cubes=1`, P3 preset, privileged) on seeds 0–2 with A1a–A1c as a bounded fallback (≤ 1 h). PASS ⇒ embodied MOVE exists, selectivity does not.
2. G0.4 multi-destination fails → keep **embodied WHEN with one verified destination**; label multi-placement WHERE as an **abstract tier**.
3. No embodied MOVE executable at all (selective and single-object both fail) → **BLOCKER** report; do not claim the human loop is feasible.

## A3. Provenance labelling
Every G0 run, figure and table is labelled `privileged feasibility diagnostic`. Rendered camera frames show visibility only; they do **not** establish sensor-grounded planning.

## A4. Runtime patches
Each patch gets an entry in `G0/PATCHES.md`: scope (files, functions), assumptions, known failure modes, the run that exercises it. W09 S1 regression byte-identical before changes, after changes, and with the proxy off.

## A5. PrplLab3D (G0.8)
Off the critical path: run only after G0.1–G0.7 receipts exist. Hard stop 2 h wall-clock, $0.

## A6. Visualization evidence (alongside execution, under `G0/viz/`)
V-G0a multi-object RGB-D contact sheet (2 and 3 cubes, base + wrist) · V-G0b selective MOVE GIF/MP4 · V-G0c destination-specific placement comparison (requested region overlaid) · V-G0d consecutive-MOVE state-continuity trace (poses of all objects vs step, MOVE boundary marked) · V-G0e human proxy in actual robot camera frames. Each caption: privileged diagnostic, seed, SHA.

## A7. Documentation corrections (done in this session)
Wed = 2026-12-02 (fix `detailed_plan.md` header); local-vs-CST dates in approval records; MENTOR_LENS §A quotes marked as paraphrases of an ASR transcript; H2 falsifier revised (gains in S-Away-Release are not by themselves leakage; no-information control only where permitted evidence is indistinguishable); `/end` stages only intended files.

## A8. Execution order and receipt
Critical first: G0.1 → G0.2 (minimal 2-cube instance) → G0.3 → G0.6 → G0.4 → G0.7 → G0.5 → viz → G0.2 full contact sheet → G0.8 → G0.9. Optional robustness work is not done. Receipt (`G0/REPORT.md`): actual commands, code SHAs, capability results, raw artifact paths, failure cases, runtime per step, frozen Shelf3D+ scope block, Mentor Lens verdicts.
