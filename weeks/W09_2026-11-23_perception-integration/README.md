# W09 · 2026-11-23 (meeting ASSUMED) · Perception Integration
**Goal:** Closed loop camera scan → TiPToP perception → perceived Shelf3D state → KinDER planner → execution; present W08 + W09 (W08 meeting 2026-11-16 skipped, workstation blockage).
**Plan:** `docs/plan.md` (approved 2026-11-17, D1–D6; supersedes W08 plan_tiptop).
**P0 (2026-11-17) PASS:** TiPToP pixi env + sm_120 + SAM-2 + cuRobo/cuTAMP on prpl-ws-0; idealized RGB-D validated (cube 0.63 mm, shelf 2.5 mm); privileged KinDER baseline seeds 0–2 success. `experiments/P0/REPORT.md`, spec `sessions/2026-11-17_spec_p0-unblock.md`.
**P1 (2026-11-17) PASS:** one-episode base + wrist look-up scan, fused map, robot self-filter, TiPToP H5 cross-check, Rerun `.rrd`, map-progress GIF/MP4. `experiments/P1/REPORT.md`, spec `sessions/2026-11-17_spec_p1-scan-fusion.md`.
**Findings:** shelf n_eff = 1 (seeds vary cube only); object is a book; scan blind ring r 1.4–1.8 m (fix before held-out).
**Next:** P2 detector bake-off + mask fusion + shelf layers + approach/re-scan (needs OPENAI key); P3 closed loop on held-out 10–19; slides.
**Code:** `code/homeostasis` branch `w09-perception` (19dd01e, local). Session: `sessions/2026-11-17_W09-plan-P0-P1.md`.
