# Session 2026-12-01 (EST, late) — G1 vertical slice: spec + execution | Work (VS Code)
**Goal:** turn the ChatGPT G0 review (conditional PASS → G1) into `/spec g1-vertical-slice` and execute it after Ruby's "go".
**Discussed:** review recommendations pasted by Ruby: keep placement and full-MOVE strict (no redefinition); o2 primary, L4 initial, L3 flagged; defer shelf-sourced Pick and layer→layer; 5-module resident, S-Finish / S-Pause first; reactions from actual state, never correctness labels; persistent turn-based scheduler; fixed-pose observation (non-detection ≠ absence); public-history WAIT/MOVE on the real executor; completion semantics; $0.
**Decided (Ruby):** spec v1.0 approved unchanged ("go") → `sessions/2026-12-01_spec_g1-vertical-slice.md`.
**Executor choices (not Ruby decisions):** code in `code/homeostasis/experiments/w11/g1/` (src/ untouched); K = 2 poses; object writes via pybullet `set_pose` of the named cube only (KinDER `set_state` re-writes the robot and every cube from float32 values; caught by the guard); viz-only witness camera for GIFs.
**Produced:**
- code `w11-human-loop` commits `548a68e`, `20dd6c8`, `d6c65dd` (pushed);
- `experiments/G1/{REPORT.md, BOUNDARIES.md, SHAS.md, obs_poses/, f1/, persistence/, g0_completion_reannotation.json, rollouts/, regression/, viz/}`;
- V-G1c = `rollouts/{S-Pause-away,S-Finish}_Immediate_s0/loop.gif`.

**Results** [verified; T2: decision visibility_filtered, MOVE planning privileged; dev seeds 0–2; $0]:
- `plan_exhausted` = normal completion (G0 30/30 executed MOVEs `plan_completed`). Completion ≠ success: placement fails 2/30, full-MOVE fails 26/30.
- F1 DESK_FLOOR→L4 12/12. 2 poses at 0.43 s per observation (vs 25 s D6r2); AWAY 0 px. Persistence after env `terminated` 6/6.
- 30 rollouts: 0 errors, intentions matched, leakage 0, robot-side writes 0; 19/19 MOVEs completed + placement + full-MOVE.
- MOVE after release → cleanup unneeded (3/3). MOVE while parked → access failure + search + retrieval (9/9).
- W09 S1 15/15 and G0 34/34 identical; pytest 198/198.

**Confounders:** [confounder] dev seeds all drew c = 2, p = 4 (History-v0 = Never in S-Finish / S-Pause-visible) · [interpretation] a helpful MOVE saves the transport, not the trip · [confounder] in S-Pause-visible, visible ⇔ committed is a design cue · [missing evidence] sensor-grounded detection, belief-based planning scene, θ ≠ WHERE, collision model, held-out seeds.
**Mentor Lens:** 1 CONCERN · 2 PASS · 3 CONCERN (planning privileged, scoped) · 4 PASS · 5 PASS · 6 PASS for the mechanism, CONCERN for policy comparison · 7 PASS · 8 PASS · no BLOCKER.
**Failure-mode coverage:**
- Handled: planning failure (logged, rollout continues), MOVE from an observation pose, post-termination continuation, unintended state writes (guard).
- Detected only: retreat collision (L3).
- Unsupported: shelf-sourced Pick, layer→layer, human-robot collision, sensor-grounded human observation.

**Open / next (Ruby):** (1) effort metric, transport vs trip; (2) E0 seeds, widen or stratify c / p; (3) S-Finish-linger and a θ ≠ L4 resident; (4) A5 detector route and paid-API cap. Then `/spec e0-validity`.
