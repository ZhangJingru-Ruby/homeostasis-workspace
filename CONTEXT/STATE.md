# STATE as of 2026-12-19 (W13 started): Idea 01 presentation framing frozen and slide module built; the claim is still a hypothesis
## W12 meeting 2026-12-14 (`W12/meetings/Meeting with Tom and Yixuan.txt`; ASR, speakers unlabelled)
- **No idea chosen.** Idea 1 is "potentially most concrete … revisit after line two" (L132). Aim: commit to one direction and its paper line by the end of the next meeting (L150). The deck format was praised (L132).
- **Idea 1:** Tom wants an example the extension covers that Patel does not (L57). Read Stein's preparation line: "no goal, but preparing for possible future human given goals" (L63). Patel's dataset is welcome (L57).
- **Idea 2:** present as one unified idea (L132). **Idea 3:** show partial observability entangled with proactivity, not "stapling" (L135–138), and define the information-gain objective (L144–153).
## Idea 01: APPROVED for presentation framing only (Ruby 2026-12-19; `W13/sessions/2026-12-19_research_idea01-freeze.md`)
- **Framing:** "Maintain the home, not just the next task". Existing Work (Patel V_goal / Dhakal C_ant) → book example → What We Do → Type 2 claim.
- **PROPOSED, untested:** persistent, personalised, activity-conditioned household-state value.
  - V_state(ξ;θ) = −(1/T)∫D_θ(s_t,z_t)dt, with D_θ = mean_o q_t(o)·1[ℓ_t(o)∉Θ_θ(o)] (WHEN × WHERE).
  - Report the pair (E[ΔV_goal − ΔC], E[ΔV_state]); no scalar.
- **NOT approved:** weights, burden constraint, scalar reward, dominance/monotonicity, a new canonical formulation. Policy rule and learning algorithm deferred.
- **Strongest alternatives:** a recurring/time-sensitive tidying goal; a task-cost planner with resident search cost. Preference evaluation must be independent (no circular evaluator).
## Idea 01 slide module (built 2026-12-19; EVIDENCE_READY draft, not frozen)
- **Deck:** `W13/slides/20261221 - Homeostasis 13.0 - ZJR - Idea01.pptx`, 4 logical / 7 physical slides (2a + Morph controls 2b–2d). QA: `W13/slides/2026-12-19_Idea01_QA-report.md`.
- **Checks:** OOXML PASS. Inspector: 0 slide-level errors; 1 expected deck-level error (a module has no risk/next slide). 7 renders reviewed. Equations verified against the arXiv PDFs (`W13/slides/2026-12-19_source-register-idea01.md`).
- **Open:** Ruby's Gate A–C review and 7 flagged deviations; Mac check (Morph, Consolas, glyph fallback); Lens 8 CONCERN (no visible risk slide); 43–62 visible words/slide vs W09 max 46.
## Literature [verified]
- **Patel & Chernova 2609.28910:** Eq. 2 V(ξ) = Σ_{G_c} v(g_t,s_t,h_t); Eq. 5–6 ΔV, ΔC vs the no-robot ξ′; §III-A3 π_r = argmax E[ΔV−ΔC]. GAP proposes candidates from the current and predicted future goals. The LLM user is not validated on real users.
- **Dhakal 2305.04692:** Eq. 3 V*_A.P. = Σ P(τ)V*_τ; Eq. 4 preparation. **AntTAMP 2407.13694** §3.2. Earlier register: `W12/slides/2026-12-14_source-register.md`.
- SLaTe-PRO: heuristic EIG query. Zhang 2605.01368: known human plan. Courteous Anticipation: robots only.
## Canonical formulation (W07 + F1, unchanged)
- WAIT/MOVE one object to maintain hidden household-specific placements without disrupting unfinished activities, using public history only.
- Outcomes are ΔE_H and M_h, never a scalar. F1: robot MOVEs right-censor WHEN evidence. LOOK/ASK are not canonical.
- Idea 01's V_state is a proposal beside this formulation, not a replacement.
## Critical risks [interpretation]
- **Idea 1 vs Stein preparation (Tom L63):** the delta must survive an explicit tidying goal and a task-cost planner with search cost.
- **Circularity:** authored preferences or residents favour a state-aware robot. Needs independent preference evaluation or real data.
- **W11 evidence:** Phases I–IV EVIDENCE_READY, none REVIEWED. Confounders: simulated seconds, scripted resident, authored households, cube proxies.
## Next steps (in order)
1. **Ruby:** review the module (QA deviations 1–7), run the Mac check, decide on a Lens 8 risk/backup slide and density trims, and merge into the W13 deck.
2. **Line 2 close reading** (Dhakal 2023, AntTAMP, Talukder ICRA'25, Courteous Anticipation). This is Tom's precondition for Idea 1 (L63, L132).
3. **Dataset/simulator search** (Patel's dataset welcome, L57). Ruby decides scope and delegation.
4. **Ruby picks ONE claim** → `/spec` the minimum informative experiment (not authorised yet).
## Code / env (prpl-ws-0)
- W11 app `w11-p4-observation-interaction` @ `0dca140` (worktrees `code/homeostasis_p{2,3,4}_worktree`). No code change in W12–W13.
- Slides: skill `ruby-research-slides` v0.3.1; LibreOffice 24.2.7 render (no Consolas). Build: `W13/slides/build_idea01/build_idea01.py`.
