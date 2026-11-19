# Phase B — Guarded-descent release (GDR) · REPORT · 2026-11-19 · prpl-ws-0
Spec `../../../sessions/2026-11-19_spec_final-sprint.md` (Phase B + amendment v1.1). Code: homeostasis `w09-final` — `planning/place_refinement.py`, `pipeline/episode.py::guarded_descent_release`, configs `experiments/w09/f_phaseB_configs.py`, analysis `f_phaseB_check.py`, figure `f_viz_phaseB.py`. Run code SHA in `CODE_SHA`. $0, CPU. Configs frozen and pushed before the dev run (workspace `7adcc4f`; sha256 dev `2ff9a256…`, held-out `5d84b790…`).

## What GDR is (and is not)
- Controller-level, closed loop on the robot's **own** state: the plan runs unchanged; if a planned open leaves `robot.grasp_active` = 1, GDR stops following the plan and repeats {EE −4 mm in world z, open} until KinDER accepts the release or 40 mm of descent are used. A descent step whose achieved joints ≠ commanded (KinDER reverted it) ends GDR without pushing further.
- Descent IK: an independent robot-only URDF (same TidyBot+Kinova model), driven by base pose + joints; numerical-Jacobian damped LS, IK error ≤ 0.011 mm. Nothing reads object or shelf state.
- **Label: geometric approximation of a contact-triggered release.** KinDER's support predicate (≤ 5 mm) is the "contact" signal. On hardware a release is never "refused", so the analogue is an F/T or tactile contact trigger, **not** gripper status. KinDER's 5 mm rule, collision checking and goal are unchanged.
- GDR3 additionally raises the planned place height by 3 mm (D1 + raise runtime patch) so that −Δz errors become +side errors that GDR can absorb.

## Amendment v1.1 (before any evaluation)
- [verified] Pre-registered GDR5 (raise 5 mm) found **no plan** on all smoke cells. Diagnosis: raise 3 / 4 / 4.6 mm → gap 3.435 / 4.432 / no plan.
- **The KinDER bilevel planner simulates the release with the same 5 mm rule**, so any planner-side raise is capped at 5 − g0 ≈ 4.55 mm. Amended to GDR3. Smoke and diagnostic runs are kept (`smoke/`, `diag_raise/`).

## Results [verified]
**Dev** (seeds 0–2; `results_dev.json`; 108 episodes):
- R1 privileged belief cells: the pre-registered window predictions match **81/81**.
- Cell by cell:
  - ctrl, z+3, hx+3: clean in all arms.
  - z+6, z+10, z+20: BASE 0/3 (release refused), GDR0 and GDR3 3/3.
  - z−2, hx−2: BASE and GDR0 0/3 (collision masked by revert), GDR3 3/3.
  - z−4: 0/3 in all arms (GDR3 boundary −3.45 mm, as predicted).
- R2 perceived:
  - σ 0: 3/3 in all arms.
  - σ 1 mm: BASE 1/3, GDR 3/3.
  - σ 2 mm: BASE 0/3, GDR 2/3. The remaining failure is `floor_penetration_proxy`: the KinDER **pick** drives a fingertip AABB to −17.5 mm. The same plan is used in BASE, where `release_refused` masks it.
- GDR0 plan sha == BASE: **36/36**.

**Held-out** (E3 configs, seeds 10–19, frozen, run once; `results_heldout.json`; 210 episodes):
| depth noise | BASE strict | GDR0 strict | GDR3 strict | official (B / G0 / G3) |
|---|---|---|---|---|
| 0 | 10/10 | 10/10 | 10/10 | 10 / 10 / 10 |
| iid 1 mm | 11/20 | **19/20** | **20/20** | 11 / 19 / 20 |
| iid 2 mm | 4/20 | **20/20** | **20/20** | 4 / 20 / 20 |
| iid 5 mm | 5/20 | **16/20** | **16/20** | 5 / 20 / 20 |
| total | **30/70** | **65/70** | **66/70** | 30 / 69 / 70 |
- BASE reproduces E3 exactly: plan sha 70/70, outcome 70/70. GDR0 plan sha == BASE 70/70.
- Remaining failures:
  - **8 = pick-phase collision reverts at σ = 5 mm** (steps 53–59, before any release; seeds 10 and 17, both noise draws). Outside GDR's scope; same plan as BASE.
  - **1 = GDR0 σ 1 mm seed 13 n0, `descent_blocked`**: the first 4 mm descent was reverted at a 5.5 mm gap. [interpretation] Hand geometry (fingertips below the stood-up book, off-centre grasp) touches the board before the book is within 5 mm. GDR stops rather than pushing. The same episode is clean under GDR3 (different plan).
- Cost:
  - GDR triggered 40/70 (GDR0) and 70/70 (GDR3, because the raise puts every perceived episode above 5 mm).
  - Median descent 4 mm, max 16 / 20 mm; +2 env steps per descent.
- Released gaps (strict episodes): BASE median 3.98 mm, max **4.97** mm (a 0.03 mm margin); GDR0 median 3.40; GDR3 median 2.98, range 1.09–4.89 mm.
- Figure: `../viz/V9-B1_gdr_vs_base.png`.

## Interpretation
- [interpretation] The release failures in E1/E3 are not a perception-accuracy problem the planner must live with. They come from **open-loop placement to an absolute height** combined with a 5 mm acceptance band. Closing the loop on the robot's own grasp state removes the + side entirely (window +4.5 mm → +44 mm). A 3 mm planned raise moves the − side from 0 to −3.45 mm.
- [interpretation] Remaining fragility moves **upstream to the pick**: σ = 5 mm grasp collisions, and floor proximity of the KinDER top-down grasp (R2 σ 2 mm: fingertip AABB −17.5 mm; every P3 R2 run −0.7…−1.5 mm). KinDER cannot see either, because it has no floor body.
- [hypothesis] On hardware, a contact-triggered release with an F/T threshold would behave like GDR with Δ → 0 (gap ≈ 0). GDR's 1–5 mm drop is a KinDER-convention artefact.

## Caveats
- KinDER kinematic conventions. "Refused release" is a simulator signal.
- Single shelf configuration; one object.
- Held-out 1–2 noise draws per seed. The iid noise model is not calibrated.
- GDR parameters were set from the 5 mm rule (not tuned). The raise was amended once, before evaluation, for the planner-feasibility reason above.
