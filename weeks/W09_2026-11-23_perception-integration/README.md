# W09 · 2026-11-23 (meeting ASSUMED) · Perception Integration
**Goal:** closed loop: camera scan → TiPToP perception → perceived Shelf3D state → KinDER planner → execution. Present W08 + W09 (W08 meeting skipped).
**Plan:** `docs/plan.md` (P0–P3, 2026-11-17) → `docs/plan2.0.md` (E1/S1/E2/E3, 2026-11-18).
**P0–P3 (2026-11-17) DONE:** env + idealized RGB-D; D6r2 scan; detector frozen = Gemini-ER-2 (recall 0.98); P2c scene (cube 2 mm, shelf 4 mm). P3 held-out: perceived 10/10 = privileged 10/10; pre-registered v1.0 0/10 → D1 (place-z patch) + D2 (front rule). `experiments/P0…P3/`.
**E1/E1b/E1c (2026-11-18):** release-gap model gap = g0 + δz + 2δs + 2.5δh + δhx − δcx; clean iff 0 ≤ Δz < 5 − g0; D3(b) no-go. `experiments/E1/`, `E1c/`; V6b, V6c.
**S1:** `run_episode(EpisodeConfig)` reproduces P3 65/65 byte for byte. H6 falsified: R2 margin to the release limit is only 0.40–2.38 mm. `experiments/S1/`, V1, `CONTEXT/ARCHITECTURE.md`.
**E2:** 7 shelf configs × 2 new seeds ($1.765). Pose variants clean 6/6 (margin ≤ 1 mm), wrong spacing 0/6; model 13/13; planner times out at tight spacing. `experiments/E2/`, V8.
**E3:** depth noise: clean 11/20 at 1 mm, 0/20 at 20 mm. Cube-extent inflation plus the +3.15 mm shelf-z bias → release refused. `experiments/E3/`, V7.
**Viz pack:** V5 GIF, V2c (D6r2), V3 Rerun shots, V5b failure anatomy. `experiments/vizpack/`.
**S2 (2026-11-18, $0):** Kinova-native cuTAMP via a 3-patch runtime shim (cuRobo Kinova = KinDER arm). Pick-and-place motion plans 3/3 (privileged dev seed 0). **G3: pick + carry executed in KinDER 3/3, 0 reverts.** Release rejected (Shelf3D surfaces = {shelf}); F6: cuTAMP places 6–7 mm above the surface vs KinDER's 5 mm. No matched V9. `docs/2026-11-18_S2_kinova_cutamp_feasibility.md`, `experiments/S2/{smoke,g3}/REPORT.md`.
**Next:** deck Sat–Sun. Ruby decides the W10 direction, S2, and the meeting date.
**Code:** `code/homeostasis` `w09-perception` @ `31edf5a`. S2: `w09-s2-cutamp` @ `d30fa12`. Sessions: `2026-11-17_*`, `2026-11-18_plan2-review.md`, `2026-11-18_E1-S1-E2-E3.md`, `2026-11-18_S2-cutamp-kinova.md`.
