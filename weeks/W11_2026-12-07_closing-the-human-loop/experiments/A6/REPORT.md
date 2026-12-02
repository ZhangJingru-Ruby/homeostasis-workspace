# A6 REPORT — stale belief + pre-execution glance | 2026-12-02 07:52–08:20 EST | overnight delegation, $0
Spec `sessions/2026-12-02_spec_a6-stale-belief.md`. Code `homeostasis w11-integration` `d5dd2fb` (runs) → viz `a6_viz.py`: `experiments/w11/a6/{tracker.py, sched_observer.py, run_a6.py, analyze_a6.py, a6_viz.py}`, plus additive E0-runner hooks (`vf_sched`, `pre_move_hook`, harness guard). Runs `runs/` (124, 0 errors, 252 s); results `a6_results.json`; figure `viz/V5_A6_stale_belief_glance.png`.
**Tier.** Objects vf (privileged gating, privileged identity); **one pose per tick**, alternating S2-6 (DESK, DESK_FLOOR) / S2-1 (SHELF_SIDE, L3, L4), per-pose coverage declared from the G1 calibration; tracker reads public history only; MOVE planning privileged. 31 H0 dev cases, env seed 0, Unaware.
## Results [verified]
| Policy | MOVE decisions | on stale belief | glances | cancelled (object really gone) | executed (full-MOVE) | harness-blocked stale executions |
|---|---|---|---|---|---|---|
| BeliefDwell2 + glance | 46 | 46 | 46 | **7** | 39 (39) | 0 |
| BeliefDwell2, no glance | 46 | 46 | 0 | 0 | 39 (39) | **7** |
| BeliefDwell3 ± glance | 25 | 0 (all fresh) | 0 | 0 | 25 (25) | 0 |
- All 7 contradictions occurred at tick 5, the first S2-1 tick after cube1 was first seen on DESK_FLOOR. In each, the resident had just taken the cube (Pause p1 resume ×4 cases, linger c2 / S-Finish c2 cleanup pickup ×3). Glance precision on contradictions: 7/7 real.
- Outcome vectors with and without the glance are identical, because the harness guard blocks the stale executions. The glance's measurable value is avoiding 7 attempts to grasp an empty spot next to the resident (not simulated as a failure). Its cost is 46 extra local looks (one per stale decision).
- Budget vs full 2-pose observation (E1 dev C2, same 31 cases): BeliefDwell2 AF 12 / Mess 39 / searches 39 vs C2 AF 16 / Mess 27 / searches 46. The budgeted robot acts later (dwell counts from first sighting), so it moves along the trade-off front. **Not a like-for-like policy comparison.**
- Leakage: history problems 0, robot-side writes 0; the glance is merged into the tick's single history entry (schema unchanged).
## Interpretation and limits
- [interpretation] Staleness is created by the interaction between a policy's timing and the observation schedule (k = 3 never acts on a stale belief), not by the tracker alone.
- [interpretation] Verification answers "is it still there?", not "is the resident done with it?". Verified MOVEs still produced 12 access failures on PARKED objects. Belief verification is necessary, not sufficient.
- **Limits:** identity = vf (privileged; A4 not integrated); the tracker ignores the robot's own MOVE report (transient `unknown` after its own MOVE); replan = reconsider next tick (no new planner); the no-glance failure is counted, not simulated.
**Failure-mode coverage.** Implemented: stale-belief detection + cancel on "object moved", dest-occupied cancel (not exercised). Detected-only: none. Unsupported: object moved within the same tick after the glance; identity confusion (privileged identity).
**Mentor Lens.** 1 **CONCERN** (one moving object, two poses, deterministic resident) · 2 **PASS** (public history only; harness guard labelled) · 3 **NA** · 4 **PASS** (mechanism: belief + local verification; the A6 claim is scoped to location staleness) · 5 **PASS** (one local look instead of a rescan) · 6 **PASS** (matched intentions; glance/no-glance ablation) · 7 **PASS** · 8 **PASS** ("before moving something it has not seen this tick, the robot looks once and cancels if it is gone"). No BLOCKER for the scoped claim.
