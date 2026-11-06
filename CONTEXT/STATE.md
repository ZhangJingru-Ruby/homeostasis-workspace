# STATE as of 2026-11-06 (after Nov 2 Greg + Tom/Yixuan meetings)
## Current formulation
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED status, commitments, future needs hidden (HELD observable). 3 difficulties: personalization, temporal uncertainty, intervention tradeoff. Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no scalar. Latest: weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md (full: W05 docs/Problem Formulation...md).
## Verified findings
- [verified] Exp W v2 (G=60, 500 matched seeds x 3 regimes x 3 G x 7 policies = 31,500 runs, not independent households): Wait60 SR 94.1/84.5/84.0% (R0/R1/R2) vs privileged release-aware 99.9/99.7/99.8%
- [verified] Wait60 zero ordinary MISS; loss = PREEMPTED 270/743/773; silent releases >60min after put-down 25.4% -> 71.9/69.7%
- [verified] Wait60 access failures/household 3.19/5.79/5.04 (synthetic)
- [verified] PublicGap75 SR 60.4/22.9/30.7% < Wait60; one weak rule, does not prove no public signal
- [verified] Pure Agent 100-case stratified single-decision probe (gpt-6.1-sol): 98 valid, 2 RateLimit; 53 MOVE (47 RELEASED->theta, 5 PARKED, 1 RELEASED->wrong), 45 WAIT; cost $1.3633
- [verified] x0=theta (config initial.locations="theta") is a WHERE shortcut: Initial-Timeout60 == OracleWhere-Timeout60 (94.4%)
- [interpretation] Fixed-timer strength in W05 (~94%) came from timer anchored at put-down + many early silent releases, not from solved WHEN
- [interpretation] Agent's 98 valid != success; 47/53 are action labels, not episode outcomes; agreement w/ reactive oracle 56/98 not accuracy
- [hypothesis] Public history carries calibrated info on future use/commitment enabling better-than-fixed-wait intervention (untested)
- [hypothesis] Capacity conflict (1 MOVE/step) is minor: >=2 opportunities in 40.6% households but no proven binding miss
- [Greg, opinion] pick-and-place cost gains small (~4-5%); richer object/env state gave 15-25% in his own work
## Open questions
- What single interpretable (cost-based) metric? how to convince reviewer behavior is good yet non-obvious?
- Preference = single resting place vs multimodal / reach-cost based (Greg)? Remembered-placement restore: better or worse?
- Compelling video/scenario (knolling, reach cost, scissors-in-drawer)? real-user or industrial data (hospital/restaurant/warehouse)?
- Greg/Ridwan collaboration scope; anchor thread for joint proposal (Tom asked; no clear answer)
- Tom/Yixuan 22:30 meeting feedback: not in transcript on file (transcript covers Greg part only) - TODO ask Ruby
## Next steps (from Nov 2 feedback)
- Define one primary cost metric; keep others as proxies (Greg)
- Build compelling user-lazy scenario + video; reframe preference as cost/reach-aware
- Public-information-value test on legal histories, held-out households (freeze doc)
- x0 variant (uniform), capacity-conflict analysis, counterfactual Pure Agent eval, bounded sequential agent run (C0-R priorities A-E; need approval)
- Look at non-home datasets/industries; Greg to follow up with Beth Phillips, Ridwan's colleague Sam
## Blockers
- Lab server pro6000 under maintenance as of 2026-11-06
- Server-only git commits ebf0709f (998 manifests) and 64263de8 (31 manifests) not in local backup: final baseline scripts, 4 of 5 chunks, later baseline code missing
- Frozen Pure Agent dataset/plan/cache missing locally -> no paired silent-release audit, no replay
- Exp W missing: resolved configs, W python script, summary/release_outcomes/public_signal csvs (not exact rerun)
## Latest pointers
- Formulation: weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
- Claims/evidence: same folder docs/Homeostasis_Nov2_Slide_Claims_FROZEN.md, ..._Research_Freeze_README.md, C0R_LATEST_STATE.md
- Slides: weeks/W06_2026-11-02_collaboration-presentation/slides/Final_6.3_Deliverables/20261102 - Homeostasis 6.3 - ZJR.pptx
- Exp W: weeks/W06.../experiments/Experiment W/ (WHEN_SUFFICIENCY_REPORT.md, RESULT_TABLES.md)
- Code: origin/feat/pure-agent-step2 @ 7cd22a4; origin/experiment-w @ d751a9c (= W result commit 2e66ec3 + docs). Local clone: code/homeostasis-at-home-backup (+ C2_worktree, W_worktree)
