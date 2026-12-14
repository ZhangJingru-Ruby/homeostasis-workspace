# STATE as of 2026-12-14 (session end, W12 deck built): engineering science per Tom; 3 candidate directions in the deck; no claim chosen
## Direction (W12): Tom's Slack, PROPOSED; Ruby's deck framing implemented, but no claim decision yet
- **Tom 12-09:** "shift into science mode". Pick one paper line and make a concrete claim: Type 1 (same setting, better method) or Type 2 (a variation where their method fails, plus a better method). Stay close to one or a few papers.
- **Tom 12-10:** he means "engineering science". **12-11:** "start in the real world"; a real multi-day put-away dataset would be "extremely valuable".
- **Seeds:** (a) recovery cost per placement; (b) user search cost; (c) the human as the other agent (vs Line 2); plus book-vs-mug and the no-interruption constraint. Source: `W12/meetings/Tom_Suggestion_in_Slack.md`.
- **Ruby's W12 deck narrative** (`W12/slides/Slides Instruction.md`): Patel & Chernova 2026 is the principal frame. Three candidates:
  - Idea 1: Household Homeostasis, persistent state value + latent activity needs (Type 2).
  - Idea 2: encounter-conditioned human model (Type 2) → human-cost-aware WAIT/MOVE (Type 1).
  - Idea 3: decision-relevant information acquisition, WAIT/LOOK/ASK by decision value, not entropy (Type 2 → 1).
  - All three are [hypothesis]; nothing is tested.
## Literature (verified 2026-12-14, $0; register `W12/slides/2026-12-14_source-register.md`)
- **Patel & Chernova 2609.28910**
  - Formalism: a_h = π_h(s, g); a_r = π_r(g, π_h, s, ξ); the robot maximises E[ΔV − ΔC] vs the no-robot ξ′; L2 (unprompted) = π_r(s, ξ).
  - GAP: Grounding / Anticipation / Planning, learned from passive relocation logs.
  - Closed-loop user: VirtualHome + HOMER+. A gpt-4o-mini user accepts, undoes or redirects when it *notices* a move (~2 h future-plan window). A scripted user corrects at the point of need.
  - Uniform action cost except for perturbations. Fully observed world. The LLM proxy is not validated on real users (§VII).
- **SLaTe-PRO (CoRL'23):** query selection is a heuristic EIG over relocation predictions (threshold 0.5); it is not a learned query policy.
- **Zhang et al. 2605.01368:** known, fixed human plan; non-interruption is a hard rule; effort = HumanStepSaved. **Courteous Anticipation 2607.20289:** robots only; each learns the cost of its own future tasks, and the planner sums them. No humans.
## Critical risks [interpretation]
- **Idea 2 novelty vs Patel's scripted point-of-need user:** the delta must be shown against both of their user models.
- **Circularity:** an authored resident search/recovery model favours a search-aware robot, which needs a misspecification test or real data. This is Mentor Lens 8 CONCERN on the deck.
- **Idea 3:** "decision value" with two outcomes (ΔE_H, M_h) needs a non-scalar rule.
## Canonical formulation (W07 + F1, unchanged)
WAIT/MOVE one object to maintain hidden household-specific placements without disrupting unfinished activities, using public history only. Outcomes are the pair ΔE_H + M_h, never a scalar. F1: robot MOVEs right-censor WHEN evidence. LOOK and ASK are NOT canonical; they are proposed in Idea 3 only.
## W12 deck (built 2026-12-14, draft, not frozen)
- **Deck:** `W12/slides/20261214 - Homeostasis 12.0 - ZJR.pptx`. 13 slides, text-only (Ruby: no visualisations), with notes. Artefacts are in the same folder; QA is in `2026-12-14_W12-deck_QA-report.md`.
- **Checks:** inspector strict 0 errors; OOXML valid; 13 renders reviewed. **NOT verified:** Morph playback, real-Consolas fit, cover autofit (needs Ruby's Mac).
- **Flagged deviations (6):** slide 2 objective = ΔV − ΔC; the cover keeps name and date; "Proposed"/"(proposed)" labels on slides 7 and 11; pink on slide 13 = "Framing" session; title box widened; shape order on slides 5 and 7 (an inspector quirk: `text_of` has no separators).
## W11 evidence base (unchanged; EVIDENCE_READY, none REVIEWED)
- **App and reports:** `w11-p4-observation-interaction` @ `0dca140` (pytest 325/325). Phase reports are listed in the W11 README.
- **Open discrepancies:** WP1 use events 14 vs 16; stale dossier §5; WP5 "embodied NOT run" outdated. **Confounders:** simulated seconds; scripted resident; authored households; cube proxies.
## Next steps (in order)
1. **Ruby:** Mac check of the deck, then accept or reject the 6 deviations. Present at W12 (Mon 2026-12-14 ~22:30 CST, ASSUMED) and record the feedback.
2. **After the meeting:** Line 2 close reading (Dhakal 2023, Anticipatory TAMP RA-L 2026, Talukder ICRA'25, Courteous Anticipation). Run a dataset/simulator search (relocations, routines, preferences, responses, longitudinal, observation limits). Ruby decides who reads and whether to delegate.
3. **Ruby picks ONE claim** (consequential) → `/spec` the minimum informative experiment. Optionally contact Maithili Patel or Greg.
## Code / env (prpl-ws-0)
- Worktrees `code/homeostasis_p{2,3,4}_worktree`, `homeostasis_int_worktree`, `homeostasis_dev_worktree`. W11 tags: `w11-p3-2026-12-03`, `w11-p2-2026-12-03`, `w11-e0-frozen`, `w11-g1-frozen`.
- **Slides:** skill `ruby-research-slides` v0.3.1. W12 build: `W12/slides/build/build_w12.py` (pptx venv python). Render with LibreOffice 24.2.7 (no Consolas; DejaVu substitute ~9.5 % wider).
## Pointers
`W12/sessions/2026-12-14_w12-deck-build.md` · `W12/sessions/2026-12-14_w11-feedback-w12-direction-intake.md` · `W12/meetings/Tom_Suggestion_in_Slack.md` · `CONTEXT/MENTOR_LENS.md` · W11 README.
