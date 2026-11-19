# W09 final sprint — execution decision & progress log (append-only)
Spec: `../../sessions/2026-11-19_spec_final-sprint.md`. Authority: Ruby's sprint message 2026-11-19 (bounded go). Entries are Work's implementation decisions unless marked otherwise; none of them is a Ruby-approved research decision.
Format: time (EST) · evidence · options · choice + why · type (impl / proposed research-arch change) · affected · result · SHA/artifacts · rollback.

## 2026-11-19 01:05 · State reconciliation
- Evidence: workspace `bafa581` clean = origin; `w09-perception@31edf5a`, `w09-s2-cutamp@d30fa12` (both = origin); pinned repos clean (kindergarden `3f57bb6`, kinder-baselines `0c13d8b`, tiptop `d8f5afd`).
- Read: STATE, DECISIONS (recent), ARCHITECTURE, W09 README, plan2.0, E1/E1c/E2/E3/S2 REPORTs, S2 memo, W07 Slack; source of KinDER `base_env.step` (revert, release rule), `shelf3d.goal_reached`, `GroundPlaceController`, cuTAMP samplers / particle init / motion solver / rollout / StablePlacement cost.
- Source facts used for design: (1) KinDER release = held object within 5 mm of ANY shelf link; episode terminates at release; refused open is a no-op. (2) cuTAMP places 4-DoF only (object orientation kept up to yaw), always starts HandEmpty, accepts external grasps (`grasps[obj]["grasps_obj"]`, M2T2 path), per-surface support tolerance `<surface>_support` (default 1 cm, cost = |sphere bottom − surface top|). (3) Robot `finger_state`/`grasp_active` are already public in P3's perceived obs.

## 01:20 · Integration branch
- Options: (a) worktree; (b) new branch in the main checkout. Choice (b) `w09-final` from `w09-perception`, `--no-ff` merge of `w09-s2-cutamp`: the venv's editable install and pytest resolve `code/homeostasis/src`, so a worktree would silently test the wrong tree. Type: impl. Result: clean merge `5c01ed0` (S2 files only); pytest 160/160. Rollback: `git switch w09-perception`.

## 01:40 · Budget reconciliation
- Evidence: W09 ledgers sum $5.672 (P2b gemini 0.5198 + openai 1.9922, P2c 0.1362, P3 held-out 1.2586, E2 1.7650; all rows priced). P0/P1/P2a: no paid calls (P2a OWLv2 local; openai SDK installed, no call).
- Decision: STATE's "$1.765" understates W09 spend against a W09-wide cap; use $5.672 + $0.50 allowance for unlogged calls ⇒ remaining ≤ $3.83. Sprint plan = $0. Type: impl (budget accounting). Flag for Ruby at handoff.

## 02:40 · Phase A — MC-v1 contract (DONE)
- Evidence: KinDER release accepts any shelf link within 5 mm; E1 front-face / collision-masked "successes".
- Options for the evaluator: (a) a new parallel evaluator; (b) extend `KinderProbe`. Choice (b) with a separate top-level `contract` key, because S1's E1-parity check compares the probe's `events` dict for equality. Type: impl.
- Floor proxy first used all robot bodies → constant −1.0 mm (the mobile base's own bottom). Changed to the arm/gripper body only (before any comparison). Broadphase AABBs refreshed with `performCollisionDetection` (a reverted step can leave them at the rejected pose; KinDER's checks use getClosestPoints or refresh themselves).
- Result: tests 15/15; E1 documented cases reproduced; regression 65/65 byte parity; P3 held-out R1 10/10, R2 10/10 strict_clean. New: R2 arm AABB dips 0.7–1.5 mm below the floor on all 13 runs (R1 ≥ +0.15 mm).
- SHA: homeostasis `e6e8c2a`. Artifacts: `A_contract/CONTRACT.md`, `A_contract/{validation,regression}/`, `viz/V9-0_contract.png`. Rollback: revert `e6e8c2a`.

## 03:10 · Phase B — GDR implemented; amendment v1.1 (GDR5 → GDR3)
- Implementation: `planning/place_refinement.py` (GDRParams, DescentIK = independent robot-only URDF, damped-LS numerical Jacobian holding EE orientation/xy; `apply_raise` = D1 + raise compiled from the unmodified method source), `pipeline/episode.py` (`guarded_descent_release`, triggered only when a planned open leaves robot.grasp_active = 1), `EpisodeConfig.place_refinement` (None = off, excluded from config_hash). Type: impl (controller + planner-side place offset; no KinDER rule changed).
- Bug found and fixed in smoke: source extraction re-indented the method (patch target not found) → verified extracted source == inspect.getsource(pristine method).
- Smoke (`B_place/smoke`): GDR0 ctrl sha 8fe33a4f (= P3), z+5 refused→released after 1 descent (gap 1.43 mm, IK err 0.011 mm), z−2 collision as predicted. GDR5: no plan on all cells.
- Diagnosis (`B_place/diag_raise`): the planner simulates the release with the 5 mm rule; raise ≤ 4.55 mm. Options: (a) keep GDR5 and report it infeasible; (b) amend to r = 3 mm before any evaluation. Chose (b) (spec amendment v1.1) and keep (a)'s smoke on record. Type: impl / pre-registration amendment.

## 03:45 · Phase B — results (DONE; GO for "validated improvement")
- Dev 108 episodes: predictions 81/81; GDR0 sha == BASE 36/36. Held-out (frozen configs, run once) 210 episodes: strict_clean BASE 30/70 → GDR0 65/70 → GDR3 66/70; BASE == E3 (sha 70/70, outcome 70/70).
- Residual failures diagnosed: 8 pick-phase reverts at σ 5 mm (same plan as BASE); 1 GDR0 descent_blocked (hand reaches the board before the book is within 5 mm) [interpretation]. Dev floor proxy −17.5 mm traced to the KinDER pick's fingertip (5 steps around the grasp), present in BASE too.
- Decision: GDR3 is the improved placement candidate for any KinDER arm in Phase D, reported **beside** BASE (never replacing it). Type: impl (choice of reported variant); the method itself = proposed engineering change for Ruby (W10 option (a) prototype).
- SHA: homeostasis `13a5d45` (GDR), configs `7adcc4f` (workspace), run `CODE_SHA`. Artifacts: `B_place/{REPORT.md,results_*.json,dev/,heldout/}`, `viz/V9-B1_gdr_vs_base.png`.

## 04:45 · Phase C — design, ref, C2 diagnostic
- Design (impl; see spec C1–C4): hybrid = KinDER nav-1 (K plan's own actions to its pick base A) → cuTAMP P1 pick at A (goal Holding, floor −8 mm in the planner world) → nav-2 = KinDER base motion planner (`run_single_arm_mobile_base_motion_planning`, seed 0, belief-geometry planner sim) to B = K plan's base at its first release attempt → cuTAMP P2 place from a held start (shim patches 4–6) → KinDER executes everything; MC-v1 scores. K's agent exposes only flat actions, so A/B are taken as observed K base poses (not K's skill parameters).
- ref dev seed 0 R1: K strict_clean, 208 steps, 0.60 s planning; A = (−0.236, −0.267, −0.362), B = (1.862, 1.552, π/2); nav-1 = 2 actions.
- C2 diag v0 (`diag_v0_aabb/`): 0 satisfying at all θ; binding constraint `shelf_board_2_in_xy` 0/1024 even at init. Cause [verified from source]: cuTAMP `approximate_goal_aabb` transforms only the two corners of a Cuboid surface (upstream TODO "not axis-aligned"); the board is rotated 90° in the arm frame at B → unsorted bounds → in_xy never satisfiable. Fix = cuTAMP's own config `placement_check="obb"` (no patch). Outward-facing upstream report: NOT filed (needs Ruby).
- C2 diag v1 (`diag/`, synthetic held start at B with q_init): θ 0/15 → 0 satisfying (H-C2a confirmed: top-down cannot insert); θ 30 → 160 satisfying, motion planning 0/160; **θ 45/60/75/90 → motion plans found** (satisfying 324/484/611/61; wall 67/6.8/6.8/6.9 s).
- Decision (impl, decomposition coupling): P1 grasp family = θ ∈ {45, 60, 75, 90}° × both x-sides (8 provided grasps), frozen from this dev diagnostic; documented as a limitation of the 2-sub-problem decomposition (cuTAMP cannot co-optimise the grasp across a base move).

## 05:20 · Phase C — C1–C4 on dev seed 0 (privileged): LEVEL 2 PASS
- Fix #1 (pitched grasps in the lying-book frame) FAILED with new information (`dev_seed0_R1/p1`, `p1/diag_grasp_ik_A.json`): P1 124 satisfying, motion planning 0/124 (approach IK_FAIL). Collision-aware IK at A: θ ≤ 30° feasible, θ ≥ 45° infeasible (one side has grasp IK at 45° but no approach); at B θ ≤ 15° infeasible, 30° fails motion planning. No pitch is feasible at both ends.
- Fix #2 (materially different): object-frame re-parameterisation "S" (book standing, K_from_S = Ry(+90°)), as KinDER's own skill does (re-orients the book in hand). cuTAMP's 4-DoF upright placement then stands the book; a world-top-down pick becomes a horizontal insertion. Geometry unchanged. Type: impl (planner adapter: object resting frame = task spec "stand the book"). Result: place diag at B 6/6 grasps plan; P1 978 satisfying, plan in 6.0 s; stage-1 execution exact (A/B err 0, grasp accepted, 291 steps, 0 stops); P2 565 satisfying, 8.1 s.
- C4 run #1 (`dev_seed0_R1/exec_full`, video): grasp ✓ carry ✓ (standing book inside the layer-2 opening, margin 83.6 mm) 0 reverts, no penetration — **release refused, gap 5.979 mm** (F6).
- C1 diagnosis (`p2_S/diag_place_gap.json`): cuTAMP's cube spheres protrude **5.0 mm** below the box; planned sphere gap 0.98 mm; planned true gap 5.979 = executed 5.979 (execution exact). No support tolerance can fix it (sphere gap ≥ 0 ⇒ true gap ≥ 5.0). S2's 6.1–7.4 mm = the same 5 mm + z_offset.
- C1 fix (impl, adapter): shrink the planner cube's vertical extent by 2 × 5.0 mm (`bottom_comp_mm` = 5.0) so the sphere bottom equals the box bottom. Verified: excess 0.0 mm.
- **C4 run #2 (`dev_seed0_R1_c1`, `f_c_run.py`): MC-v1 strict_clean, gap 3.302 mm (planned = executed), 0 reverts, 498 steps, cuTAMP P1 6.0 s + P2 7.8 s, nav-2 planning 0.75 s.** Residual risk: cuTAMP kinematic tolerance pos_err ≤ 5 mm lets the refined pose differ from the particle (here +0.3 mm above the 3 mm support tolerance).
- SHA homeostasis: see next commit. Rollback: drop `--frame S/--bottom-comp-mm` (defaults reproduce fix #1).

## 02:12 · CORRECTION — timestamps
- The times in the headings above (01:05 … 05:20) were estimated, not read from the clock, and are wrong. The actual times (EST) are the git commit times: state reconciliation 01:04–01:09 (integration merge `5c01ed0` 01:09); spec v1 `46eeda1` 01:14; Phase A `e6e8c2a`/`75e6716` 01:21; GDR + amendment v1.1 `13a5d45`/`53b4001` 01:25; Phase B results `1a3e6f6` 01:32; Phase C ref + C2 `a79b283` 01:45; Level 2 `d58b105` 01:59; amendment v1.2 `fd9c853` 02:00; amendment v1.3 `d3b71f5`/`23ff636` 02:11. Content of the entries is unaffected. From now on headings use `date`.
- Code note: `devval_v13` (started 02:11 with CODE_SHA `23ff636`) may have spawned later episodes from `570f2e8` (02:12), which only adds video/close-up rendering behind `--video`; the non-video path is byte-identical (diff reviewed).

## 02:29 · Phase D — dev validation v1.2→v1.5, freeze, evaluation launched
- v1.2 (`devval/`): R1 seeds 1, 2 H strict; R2 seed 0 P1 no plan after 466 s (perceived cube bottom 4.1 mm into the floor → final-retract start collision; no motion-refine cap). R2 seeds 1, 2 aborted (same mechanism; TaskStop, no orphans). → v1.3: P1 floor margin 15 mm; refine cap 25. Type: impl (planner adapter + budget enforcement).
- v1.3 (`devval_v13/`): R1 3/3 strict; R2: 2 release refused (6.3 / 7.8 mm, predicted) + 1 revert (cube top hits board 3: the symmetric compensation removed the top margin, and the perceived +3.1 mm shelf bias did the rest). → v1.4 bottom-only compensation.
- v1.4 (`devval_v14/`): R2 better (1 strict, 2 refused), but R1 seeds 0 and 2 revert mid-approach (zero bottom padding; box edges outside the sphere model graze board 2's front edge). Final planned gaps were fine (diag). → **Anti-loop stop**: two materially different compensation variants each trade release failures for collisions. Compensation line stopped; kept as arm H-sym (v1.3) for transparency.
- v1.5 (`devval_v15/`): H-nat (native margins) release refused 6/6, as predicted. First H-nat+GDR0 pass showed 4/6 "max_descent 0 mm". **Bug** (mine): GDR used run_episode's 500-step cap, but hybrid episodes reach ~506 steps → GDR never ran. Fixed in `104d607` (step cap = episode budget 1000; honest label), tests 38/38. GDR re-executed from the same frozen plans: **6/6 strict** (R1: 1 descent, R2: 2 descents, 0 reverts). The buggy runs are kept.
- K+GDR0 dev 6/6 (GDR never triggered; R2 margins ≤ 2 mm).
- Freeze recorded in the spec at workspace `482d049`. Evaluation script `D_compare/eval/run_eval.sh` (sequential; held-out seeds 10–19 × R1/R2 × 5 arms).

## 02:30 · V9-B selection rule (declared before the evaluation results are read)
- Re-execute the frozen plans with `--video` (deterministic; MC-v1 must match the evaluation result, else the GIF is not used).
- **Success pair:** the lowest-numbered held-out seed in D2 (perceived) where both K and H-nat+GDR0 are strict_clean. Fallback: D1.
- **Informative failure:** the lowest-numbered held-out seed in D2 where H-sym or H-nat (no GDR) is not strict, shown next to K for the same seed. This is a real failure execution; no planning-only trace.

## 02:53 · Phase D — evaluation done (frozen `104d607`, 02:28–02:53)
- 60 hybrid + 20 K+GDR0 episodes. K plan sha == P3 20/20. Strict clean D1/D2: K 10/10 / 10/10; K+GDR0 10/10 / 10/10 (never triggered); H-sym 7/10 / 1/10; H-nat 0/10 / 0/10; H-nat+GDR0 9/10 / 10/10. All v1.2/v1.5 predictions held. Unexplained: D1 seed 12 H-nat transfer within 0.07 mm of board 2 despite 5 mm padding ([missing evidence]).

## 03:07 · Visualization + wrap-up
- V9-A / V9-C from `eval/results.json`. Palette: an ad-hoc order failed the validator (orange next to magenta) → reference order. Layout fixes after visual checks.
- V9-B: rule-selected seed 10 (D2). Re-executions with `--video` reproduce the evaluation (K sha; MC, final geometry and steps for H-nat / H-nat+GDR0). **Correction before commit:** the first GIF label carried a hand-typed K gap of 3.47 mm, but the true value is 4.14 mm. Labels are now generated from the result JSONs (`viz/v9b_runs/labels.json`). The 16.8 MB → 3.7 MB GIF uses the board-2 close-up only; the two-view MP4 masters are kept.
- pytest 175/175 at `55dfc58`. Upstream repos clean at pinned SHAs. No ledger changed (sprint /bin/bash; W09 total .672).
- Reports: `REPORT.md` (handoff), `D_compare/REPORT.md`, `C_cutamp/REPORT.md` (corrected), `viz/INDEX.md`, `viz/SHA256SUMS.txt`, `manifest.json` (all F MP4s).
