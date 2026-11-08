# STATE as of 2026-11-08 (end of session: E0-B Shelf3D-o1 smoke test; engineering only, no scientific change)

## Current formulation
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED, commitments, future needs hidden. Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_*/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md

## Verified findings (W06; synthetic, not real-user evidence)
- [verified] Exp W v2: Wait60 SR 94.1/84.5/84.0% vs privileged release-aware 99.9/99.7/99.8%; loss = PREEMPTED 270/743/773
- [verified] Silent releases >60min 25.4% -> 71.9/69.7%; PublicGap75 SR 60.4/22.9/30.7% < Wait60 (one weak rule, not proof of no public signal)
- [verified] Pure Agent 100-case probe: 98 valid, 53 MOVE, 45 WAIT, $1.3633; Initial-Timeout60 == OracleWhere-Timeout60
- [hypothesis] Public history carries calibrated info on future use enabling better-than-fixed-wait intervention (untested)

## E0-A audit (2026-11-07, static read only)
- [verified] kinder 3f57bb6 = env library, no planner; kinder-baselines 0c13d8b has bilevel baselines for KinematicShelf3D-o1 / PrplLab3D-o1; search = bilevel_planning 0.1.4 (A* + pyperplan hFF)
- [verified] SESAME = fully-observed, deterministic, goal = positive atoms; no belief/human/preference model; planner input = privileged ObjectCentricState; no camera->state path
- [hypothesis] WHERE is not a decision variable in the planner; b1 (perception into unchanged planner) vs b2 (uncertainty into decisions) unresolved

## E0-B smoke test (2026-11-08, executed locally)
- [verified] `kinder/KinematicShelf3D-o1-v0` runs end-to-end on this Mac via `~/.venvs/e0b-kinder` (CPython 3.11.15): outcome A, planning 41.6 s/60 s, exec 1.17 s, 210 steps, terminated, 10 frames
- [verified] No source modified; repos clean before/after. Runner needs `kinder.register_all_environments()` before `make`; `AgentFailure` subclasses `BaseException`
- [hypothesis] 41.6 s on 1 object leaves little headroom; treat planning_timeout + scene size as explicit variables before multi-seed. Does NOT bear on b1 vs b2, preferences, or WHEN/WHERE

## W07 direction (PROPOSED unless noted)
- [verified] Folder W07_2026-11-09_from-tidying-to-helping; meeting 11-09 ASSUMED. docs/plan.md approved as WORKING plan only; AHE metric, experiments, architecture, direction NOT approved
- [proposed] D1 direction note (Kitchen) -> D2a problem validity -> D2b public-history vs fixed-wait

## Open questions
- b1 vs b2; where the WHEN/WHERE layer lives; 4-vector vs one cost metric; Kitchen vs Entryway
- `homeostasis-env-support` PR timing: CLOSED for now (Ruby 11-08); branch untouched, 5 commits ahead of fork main

## Blockers
- pro6000 unreachable (10.249.9.193:22); server-only commits ebf0709f, 64263de8 missing. at-home uv.lock points to ../kindergarden (missing) and pins 0.2.4

## Next steps
- Decide whether E0-B suffices as readiness evidence or needs multi-seed / larger-scene runs (new spec)
- D1 writing; D2 execution needs approved /spec + go

## Latest pointers
- W07: weeks/W07_2026-11-09_from-tidying-to-helping/docs/ (plan.md, 2026-11-07_E0A_audit_results.md, 2026-11-07_chat_handoff.md)
- E0-B: weeks/W07_*/experiments/E0B/ + sessions/2026-11-08_{spec,session}_E0B_shelf3d_smoke.md
- Code: at-home main e68754b; kinder fork main 23001d4 (+ homeostasis-env-support ba37c7f)
