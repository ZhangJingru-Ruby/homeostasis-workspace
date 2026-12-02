# STATE as of 2026-12-01 end (W11 plan APPROVED, G0 spec written; nothing implemented yet)
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`.
**W11 framing (approved):** "Closing the Human Loop: From Manipulation to Assistance". Under what observable information conditions can an autonomous robot decide when / where / whether to intervene so that it actually helps the resident?
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Last meeting 2026-11-23 (transcript file named 11-26). W10 paused (applications).
## Advisor mandate (2026-11-23) [verified transcript]
Yixuan + Tom: close the loop with a human in the environment first; perception polish is engineering. Yixuan flagged object identity across views, reconstruct-and-simulate, multi-modal release failure (adaptive local observation). Lessons fixed in `CONTEXT/MENTOR_LENS.md` v1.0 (8 lenses, stage hooks, verdicts PASS/CONCERN/BLOCKER/NA).
## W11 plan (Ruby approved D1–D8, 2026-12-01)
Env **Shelf3D+** (KinematicShelf3D, 2–3 cubes, human proxy), W09 frozen as regression reference, PrplLab3D audit ≤ 2 h $0. Scripted visible kinematic resident, four scenario families (S-Finish, S-Pause, S-Two-Object, S-Away-Release), turn-based ticks (1 tick = 15 household-min), three worlds (execution / belief / planning), three observer modes (privileged / visibility-filtered / sensor-grounded), reaction interface (access, search, corrective relocation, self-cleanup, interruption). Experiments: E0 validity + E1 information ablation (primary), E2–E4 target. WP-A world · WP-B resident · WP-C policy + evaluation.
Files: `weeks/W11_2026-12-07_closing-the-human-loop/{docs/detailed_plan.md, plan.md, sessions/2026-12-01_research_w11-plan-approval.md}`.
Gates: G0 Wed 12-02 feasibility · G1 Thu vertical slice (first embodied human loop) · G2 Fri correspondence + E0 · G3 Sat E1 · G4 Sun evidence freeze · G5 Mon deck.
## Open (Ruby decides)
- G0 spec written: `weeks/W11_2026-12-07_closing-the-human-loop/sessions/2026-12-01_spec_g0-feasibility.md` — awaiting Ruby's "go" to execute. W11 paid-API cap (proposal $10 as in W09; W09 spent $5.672).
- G0 unknowns [missing evidence]: per-object goals / layer destinations / shelf-sourced Pick / persistent execution in kinder-baselines; human-proxy detectability; embodied rollout runtime.
## Evidence base (W09, verified; details in W09 README + `experiments/F/REPORT.md`)
P3 perceived 10/10 = privileged 10/10; E1 ~4.5 mm one-sided place window; E3 1 mm noise → 11/20; GDR 30/70 → 65–66/70 strict; KinDER vs cuTAMP+GDR0 matched 10/10 vs 9/10 (priv.), 10/10 vs 10/10 (perc.); hybrid nav, n_eff = 1. Exp W (W06): Wait60 94.1/84.5/84.0 % vs privileged 99.9/99.7/99.8 %, losses PREEMPTED; configs `code/homeostasis-at-home-backup/configs/experiment_w/r{0,1,2}.toml` (dt 15 min, G 60; "design example, not calibrated").
## Code / env (prpl-ws-0)
`code/homeostasis w09-final @ 55dfc58` (eval frozen `104d607`), `homeostasis_s2 @ d30fa12`, `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b`, `tiptop @ d8f5afd`, all clean. New read-only clone `code/homeostasis-at-home-backup experiment-w @ d751a9c`. W11 work branch `w11-human-loop` to be created from `w09-final` in G0. venv py3.11; pixi for cuTAMP/detection; keys in `~/.secrets`.
## Next step
Ruby: "go" to execute the G0 spec → G0 Wed 12-02 → vertical slice Thu 12-03.
## Pointers
W11 README; `CONTEXT/MENTOR_LENS.md`; `CONTEXT/ARCHITECTURE.md` (§W11 proposed); W09 README; `CONTEXT/WORKFLOW.md`.
