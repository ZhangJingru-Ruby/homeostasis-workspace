# P3 closed loop: perceived scene → KinDER bilevel planner → execution · REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p3-closed-loop.md`, pre-registered at `5fc0504`; amendment D1/D2 at `c54d8cf`, made **after the dev dry run and before any held-out run**. Code: `homeostasis` `w09-perception` held-out scan + detection @ `e1b10db`, plan re-run @ `a751bb9` (crash fix only). Frozen upstream: scan `W09-P2-D6r2`; detector Gemini-ER-2-preview; P2c v1.1. Gemini held-out: 640 **fresh** calls, **$1.259** (cap $2), 639 ok + 1 parse error. Tests 59/59.

## Headline (held-out seeds 10–19, N = 10, `heldout/results_runs_v3.json`)
| arm | success | plan found | median planning time | median steps (successes) |
|---|---|---|---|---|
| R0 privileged, from reset (P0 protocol) | 10/10 | 10 | 0.73 s | 187.5 |
| **R1 privileged, after scan** | **10/10** | 10 | 0.71 s | 184.5 |
| **R2 perceived, after scan** (scan → Gemini → SAM-2 → P2c v1.1; planner patch D1) | **10/10** | 10 | 0.75 s | 186.5 |
| R1u privileged, unpatched planner | 10/10 | 10 | 0.75 s | 184.5 |
| R2f perceived, **frozen v1.0 + unpatched** (as pre-registered) | **0/10** | 0 | 2.27 s | — (all "planning") |

- Matched R1 vs R2: 10 seeds both succeed, 0 discordant; exact McNemar p = 1.0. [interpretation] With N = 10 this is descriptive: it is consistent with no perception penalty, but it **does not prove equivalence**.
- [verified] **R1 and R1u plans are byte-identical on 10/10 seeds** (action sha256), so the D1 patch is identity for the default shelf.
- [verified] Held-out perception (evaluator):
  - cube center error 1.9–2.1 mm; yaw ≤ 0.2°; half-extent error ≤ 2.4 mm;
  - shelf position 3.7 mm; yaw 0.0° (mod 2π, so v1.1 picked the front); layer-1 height 3.2 mm;
  - 0 phantoms; grounding on(book, shelf) correct in 10/10.

## What the dev dry run exposed (the main scientific point)
The P2c perception passed every offline target on dev (yaw error mod π = 0°, layer-1 error 3 mm against a 10 mm target), yet **the pre-registered closed loop failed 3/3 on dev and 10/10 on held-out (R2f)**. Two reasons, both invisible to perception-only metrics:
1. **[verified] Planner place height ignores the shelf z** (`kinder_models/.../shelf3d/parameterized_skills.py:348-351`: absolute z = 2(spacing + height) + height/2 + half_x).
   - Measured tolerance: shelf z 0.019–0.021 plans; **0.023 (our +3 mm estimate) gives no plan**.
   - ⇒ The required perception accuracy is set by the planner (~1–2 mm in z), not by our 10 mm target.
2. **[verified] A geometric symmetry is not a semantic symmetry.** The shelf model is identical under yaw + π, but the planner computes its approach pose in the shelf frame (`target_surface_pose.to_se2()`), so yaw = −π sends the robot behind the shelf.
- **Fixes, decided by Ruby on dev evidence before held-out:**
  - **D1:** runtime patch, place z += (shelf z − 0.02). The PRPL repo is not modified.
  - **D2:** P2c v1.1, the shelf front faces the scan's mean camera position.
- [interpretation] **Closed-loop evaluation is necessary**: module metrics chosen a priori missed both failure modes. This is the case for Yixuan's route ("evaluate the planners on the perceived map").

## Protocol log
1. Dev dry run (seeds 0–2, cached detections):
   - R2 0/3 "No plan found" → single-factor diagnosis (scratchpad scripts `p3_diag*.py`; logged here);
   - with D1 + D2, R2 3/3 with steps 207/210/185, vs R1 208/210/185.
2. Held-out run 1 (`runs_v2`, code `e1b10db`): scan and fresh detection completed. The **plan phase crashed** (`OSError: could not get source code`): a reused pool worker re-applied the runtime patch.
   - Completed before the crash: seed 11 R1/R2 success (177 steps each); R2f seeds 10–12 planning failure.
   - Caveat: in run 1 the unpatched arms could have run in an already-patched worker, so the run-1 R1u/R2f rows are not trustworthy. Kept as is in `heldout/runs_v2`, `results_runs_v2.json`.
3. Fix `a751bb9`: an idempotent patch plus `maxtasksperchild=1` (one job per fresh process). No perception, parameter or data change.
   - Plan phase re-run (`runs_v3`), consistent with the run-1 rows that did complete.

## Caveats (for the slide)
- **Upper bound**: idealized depth (D1), exact proprioception, a static scene, one object, the known shelf model (D3a), open-loop execution.
- **Shelf n_eff = 1**: every seed has the same shelf pose, so held-out tests generalization over **cube position only**. D1 and D2 both concern the shelf and are **not independently validated** by held-out.
- D1 is a planner change: R2 vs R1 is compared under the same patched planner, and R1u shows it is identity for the privileged case.
- The detector is an API preview model (`gemini-robotics-er-2-preview`, undated): about $0.13 per episode, with one parse error in 640 calls.

## Files
`heldout/results_runs_v3.json` (primary) · `heldout/results_runs_v2.json` (crashed run 1) · `heldout/runs_v3/seed*_*/result.json` · `heldout/viz/V5_seed{10,14}_R1_vs_R2.mp4` (side-by-side, gitignored, in the manifest) · `heldout/viz/V6_results.png` · `heldout/CODE_SHA`, `run_log*.txt` · `dev/` (dry run: `runs`, `runs_patched`, `runs_v2`) · `{dev,heldout}/manifest.json` (SHA256 of `data/` and the MP4s).
