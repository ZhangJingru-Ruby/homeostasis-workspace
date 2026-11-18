# STATE as of 2026-11-17 (W09 perception-integration: closed loop done on prpl-ws-0; P4 D3(b) spec pending)

## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcome vector: SR_G, Mess, AccessFailures, Moves; no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science is paused for engineering (Tom, W07); Yixuan's route step 2 = perceived map → planners.

## Meetings
- The W08 meeting (2026-11-16) did NOT happen. Next meeting ASSUMED Mon 2026-11-23; it must cover W08 + W09.

## W09 pipeline (frozen pieces; details in DECISIONS + week README)
- Scan `W09-P2-D6r2` (c_mid3_k16, 104 steps, 64 unique images).
- Detector Gemini-ER-2-preview, using the TiPToP prompt verbatim (`docs/2026-11-17_method_freeze_detector.md`).
- P2c v1.1 perceived scene (`docs/2026-11-17_method_freeze_p2c.md`):
  - shelf D3(a) = known model plus ICP pose, with the front rule;
  - cube = top-face rectangle;
  - goal by map-level vote.
- P3 planner patch D1 (KinDER place z follows the shelf z; identity for the default shelf).

## Evidence (verified unless tagged)
- **P3 held-out 10–19:** R1 privileged 10/10 = **R2 perceived 10/10** (McNemar p = 1); R0 10/10; R1u plans byte-identical.
  - The pre-registered R2f (v1.0, unpatched) was **0/10**.
  - Perception error: cube ~2 mm, shelf 3.7 mm, 0 phantoms.
  - `experiments/P3/REPORT.md`; V5 videos, V6 figure.
- **Lesson:** module metrics missed two planner-facing failures.
  - The place-z tolerance is ~1–2 mm, against our 10 mm target.
  - The shelf's yaw-π symmetry is geometric but not semantic.
- **P2b:** Gemini recall 0.98, FP 1.8%; OWLv2-L 0.81; gpt-5.5 0.16. Shelf-class FPs and per-view atoms are unreliable, so they are filtered in 3D.
- **P2c ablation:** lift cleanup and the 3D filter are each sufficient; both off gives 48 phantoms.
- **Caveats:**
  - Upper bound: idealized depth and pose, static scene, one object.
  - Shelf n_eff = 1, so held-out tests cube position only. [missing evidence] D1/D2 under a different shelf pose or geometry.
  - Detector = undated preview API (~$0.13 per episode).
- Not verified: cuRobo / cuTAMP solve (the D4 column is deferred); noise robustness; PrplLab3D.

## Code / env (prpl-ws-0)
- `code/homeostasis` branch `w09-perception` @ `a751bb9`, pushed. pytest 59/59.
  - Key modules: perception/{scan, coverage, detect, scene, perceived_state}.py.
  - Key scripts: experiments/w09/p2{a,b,c}_*, p3_run.py, p3_planner_patch.py.
- Envs:
  - homeostasis venv: py3.11, numpy 1.26.
  - TiPToP pixi env: torch cu129, transformers 5.23, openai 3.52, google-genai 1.70. OpenAI needs `Accept-Encoding: gzip, deflate` because brotli 1.1.0 is broken there. A `pixi install` may revert idna.
- Keys: `~/.secrets/{openai,gemini}.env`. Scripts source them explicitly; they are never logged.
- Bulk data is gitignored with SHA256 manifests. The KinDER/PRPL repos are unmodified (the patch is applied at runtime).

## Next gate
1. Ruby answers P4 D3(b) spec Q1–Q3 (`sessions/2026-11-17_spec_p4-d3b-shelf-geometry.md`): planner tolerance sweep, geometry estimator, and shelf-variation set V (seeds 30–41, cap $2). Time-box 1 day.
2. Meeting deck (~10 slides): W08 contract plus the negative E2 result → audit-driven redesign → V2 scan GIF / V3 scene / V4 detections / V5 videos / V6 table → lesson (closed-loop evaluation) → limits → asks (D4 embodiment, M2T2, real-robot platform, next direction).
3. After the meeting: W10+ roadmap (depth-noise ablation, PrplLab3D multi-object, link the perceived belief back to A4).

## Pointers
W09 README → `weeks/W09_2026-11-23_perception-integration/README.md`; latest session `sessions/2026-11-17_P2-P3-closed-loop.md`. Architecture: `CONTEXT/ARCHITECTURE.md` (not yet updated for W09 modules).
