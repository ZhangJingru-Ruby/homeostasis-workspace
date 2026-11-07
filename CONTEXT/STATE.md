# STATE as of 2026-11-07 (end of session: W07 E0-A engineering audit; no scientific change)

## Current formulation
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED, commitments, future needs hidden (HELD observable). Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md

## Verified findings (W06; synthetic, not real-user evidence)
- [verified] Exp W v2 (G=60, 500 matched seeds x 3 regimes x 3 G x 7 policies): Wait60 SR 94.1/84.5/84.0% vs privileged release-aware 99.9/99.7/99.8%; loss = PREEMPTED 270/743/773
- [verified] Silent releases >60min 25.4% -> 71.9/69.7%; PublicGap75 SR 60.4/22.9/30.7% < Wait60 (one weak rule, not proof of no public signal)
- [verified] Pure Agent 100-case probe: 98 valid, 53 MOVE, 45 WAIT, $1.3633; x0=theta is a WHERE shortcut (Initial-Timeout60 == OracleWhere-Timeout60)
- [hypothesis] Public history carries calibrated info on future use enabling better-than-fixed-wait intervention (untested)

## W07 direction (PROPOSED unless noted)
- [verified] Folder W07_2026-11-09_from-tidying-to-helping; meeting 11-09 ASSUMED. docs/plan.md approved as WORKING plan only; AHE metric, experiments, architecture, direction NOT approved
- [proposed] D1 direction note (Kitchen) -> D2a problem validity -> D2b public-history vs fixed-wait; Monday ~6 slides, no invented results

## E0-A audit (2026-11-07, static read only, nothing executed)
- [verified] kinder 3f57bb6 = env library, no planner. kinder-baselines 0c13d8b has bilevel baselines for KinematicShelf3D-o1 and PrplLab3D-o1; search is external bilevel_planning 0.1.4 (PyPI sdist, no SHA): A* + pyperplan hFF
- [verified] SESAME = fully-observed, deterministic, goal = positive atoms; no belief/human/preference model; planner input = privileged ObjectCentricState; no camera->state path anywhere
- [verified] Base rotation OK at env level, skills cap +-45 deg; place skills sample small offsets only
- [hypothesis] WHERE is not a decision variable in the planner; Yixuan step (b) = b1 (perception into unchanged planner) or b2 (uncertainty into decisions), unresolved

## Open questions (9 items for Chat: weeks/W07_*/docs/2026-11-07_chat_handoff.md)
- b1 vs b2; where the WHEN/WHERE layer lives; 4-vector vs one cost metric; Kitchen vs Entryway
- homeostasis-env-support PR timing; ../kindergarden path fix; local env build; agenticgentamp (not yet triggered)

## Blockers
- pro6000 unreachable (10.249.9.193:22 timeout); server-only commits ebf0709f, 64263de8 missing -> exact Exp W rerun impossible (34 W outputs only in _code_bundles tarball)
- Mac has no sim stack (python 3.9.6; uv + cpython 3.11 available); at-home uv.lock points to ../kindergarden (does not exist) and pins 0.2.4

## Next steps
- Chat decides handoff items; D1 writing; D2 execution, env build, paid Agent run need approved /spec + go

## Latest pointers
- W07: weeks/W07_2026-11-09_from-tidying-to-helping/docs/ (plan.md, 2026-11-07_E0A_audit_results.md, 2026-11-07_TODO_Chat_Claude.md, 2026-11-07_chat_handoff.md)
- Code: at-home main e68754b; kinder fork main 23001d4 (+ homeostasis-env-support ba37c7f); new shallow clones in code/: kinder-upstream, kinder-baselines, bilevel-planning-src
