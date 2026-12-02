# W11 plan approval and workspace alignment | W11 | 2026-12-01
Status: APPROVED (plan); nothing IN_EXECUTION yet
Question: how to turn the 2026-11-23 advisor feedback ("close the loop with the human, then revisit the scientific question") into an executable, evidence-oriented W11 with ~two weeks of progress in six days?

## Approval
Joint review Ruby + ChatGPT + Claude Code (Work) produced W11 Plan v2.0; Ruby explicitly approved all eight decisions (D1–D8) and the permanent Mentor Lens on 2026-12-01 (pasted mandate in the Work session). Recorded in `CONTEXT/DECISIONS.md` (2026-12-01 lines). **Dates:** workspace records use the local date of prpl-ws-0 (US/Eastern, commits `-0500`); approval at ~21:00 EST 2026-12-01 = ~10:00 CST 2026-12-02. Meeting times are CST. The W09 commit `392687d` is stamped `+0800` (2026-12-02 08:46 CST = 2026-12-01 19:46 EST). Full plan: `../docs/detailed_plan.md`; daily checklist `../plan.md`.

## Decisions (short)
D1 Shelf3D+ primary, W09 frozen reference, bounded PrplLab3D audit (≤ 2 h, $0), env-agnostic research logic · D2 minimal visible kinematic scripted resident, four scenario families from one simulator · D3 turn-based scheduler, human paused during MOVE, ticks ≠ sim steps ≠ wall-clock · D4 three worlds (execution / belief / planning), three observation modes (privileged / visibility-filtered / sensor-grounded), strict public-information boundary · D5 common reaction interface (access, search, corrective relocation, self-cleanup, discrete interruption) driven by intentions + memory + actual outcomes, never by correctness labels; A4 outcome vector kept, human-effort diagnostics added · D6 E0 validity + E1 information ablation primary; E2–E4 target; negative results valid · D7 Mentor Lens permanent · D8 WP-A/B/C; vertical slice Thu 12-03; evidence freeze Sun 12-06; deck Mon 12-07.

## Scientific motivation and remaining uncertainties
Motivation: W09 is a static single-object manipulation loop; the Homeostasis question needs a resident who changes the world, hidden preferences and commitments, autonomous WAIT/MOVE, and measurable consequences. [hypothesis] H1–H5 in `detailed_plan.md` §4.
Uncertain: (a) native Shelf3D planning model may not support per-object goals, layer-level destinations, shelf-sourced picks or persistent execution — listed in the approved plan, **not yet verified against kinder-baselines source** (G0.1); (b) detectability of a crude human proxy by Gemini/OWLv2 [missing evidence]; (c) runtime of embodied rollouts; (d) comparability with Exp W is qualitative only (different objects, zones, visibility, embodied MOVE).

## Evidence recovered today [verified]
- Code: `code/homeostasis w09-final @ 55dfc58`, `homeostasis_s2 @ d30fa12`, `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b`, `tiptop @ d8f5afd`, all clean.
- Meeting file `weeks/W09_*/meetings/20261126_meeting.txt`: recording header 2026-11-23 23:26 CST (file name says 11-26).
- Exp W configs recovered: `code/homeostasis-at-home-backup` (new shallow clone, `experiment-w @ d751a9c`, ignored by workspace git) `configs/experiment_w/r{0,1,2}.toml`: dt 15 min, G 60, reading pause `randint[1,12]` (R0) / `[1,16]` (R1/R2), R2 per-daytype beta; "DESIGN EXAMPLE, NOT CALIBRATED".
- KinDER: Shelf3D `num_cubes=2` default; PrplLab3D exists, never run by us; `pybullet_data/humanoid/humanoid.urdf` present in the venv.
- W09 perception binds exactly one cube (`scene.py`, `perceived_state.py`).

## Workspace alignment done in this session
Created `weeks/W11_2026-12-07_closing-the-human-loop/{meeting,slides,docs,experiments,sessions}`, `docs/detailed_plan.md`, `plan.md`, this checkpoint, README. `CONTEXT/MENTOR_LENS.md` v1.0 (replaces the uncommitted 2026-12-01 draft). Mentor Lens referenced from `CONTEXT/WORKFLOW.md`, `CLAUDE.md`, `.claude/commands/{spec,end}.md`. STATE rewritten; TIMELINE (W10 pause, W11 line); DECISIONS appended; ARCHITECTURE gained a PROPOSED W11 section.

## Scope
Approved: `detailed_plan.md` §14 (minimum / target / stretch). Deferred: high-fidelity human motion, concurrency, human-aware collision avoidance, PrplLab3D perception migration, further planner comparison, learned policies, scalar reward.

Handoff: next = `/spec g0-feasibility` per `detailed_plan.md` §17; wait for Ruby's "go". No experiments, code changes, dependency installs or paid calls were made in this session.
