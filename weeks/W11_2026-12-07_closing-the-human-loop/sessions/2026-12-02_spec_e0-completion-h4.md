# Spec · E0 Phase 3 completion + H4 initialization-swap control (e0_dev_v2) · v1.0 · 2026-12-02 (EST)
Status: IN_EXECUTION under Ruby's overnight delegation (`sessions/2026-12-02_overnight-sprint.md`); not an individually approved scientific decision. Parent: `2026-12-01_spec_e0-validity.md` (approved) + `E0/DESIGN.md` (approved 2026-12-02).
**Question.** (1) Finish the approved E0 Phase 3 tests on `e0_dev_v1` without changing any definition. (2) Is θ(cube1) disclosed by the initial public state? v1 cannot answer: H2/H3 have different initial observations (erratum). H4 = H2's exact initial state (cube0 L2, cube1 L4) with θ(cube1) = L4 instead of L3.
**Code.** `homeostasis w11-e0` (from `36239cb`). Additive only: `load_e0()` reads env `E0_CONFIG` (default `e0_dev_v1`); `run_e0.py --households/--runs-subdir` (defaults reproduce v1 item lists: contenders dry-run = 282). New `configs/e0_dev_v2.toml` (= v1 + `[households.H4]`; every v1 block verbatim). No G1/G0/W09/upstream edit.
## Steps
1. v1 (unchanged): wait for `contenders → probes → probes_w`; `--block repro`; `crosscheck.py --runs`; `analyze.py`; `e0_viz.py`.
2. v2 H4 (before inspecting any v1 contender/probe outcome): `E0_CONFIG=e0_dev_v2 run_e0.py --block never --households H4 --runs-subdir runs_v2`, then `--block contenders` likewise (8 Never + 48 contender runs, all 3 awareness, parity with H2/H3).
3. v2 analysis (`analyze_v2.py`, new): H2~H4 Never public-history divergence tick; remember-initial / last-observed estimators over H0/H2/H3/H4 (offline T1); T-matched + T-info on `runs_v2`.
4. `E0/DESIGN_addendum_v1.1.md`: errata (§4 initial observations; §2 linger formula → actual indistinguishable intervals derived from Never public-history prefixes) + H4. The original DESIGN.md is not edited.
5. `E0/REPORT.md`, `E0/eval_distribution_proposal.md`, Stage G review (Mentor Lens; lens 6 explicit).
## Predeclared (H4)
- H2~H4 Never public histories identical for ticks 0..5; first divergence at tick 6 (observation-activity cleanup put-back to θ). Divergence < 6 ⇒ initialization leak ⇒ stop and report.
- Any function of the initial public state is correct on exactly one of {H2, H4}; the observation-phase put-back is the only legitimate θ evidence before intervention_start = 8.
- Runs: 56 embodied rollouts (E0 cap 900 incl. ≈ 646 v1).
## Acceptance
v1 Phase-3 acceptance as in the parent spec (A4–A9). v2: 56/56 runs without error; 0 leakage problems / robot-side writes / intention mismatches; divergence tick reported against the prediction.
## Mentor Lens (pre)
Assumptions: 1 object per activity, L4 the only embodied WHERE, deterministic resident. Provenance: θ, init and commitments private; robot sees vf observations (privileged gating). Stress test: identical initial state, different θ (this spec). Relevance: initialization leakage is a precondition for E2 preference claims. Simpler alternative: argue analytically from configs; rejected because the embodied observation path (detector τ, occlusion) is what could leak.
## Stop
Divergence before tick 6; any leakage hit, robot-side write or intention mismatch; a v1 definition would need to change; E0 cap exceeded.
