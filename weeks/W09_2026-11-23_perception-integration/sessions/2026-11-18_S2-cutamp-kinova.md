# 2026-11-18 · S2 — Kinova-native cuTAMP: audit → smoke → KinDER execution (Work, Claude Code)

**Goal:** plan2.0 (rev. `1407475`) S2/G5 — a credible path from our Shelf3D state to cuTAMP planning + execution for *our* TidyBot+Kinova (no Franka stand-in).

**Discussed**
- Audit (read-only): cuTAMP v0.0.6 has no Kinova or mobile-base module. cuRobo `b5fad1d` ships a `kinova_gen3` config whose arm chain is identical to KinDER's tidybot-kinova. M2T2 is optional. Robot dispatch happens at 3 points.
- Risks: F1 base must move between pick and shelf (cuTAMP starts HandEmpty); F2 enclosed-layer insertion vs top-down grasp; F3 `goal_reached` checks z only; F4 "cuTAMP did Kinova" unsourced; F5 shim vs fork.
- v1 G0 `book_shelf` failed: not a README demo, closed shelf [hypothesis].
- v1.1 G2-lite (pick-only) failed only at the final post-pick retract: the attached cube rests flush on the floor [interpretation].
- Upstream bug: cuTAMP `get_world_cfg(include_movables=True)` extends `env.movables` in place. It crashed run 1; worked around in scratch code.

**Decided (Ruby, chat):** S2-smoke with the runtime shim on a separate branch; amendment v1.1 G0′ = README demos; v1.2 G2-lite goal `On(cube0, floor) ∧ HandEmpty`; G3 = execute the frozen v1.2 trajectories in KinDER; commit + push before and after each run.

**Results** ($0, privileged dev-seed-0 scene, 3 solver seeds), all [verified]:
- G0′ PASS; G1 PASS (FK ≤ 0.0003 mm, IK 20/20, 3-patch shim); G2-lite v1.2 motion plans 3/3, KinDER grasp-zone check 3/3 (EE +15.3 mm, as predicted).
- **G3: pick + carry executed in KinDER 3/3**: 0 silent reverts, KinDER grasp acquired, rigid carry. Release rejected as predicted (Shelf3D surfaces = {shelf}).
- **F6:** cuTAMP leaves the cube 6–7 mm above the surface (z_offset ∈ [1, 10] mm, 1 cm tolerance), but KinDER releases only at ≤ 5 mm.

**Produced**
- `docs/2026-11-18_S2_kinova_cutamp_feasibility.md` (+ update note); specs `sessions/2026-11-18_spec_s2-smoke-with-runtime-shim.md` (v1, v1.1, v1.2) and `sessions/2026-11-18_spec_g3-execute-v1-2-trajectory-in-kinder.md`.
- `experiments/S2/smoke/REPORT.md`, `experiments/S2/g3/REPORT.md` (+ MP4/GIF, manifests); code `homeostasis` branch `w09-s2-cutamp` @ `d30fa12` (worktree `code/homeostasis_s2`).

**Open / next (Ruby):**
- Accept "Kinova-local cuTAMP pick + carry executes in KinDER (shared navigation, privileged)" as the S2 Friday deliverable? Shelf placement needs a new spec (F1 navigation, F2 insertion, F6 tolerance); risky before Friday.
- Untested: R2 perceived scenes, other seeds, gripper yaw, a completed place. F4 citation; whether to report the `get_world_cfg` bug upstream (outward-facing).
