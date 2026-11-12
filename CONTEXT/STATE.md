# STATE as of 2026-11-12 (W08 E0 reviewed; E1 RGB capture complete)

## Canonical formulation (unchanged)
Q: when should a household robot intervene (WAIT / MOVE one object to legal placement) to maintain hidden household-specific preferred placements theta without disrupting resident's unfinished activities? Robot sees only public history H_t; PARKED/RELEASED, commitments, future needs hidden. Outcomes = vector (SR_G, Mess, AccessFailures, Moves), no approved scalar. Latest: weeks/W06_*/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
- Unresolved: WHEN/WHERE placement; b1 (perception into unchanged planner) vs b2 (uncertainty into decisions); 4-vector vs ONE cost metric (Greg); Kitchen vs Entryway. W07 human-effort/preference-burden metrics are PROPOSED.

## Scientific evidence (synthetic, not real-user validation)
- [verified] W06 Exp W v2: Wait60 SR 94.1/84.5/84.0% vs privileged release-aware 99.9/99.7/99.8%; loss = PREEMPTED 270/743/773.
- [verified] W06 Pure Agent 100-case probe: 98 valid, $1.3633; PublicGap75 SR < Wait60 (one weak rule, not proof of no public signal).
- [hypothesis] Public history carries calibrated info enabling better-than-fixed-wait intervention (untested).

## Engineering evidence
- [verified] W07 E0-A: SESAME fully observed; TAMP input is privileged ObjectCentricState, no camera→state path, no human/preference model. W07 E0-B: Shelf3D-o1 seed 0 outcome A, planning 41.6s, 210 steps; not perception validation.
- [verified] W08 F0–F3: PR-F1 patches archived; Architecture v0 approved 2026-11-11; homeostasis private repo created (base 445ab10); pinned kindergarden 3f57bb6 and kinder-baselines 0c13d8b; F3 smoke 4/4.
- [verified] W08 E0 (2026-11-12): three local editable packages installed in homeostasis venv via uv; seeded Shelf3D-o1 reset and actual observation→state conversion succeed; 4/4 smoke tests. Fresh clone still needs manual editable installs.
- [verified] W08 E1 RGB (2026-11-12): seed-0 overview/base/wrist 360×640 frames and grid archived at weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/experiments/E1/. Three-camera access uses a private KinDER wrapper attribute pinned to 3f57bb6. No depth, intrinsics, extrinsics, or verified frame convention in artifact.
- [interpretation] Base sees mostly floor; wrist target is at image edge. Camera-only object localization for E2 is unproven. E1 plan's calibration/visibility portion remains open; no E2/TAMP camera-input run.

## W08 direction and constraints
- Perception-first priority approved by Ruby 2026-11-11: camera observations → estimated scene → existing TAMP → manipulation. Option B (human embodiment) optional after A evidence; no human-benefit claims. docs/plan.md is active checklist.
- PR-F1 remains PAUSED. [missing evidence] working_diff_backup.patch origin unclear; preserve ba37c7f until clarified.
- pro6000 was unreachable as of 2026-11-08; server-only commits ebf0709f and 64263de8 missing. W08 meeting 2026-11-16 is ASSUMED.

## Next discriminating work
- Assess target visibility over frozen seeds/robot poses and extract verified camera intrinsics/extrinsics before using RGB for world-frame estimation. Keep privileged poses offline for evaluation only.
- Then E2–E5 per W08 plan. No scientific formulation or metric change approved by this engineering smoke check.

## Pointers
- W08: weeks/W08_2026-11-16_from-privileged-state-to-robot-perception/README.md; spec, receipt, and review in sessions/; archived E1 artifact in experiments/E1/.
- Code: code/homeostasis (separate private repo); pinned code/kindergarden and code/kinder-baselines remain read-only dependencies.
