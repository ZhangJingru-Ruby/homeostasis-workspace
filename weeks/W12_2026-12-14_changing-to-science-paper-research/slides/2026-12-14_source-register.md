# W12 deck · research verification and source register
2026-12-14 · Work (main thread, no subagents) · $0.

## How each source was read
- **Method:** each source was read with WebFetch on arxiv.org (abs page, plus the HTML full text where noted) or found with WebSearch (bibliographic records).
- **Depth:** "abs" means the abstract only. "HTML §…" means targeted questions were asked against the full HTML text; the sections cited are the ones the answers came from.
- **Paraphrase:** WebFetch returns a model-paraphrased answer, not verbatim text. Wording on the slides is therefore paraphrase.
- **Before freezing the deck:** Ruby should open §II-A of 2609.28910 and §5.2 of 2309.06252 herself. These two carry the deck's formal claims.

## Register
| # | Source | Identity / venue (status) | Read | Claims used in the deck (slide) |
|---|---|---|---|---|
| L1-1 | Patel & Chernova, *Proactive Robot Assistance via Spatio-Temporal Object Modeling* | arXiv 2211.15501 (2022-11-28); PMLR 205:881–891 = CoRL 2022 [verified] | abs | **STOT:** a generative GNN model of object arrangements over time. It predicts where and when objects move. HOMER dataset: 5 simulated households, 50+ days (slide 3 notes). The name "STOT" is confirmed in 2309.06252 §7.3 |
| L1-2 | Patel, Prakash & Chernova, *Predicting Routine Object Usage for Proactive Robot Assistance* | arXiv 2309.06252 v2; PMLR 229:1068–1083 = CoRL 2023 [verified] | abs + HTML §4, §5.2, §7.3 | **SLaTe-PRO model:** transformer encoder, GNN decoder and a latent temporal transformer. It predicts object relocations and activities. **Queries:** activity and object queries. Selection is a heuristic: expected entropy reduction of the relocation distribution, threshold 0.5, objects above 90 % confidence excluded, one query per prediction. The answer corrects the latent state (weight 0.8). **Results:** F1 0.43 → 0.57 → 0.60. HOMER+ has 24 activities in 3 households (slides 3, 10) |
| L1-3 | Patel & Chernova, *Robots That Take Initiative* | arXiv 2609.28910 v1 (2026-09-24); no venue [verified] | abs + HTML §II–VII, App. B, D-B2 | **Formalism (§II-A):** a^h_t = π^h(s_t, g_t); a^r_t = π^r(g_t, π^h, s_t, ξ_0:t−1) (Eq. 4). V = Σ over completed goals of v(g, s, h_t), with hidden user state h_t. C_h = Σ c_h(a^h); C_r is often 0. The robot maximises E[ΔV − ΔC] against the no-robot ξ′ (§III-A3). **Levels:** L0 / L1 / L2, with L2 = π^r(s_t, ξ_0:t−1). **GAP** = Grounding (LLM) + Anticipation (learned task graphs, particle filter, transformer) + Planning (heuristic scorer with learned acceptance). It learns from passive relocation logs and is retrained every 5 days. **Closed-loop user (§IV-A1, D-B2):** VirtualHome + HOMER+ routines. gpt-4o-mini decides accept/allow, undo or redirect "right after" noticing the robot's move, given the day's history and the next ~2 h of planned actions. A scripted user relocates an object when it is not where expected. **Metrics (§IV-A2):** net actions saved, perturbed actions, F1; "uniform cost per action, except for perturbations". **§IV-B:** F1 0.634 / 0.677 offline → 0.216–0.264 / 0.002–0.296 closed loop. **§VII:** the LLM proxy needs real-user validation, and uniform costs are a limitation. **Fig. 1:** "fully observed environment". **App. B-C:** partial observability and multiple users as extensions (slides 2, 3, 6, 7, 8, 11) |
| L2-1 | Dhakal, Talukder & Stein, *Anticipatory Planning: Improving Long-Lived Planning by Estimating Expected Cost of Future Tasks* | arXiv 2305.04692; ICRA 2023, pp. 11538–11545, DOI 10.1109/ICRA48891.2023.10160260 [verified, search record] | search snippet | Learned estimate of the expected cost of future tasks, added to the current plan cost (slide 8 LIMITS, slide 13) |
| L2-2 | Dhakal, Nguyen, Silver, Xiao & Stein, *Anticipatory Task and Motion Planning* | arXiv 2407.13694; RA-L vol. 11 no. 2 (Feb 2026), DOI 10.1109/LRA.2025.3631357, retitled "… Improved Rearrangement in Persistent Continuous-Space Environments" [verified, search record] | abs | Learned GNN future-cost estimate chooses among TAMP plans. Per-task cost −32.7 % / −16.7 %; −83.1 % / −22.3 % with preparation time (slide 13 notes) |
| L2-3 | Talukder, Arnob & Stein, *Anticipatory Planning for Performant Long-Lived Robot in Large-Scale Home-Like Environments* | arXiv 2411.12837; arXiv comment "submitted to ICRA 2025"; Stein group page dated 2025-05 [acceptance not confirmed by a proceedings record] | abs | GNN over a 3D-scene-graph-like representation; ProcTHOR + ALFRED-derived tasks; −5.38 % (home) / −31.5 % (restaurant) (slide 13 notes) |
| L2-4 | Talukder, Phillips & Stein, *Courteous Anticipation* | arXiv 2607.20289 v2 (2026-11-13); no venue [verified] | abs + HTML §IV, V-B, VII | **Agents:** multiple robots, with **no humans** (they are neither modelled nor listed as future work). **Estimator:** each robot's GNN estimates the expected cost of *its own* future tasks. It is trained offline on FastDownward-solved sampled tasks. **Planner:** argmin over candidate plans of own immediate cost + Σ_r estimated future cost (Eq. 3). **Results:** −10.4 % / −4.5 % (home), −20.5 % / −6.7 % (restaurant) (slide 6) |
| L3-1 | Zhang et al., *Assistance Without Interruption* | arXiv 2605.01368 (2026-05-02); no venue [verified] | abs + HTML §I, III, IV, V-A, VI | **Setting:** NIABench in AI2-THOR. The human step list is given to the robot and is fixed and replayable (no closed loop). **Interruption:** non-interruption is a hard requirement ("never interrupted"), not a cost. **Metrics:** HumanStepSaved, SuccessAcc, SelectionAcc. Dynamic plans and partial observability are future work (slides 3, 6) |
| L3-2 | Liu et al., *Proactive Robot Assistance via Event-Driven Reasoning over State Changes* | arXiv 2610.08344 v2; no venue [verified] | abs | A VLM reasons over stabilised pre/post snapshots of human-caused state changes; 3 real tabletop tasks (slide 3 notes only) |
| L3-3 | Lee et al., *An Agentic Framework for Proactive Robots with Procedural Assistance Memory* | arXiv 2610.21211 (2026-10-15); arXiv comment: CoRL 2026 [verified] | abs | **PAM:** an FSM of activity phases with assistance rules. A VLM predicts the task and a VLA executes it. Reflection updates the memory daily. Evaluated in a 5-day desk study (slides 3, 6) |
| R-1 | Kant et al., *Housekeep* | arXiv 2205.10712; ECCV 2022 [verified at abstract level in W11 `docs/2026-12-03_human-model-literature-check.md`] | abs (W11) | Crowdsourced placement preferences; finding and rearranging misplaced objects (slide 3) |
| R-2 | Kapelyukh & Johns, *My House, My Rules* | arXiv 2111.03112; CoRL 2021, PMLR 164:740–749 [verified] | search record | NeatNet (VAE + GNN) user preference vector; 75 users (slide 3) |
| R-3 | Wu et al., *TidyBot* | arXiv 2305.05658; IROS 2023 + Autonomous Robots 47(8) 2023 [verified] | search record | An LLM summarises a few placement examples into rules; 85.0 % of objects put away in real tests (slide 3) |
| R-4 | Ramachandruni, Zuo & Chernova, *ConSOR* | arXiv 2310.00371; IROS 2023 [verified] | search record | Completes an arrangement from the context of a partially arranged scene; Transformer + ConceptNet (slide 3) |
| R-5 | Fern, Natarajan, Judah & Tadepalli, *A Decision-Theoretic Model of Assistance* | IJCAI 2007 pp. 1879–1883; JAIR 50 (2014) [verified] | search record | An assistant POMDP with hidden user goals that reduces user effort; HAMDPs (slides 8, 12 LIMITS) |
| R-6 | Howard, *Information Value Theory* | IEEE Trans. SSC-2(1):22–34, 1966 [verified] | search record | Value of information: the difference between acting with and without the information (slide 12) |
| R-7 | Krause & Guestrin, *Optimal Value of Information in Graphical Models* | JAIR 35:557–591, 2009 [verified] | search record | Decision-theoretic VOI is #P-complete even for naive Bayes (slide 12 notes) |
| R-8 | Boutilier, *A POMDP Formulation of Preference Elicitation Problems* | AAAI-02 pp. 239–246 [verified] | search record | Preference elicitation (asking) as a POMDP (slide 12 notes) |
| R-9 | Bajcsy, *Active Perception* | Proc. IEEE 76(8):966–1005, 1988 [verified] | search record | Active sensing origin (slide 12 notes) |

## Corrections to the content contract (smallest evidence-supported change)
1. **Slide 2 objective.**
   - The contract had `maximize V(ξ) − C_h(ξ) − C_r(ξ)`.
   - The paper scores the robot by its *effect*: E[ΔV − ΔC], with ΔV and ΔC measured against the counterfactual no-robot trajectory ξ′, and "the robot derives no inherent value from task completion" (§II-A, §III-A3).
   - The visible code now reads `maximize E[ΔV − ΔC]` with the comment `# Δ: with robot − without robot`.
   - The robot line keeps Eq. 4 and adds the L2 (unprompted) form, π_r(s, ξ), which is the level that GAP and Homeostasis address.
2. **Slide 6: response timing.**
   - Patel's LLM user decides when it *notices* the robot's move, with the next ~2 h of its routine in context (App. D-B2).
   - Their scripted user corrects only when an object is not where it expects it. That is already a point-of-need response.
   - The notes for slides 6–7 state this. The encounter-conditioned idea (slide 7) must be defined against **both** user models. Otherwise the claimed delta reduces to the scripted user plus search cost.
3. **Slide 6: Courteous Anticipation.**
   - Its agents are robots only.
   - Each robot learns the expected cost of its *own* future tasks, and the planner sums these estimates over all robots.
   - The visible phrase "Future costs of other agents" is kept. It is accurate as "the acting robot accounts for other robots' future costs".
4. **Slide 3: "Task-centered" for Patel 2023/2026.**
   - Both predict object *relocations*, and GAP's planner scores placements with a learned acceptance estimate.
   - The column is therefore an emphasis, not a category. The notes say so, as guardrail B requires.

## Not verified / residual uncertainty
- Abstract-level only: L2-1, L2-2, L2-3, L3-2, L3-3 and R-1 to R-9. Their method details beyond the abstract are not cited on the slides.
- 2609.28910 App. B was read through a paraphrasing fetch. The exact wording on preferences and cost modelling (P1) should be checked in the PDF.
- STREAK (a baseline in 2609.28910) was not identified. It is not used on the slides.
