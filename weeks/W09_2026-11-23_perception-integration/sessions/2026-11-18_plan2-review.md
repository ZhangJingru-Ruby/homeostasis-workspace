# Session 2026-11-18 · W09 review → plan 2.0
**Goal:** /start review (weekly goal, distance, drift, demo-ready outcome), plain-language explanation of the engineering progress, re-plan Wed–Fri.

**Discussed**
- Ruby: no rush on science; embodied human tentatively next week (W10). Focus now = engineering structure integrity, real milestone progress, clear visualization, small experiments with rich insight.
- Plain explanation of the P3 lesson: pre-registered 0/10 = KinDER planner returned "No plan" because its place height ignores shelf z (tolerance ~1–2 mm) and the shelf's yaw-π front is ambiguous in the point cloud. This is brittleness of a planner built for privileged input, not poor planner performance; after D1/D2 it is 10/10, ~0.7 s.
- Existing visuals [verified]: V5 side-by-side MP4 (seeds 10, 14), 40 per-run overview MP4s, V6 png. V6's shelf-error lines are flat across seeds, which makes shelf n_eff = 1 visible.
- TiPToP audit [verified, references/tiptop d8f5afd]: cuTAMP robot modules = franka, franka_robotiq, ur5 (fixed-base); no mobile-base/Kinova mention; simulator = droid-sim-evals (IsaacLab, Franka). [interpretation] Executing cuTAMP inside KinDER needs an embodiment port, W10+ scale.
- Ruby asked whether to evaluate the TiPToP planner before E1–E3. Answer: E1 measures the planner, E2/E3 measure perception; none modifies the planner, so they are needed regardless.
- Proposed but NOT approved: cuTAMP "Path B" (same perceived scene, Franka, plan-only) and a read-only cuTAMP feasibility audit.

**Decided** (DECISIONS)
- E1 tolerance map, S1 single entry point, E2 shelf-variation set V, E3 depth-noise ablation: approved.
- Two-planner comparison (KinDER vs TiPToP: stats chart + good/bad GIF) is required; scope and timing decided in chat, kept out of plan 2.0.
- D3(b) go/no-go after E1.

**Produced:** `docs/plan2.0.md` (gaps G1–G4, items, schedule, viz table V1–V9, discipline).

**Open / next**
- [critique, proposed] V never changes shelf z, so E2 tests D1 only through perception error; add a 7th config (shelf z +30 mm)?
- P4 Q2 (no yaw variants) and Q3 (re-scan → W10) not explicitly answered; meeting 2026-11-23 unconfirmed.
- Next: `/spec` E1 from P4 draft Part A.
