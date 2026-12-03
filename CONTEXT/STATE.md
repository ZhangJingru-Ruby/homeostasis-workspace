# STATE as of 2026-12-03 ~05:00 EST — W11 realignment brief written (PROPOSED); overnight sprint evidence still awaiting Ruby's review
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcome vector: SR_G, Mess, AccessFailures, Moves; no approved scalar (W06 A4). **Design of record for human outcomes:** ΔE_H (human seconds saved vs no-robot) and M_h (time-averaged preference burden with set-valued Θ_h), Ruby's W07 Notion page, archived `CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md`; A4 + E0 effort components are its count-based single-placement special case.
**Objective of record (Tom, W07 Slack):** a real robot that puts objects away when and where the resident wants, with when/where rapidly learned from limited observations and interactions; system = engineering contribution, learning theory = science; focus on systems/realistic sim now (RSS-style "science and systems").
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Framing: "Closing the Human Loop: From Manipulation to Assistance" → learner-ready system.
## Where we are (all $0)
- **Overnight sprint 12-02 (delegated, NOT reviewed):** E0 frozen (Unaware: no MOVE timing Pareto-helps); E1 held-out 1300 runs (human history removes premature MOVEs only in visible pauses, Mess cost; clock confound; onset control partially supports artefact); E2 put-backs carry θ; E3 awareness flips consequences; E4 failure atlas; A4/A5/A6; RECON + `sg_full` 18/18. Record: `weeks/W11_*/sessions/2026-12-02_overnight-final-report.md` §7 decisions need Ruby.
- **12-03 realignment (Ruby's brief → Work):** `weeks/W11_*/docs/2026-12-03_learner-ready_decision_brief.md`: gap map (persistent households, activity requirements, multi-object, action-time model, ΔE_H/M_h meter, PrplLab3D = unsupported/partial), long-term architecture with a learner slot, WP1 activity engine (Reading, Interrupted Cooking) · WP2 episodes + meter · WP3 PrplLab3D slice · WP4 demo suite (W03-layout renderer), minimum scope, acceptance A1–A7, 8 open decisions. **No code changed; awaiting "go".**
- **Tools:** ERL Research Skills installed (13/28 in `.claude/skills/`, clone in `references/erl-skills @ 9d50603`); discovery to be confirmed at next session start (`/research-plan-grill`).
## Next steps (in order)
1. Ruby: answer brief §7 (scope, effort units, PrplLab3D placements, clear-region semantics, correction events, INFORM, episode series, ticks) and review overnight §7 decisions.
2. `/spec learner-ready-sprint` (Mentor Lens) → branch `w11-learner-ready` from `w11-integration @ f0974f1` → WP4 renderer + WP1 programs first (brief §5–6).
3. Deck Mon: method we will build, substrate it needs, where we stand; E0–E3 as motivation. Draft walkthrough `slides/2026-12-02_deck_draft_walkthrough.md` to be re-cut.
## Known confounders / limits
- One active object; 3 zones; L4 the only embodied WHERE; scripted resident; durations not time-modelled; proxy invisible from the base camera home pose (G0 F6), visible in overview/witness and the two observation poses.
- Main runs: objects vf (privileged gating + identity), planning privileged; sensor-grounded loop on 9 dev cases, Unaware. Layout-dependent execution (seeds 19 / 25).
- PrplLab3D: only `-o1` floor→countertop verified (G0.8, 5.65 s); no zones, no placement validity, no proxy.
## Code / env (prpl-ws-0)
- `code/homeostasis`: `w11-integration @ f0974f1` (tag `w11-overnight-2026-12-02 = 4faa6f0`), `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`, `w11-sg-loop @ 66d2157`. Symbolic engine `homeostasis-at-home-backup @ d751a9c` (read-only; W03 renderer `scripts/render_generated_activity_demo.py`). Pinned deps unchanged. System python lacks numpy: use `code/homeostasis/.venv/bin/python`.
## Pointers
W11 README · decision brief (docs) · overnight final report · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md` · `.claude/skills/README.md`.
