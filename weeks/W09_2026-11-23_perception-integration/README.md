# W09 · 2026-11-23 (meeting ASSUMED) · Perception Integration
**Goal:** Closed loop camera scan → TiPToP perception → perceived Shelf3D state → KinDER planner → execution; present W08 + W09 (W08 meeting 2026-11-16 skipped, workstation blockage).
**Plan:** `docs/plan.md` (approved 2026-11-17, D1–D6; supersedes W08 plan_tiptop).
**P0 (2026-11-17) PASS:** TiPToP pixi env + sm_120 + SAM-2 + cuRobo/cuTAMP on prpl-ws-0; idealized RGB-D validated (cube 0.63 mm, shelf 2.5 mm); privileged KinDER baseline seeds 0–2 success. `experiments/P0/REPORT.md`, spec `sessions/2026-11-17_spec_p0-unblock.md`.
**P1 (2026-11-17) PASS:** one-episode base + wrist look-up scan, fused map, robot self-filter, TiPToP H5 cross-check, Rerun `.rrd`, map-progress GIF/MP4. `experiments/P1/REPORT.md`, spec `sessions/2026-11-17_spec_p1-scan-fusion.md`.
**P2a (2026-11-17) PASS:** scan protocol `W09-P2-D6r2` = c_mid3_k16 (Ruby approved). It replaces P1's blind spots: corners r 1.34–1.41 m in P1, and r≈0.3 m in the v1 choice. With it every feasible (cell, yaw) is seen at ≥200 px in ≥2 views. OWLv2 large/base installed in the pixi env and smoke-tested. `experiments/P2a/{blindring,owlv2}/REPORT.md`, spec `sessions/2026-11-17_spec_p2a-blindring-owlv2.md`.
**Findings:** shelf n_eff = 1 (seeds vary cube only); object is a book; cube yaw always 0 in Shelf3D; the "80% spawn-square" blind-ring figure was not reproduced (94–97%).
**P2b (2026-11-17) DONE:** detector FROZEN = Gemini-ER-2-preview (recall 0.98, FP 1.8%). OWLv2-L 0.81 and gpt-5.5 0.16 rejected. `experiments/P2b/REPORT.md`, `docs/2026-11-17_method_freeze_detector.md`, V4 grid.
**P2c (2026-11-17) DONE/FROZEN:** perceived scene from scan; all dev targets met (cube 2 mm, shelf 4 mm, 0 phantoms). `experiments/P2c/REPORT.md`, V3 visuals.
**P3 (2026-11-17) DONE:** held-out 10–19: R2 perceived 10/10 = R1 privileged 10/10; pre-registered R2f 0/10 → planner-facing fixes D1 (place-z patch) and D2 (shelf front rule). `experiments/P3/REPORT.md`, V5 videos, V6 figure.
**Plan 2.0 (2026-11-18):** `docs/plan2.0.md` approved E1 tolerance map, S1 entry point, E2 shelf variation, E3 depth noise (Wed–Fri), D3(b) after E1; cuTAMP comparison required, scope TBD in chat. Session `sessions/2026-11-18_plan2-review.md`.
**Next:** `/spec` E1 → run; then S1/E2/E3; meeting deck Sat–Sun.
**Code:** `code/homeostasis` branch `w09-perception` (a751bb9). Sessions: `sessions/2026-11-17_W09-plan-P0-P1.md`, `sessions/2026-11-17_P2-P3-closed-loop.md`.
