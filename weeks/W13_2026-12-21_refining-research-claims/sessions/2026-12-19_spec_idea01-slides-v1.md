# W13 | Idea 01 slide production handoff | v1.0 | 2026-12-19
Status: APPROVED presentation scope; proposed scientific claim. Owner: Ruby.
## Goal and setup
Produce a standalone, editable four-logical-slide English PowerPoint module for the planned 21 December advisor meeting, ready to merge into the W13 deck. First inspect git status, safely synchronize main, read CONTEXT/WORKFLOW.md, STATE.md, MENTOR_LENS.md, the adjacent research checkpoint, and W12 README/source register. Follow installed ruby-research-slides v0.3.1 and its review gates; use the approved W12 visual language and source deck as style reference, not a new theme. Do not assume all visual decisions from W12 apply to W13: Ruby has approved a simple book-example schematic for this module. Do not bypass skill review gates or overwrite W12.
## Canonical workspace alignment
Work/Claude Code owns canonical maintenance. Verify the week date/cadence and existing local changes; use weeks/W13_2026-12-21_refining-research-claims unless a conflicting existing W13 directory requires reconciliation. Create/update W13 README (<=15 lines), CONTEXT/STATE.md (<=40 lines), TIMELINE and DECISIONS per SOP. Record only Ruby's approval of the presentation framing and scope, not approval of a scientific result or replacement formulation. Link checkpoint and this spec. Preserve W11/W12 records and all unresolved evidence. Record date as planned/assumed if not confirmed. No destructive git operations.
## Frozen narrative and slide content
**Slide 1 | Existing Work**
Title: Maintain the Home, Not Just the Next Task.
Two balanced columns:
- Proactive Assistance (Patel & Chernova, 2026): V_goal(xi) = sum_{g_t in G_c} v(g_t,s_t,h_t). Help humans achieve valuable goals.
- Anticipatory Planning (Dhakal et al., 2023–2026): C_ant(s) = sum_tau P(tau) V*_tau(s). Reduce expected future task costs.
Bottom question: What if the environment itself is something the human values?
Notes: Eq. 2 and 5–6 in Patel; Dhakal 2023 Eq. 3–4 and AntTAMP §3.2. Distinguish instantiated objective from general representational capacity; both lines already support timing, preparation and tidying in appropriate settings.

**Slide 2 | Motivating Example**
Title: The Book Nobody Plans to Put Away.
One shared room schematic in three matched panels (dining table, sideboard, bookshelf, same book). Reading finished; no future need for book within horizon; no predicted human book relocation; later robot table-setting task; sideboard cheaper; shelf preferred. GAP-style → leave it (until relevant goal); task-cost preparation → sideboard (if worthwhile); Homeostasis → bookshelf (if state benefit justifies cost). Labels concise. These are illustrative decisions, not measured algorithm outputs.
Bottom: A desirable state need not correspond to an upcoming task.
Progressive reveals (native shapes, Morph if compatible with established workflow; extra physical slides allowed only for these reveals): cancel future task → maintenance can still matter; different household, same task/search costs → WHERE changes; unfinished reading → WHEN changes, WAIT may be appropriate.
Notes: resident knows location or search costs held equal; no future retrieval within horizon; all moves feasible; no implied universal rankings. Include early vs late restoration thought experiment in notes (identical realized goal values, action costs, final state; 14:00 vs 21:00 gives seven additional hours of exposure). Finite horizon does not establish intrinsic preference in real households.

**Slide 3 | What We Do**
Title: From Goal Achievement to State Maintenance.
Show original objective E[Delta V_goal - Delta C] and the added component V_state(xi;theta)=-(1/T) integral_0^T D_theta(s_t,z_t) dt.
Show minimal D_theta(s_t,z_t)=(1/|O|) sum_o q_t(o) 1[ell_t(o) not in Theta_theta(o)], with WHEN and WHERE underbraces. WHERE: Which arrangements are desirable? WHEN: When are these arrangements desirable?
Notes: theta household preference, z latent commitments, q applicability not a hard action veto; task-related search/retrieval/recovery belongs in cost, not D. Report two objectives separately; counterfactual Delta V_state = V_state(xi^pi)-V_state(xi'). Our narrower canonical outcomes Delta E_H and M_h remain unchanged. No scalar, weights or epsilon constraint approved. Do not imply the two metrics are exactly Patel's net benefit.

**Slide 4 | Type of Claim**
Title: Maintain the Home, Not Just the Next Task.
Type 2 · Problem variation + proposed improved approach.
Problem variation: Persistent, personalized, activity-conditioned household-state value.
Limitation: Task-driven assistance can overlook valuable maintenance actions, even with accurate task predictions.
Proposed approach: Joint reasoning about task benefits and desirable household states.
Closing: Learn what the human wants to do, and what the human wants their home to be like.
Notes: hypothesis, not verified; explicit maintenance candidates alongside GAP task candidates are one possible instantiation, not chosen algorithm. Strong alternatives are recurring/time-sensitive tidying goals and task-cost planner with human search cost. Test matched task predictions, legal action space and costs; state-value/preferences independently evaluated. No guaranteed Pareto dominance or monotonicity. A time-sensitive maintenance goal could encode the proposed objective.
## Production and acceptance
- Use editable native shapes/text/equations where feasible; no stock decorative imagery. Maintain W12 density, typography, margins and hierarchy; keep the book schematic clean and consistent. Use established skill minimum font and QA rules.
- Four logical slides, plus only justified Morph reveal duplicates. English slide text and notes. Avoid a separate cover or full weekly deck. References in notes and concise visible citations as appropriate.
- Save module under W13/slides/ with unambiguous Idea01 filename; include storyboard, source register or anchored notes, build scripts/manifest and QA report according to skill. Render every slide, inspect legibility, equation accuracy, clipping/overlap and visual continuity; report physical slide count and any unverified PowerPoint/Mac/Morph behavior. Do not claim those checks passed unless actually performed.
- Mentor Lens: provenance [paper text vs interpretation vs proposed example], general case [scope to selected instantiations], causal validity [illustrative, not experiment], physical explanation [same goals, different state occupancy]. Flag deviations rather than silently changing content.
- No simulation, new paper search unless needed to verify an exact citation, code changes to Homeostasis, paid requests, or work on information acquisition/other-agent-human ideas. No new canonical formulation. Follow SOP for staging only intended files, commit/push and report verified SHA; stop on conflicts or unresolved gates.
## Source anchors
Adjacent research checkpoint; Patel & Chernova arXiv:2609.28910 §II-A, III-A, V, Appendix IV-B; Dhakal et al. arXiv:2305.04692 §III-B Eq. 3–4; arXiv:2407.13694 §3.2; W07 MEDOC §2; W12 source register. Ruby's approved W13 HQ discussion supersedes v0.2 proposals for optimization, weights, dominance and moderators.
