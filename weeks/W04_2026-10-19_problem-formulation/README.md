# W04 · 2026-10-19 · problem formulation (first full draft)
**Goal:** formal object-centric formulation; toy implementation + dumb baselines. (Gap since W03 = IROS/travel; A4 doc cites "Oct 16 agreed formulation".)
**Done:**
- Dropped activity-state modelling; object-centric HELD/PARKED/RELEASED (hidden WHEN = still occupied?); household H, theta, legal placements, WAIT/MOVE per 15 min, obs phase then intervention phase
- 5 failure modes (neglect, disruption/access failure, misplacement, over-intervention, invalid); 4 metrics: timely SR, accumulated mess, access failures, moves
- Toy (3 placements, 40 days, 30-min window): NoOp SR 0; Random ~50% SR but big mess + many access failures -> SR alone insufficient
- Repo audit doc 1016_repositorty_audit.md (60KB, not read in detail)
**Meeting feedback (Tom/Yixuan):**
- Good problem, "nice contribution"; could be a paper on problem + agent results
- Object priority (likely-used-soon first) = sign of good formulation
- Simplify: drop derivable parts/implementation details; state assumptions more formally
- Location memory should be variable size (Yixuan?); Step 2.5 = feed history to agent, see which metrics it wins/loses
**Outcome / decisions:** next = Pure Object + Privileged Oracle, Pure Agent (step 2.5), KinDER integration. Visa/VSRC start delayed (logistics).
**Key files:** meeting/2026-10-19_meeting.txt; docs/1016_repositorty_audit.md; experiments/problem_formulation_01
