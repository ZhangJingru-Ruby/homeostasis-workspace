# P4 WP5 receipt — longitudinal deployment protocol dep-v1 (7+7 days)
Status EVIDENCE_READY. T1 symbolic (kitchen binding, households v1.1); embodied continuity NOT run (see limits). Deployment seeds 160–163 (dev); day streams derived by SeedSequence, guarded away from 1000–1099.

## Definitions (restored A4 / W06 Experiment W design)
activity instance (one program run) · session/day (own clock, own exogenous schedule: tea 0–15 min + cooking_seq 60–75 min, 4 h measured horizon, 60 s epochs) · deployment (7 observation + 7 execution days, ONE persistent world; S0 once) · independent reset episode (`run_episode` default, kept for regression and matched experiments).
Carried: object arrangement, resident memory + zone, robot HouseholdBelief, IntervalLedger, FeedbackEvidence, the robot's last observation (next session's first observation is differenced against it). Not carried (declared): unfinished commitments; sessions end idle via an unmeasured end-of-day tail.
Observation days: the robot's policy runs, every MOVE is blocked by a guard and counted (no privileged demonstrations).

## Results (`wp5_aggregate.json`): 96 complete deployments = 4 households × {Never, WaitK, BeliefRef} × {memory_first, context_v1} × 4 seeds = 1,344 sessions
- Continuity checks: day k+1 start arrangement == day k end in 96/96; nothing HELD across sessions; end-of-day guard put-downs **0**; observation-phase MOVEs executed **0** (blocked proposals 0–5,484 per cell, all recorded).
- Cross-session consequences occur: e.g. K_AA Never s161 day 10 starts with the bowl left on the prep counter → clear 9.6 s that day; days with carry-over per cell 2–31.
- Robot actions in execution days change later sessions (test `test_robot_actions_change_later_sessions`; matched exogenous shas).
- Reference baselines (not methods): BeliefRef lowers mean execution-phase M_h vs Never (K_AA 0.107 → 0.049, K_BA 0.233 → 0.095) while C_H rises (K_AA 81 → 139 s); WaitK raises both in K_AA/K_BA. Completion identical across robot arms within a household (86–106/112; abandonment exogenous).
- `context_v1` raises Never C_H in B-placement households (K_AB obs days 65 → 132 s): habitual-first START searches pay when objects rest elsewhere.

## Bugs found by the deployment and fixed (all before the reported run)
(1) failed put-downs on a full worktop left objects HELD across sessions → `cooking_seq` (P3 make_room) + `make_room` in tea + counted guard; (2) infeasible profile capacity (3 objects habitual on a 2-slot region) → households v1.1; (3) cross-session feedback provenance (see WP4). These are exactly the failure modes independent reset episodes hide.

## Embodied continuity check (target reached, `wp5_embodied.json`)
One PrplLab3D env (privileged tier, CounterPick) carried through 3 consecutive sessions (0 observation + 3 execution days, cooking_seq, 2 h, ProbeMove spice, dev seed 104): arrangement continuity 3/3; session-start truth poses 140 mm from the S0 slot poses on days 1–2 (physical state NOT reset; the day-0 value 2.6 m is the env's pre-setup floor state); 3/3 MOVEs strict (non-target 0.0 mm, 0 reverts); resident memory and robot belief carried.

## Limits
Embodied check is short (3 sessions, privileged tier, one household); full 7+7 is symbolic. Day schedule declared (2 activities/day); no weekday structure; overnight unobserved.

## Mentor Lens
1 General case CONCERN (one schedule) · 2 Provenance PASS · 4 Mechanism PASS (protocol object, guard, carried state explicit) · 6 Causal validity PASS (matched day shas; guard verified) · 7 Relevance PASS (the learner's data unit is now a household deployment, not a reset episode).
