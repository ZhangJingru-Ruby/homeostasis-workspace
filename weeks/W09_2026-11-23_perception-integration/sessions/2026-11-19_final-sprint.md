# 2026-11-19 · W09 final engineering sprint (Work, Claude Code, autonomous) · EVIDENCE_READY
**Mandate:** Ruby's sprint message 2026-11-19 (explicit go, bounded scope, $10 W09 cap). Spec `2026-11-19_spec_final-sprint.md` (v1 + v1.1–v1.5 + FREEZE). Log `../experiments/F/EXEC_LOG.md`. Handoff `../experiments/F/REPORT.md`.

**Done** (all $0, local)
- **A:** MC-v1 strict manipulation contract (evaluator-only). E1 loopholes reproduced; P3 regression 65/65 byte-identical; P3 re-scored R1 10/10, R2 10/10 strict.
- **B:** guarded-descent release (GDR). Held-out strict 30/70 → 65/70 (GDR0) / 66/70 (GDR3); 81/81 dev predictions. Finding: the KinDER planner simulates the 5 mm rule internally (raise ≤ 4.55 mm).
- **C:** hybrid cuTAMP-Kinova layer-2 placement executed in KinDER (Level 2). Fixes:
  - OBB placement check (aabb bug for rotated boards);
  - standing object frame (enclosed-layer insertion);
  - held-start shim (base relocation);
  - F6 explained (5 mm sphere padding).
- **D:** frozen 5-arm comparison, held-out seeds 10–19, privileged + perceived (Level 4 at hybrid / n_eff = 1 scope). Strict clean:
  - K 10/10 + 10/10;
  - H-nat+GDR0 9/10 + 10/10;
  - H-sym 7/10 + 1/10;
  - H-nat 0 + 0.
- Visuals: V9-0, V9-B1, V9-A, V9-B (real GIF + MP4 masters), V9-C (`../experiments/F/viz/INDEX.md`).

**Problems on the way (kept on record)**
- GDR5 infeasible (amended to GDR3).
- Pitched grasps: no single pitch works at both ends (fix #1 failed).
- F6 compensation: symmetric / bottom-only both fragile ⇒ anti-loop stop; native margins + GDR0.
- v1.2 perceived pick: retract collision (cube believed in the floor) and no motion-refine cap (466 s).
- My bugs: source re-indentation in the raise patch; GDR step cap 500; a hand-typed GIF label (3.47 instead of 4.14 mm); estimated log timestamps (corrected by appended notes).

**For Ruby (decisions, not taken)**
1. Accept "Level 4 at stated scope" wording for the deck (hybrid, shared nav from KinDER's plan, n_eff = 1, idealized depth).
2. Make contact-triggered release (GDR) a default execution layer (W10 option (a) prototype is now evidence-backed in sim).
3. W10: rerun D on E2 shelf variants + E3 noise ($0), and/or perception bias fixes.
4. Whether to report the cuTAMP `approximate_goal_aabb` rotated-surface issue and the `get_world_cfg` in-place bug upstream (outward-facing).
5. Budget: W09 ledgers total $5.672, not $1.765.

**Code:** homeostasis `w09-final` (eval frozen `104d607`, head `55dfc58`), pytest 175/175. `w09-perception`, `w09-s2-cutamp` and the upstream repos are untouched.
