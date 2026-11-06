# STATE as of 2026-11-06 (W07 planning; after Nov 2 Greg + Tom/Yixuan meetings)
## Current formulation
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED status, commitments, future needs hidden (HELD observable). Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
## Verified findings (W06; synthetic, not real-user evidence)
- [verified] Exp W v2 (G=60, 500 matched seeds x 3 regimes x 3 G x 7 policies = 31,500 runs, not independent households): Wait60 SR 94.1/84.5/84.0% (R0/R1/R2) vs privileged release-aware 99.9/99.7/99.8%; Wait60 zero ordinary MISS, loss = PREEMPTED 270/743/773
- [verified] Silent releases >60min after put-down 25.4% -> 71.9/69.7%; Wait60 access failures/household 3.19/5.79/5.04
- [verified] PublicGap75 SR 60.4/22.9/30.7% < Wait60; one weak rule, does not prove no public signal
- [verified] Pure Agent 100-case single-decision probe (gpt-6.1-sol): 98 valid, 2 RateLimit; 53 MOVE (47 RELEASED->theta, 5 PARKED, 1 RELEASED->wrong), 45 WAIT; cost $1.3633
- [verified] x0=theta (initial.locations=theta) is a WHERE shortcut: Initial-Timeout60 == OracleWhere-Timeout60 (94.4%)
- [interpretation] W05 fixed-timer strength (~94%) came from timer anchored at put-down + many early silent releases, not solved WHEN; Agent 98 valid != success (action labels, not episode outcomes)
- [hypothesis] Public history carries calibrated info on future use enabling better-than-fixed-wait intervention (untested); capacity conflict (1 MOVE/step) is minor (untested)
- [Greg, opinion] pick-and-place cost gains small (~4-5%); richer object/env state gave 15-25% in his own work
## W07 direction (PROPOSED unless noted)
- [verified] Folder = W07_2026-11-09_from-tidying-to-helping (4c32877); meeting date 11-09 ASSUMED. Ruby approved docs/plan.md as WORKING plan only; metric, experiments, architecture, direction NOT approved. SOP v2.0 (CONTEXT/WORKFLOW.md) approved for workflow mechanics only
- [proposed] Reframe: is an intervention helpful for the resident (candidate Additional Human Effort, NOT approved)? D1 direction note (Kitchen scenario) -> D2a problem validity, then D2b public-history vs fixed-wait test -> D3 KinDER/TAMP read-only audit (E0-A) first
- [proposed] Monday ~6 slides; tiers Minimum (design + audit) / Good / Strong / Stretch; no invented results
## Open questions
- One interpretable cost metric (Greg) vs 4-vector? Preference = single place vs multimodal / reach-cost?
- Compelling scenario/video; non-home data (hospital/restaurant/warehouse)? Greg/Ridwan collaboration scope
- [settled, Ruby 2026-11-06] Tom/Yixuan Nov 2 feedback of record = weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md; no separate transcript expected, do not re-ask. Tom: build a real robot that puts objects away WHEN+WHERE a human wants, learned from limited observation/interaction; shift focus to engineering + robot-realistic sim; imagine the most compelling real user study and make it 'real'. Yixuan: Shelf3D in PrplLab3D; study KinDER bilevel TAMP; remove privileged object-centric input (wrist/base partial views, base rotate pi, TiPToP map); replace TAMP solver only if it is the bottleneck
## Blockers
- pro6000 under maintenance (2026-11-06); server-only commits ebf0709f, 64263de8 missing locally -> final baseline scripts, frozen Pure Agent dataset, Exp W resolved configs/scripts/csvs missing (no exact rerun)
- Workspace-maintenance audit (code backup + SOP commands) READY_FOR_SPEC, not run; /start pulls before checking dirty tree
## Next steps
- Needs approved bounded spec first: E0-A audit, D2 experiment, any paid Pure Agent run
- D1 writing; look at non-home datasets (Greg to follow up with Beth Phillips, Sam)
## Latest pointers
- W07 plan: weeks/W07_2026-11-09_from-tidying-to-helping/docs/plan.md; Greg summary: same folder docs/2026-11-06_Greg_meeting_summary.md
- W06 claims/evidence: weeks/W06_2026-11-02_collaboration-presentation/docs/ (Homeostasis_Nov2_Slide_Claims_FROZEN.md, C0R_LATEST_STATE.md); Exp W in W06 experiments/Experiment W/
- Code: origin/feat/pure-agent-step2 @ 7cd22a4; origin/experiment-w @ d751a9c. Local clone: code/homeostasis-at-home-backup (+ C2_worktree, W_worktree)
