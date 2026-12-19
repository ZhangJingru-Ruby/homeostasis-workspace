# W13 Idea 01 module · source register (equation receipts)
2026-12-19 · Work · $0.
- **Method:** arXiv PDFs downloaded with `curl` from arxiv.org/pdf/<id> to the session scratchpad, then extracted with `pdftotext -layout`. The PDFs are not committed; SHA-256 below.
- **Scope:** only the exact equations and sections cited on the slides. No new literature search.

| ID | Paper | PDF SHA-256 | Verified text (as extracted) | Slide use | Status |
|---|---|---|---|---|---|
| P-1 | Patel & Chernova, *Robots That Take Initiative: A Framework for Building and Evaluating Proactive Robots*, arXiv 2609.28910 | `8d3fb5a0…f539bf02` | §II-A Eq. 2: `V(ξ) = Σ_{g_t∈G_c} v(g_t, s_t, h_t)`, "the sum over all completed goals G_c"; h_t = "hidden state … hunger and fatigue along with external influences". Eq. 5: `ΔV(π^r) = V(ξ) − V(ξ′)`. Eq. 6: `ΔC(π^r) = [C_h(ξ)+C_r(ξ)] − [C_h(ξ′)+C_r(ξ′)]`; ξ′ = the no-robot counterfactual. §III-A3: `π^r = argmax_{π^r} E_{ξ^{π^r}}[ΔV(ξ^{π^r}) − ΔC(ξ^{π^r})]`, "maximizing expected net value change over the anticipated future". | s1 left; s3 row 1 | [verified] |
| P-2 | (same PDF) | same | GAP planner: "The planner proposes candidate object placements from the inferred current goal and the predicted future goals … proposes the candidate actions whose confidence exceeds a tunable threshold c_thresh" (extract lines 372–380; §IV method text) | s2 GAP panel ("until a relevant goal"); s4 notes | [verified] |
| D-1 | Dhakal, Hossain et al., *Anticipatory Planning: Improving Long-Lived Planning by Estimating Expected Cost of Future Tasks*, arXiv 2305.04692 (ICRA 2023) | `754a6ee0…ee2e1f7f70` | §III-B Eq. 3: `V*_{A.P.}(s) = Σ_{τ′} P(τ′) V*_{τ′}(s)`. Eq. 4: `s*_prep = argmin_{s∈S} V*_{A.P.}(s)`; preparation is used "for which a current task is not given". | s1 right; s2 task-cost panel | [verified] |
| D-2 | Dhakal, Nguyen, Silver, Xiao & Stein, *Anticipatory Task and Motion Planning*, arXiv 2407.13694 | `a2f144d4…6f697fdc7` | §3.2 Eq. 2: immediate task cost + `Σ_τ P(τ) V_τ(⟨σ_g, k_g⟩)`, with V_A.P. "shorthand for expected future cost". Eq. 3: preparation `k*_prep = argmin V_A.P.(⟨σ_0, k_prep⟩)`, i.e. "task-free anticipatory planning". | s1 right ("2023–2026") | [verified] |

## Notation mapping (slide vs source): renames only; no change in content
- **V_goal(ξ)** on the slides = Patel's V(ξ). The subscript separates it from V_state.
- **C_ant(s)** on the slides = Dhakal's V*_{A.P.}(s). It is renamed because it is a cost; the right-hand side is the same.
- **E[ΔV_goal − ΔC]** = the expectation in Patel's §III-A3 planning objective (the argmax is dropped).
- **V_state and D_θ** are our proposal (checkpoint `../sessions/2026-12-19_research_idea01-freeze.md`), not from any paper.

## Not verified here
- The venue and author list beyond the PDF title page (see the W12 register `../../W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register.md`, L1-3, L2-1, L2-2).
- No code audit of GAP or AntTAMP.
- The exact section number for P-2 was not re-checked: the extract shows the method text, which the checkpoint cites as §III-A / App. IV-B.
- What GAP would do with an explicit tidying goal is not established by the paper. It is treated as the strongest alternative, not as a GAP failure.
