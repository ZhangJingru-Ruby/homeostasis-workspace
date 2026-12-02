# STATE as of 2026-12-02 (EST) — W11: G1 frozen; E0 Phase 2 done, Phase 3 runs in progress; A5 Stages 1–2 done
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcome vector: SR_G, Mess, AccessFailures, Moves; no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`.
**W11 framing:** "Closing the Human Loop: From Manipulation to Assistance". **Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan).
## Where we are (all $0, dev only, held-out seeds 10–19 untouched)
- **G1** frozen as an interactive feasibility reference: tag `w11-g1-frozen` = `homeostasis@d6c65dd` (pushed). Not evidence that history-aware policies are better; not sensor-grounded planning.
- **E0 (gate G2):** spec `sessions/2026-12-01_spec_e0-validity.md`; DESIGN `experiments/E0/DESIGN.md` (approved 2026-12-02); config `e0_dev_v1`; code `w11-e0 @ 36239cb`.
  - Phase 2 [verified]:
    - H2/H3 feasibility pass;
    - EvaluatorE0 hand traces 16/16;
    - real A4 `evaluate()` cross-check 342/342;
    - T-compat 30/30 identical to G1;
    - pytest 226/226;
    - no existing file edited.
  - Phase 3 in progress: `experiments/E0/runs/` (contenders + probes running at session end; uncommitted). The 4 declared Pause-away↔Away-Release pairs are confirmed indistinguishable.
  - Errata in DESIGN text: §4 "identical initial observations" is false; §2 linger formula fails in 6/16 pairs.
- **A5 Stages 1–2** (`experiments/A5/REPORT.md`, `w11-a5 @ 6dabf70`): proxy detector from robot RGB-D, nominal 80/80, absent FP 0/20 (FP ≤ 0.02 not established), white-capsule decoy 10/20 FP; exact-grey colour gate = rendering artefact. Stage 3 (`sg_human` observer mode) waits for the E0 freeze.
## Next steps (in order)
1. Finish E0 Phase 3 when the runs complete:
   - steps: repro → crosscheck → analyze → viz → `E0/REPORT.md` + `eval_distribution_proposal.md`, then commit the runs;
   - commands: see the session note `sessions/2026-12-02_e0-phase2.md`;
   - if the background runs died, rerun blocks `contenders`, `probes`, `probes_w`.
2. Stage G review of E0 (stop condition: no stratum with both helpful and harmful timing) → Ruby freezes the eval distribution (`e0_dev_v2` if anything changes).
3. A5 Stage 3, rebased on the E0 freeze; then E1 (does human history carry decision value?).
4. Ruby to decide: whether to fix the DESIGN errata via an addendum; whether to add an H4 household (same initial observation as H2, θ = L4) as a true swap pair.
## Known confounders / limits
- One active object, 3 zones, L4 the only embodied destination, a deterministic scripted resident, a single env seed per dev case.
- Observation = visibility-filtered (privileged segmentation gating, NOT perception); MOVE planning privileged.
- Access counted at the actual take tick (declared); the first-attempt convention is reported as a sensitivity check.
## Code / env (prpl-ws-0)
- `code/homeostasis` branches: `w11-e0` (E0), `w11-a5` (A5), `w11-human-loop` (G1); all pushed.
- Symbolic engine `homeostasis-at-home-backup @ d751a9c`: read-only, run from `E0/symbolic_export/` (gitignored, run with `/usr/bin/python3`).
- Pinned deps: `homeostasis_s2 d30fa12`, `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`, `tiptop d8f5afd`. venv `code/homeostasis/.venv`.
## Pointers
W11 README; sessions `2026-12-01_e0-a5-execution.md`, `2026-12-02_e0-phase2.md`; `CONTEXT/MENTOR_LENS.md`; `CONTEXT/WORKFLOW.md`.
