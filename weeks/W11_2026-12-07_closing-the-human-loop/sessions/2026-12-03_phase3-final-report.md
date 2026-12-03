# W11 Phase III final report — "Closing the Reality Gap" (v1.0, 2026-12-03)
Autonomous sprint under Ruby's Phase III GO (WP1–WP5). Started 12:21 UTC, stopped 14:00 UTC; deadline 2026-12-04 00:00 UTC. $0.
Status **EVIDENCE_READY** (not REVIEWED). Spec `sessions/2026-12-03_spec_phase3-sprint.md`; checkpoint `sessions/2026-12-03_phase3-autonomous-sprint.md`; evidence package `docs/2026-12-03_phase3_evidence_package.md`.

## 1. Why the sprint stopped
Mandatory stop condition: **the complete eligible scope was executed and verified**, about 10.0 h before the deadline. No blocker, no leakage, no frozen-evidence threat, no paid API, no upstream edit, and the reserved partition was not opened. No extra tasks were invented.

## 2. Completion status
| WP | Status | Receipt |
|---|---|---|
| WP1 countertop manipulation | **done, capability established** (privileged planning) | `experiments/P3/WP1/REPORT.md` |
| WP2 HD visualization | **done** (8 HD videos + GIF06 v2, machine QA) | `experiments/P3/WP2/REPORT.md`, `media/MEDIA_MANIFEST.json` |
| WP3 sensor-derived hh2 | **done at stated scope** (complete T3-sg loop, 5 matched cases) | `experiments/P3/WP3/REPORT.md` |
| WP4 temporal integrity | **done** (contract + tests; F1 clarification *proposed*) | `experiments/P3/WP4/REPORT.md`, `docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md` |
| WP5 effort-positive scenarios | **done** (candidate extension; positive but conditional headroom, plus a negative finding) | `experiments/P3/WP5/REPORT.md` |

## 3. Countertop manipulation [verified, privileged planning, dev seeds 100–102]
- **Root cause of the Phase II 0/18.** The upstream pick is a floor skill: its base pose lands inside the counter, and its arm approach is not collision-checked. In addition, the planner's edge checking and the env's per-step collision checking differ by a few mm, which produced reverted steps.
- **Mechanism.** A new application-side **CounterPick** skill:
  - geometry-derived front approach region;
  - top-down collision-checked approach;
  - lift / retreat / retract;
  - every arm plan replayed in the planning sim exactly as the env steps it.
- **Results:**
  - planner-integrated matrix **30/30 strict** (both directions; other object on the floor, on the destination side, or adjacent at 5 cm; 4 source offsets);
  - **9/9 correct refusals** (goal already true, beyond reach, counter → floor);
  - hh2 Interrupted Cooking on the real countertop: **28/28 executed MOVEs strict** under the trajectory-maximum non-target criterion (2 planner refusals, no motion).
- **Same MOVE, two futures:** −7.0 s (future A) vs **+2.0 s** (future B, clearing avoided).
- **Boundary:** counter → floor, cabinets/drawers, second countertop unsupported; observation in the loop is privileged.

## 4. Sensor-grounded integration and remaining privileged inputs [verified at WP3 scope]
- **New tier T3-sg (Shelf3D+):**
  - A5 human detector and A4 depth clusters on the robot's own RGB-D;
  - identity seeded at the declared public S0;
  - lookalikes moved unwatched become an explicit ambiguity set;
  - "absent" only with positive evidence (empty depth seen).
- **Planning input:** built from NaN (proprioception + declared priors + perceived poses via W09 `fit_cube` after one declared **local look**), with a per-field ledger. Unperceived objects are excluded and planning is refused if the target is not identified. Truth-perturbation test passes.
- **RECON audit:** its `perceived_obs` copied the true vector, which would leak unperceived objects' truth. It is superseded for hh2.
- **Loop (5 matched cases, 405 epochs):**
  - **0 wrong identities or placements in 642 detected reports**; human channel 405/405 equal to the vf shadow;
  - **6/6 sensor-loop MOVEs selective-strict** (planning pose error ≤ 1.0 mm / 0.1°);
  - without ambiguity (H_BB) it is identical to the privileged loop; with ambiguity the robot acted later or not at all.
- **Repairs:** 2 for grasp accuracy (the 2nd fixed it; budget exhausted).
- **Remaining privileged inputs:**
  - the empty-scene calibration (all objects removed once before the episode);
  - the S0 identity seed;
  - declared placement geometry and object model;
  - evaluator-side MOVE scoring.
- **Unsupported:** held-object inference, PrplLab3D sensor tier.

## 5. Temporal integrity [verified]
The reference accumulator has five defects, now documented:
- L1: a robot censor during the pending state is measured from the resident's return (120 s instead of 600 s);
- L2: a visit without use restarts the interval;
- L3: an unobserved disappearance is counted as "no return";
- L4: the return gap ends at arrival, not at the interaction;
- L5: a pick-up seen at the arrival observation is counted as a no-return. In frozen G3_v2 (H_AB) this happened 2× — a CONCERN for the WHEN-count figure, not for the G3 claims.

The accumulator stays frozen, and the new **IntervalLedger v1** contract is used for new evidence:
- interval identity and original start; presence ≠ use;
- observed return / put-back; confirmed vs unconfirmed robot censoring; administrative censoring at the last confirming observation; unresolved and possible-event kinds;
- event times interval-censored between observations.

Other changes:
- Post-MOVE observation: the docstring now matches the loop; `p2-v1+pmo` is opt-in.
- Horizon: the convention is documented and an audit field was added. **0/400** G4_v2 episodes had an action in progress at T.
- F1 clarification C1–C4 is **proposed only**.

## 6. Effort-positive scenarios [verified at T1 + one embodied pair]
- **Scenario:** candidate Reading → later Cooking on the same worktop. The household's own cleanup habit sometimes leaves leftovers, and clearing them for the next task is eq.-1 clear effort.
- **Headroom:** C_H(Never) rises from 3.3 to **5.29 s**.
  - The privileged reference saves **+5.29 s** under the trust reaction (help 33/80, harm 0).
  - When the household skips cleanup: **+6.46 s (trust) / +3.35 s (search)**, ΔM_h +0.22.
  - When it would have tidied anyway: −11.2 s under search (verification search).
- **Embodied pair (H_BB s107):** +29.5 s, identical to T1.
- **Negative finding:** mean headroom stays bounded by the frequency of omitted cleanup. Frequencies were not tuned.
- [interpretation] Whether a MOVE helps depends on whether *this household* would have tidied, which is a learnable WHEN signal.

## 7. Tests and regressions actually executed
- Full suite ****301/301**** at `0c0f478` (pytest output: `experiments/P3/regression/`).
  - 278 legacy + 16 WP4 (hand-computable) + 7 WP3 (simulator-backed structural).
  - One test-isolation issue was found and fixed: the G0 runtime patch leaked from the new fixture.
- Frozen code identity: `git diff d4f7574 HEAD -- src experiments/w11/{g0,g1,e0,a4,a5,a6,e1,e2,e3,e4,recon}` is empty.
- Frozen tags unchanged: `w11-p2-2026-12-03 = 3adbec2`, `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`.
- p2-v1 defaults reproduce frozen results:
  - **G4_v2 `meter_rows.jsonl` + `meter_summary.json` byte-identical**;
  - **G3_v2 `series.json` byte-identical**;
  - 336/384 episode files byte-identical; the other 48 summaries differ only in `wall_s` and in the `cleanup_reaction` field that Phase II added after G3_v2 was written.
- Frozen-run reproductions:
  - 8 P2 embodied demo episodes identical (C_H, M_h, intentions sha, MOVEs);
  - Phase I sg_full+recon case identical (MOVEs, history, A4).
- E0 T-compat / W09 S1 not re-run: code identity verified instead, as in P2.
- Reserved seeds: P3 used dev seeds 100–119 only; 1000–1099 unopened (`check_seed` still raises).

## 8–9. Video and figure inventory, encoding, QA
`experiments/P3/media/MEDIA_MANIFEST.json` lists every asset with sha256, source traces, code SHA, tier, claim, limits, format and cadence. Pushed: presentation MP4s V01–V08, V06/V08 inspection MP4s, GIF06 v2, keyframes. GIF previews and other inspection MP4s stay local (paths + sha256).
- Encoding: libx264 preset slow, CRF 18, yuv420p, constant 30 fps, native 1920×1080; GIF previews 1280 px, 15 fps, palettegen/paletteuse.
- QA: decoded-file machine QA (format, distinct-frame cadence 21–28 fps in motion, longest hold ≤ 3 s) plus my own frame inspection. **No human visual QA has occurred.**
- Figures: `experiments/P3/figures/figP3_1…4` (validated palette).

## 10. Decisions made autonomously (in-scope engineering)
- **Branch:** `w11-p3` (new worktree).
- **WP1:**
  - top-down approach chosen from a reachability scan;
  - execution-consistent plan validation;
  - approach-region rejection sampling;
  - countertop binding vocabulary (prep counter = workspace, side counter = storage) and p3 counter household Θ;
  - stage-F matrix design (mirrors G5_prpl).
- **WP2:**
  - record-then-render (EGL only in the render process);
  - cameras, object colours and labels (render only);
  - declared playback rates and idle compression;
  - GIF previews and most inspection MP4s kept local.
- **WP3:**
  - S0 identity seed; positive-evidence absence rule;
  - exclusion of unperceived objects from the planning world;
  - declared local-look pose (0.6 m, wrist +0.45 rad);
  - `object_state` added to the observation whitelist (sensor tier only);
  - T3-sg NOT made default.
- **WP4:** ledger as a separate contract (reference frozen); pmo and horizon audit opt-in; F1 only proposed.
- **WP5:**
  - `make_room` requirement; gap 25–45 min (declared before the run);
  - households' own cleanup parameters unchanged; separate RNG stream;
  - both reaction variants reported.

## 11. Unresolved scientific decisions (Ruby)
- (a) Adopt IntervalLedger and the F1 clarification C1–C4 for WHEN evidence?
- (b) Sequential-activity scenario as a benchmark extension, and with which declared frequencies?
- (c) T3-sg (+ local look) as the default embodied tier for learner studies?
- (d) pmo in future protocols?
- (e) Phase I claims review.
- (f) Deck freeze.
- (g) Still deferred from 12-03: the reaction model, the exploration method, the censored-data estimator.

## 12. Commits, branches, paths, recovery
- App: `ZhangJingru-Ruby/homeostasis` branch **`w11-p3`** @ `0c0f478` (pushed), from `d4f7574`. Phase III commits: 7d3a85e (WP1 skill), ad8149c / 5d4b853 (WP4), d129820 (stage F + HD pipeline), 0d77496 (WP2), 6761a8e / 448fbbb (WP3, WP5), dc4d540 (tests), 4d23056 (figures), e499270 (media inventory), `0c0f478` (final: panel label for multi-activity episodes).
- Workspace: `main` @ final commit of this report (pushed).
- Local heavy artifacts: `code/homeostasis_p3_worktree/experiments/w11/p3/runs/` (gitignored):
  - `suite/` (V01–V05 MP4/GIF, segments, episode traces);
  - `extra/` (V06–V08);
  - `wp1_*`, `wp3_sg`, `wp5*`, `regress`, `gif06_v2`.
- Recovery: `git -C code/homeostasis worktree add ../homeostasis_p3_worktree w11-p3`; re-render any video from its `trace.pkl` with `PYTHONPATH=src python experiments/w11/p3/hdvideo/render.py --trace <trace.pkl> --mode presentation --out <mp4>`; re-run any receipt with the command in each script's docstring (dev seeds listed per receipt).

## 13. Mentor Lens verdicts (after implementation) and verified capability boundaries
No BLOCKER.
| Lens | WP1 | WP3 | WP4 | WP5 |
|---|---|---|---|---|
| 1 General case | CONCERN (1 counter, 3 seeds) | CONCERN (lookalike cubes, 5 cases) | CONCERN (declared coverage behind "confirmed") | CONCERN (1 scenario family) |
| 2 Provenance | PASS (privileged, labelled) | PASS (ledger + perturbation test) | PASS | — |
| 3 Reconstruct and simulate | CONCERN (truth planning world) | PASS at scope | — | — |
| 4 Patch vs mechanism | PASS | PASS | PASS | PASS |
| 6 Causal validity | PASS | PASS | PASS (no formulation change) | PASS (frequencies declared, no tuning) |
| 7 Science relevance | PASS (the real workspace) | PASS | PASS (learner data) | PASS (learnable WHEN signal) |
Verified boundaries:
- PrplLab3D counter ↔ counter (privileged planning);
- Shelf3D+ sensor-derived loop at 2 fixed poses + 1 local look, with identical cube proxies;
- WHEN ledger on hand cases and frozen histories;
- WP5 at T1 + 1 embodied pair.

Nothing here is a learner, a held-out evaluation, or a human-data claim.
