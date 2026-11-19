# W09 final engineering sprint — REPORT & handoff · 2026-11-19 (01:04–03:10 EST) · prpl-ws-0
Status: **EVIDENCE_READY** (executor's receipt; scientific review and any direction decision are Ruby's).
Spec + amendments v1.1–v1.5 + FREEZE: `../../sessions/2026-11-19_spec_final-sprint.md`. Decision/progress log: `EXEC_LOG.md`. Phase reports: `A_contract/CONTRACT.md`, `B_place/REPORT.md`, `C_cutamp/REPORT.md`, `D_compare/REPORT.md`. Figures: `viz/INDEX.md`.

## A. Highest milestone: **Level 4 at the stated scope**
Matched same-robot comparison on **perceived** state:
- same TidyBot + Kinova, same KinDER Shelf3D env, same layer-2 task;
- same P2c perceived scenes (held-out seeds 10–19), same MC-v1 evaluator.

Scope qualifiers that must travel with the claim:
- **hybrid**: cuTAMP plans the Kinova-local manipulation only; navigation is shared KinDER, with base poses from KinDER's plan;
- **one shelf** (n_eff = 1), n = 10 scenes per cell;
- idealized depth; cached detections.

| level | status | evidence |
|---|---|---|
| 1 cuTAMP Kinova pick/carry | ✓ (S2, 11-18) | `../S2/g3/REPORT.md` |
| 2 cuTAMP Kinova shelf placement, privileged | ✓ | dev seed 0 `C_cutamp/dev_seed0_R1_c1` strict (gap 3.30 mm); held-out D1: H-sym 7/10 (cuTAMP-only release), H-nat+GDR0 9/10 |
| 3 matched privileged comparison | ✓ | D1: K 10/10, H-sym 7/10, H-nat 0/10, H-nat+GDR0 9/10 |
| 4 matched perceived comparison | ✓ (scope above) | D2: K 10/10, H-sym 1/10, H-nat 0/10, H-nat+GDR0 10/10 |

## B. Placement integrity
- **MC-v1 contract** (`A_contract/CONTRACT.md`, V9-0): evaluator-only and planner-agnostic. Fields: grasp, carry, release, on-target-layer (geometric support proxy), penetration, arm-floor proxy, reverts, strict_clean; official success kept separately.
  - Tests 15/15; E1 documented cases reproduced; P3 regression 65/65 byte-identical.
- **Validated improvement, GDR** (`B_place/REPORT.md`, V9-B1): guarded-descent release closed on the robot's own grasp state.
  - Held-out strict_clean (E3 configs): **30/70 → 65/70 (GDR0) / 66/70 (GDR3)**; BASE = E3 exactly.
  - Dev predictions 81/81.
  - Residual failures are upstream: 8 pick-phase collisions at σ = 5 mm, 1 hand-before-book contact.
  - Labelled as a kinematic-sim proxy of contact-triggered release.

## C. Quantitative evidence (D, held-out seeds 10–19; `D_compare/REPORT.md`, V9-A, V9-C)
- **Plans and grasps:** plan found 20/20 and grasp 20/20 for both planners.
- **Strict clean (D1 / D2):** K 10/10 / 10/10; H-nat+GDR0 9/10 / 10/10; H-sym 7/10 / 1/10; H-nat 0/10 / 0/10.
- **Planning, median wall:** K 0.6 s; H 15–17 s (includes cuTAMP's default warm-up).
- **Execution length:** K 185 steps; H ≈ 510 steps.
- **K's margin under perception:** K perceived release gaps 2.6–4.4 mm, i.e. 0.6–2.4 mm from the release limit.
- Every failure is categorised per seed in `eval/results.json` (`rows`).

## D. Visualization
- V9-0 contract schematic; V9-B1 GDR vs BASE; V9-A planner comparison; V9-C placement anatomy.
- **V9-B real paired execution GIF** (held-out seed 10, perceived, K / H-nat / H-nat+GDR0) with MP4 masters.
- See `viz/INDEX.md` (paths, seeds, SHAs, readiness).

## E. Insights
**[verified]**
- KinDER's official success accepts releases near any shelf face, and silently reverted collisions. MC-v1 separates these:
  - E1 s−10: official success, 30 mm off the board;
  - z−3: official success with masked collisions.
- The KinDER bilevel planner simulates the 5 mm release rule internally, so a planner-side place raise is capped at 4.55 mm (GDR5 → no plan).
- cuTAMP's cube collision spheres protrude 5.0 mm below the true box. Its placements therefore sit 5–9 mm above the support, and KinDER refuses the release.
  - Executed pose = planned pose (0.001 mm).
  - This is S2's F6, explained.
- cuTAMP's default `placement_check="aabb"` cannot represent a board rotated 90° in the arm frame (two-corner AABB, upstream TODO). `"obb"` works.
- cuTAMP's 4-DoF upright placement plus a top-down grasp cannot insert into the 241 mm enclosed layer:
  - pitched grasps ≥ 45° fit at the shelf but are not reachable at the floor;
  - declaring the book's resting frame as standing (which KinDER's skill hard-codes) solves it.
- cuTAMP needs a collision-free initial scene. A perceived cube 4 mm into the floor made every pick fail.
- Motion refinement is unbounded by default (466 s). `max_motion_refine_attempts` caps it.

**[interpretation]**
- **Placement/release semantics, not TAMP search, separated the planners.** Both always found plans.
- Planning margins and release tolerance should be decoupled: removing cuTAMP's margin to fit KinDER's band produced collisions, while an execution-layer contact trigger (GDR) fixed both planners.
- Perception errors act through these margins: the +3.2 mm shelf-z / cube-extent bias consumes most of KinDER's band and pushes cuTAMP further out.

**[hypothesis]**
- On hardware, release by F/T contact would remove the band-fitting problem entirely.
- A pre-warmed persistent cuTAMP solver would cut its latency substantially.

**[missing evidence]**
- Why one cuRobo transfer (D1 seed 12) came within 0.07 mm of the board despite 5 mm padding.
- Robustness across shelf configurations (n_eff = 1), depth noise for the hybrid, real-robot contact.
- A whole-body or independent-navigation cuTAMP.

**Deployment-relevant limitations [verified, proxies]**
- KinDER has no floor body. The R2 KinDER grasp drives the fingertip AABB 0.7–1.5 mm below the floor (−17.5 mm at σ = 2 mm).
- The hybrid's arm AABB reaches −3.7 mm.
- KinDER checks collisions only at step endpoints (tunnelling is unchecked for both planners).

## F. Handoff
- **Gates:** A ✓; B ✓; C1 ✓ (diagnosed; frozen fix = native margins + GDR0); C2 ✓ (standing frame); C3 ✓ (held-start shim + shared nav); C4 ✓; D1 ✓; D2 ✓ (scope-qualified). Not done: none of the spec's gates is open. Out of scope: an independent cuTAMP navigation.
- **Key decisions** (all implementation-level; logged in `EXEC_LOG.md`, none is a Ruby research approval):
  - integration branch;
  - MC-v1 inside KinderProbe;
  - GDR5 → GDR3 (amendment v1.1);
  - OBB placement check;
  - standing object frame;
  - sphere compensation tried, then stopped by the anti-loop rule (v1.3 → v1.5);
  - P1 floor margin 15 mm; refine cap 25;
  - GDR step-cap bug fix;
  - V9-B selection rule declared before the results.
- **Code SHAs:**
  - homeostasis `w09-final`: evaluation frozen at `104d607`; head `55dfc58` (viz only after the freeze).
  - `w09-perception` (`31edf5a`) and `w09-s2-cutamp` (`d30fa12`) untouched.
  - Pinned upstream clean: kindergarden `3f57bb6`, kinder-baselines `0c13d8b`, tiptop `d8f5afd`, cuTAMP `e206ab8`, cuRobo `b5fad1d`.
- **Tests:** pytest **175/175** on `55dfc58` (160 previous + 15 MC-v1). GDR, the cuTAMP shim and the hybrid driver are covered by recorded integration runs, not unit tests.
- **Cost:** **$0 this sprint** (no ledger changed). W09 cumulative = **$5.672** ledgered (P2b $2.512, P2c $0.136, P3 $1.259, E2 $1.765). STATE's "$1.765" covered only the 11-18 run.
- **Highest remaining risk:** every comparison number comes from one shelf configuration with idealized depth, and the hybrid borrows KinDER's base poses. A deck that shows "cuTAMP 10/10" without "+GDR0, hybrid, n_eff = 1" would overstate the result.
- **Recommended next step (for Ruby to decide):**
  - make contact-triggered release (GDR) the default execution layer for both planners;
  - then rerun D on E2's shelf variants and E3's depth noise (both $0 with cached data) to get n_eff > 1, before any planner-superiority statement;
  - in parallel, ask Yixuan whether a persistent cuTAMP solver and an independent base-pose sampler are worth W10 time.
