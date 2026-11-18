# STATE as of 2026-11-17 (W09 perception-integration: P0–P3 done on prpl-ws-0; D3(b) + slides next)

## Canonical formulation (unchanged)
Q: when/where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science paused for engineering (Tom W07); W06 synthetic WHEN evidence unchanged.

## Meetings
- W08 meeting 2026-11-16 did NOT happen (workstation blockage) → no advisor feedback on W08 E1/E2/TiPToP. Next meeting ASSUMED Mon 2026-11-23; must present W08 + W09.

## Active plan (approved 2026-11-17)
`weeks/W09_2026-11-23_perception-integration/docs/plan.md` (supersedes W08 plan_tiptop). Goal: closed loop scan → TiPToP perception → perceived Shelf3D state → KinDER bilevel planner → execution; 2×2 {privileged, perceived} × {KinDER, cuTAMP}. D1 sim depth = idealized sensor; D2 detector bake-off (OpenAI / local OWLv2 / Gemini-ER), freeze before held-out; D3 shelf layers from cloud, fallback known-fixture prior; D4 cuTAMP/Kinova port deferred; D5 Shelf3D first, PrplLab3D stretch; D6 revised scan (base 2π + wrist look-up 2π, approach + re-scan). Held-out seeds 10–19 untouched.

## Evidence (verified unless tagged)
- KinDER robot = TidyBot + Kinova Gen3 + Robotiq, PyBullet; TiPToP supports only Franka/UR5 (port = cuTAMP module + spheres + edits).
- P0: TiPToP pixi env (torch 2.7.1/cu129, sm_120) + SAM-2 + cuRobo build + cuTAMP 0.0.6 import PASS. RGB-D re-render byte-identical to KinDER; depth median error cube 0.63 mm, shelf 2.5 mm. Privileged KinDER planner seeds 0–2 success (210/217/190 steps, warm planning ≤8 s). `experiments/P0/REPORT.md`.
- P1: one-episode scan, fused 1 cm map, robot self-filter (0% robot pts), TiPToP H5 cross-checked in TiPToP code (only its +15 mm loader offset), `.rrd` ×3 verified, map-progress GIF/MP4. `experiments/P1/REPORT.md`.
- Shelf3D-o1 seeds vary only cube ⇒ shelf n_eff = 1. Object renders as a book. Cube yaw always 0 (KinDER sampler); spawn [-1,1]², feasible r ≥ 0.30.
- P2a: the "80% spawn square" figure was wrong (94–97%). The real cube blind spot was the P1 corners r 1.34–1.41 m. **Scan protocol `W09-P2-D6r2` = c_mid3_k16 (Ruby approved):** P1 + an extra 2π sweep with the wrist at +0.45 rad; 104 steps, 48 views; every feasible (cell, yaw) is seen at ≥200 px in ≥2 views (library + real-run validation + e2e). P1 acceptance still holds on seeds 0–2. S1b/S2 base images duplicate S1's ⇒ 64 unique images/episode. `experiments/P2a/blindring/REPORT.md`.
- P2a OWLv2: large-patch14 (95e2693) and base-patch16 (cfd3195) run on sm_120 (157 / 42 ms); functional smoke only. transformers 5.x has no `post_process_object_detection` ⇒ our own decode.
- P2b detector bake-off (dev only): **FROZEN Gemini-ER-2-preview**. Cube recall 0.98, cube FP 1.8%, box IoU 0.98, $0.52/256 calls. OWLv2-L 0.81 (fails G2), gpt-5.5 0.16 (poor localization). ER-1.6 retired (404). Shelf-class false positives 34/247 views and per-view goal atoms are unreliable ⇒ P2c must filter in 3D and ground the goal at the map level. `experiments/P2b/REPORT.md`, `docs/2026-11-17_method_freeze_detector.md`.
- P2c perceived scene (dev, 11 scans) **FROZEN**: cube error 2 mm, shelf error 4 mm, layer-1 error 3 mm, 0 phantoms, grounding 11/11, leakage test byte-identical. D3(a) is the known shelf model (prior); approach + re-scan not needed. Ablation: lift cleanup and the 3D filter are each sufficient; with both off there are 48 phantoms. Idealized sensing ⇒ an upper bound. `experiments/P2c/REPORT.md`, `docs/2026-11-17_method_freeze_p2c.md`.
- **P3 held-out 10–19 (fresh Gemini, $1.26):** R1 privileged-after-scan 10/10, **R2 perceived 10/10** (matched; McNemar p = 1); R0 10/10; R1u = R1 plans byte-identical; **R2f (pre-registered v1.0 + unpatched) 0/10**. Dev exposed two planner-facing failures that the module metrics missed: the KinDER place z ignores shelf z (~1–2 mm tolerance) → D1 runtime patch; shelf yaw π symmetry is not semantic → D2 P2c v1.1 front rule. Held-out run 1 crashed (pool patch reuse) → fixed + re-run, both reported. Upper bound (idealized); shelf n_eff = 1 ⇒ the D1/D2 fixes are not independently validated. `experiments/P3/REPORT.md`.
- Not verified: cuRobo motion gen / cuTAMP solve; noise robustness; PrplLab3D.
- W08 frozen: E2 custom RGB heuristic partial/negative (held-out 2/3, 35–44 mm); `homeostasis@4b35cf3`.

## Code / env (prpl-ws-0)
- `code/homeostasis` branch `w09-perception`: 4b4746f (P0), 9f42ada (P1), 19dd01e (viz), 03725dc (P2a) — pushed to origin 2026-11-17. Modules: adapters/kinder_rgbd.py, tiptop_h5.py; perception/scan.py, fusion.py, coverage.py. pytest 33/33.
- pixi env + transformers 5.23.0, openai 3.52.0 (click/idna bumped; idna pip-overrides conda → `pixi install` may revert). `OPENAI_API_KEY` in `~/.secrets/openai.env` (source explicitly in scripts).
- homeostasis venv py3.11 (numpy 1.26.4, IKFast built via LAPACK/BLAS shim); TiPToP pixi env py3.12 at `references/tiptop/.pixi` (16 GB) — runs rerun, crosscheck, SAM-2. P1 bulk data gitignored (`experiments/P1/data`, manifest SHA256).
- No Gemini key. M2T2/FoundationStereo private repos (not needed yet). pro6000 status unknown.

## Next gate
1. Ruby: ask Tom/Yixuan re M2T2 access. Gemini key in `~/.secrets/gemini.env`.
2. D3(b) layer heights from the point cloud (Ruby: after P3), then the meeting deck (W08 + W09; V2–V6 exist), then a W10+ roadmap (noise ablation, PrplLab3D, link back to A4).
3. P3: perceived state → KinDER planner → execution, matched privileged vs perceived on held-out 10–19.
4. Meeting deck: W08 contract + negative E2 → audit-driven redesign → P0/P1 visuals → P2/P3 results → asks (embodiment D4, M2T2, Gemini budget).

## Pointers
W09 README → `weeks/W09_2026-11-23_perception-integration/README.md`; session `sessions/2026-11-17_W09-plan-P0-P1.md`. Architecture: `CONTEXT/ARCHITECTURE.md` (not yet updated for W09 modules).
