# STATE as of 2026-11-18 (W09: plan 2.0 executed — E1/E1b/E1c, S1, E2, E3, viz pack; S2 Kinova cuTAMP pick+carry in KinDER; deck next)
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only; outcome vector (SR_G, Mess, AccessFailures, Moves); no approved scalar. Latest: W06 `docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md`. Science paused for engineering (Tom, W07); W09 = Yixuan route step 2 (perceived map → planners). Embodied human tentatively W10.
## Meetings
- Next meeting ASSUMED Mon 2026-11-23 (unconfirmed); covers W08 + W09.
## W09 pipeline (frozen) — one entry point
`run_episode(EpisodeConfig)` (S1): scan D6r2 → Gemini-ER-2 + SAM-2 → P2c v1.1 (D3a dims) → KinDER bilevel + D1 → evaluator probe (release gap, reverts, on_top, clean). Reproduces P3 65/65 byte for byte. E1/E2/E3 are configs.
## Evidence (verified unless tagged)
- **P3** held-out: perceived 10/10 = privileged 10/10.
- **Release-gap model** (E1/E1b/E1c): gap = g0 + δz + 2δs + 2.5δh + δhx − δcx (δ = belief − truth).
  - KinDER clean iff 0 ≤ Δz < 5 − g0 (g0 0.38–1.42 mm, depends on geometry).
  - Δz < 0 collides (KinDER's revert masks it); Δz above the window → release refused.
  - D3(b) no-go.
- **S1:** P3 R2 margin to the release limit is only 0.40–2.38 mm.
- **E2** (7 shelf configs, 14 new seeds, $1.765):
  - R2a clean 6/6 on pose variants (margins 0.33–1.04 mm), 0/6 with wrong spacing, 2/2 with wrong thickness (ICP compensation).
  - Model 13/13. R1: the planner times out at spacing ≤ ~0.24. R2f 0/14.
- **E3** depth noise (150 episodes):
  - Clean 10/10 → 11/20 at iid 1 mm → 4/20 at 2 mm → 0/20 at 20 mm.
  - Failure = release refused: the cube-extent min/max fit inflates under noise, on top of a systematic +3.15 mm shelf-z bias (present on every pose).
  - Model 117/121 at outcome level; the gap-level prediction is falsified ([interpretation] cube-yaw channel).
- **Lessons:** the planner sets the accuracy spec; KinDER "official success" has loopholes (release near any surface; colliding steps reverted), so report clean / on_top too.
- **S2** (S2 session, $0, privileged dev seed 0 × 3 solver seeds; `experiments/S2/{smoke,g3}/REPORT.md`):
  - cuTAMP v0.0.6 + cuRobo Kinova Gen3 via a 3-patch runtime shim (no upstream edits); motion plans 3/3. **G3: frozen trajectories executed in KinDER 3/3 pick + carry**, 0 reverts. Release rejected (Shelf3D surfaces = {shelf}).
  - **F6:** cuTAMP places 6–7 mm above the surface vs KinDER's 5 mm rule. [interpretation] Same release bottleneck as E1/E3.
- **Caveats:** idealized depth (except E3); static scene, single object; n = 2 per config in E2; undated Gemini preview.
## Open (Ruby decides)
- W10 direction: (a) place-on-contact planner skill (removes the window); (b) perception fixes (percentile cube extents, shelf-z bias); (c) D3(b). Plus the embodied human.
- S2: accept "Kinova-local cuTAMP pick + carry in KinDER (shared nav, privileged)" as the Friday deliverable? Shelf placement = new spec (F1 nav, F2 insertion, F6 tolerance); matched V9 not available. Also open: F4 citation, upstream `get_world_cfg` bug report (outward-facing), meeting date.
## Code / env (prpl-ws-0)
- `code/homeostasis` `w09-perception` @ `31edf5a`, pushed, pytest 160/160.
  - New: `pipeline/` (config, episode), `eval/kinder_probe.py`, `planning/kinder_patch.py` (D1).
  - CLIs: `run_episode.py` (`--preset P3/E1`, `--config`, `--scan-only`), plus `s1_/e2_/e3_check.py`.
- S2: branch `w09-s2-cutamp` @ `d30fa12`, pushed (worktree `code/homeostasis_s2`, `experiments/w09/s2/`). TiPToP pixi: cuRobo `b5fad1d`, cuTAMP `e206ab8`.
- PRPL repos clean (kindergarden `3f57bb6`, kinder-baselines `0c13d8b`). venv py3.11; pixi env for detection and rerun; keys in `~/.secrets`.
- Paid API under the delegated $10 cap: $1.765 (E2 only).
## Next step
Meeting deck (W08 + W09) Sat–Sun from V1–V8 and the REPORTs (V6 not regenerated with V). Then Ruby decides W10 and S2.
## Pointers
W09 README; sessions `2026-11-18_E1-S1-E2-E3.md`, `2026-11-18_S2-cutamp-kinova.md`; REPORTs in `experiments/{E1,E1c,S1,E2,E3,vizpack}`; `CONTEXT/ARCHITECTURE.md` (updated).
