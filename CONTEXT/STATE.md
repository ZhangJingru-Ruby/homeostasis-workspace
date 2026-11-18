# STATE as of 2026-11-18 (W09: closed loop done; plan 2.0 approved: E1/S1/E2/E3 Wed–Fri, then deck)

## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science paused for engineering (Tom, W07); W09 = Yixuan route step 2 (perceived map → planners). Embodied human tentatively W10.

## Meetings
- W08 meeting (2026-11-16) did NOT happen. Next meeting ASSUMED Mon 2026-11-23 (unconfirmed); covers W08 + W09.

## W09 pipeline (frozen)
Scan `W09-P2-D6r2` (104 steps, 48 views) → Gemini-ER-2-preview + SAM-2 (TiPToP prompt) → P2c v1.1 scene (cube box fit; shelf = known model D3a + ICP + front rule) → KinDER bilevel planner + runtime patch D1 (place z follows shelf z).

## Evidence (verified unless tagged)
- **P3 held-out 10–19:** privileged 10/10 = perceived 10/10; pre-registered v1.0 unpatched 0/10 ("No plan"). Cube ~2 mm, shelf 3.7 mm, 0 phantoms. `experiments/P3/REPORT.md`.
- **Lesson:** module metrics missed planner-facing failures (shelf-z tolerance ~1–2 mm; yaw-π geometric ≠ semantic) → accuracy targets must come from the planner.
- P2b: Gemini recall 0.98, FP 1.8% (OWLv2-L 0.81, gpt-5.5 0.16).
- TiPToP d8f5afd: cuTAMP robots = franka / franka_robotiq / ur5, fixed-base; no mobile base or Kinova; sim = droid-sim-evals (IsaacLab, Franka). [interpretation] cuTAMP execution in KinDER = embodiment port, W10+.
- Caveats: idealized depth/pose, static scene, one object, known shelf model, **shelf n_eff = 1**, undated preview API (~$0.13/episode). Not verified: cuTAMP solve on ws-0, noise robustness, PrplLab3D.

## Plan 2.0 (`weeks/W09_2026-11-23_perception-integration/docs/plan2.0.md`)
- Wed: **E1** KinDER tolerance map (privileged, dev 0–2, $0) → D3(b) gate (go if s, h tolerance ≥ 3 mm); viz safety pack (V5 GIF, V2c with D6r2, Rerun shots, V5b failure anatomy); S1 start.
- Thu: **S1** `run_episode(EpisodeConfig)` (acceptance: dev action sha256 byte-identical) + ARCHITECTURE.md + V1; **E2** shelf-variation V (seeds 30–41, R1/R2a/R2f, ≤ $2); **E3** depth-noise ablation (held-out cached scans, $0).
- Fri: D3(b) if go → R2b on cached V; REPORTs; freeze. Sat–Sun: deck. Viz table V1–V9 in plan2.0 §5.

## Open (decide in chat)
- **cuTAMP / TiPToP planner:** Ruby requires a two-planner comparison (stats chart + good/bad GIF); scope/timing TBD. Proposed only: "Path B" = same perceived scene, Franka, plan-only.
- E2 7th config (shelf z +30 mm, proposed); P4 Q2 (no yaw) / Q3 (re-scan → W10); meeting date.

## Code / env (prpl-ws-0)
- `code/homeostasis` `w09-perception` @ `a751bb9`, pushed, pytest 59/59. perception/{scan, coverage, detect, scene, perceived_state}.py; experiments/w09/ (~19 scripts).
- venv py3.11; TiPToP pixi env (torch cu129, google-genai 1.70; OpenAI needs `Accept-Encoding: gzip, deflate`). Keys `~/.secrets/{openai,gemini}.env`, never logged. Bulk data gitignored + SHA256 manifests. PRPL repos unmodified.

## Next step
`/spec` E1 (from P4 draft Part A) → "go" → run.

## Pointers
W09 README; sessions `2026-11-17_P2-P3-closed-loop.md`, `2026-11-18_plan2-review.md`. `CONTEXT/ARCHITECTURE.md` stale for W09 (S1 fixes).
