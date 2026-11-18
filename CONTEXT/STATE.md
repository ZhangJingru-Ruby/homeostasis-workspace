# STATE as of 2026-11-17 (W09 perception-integration: closed loop done on prpl-ws-0; P4 D3(b) spec pending)

## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science is paused for engineering (Tom, W07); this work is Yixuan's route step 2, perceived map → planners.

## Meetings
- The W08 meeting (2026-11-16) did NOT happen. Next meeting ASSUMED Mon 2026-11-23; it must cover W08 + W09.

## W09 pipeline (frozen; details in DECISIONS + week README)
- Scan `W09-P2-D6r2` (104 steps, 64 unique images) → detector Gemini-ER-2-preview with the TiPToP prompt verbatim (`docs/..._method_freeze_detector.md`).
- → P2c v1.1 scene (`docs/..._method_freeze_p2c.md`): shelf D3(a) = known model + ICP pose + front rule; cube = top-face rectangle; goal = map-level vote.
- → KinDER bilevel planner with runtime patch D1 (place z follows shelf z; identity for the default shelf).

## Evidence (verified unless tagged)
- **P3 held-out 10–19:** R1 privileged 10/10 = **R2 perceived 10/10** (McNemar p = 1); R0 10/10; R1u plans byte-identical.
  - The pre-registered R2f (v1.0, unpatched) was **0/10**.
  - Perception error: cube ~2 mm, shelf 3.7 mm, 0 phantoms. `experiments/P3/REPORT.md`, V5 videos, V6 figure.
- **Lesson:** module metrics missed two planner-facing failures: place-z tolerance ~1–2 mm (vs our 10 mm target), and the shelf's yaw-π symmetry is geometric but not semantic.
- **P2b:** Gemini recall 0.98, FP 1.8%; OWLv2-L 0.81; gpt-5.5 0.16. **P2c ablation:** lift cleanup and the 3D filter are each sufficient; both off gives 48 phantoms.
- **Caveats:**
  - Upper bound (idealized depth and pose, static scene, one object).
  - Shelf n_eff = 1, so held-out tests cube position only. [missing evidence] D1/D2 under another shelf pose or geometry.
  - Detector = undated preview API (~$0.13/episode).
- Not verified: cuRobo / cuTAMP solve (D4 deferred); noise robustness; PrplLab3D.

## Code / env (prpl-ws-0)
- `code/homeostasis` `w09-perception` @ `a751bb9`, pushed, pytest 59/59. perception/{scan, coverage, detect, scene, perceived_state}.py; experiments/w09/p2*, p3_run.py, p3_planner_patch.py.
- Envs:
  - venv: py3.11, numpy 1.26.
  - TiPToP pixi env: torch cu129, transformers 5.23, openai 3.52, google-genai 1.70. OpenAI needs `Accept-Encoding: gzip, deflate` (brotli 1.1.0 is broken there).
- Keys: `~/.secrets/{openai,gemini}.env`, sourced in scripts and never logged. Bulk data is gitignored with SHA256 manifests. The PRPL repos are unmodified.

## Next gate
1. Ruby answers P4 D3(b) Q1–Q3 (`sessions/2026-11-17_spec_p4-d3b-shelf-geometry.md`): tolerance sweep, geometry estimator, shelf-variation set V (seeds 30–41, cap $2). Time-box 1 day.
2. Meeting deck (~10 slides): W08 contract + negative E2 → redesign → V2–V6 → lesson (closed-loop evaluation) → limits → asks (D4 embodiment, M2T2, real robot, next direction).
3. After the meeting: W10+ roadmap (depth-noise ablation, PrplLab3D multi-object, link back to A4).

## Pointers
W09 README → `weeks/W09_2026-11-23_perception-integration/README.md`; session `sessions/2026-11-17_P2-P3-closed-loop.md`. `CONTEXT/ARCHITECTURE.md` is not yet updated for the W09 modules.
