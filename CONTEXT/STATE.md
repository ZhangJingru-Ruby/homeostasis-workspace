# STATE as of 2026-12-20 (W13, meeting 2026-12-21 planned): one idea, W13 deck built; everything scientific is still a hypothesis
## Direction (Ruby 2026-12-20)
- **One idea for W13: "Maintain the home, not just the next task"** (Idea 01, Type 2 vs Patel & Chernova 2026). W12 Idea 3 (information acquisition) is now **the approach layer of Idea 01**, not a second claim; W12 Idea 2 (encounter) dropped from the deck.
- **Logic skeleton (APPROVED):** `W13/sessions/2026-12-20_research_idea02-approach-logic.md` v2.1. Question part = Idea 01 freeze; approach part = four-step argument (same entropy ≠ same decision value → randomness got expensive → the hidden quantities are mental → asking has a cost, so ration it) + opponent table (never ask / entropy / always / timer / **decision-value asking**).
- **Assumptions set by Ruby:** observation and assistance separate; no learning cost of acting; no continual retraining. Asking primary, sensing secondary.
- **PROPOSED, untested:** V_state(ξ;θ) = −(1/T)∫D_θ dt, D_θ = mean_o q_t(o)·1[ℓ_t(o)∉Θ_θ(o)] (WHEN × WHERE); report the pair (E[ΔV_goal−ΔC], E[ΔV_state]); ASK q iff E_ans[J(a*(ans))] − J(a*) > c_ask about z_t or θ. How the pair is compared = deferred policy rule (not approved). No weights, scalar, dominance.
## W13 deck (built 2026-12-20, EVIDENCE_READY draft, not frozen)
- `W13/slides/20261221 - Homeostasis 13.0 - ZJR.pptx`: 23 physical / 17 messages. Cover · logic-line map (×3, red outline moves) · Part 1 problem (existing, gap, book example + 3 controls, design goal) · Part 2 claim (Patel formulation, what it does not score, V_state, Type 2 claim) · Part 3 approach (existing approaches, mental-facts table, randomness, book & glasses, decision-value asking + week build, why, opponent table) · Next (3 questions).
- Checks: OOXML PASS; inspector 0 errors/0 warnings; audit run (density flags on formal slides expected); 23 renders reviewed. QA: `W13/slides/2026-12-20_W13-deck_QA-report.md`. Build: `W13/slides/build_w13/`. Idea 01 module reused via `build_idea01.py`.
- **Not run:** Mac check (Consolas, sketched outline, Morph 2→14→23, 5→8, 19→20). Ruby's Gate A–C review pending; Work's open-choice decisions in `…-narrative.md` §7.
## W12 feedback this deck answers (`W12/meetings/Meeting with Tom and Yixuan.txt`)
- Tom L57 example → book; L63 Stein line → slide 1.1; L132 commit → one idea; L135–138 entanglement → Part 3; Yixuan L144/L153 define info gain + objective → slide 3.5.
## Literature [verified]
- Patel & Chernova 2609.28910: Eq. 2 V over completed goals; Eq. 5–6 Δ vs no-robot; §III-A3 argmax E[ΔV−ΔC]; Fig. 1 fully observed; App. B-C partial observability as extension; LLM user reacts immediately; uniform cost limitation.
- SLaTe-PRO 2309.06252 §5.2: activity + object queries by entropy reduction (threshold 0.5, one per prediction). Dhakal 2305.04692 Eq. 3–4; AntTAMP 2407.13694 §3.2. Zhang 2605.01368: non-interruption as hard constraint. Howard 1966 VOI; Krause & Guestrin 2009 #P-complete.
- Registers: `W13/slides/2026-12-19_source-register-idea01.md`, `W12/slides/2026-12-14_source-register*.md`.
## Canonical formulation (W07 + F1, unchanged)
- WAIT/MOVE one object to maintain hidden household placements without disrupting unfinished activities, public history only; outcomes ΔE_H and M_h. V_state and decision-value asking are proposals beside it.
## Critical risks [interpretation]
- Strongest Idea 01 alternatives: recurring/time-sensitive tidying goal; task-cost planner with resident search cost. Cheapest approach rival: timer. Prior art for the approach: SLaTe-PRO asks; VOI classic; decision-aware sensing (Greigarn, Ernst). Delta = variable asked (z, θ) + yardstick (state value, c_ask).
- [missing evidence] whether Patel's acceptance learning can separate paused from finished. Circular evaluator risk addressed only by design (resident answers).
- W11 Phases I–IV EVIDENCE_READY, none REVIEWED; not used in the deck.
## Next steps
1. **Ruby:** review deck (Gates A–C, density of 3.2/3.5/3.7, VOI formula), Mac check, present 2026-12-21.
2. **After the meeting:** record commit / paper split / policy-rule answers; then simulator/dataset search (Patel's HOMER+ candidate) and `/spec` the minimum experiment (oracle → stapled/never-ask/entropy/timer → decision-value asking).
## Code / env (prpl-ws-0)
- W11 app `w11-p4-observation-interaction` @ `0dca140`; no code change W12–W13. Slides: skill `ruby-research-slides` v0.3.1; LibreOffice 24.2.7 render.
