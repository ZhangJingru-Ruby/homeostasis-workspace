# STATE as of 2026-11-19 (W09: plan 2.0 + S2 done; final sprint done → matched same-robot planner comparison; deck next)
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science paused for engineering (Tom, W07); W09 = Yixuan route step 2 (perceived map → planners). Embodied human tentatively W10.
**Meeting:** next ASSUMED Mon 2026-11-23 (unconfirmed); covers W08 + W09.
## W09 pipeline (frozen) — one entry point
`run_episode(EpisodeConfig)`: scan D6r2 → Gemini-ER-2 + SAM-2 → P2c v1.1 (D3a dims) → KinDER bilevel + D1 → evaluator (KinderProbe + **MC-v1** strict contract). Reproduces P3 65/65 byte for byte. Optional `place_refinement` (GDR) is off by default.
## Evidence (verified unless tagged; details in W09 README + REPORTs)
- **P3** held-out: perceived 10/10 = privileged 10/10. MC-v1 re-score keeps 10/10.
- **E1/E1c:** release gap = g0 + δz + 2δs + 2.5δh + δhx − δcx; clean iff 0 ≤ Δz < 4.55 mm; official success hides off-board releases and reverted collisions. **E2/E3:** pose variants margin ≤ 1 mm; 1 mm depth noise → 11/20 (cube-extent inflation + 3.15 mm shelf-z bias). **S2:** cuTAMP-Kinova shim, pick + carry 3/3.
- **Final sprint (`experiments/F/REPORT.md`, $0):**
  - **MC-v1** (evaluator-only): grasp/carry/release/on-target/penetration/floor proxy/reverts → strict_clean.
  - **GDR** (descend 4 mm and retry on a refused release, robot-own state): held-out strict 30/70 → 65/70 (GDR0) / 66/70 (GDR3). The KinDER planner caps a place raise at 4.55 mm.
  - **Hybrid cuTAMP-Kinova** (cuTAMP pick at base A → shared KinDER nav → cuTAMP held-start place on enclosed board 2) executes in KinDER.
    - F6 = cuTAMP's 5 mm sphere padding.
    - Insertion needs the standing object frame.
    - cuTAMP's aabb placement check fails for rotated boards (use obb).
  - **Matched comparison** (held-out 10–19, n = 10 per cell; strict clean privileged / perceived):
    - KinDER 10/10 / 10/10 (perceived margin 0.6–2.4 mm); cuTAMP + GDR0 9/10 / 10/10; cuTAMP compensated 7/10 / 1/10; cuTAMP native 0 / 0 (release band). Planning 0.6 s vs 15–17 s.
- **Lesson [interpretation]:** placement/release semantics, not TAMP search, separate the planners. Planning margins and release tolerance should be decoupled by contact-triggered release.
- **Caveats:** hybrid (shared nav, base poses from KinDER's plan); one shelf (n_eff = 1); idealized depth; cached detections; static scene, one object. KinDER has no floor body: the R2 grasp fingertip AABB is up to 1.5 mm below the floor (17.5 mm at σ = 2 mm).
## Open (Ruby decides)
- Deck wording: "Level 4 at stated scope" (hybrid, n_eff = 1) or weaker.
- GDR as the default execution layer. W10: rerun D on E2 variants + E3 noise ($0) / perception bias fixes / D3(b). Embodied human.
- Outward-facing: upstream reports (cuTAMP rotated-surface AABB, `get_world_cfg` in-place bug). F4 citation. Meeting date.
## Code / env (prpl-ws-0)
- `code/homeostasis` `w09-final` @ `55dfc58` (eval frozen `104d607`), pushed, pytest 175/175; `w09-perception` @ `31edf5a`, `w09-s2-cutamp` @ `d30fa12` untouched. New: `eval/manipulation_contract.py`, `planning/place_refinement.py`, `experiments/w09/f_*.py`, `s2/cutamp_shelf.py` (6-patch shim).
- PRPL repos clean (kindergarden `3f57bb6`, kinder-baselines `0c13d8b`); tiptop `d8f5afd` / cuTAMP `e206ab8` / cuRobo `b5fad1d` clean. venv py3.11; pixi for cuTAMP and detection; keys in `~/.secrets`.
- **Paid API, W09 cumulative: $5.672 ledgered** (P2b 2.512, P2c 0.136, P3 1.259, E2 1.765); final sprint $0. The earlier "$1.765" covered only 11-18.
## Next step
Deck Sat–Sun from V1–V9 (V9-A comparison, V9-B real GIF, V9-C anatomy, V9-B1 GDR) with scope captions. Then Ruby decides W10.
## Pointers
W09 README; sessions `2026-11-19_final-sprint.md`, `2026-11-19_spec_final-sprint.md`; `experiments/F/{REPORT.md,EXEC_LOG.md,viz/INDEX.md}`; `CONTEXT/ARCHITECTURE.md`.
