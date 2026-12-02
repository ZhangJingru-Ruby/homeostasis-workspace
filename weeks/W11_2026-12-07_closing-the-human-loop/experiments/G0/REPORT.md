# G0 Feasibility REPORT — Shelf3D+ | executed 2026-12-01 21:15–21:45 EST (= 12-02 CST) | code `homeostasis w11-human-loop @ e16a42c`
Spec: `sessions/2026-12-01_spec_g0-feasibility.md` + `..._addendum-v1.1.md`. **Every run below is a privileged feasibility diagnostic** (planner reads the true observation vector; evaluator reads pybullet truth). Rendered frames show visibility only, not sensor-grounded planning. $0; no detector or paid API call. Seeds 0–2 (dev); held-out 10–19 untouched. **G1 not started.**

## Capability table (raw: `capabilities.json`, `runs/critical_rerun_table.json`)
| Gate | Verdict | Evidence (privileged diagnostic, seeds 0–2) [verified] | Path |
|---|---|---|---|
| G0.1 | PASS | S1 dev regression 15/15 byte-identical before changes and after (adapter patch in, proxy off); ledger of 15 items with source lines | `regression/{pre,post}/results.json`, `ledger.md`, `SHAS.md` |
| G0.2 | PASS | o2 and o3 D6r2 scans: every cube visible in ≥ 6/64 robot views, 6/6 runs; adapter failed on o2 before patch A-1 | `frames/`, `viz/V-G0a_contact_sheet.png`, `g02/` |
| G0.3 | PASS* | selective MOVE 9/9 strict (o2 cube1→L3, o2 cube0→L3, o3 cube1→L3): held = requested cube 9/9, region = L3 9/9, non-target max displacement 0.0 mm / 0.0° over every step | `runs/critical*/g03_*`, `viz/` GIF below |
| G0.4 | PASS* | L3 3/3, **L4 3/3** (0 reverts), **L2 2/3** (seed 1: held cube grazes shelf side support, −0.45 mm, pre-release); L1 No plan (OnFixture z > 0.3); floor/DESK placement: no operator | `runs/critical*/g04_*`, `viz/V-G0c_destinations.png` |
| G0.5 | FAIL | cube on shelf: native targeted goal → `Abstract plans cannot be empty` (OnFixture already true, layer-agnostic); Holding goal → No plan (Pick needs OnGround); P3 (drop OnGround) → No plan in 60 s, 3/3 | `runs/g05/` |
| G0.6 | PASS* | two MOVEs, one env, no reset, **new agent per MOVE**: MOVE2 6/6 executed, strict 5/6 (L2 seed 1 as G0.4); end(MOVE1)→start(MOVE2) max diff 0.0; planning never touched real env (0.0); env terminates only when all cubes are up; post-terminal step harmless 9/9. Agent reuse 0/3 (goal bound at construction) | `runs/critical*/g06_*`, `viz/V-G0d_continuity.png` |
| G0.7 | PASS / CONCERN | humanoid proxy (1.62 m) visible in 9/64 D6r2 views at DESK (2 base, 7 wrist); teleport + removal OK; MOVE with proxy present: identical plan sha + outcome. Proxy **not in collision set**; base camera sees floor only (92 px sliver); SHELF_SIDE out of view from the shelf-front pose (0 px at 6 sampled steps) | `runs/g07/`, `viz/V-G0e_human_proxy.png` |
| G0.8 | PASS | PrplLab3D-o1: make+reset 2.0 s, base/wrist RGB-D rendered, privileged plan 2.9 s (232 actions), goal reached at step 175; 6 s of the 2 h box | `runs/g08/` |
*PASS in the W09-comparable MC-v1 window (through release/GDR). **Full-MOVE window: 0/9 for L3**, because the upstream post-release lift drives the fingers 7–15 mm into the just-released cube → 1–3 reverted steps, then a larger step passes. W09 never executed this phase (o1 episodes terminate at release). L4 full-move 3/3. Both windows are stored per MOVE (`selective_strict`, `selective_strict_full_move`). [verified]

## Failure cases (all reproduced on e16a42c: 34/34 MOVE records identical in `runs/critical_rerun_e16a42c`)
F1 post-release retreat collision (L2/L3, all seeds; detected-only). F2 L2 carry grazes side support (seed 1, 2 runs). F3 layer→layer and shelf-sourced MOVE inexpressible/unplannable (G0.5). F4 L1 unplannable. F5 agent reuse across MOVEs. F6 human proxy non-colliding; not visible from base camera or from the shelf-front pose.

## Runtime (no video; 30 executed MOVEs) [verified]
Planning median 1.71 s (max 9.39 s); execution median 0.25 s, 299 steps (max 328); one 2-cube MOVE job ≈ 3–11 s incl. env startup. Video capture adds ~85 s per MOVE (rendering). S1 regression 15 episodes 12.5 s; D6r2 scan 25 s; G0.5 P3 probes hit the 60 s timeout.

## Frozen Shelf3D+ scope block (proposed for G1; Ruby to confirm)
- **Env:** `KinematicShelf3D-o2` primary (o3 stress); default shelf (2.0, 2.4); for a seed, o3 = o2 + cube2.
- **Objects:** cube0, cube1 (distinct textures → identity is trivially visible; H5 caveat).
- **Robot destinations (embodied):** L3, L4 reliable; L2 embodied but flagged (2/3). L1 and floor/DESK: unsupported.
- **Source regions (robot pick):** floor only. Layer→layer relocation and shelf→desk = **abstract tier**.
- **Resident:** kinematic put-down on the floor DESK region via the resident executor (`allow_state_access=True` confined to it); zones DESK (−1.3, 0.9), SHELF_SIDE (2.75, 2.3), declared, not calibrated.
- **Proxy:** humanoid.urdf ×0.25, visual-only, non-colliding; observed via wrist lookup views.
- **Observer modes this week:** privileged ✓; visibility-filtered ✓ (per-view visibility from evaluator segmentation for cubes and proxy); sensor-grounded: frames ✓, human detectability [missing evidence].
- **MOVE executor:** new planner per MOVE (P1 + P2), GDR as W09; success = A1a ∧ A1b ∧ A1c ∧ MC-v1-dest strict (W09 window), retreat reverts reported separately.
Fallbacks (addendum A2): ladder step 1 not triggered (selective MOVE works); step 2 partial (multi-destination embodied for L3/L4, layer→layer abstract); step 3 not triggered.

## Mentor Lens verdicts (G0 capabilities)
1 General case **CONCERN**: 2→3 objects and 3 layers pass; floor-only sources, non-symbolic layers, textured identities, one shelf. · 2 Provenance **PASS**: all runs labelled; evaluator reads isolated; G1 must confine state writes. · 3 Reconstruct-and-simulate **NA** (privileged by design; no perception claim). · 4 Patch vs mechanism **CONCERN**: P1/P2 are scoped patches; F1 detected-only; F3 unsupported. · 5 Minimal info **PASS**: one-parameter layer patch instead of planner surgery; abstract tier for the rest. · 6 Causal validity **NA** (no policy comparison). · 7 Science relevance **PASS**: embodied WHEN plus WHERE ∈ {L3, L4} is feasible. · 8 Physical sentence **PASS**: "the place skill aims at one fixed board height; we make the board a parameter and check that the requested cube ends on the requested board while the other cube never moves." No BLOCKER.

## Commands (repo `code/homeostasis`, `.venv/bin/python`; G = this folder)
`experiments/w09/run_episode.py --preset P3 --cache-root <W09>/experiments/P3/dev --out G/regression/{pre,post}/runs --seeds 0 1 2` + `experiments/w11/g0/regression_check.py --runs … --out …/results.json` · `experiments/w11/g0/g0_moves.py --jobs G/runs/critical_jobs.json --out G/runs/critical` (rerun: `critical_rerun_jobs.json` → `critical_rerun_e16a42c`) · `g02_frames.py --out G/frames` · `g05_shelf_source.py --out G/runs/g05` · `g07_proxy.py --out G/runs/g07 --ref G/runs/critical/g03_o2_s0_cube1_L3/result.json` · `g08_prpllab.py --out G/runs/g08` · `g0_viz.py --g0 G` · `pytest tests/test_g0_shelfplus.py tests/test_kinder_proprioception.py tests/test_manipulation_contract.py` (23 passed).
Visual evidence: V-G0a `viz/V-G0a_contact_sheet.png` · V-G0b `runs/critical/g03_o2_s0_cube1_L3/move.{gif,mp4}` (overview | base | wrist) · V-G0c `viz/V-G0c_destinations.png` · V-G0d `viz/V-G0d_continuity.png` · V-G0e `viz/V-G0e_human_proxy.png`.
