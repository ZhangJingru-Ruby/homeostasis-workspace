# STATE as of 2026-11-20 (W09 FROZEN for meeting prep; presentation walkthrough drafted; deck next)
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science paused for engineering (Tom, W07); W09 = Yixuan route step 2 (perceived map → planners). Embodied human tentatively W10.
**Meeting:** next ASSUMED Mon 2026-11-23 (unconfirmed); covers W08 + W09.
## W09 pipeline (frozen) — one entry point
`run_episode(EpisodeConfig)`: scan D6r2 → Gemini-ER-2 + SAM-2 → P2c v1.1 (D3a dims) → KinDER bilevel + D1 → evaluator (KinderProbe + **MC-v1** strict contract). Reproduces P3 65/65 byte for byte. Optional `place_refinement` (GDR) is off by default.
## Evidence (verified unless tagged; details in W09 README + REPORTs)
- **P3** held-out: perceived 10/10 = privileged 10/10; MC-v1 re-score keeps 10/10. Pre-registered v1.0 0/10 (3 mm shelf-z + yaw-π symmetry).
- **E1/E1c:** one-sided ~4.5 mm place-height window; official success hides off-board releases and reverted collisions. **E2:** pose variants 6/6 clean (margin ≤ 1 mm), wrong dims 0/6. **E3:** 1 mm depth noise → 11/20.
- **Final sprint (`experiments/F/REPORT.md`, $0):**
  - **GDR** (descend 4 mm and retry on a refused release, robot-own state): held-out strict 30/70 → 65/70 (GDR0) / 66/70 (GDR3).
  - **Hybrid cuTAMP-Kinova** (6-patch shim; cuTAMP arm-only, KinDER nav/base poses) places on board 2 in KinDER.
  - **Matched comparison** (held-out 10–19, n = 10/cell, strict privileged / perceived): KinDER 10/10 / 10/10; cuTAMP + GDR0 9/10 / 10/10; cuTAMP native 0 / 0 (5 mm sphere padding vs 5 mm release band). Planning 0.6 s vs 15–17 s.
- **Lesson [interpretation]:** placement/release semantics, not TAMP search, separate the planners; decouple planning margins from release tolerance (contact-triggered release).
- **Caveats:** hybrid nav; one shelf (n_eff = 1); idealized depth; cached detections; static scene, one object; KinDER has no floor body.
## Presentation (2026-11-20)
- Walkthrough draft (not yet approved): `weeks/W09_.../slides/2026-11-20_presentation_walkthrough.md` (`da19024`). Arc: recap → headline → architecture → pipeline visuals → where it breaks → two planners → status → decisions → next.
- Flags:
  - `S1/viz/V1_pipeline.png` is stale (shows cuTAMP as "Franka, plan-only?") → re-render or use the §2 code block.
  - Drop "Level 4"; caption every V9 slide "hybrid, n_eff = 1".
  - [missing evidence] PrplLab3D background appears not done; Ruby to confirm.
## Open (Ruby decides)
- Approve the walkthrough narrative and wording; decide the V1 re-render.
- GDR as the default execution layer. W10: rerun D on E2 variants + E3 noise ($0) / perception bias fixes / D3(b) / PrplLab3D / embodied human.
- Outward-facing: upstream reports (cuTAMP rotated-surface AABB, `get_world_cfg` in-place bug). F4 citation. Meeting date.
## Code / env (prpl-ws-0)
- `code/homeostasis` `w09-final` @ `55dfc58` (eval frozen `104d607`), pushed, pytest 175/175; `w09-perception` @ `31edf5a`, `w09-s2-cutamp` @ `d30fa12` untouched.
- PRPL repos clean (kindergarden `3f57bb6`, kinder-baselines `0c13d8b`); tiptop `d8f5afd` / cuTAMP `e206ab8` / cuRobo `b5fad1d` clean. venv py3.11; pixi for cuTAMP and detection; keys in `~/.secrets`.
- **Paid API, W09 cumulative: $5.672 ledgered**; final sprint and 11-20 $0.
## Next step
Ruby reviews the walkthrough → deck Sat–Sun (V1–V9 with scope captions) → meeting → W10 decision.
## Pointers
W09 README; sessions `2026-11-20_presentation-walkthrough.md`, `2026-11-19_final-sprint.md`; `experiments/F/{REPORT.md,viz/INDEX.md}`; `CONTEXT/ARCHITECTURE.md`.
