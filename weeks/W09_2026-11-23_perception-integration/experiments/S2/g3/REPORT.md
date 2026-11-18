# S2 G3 REPORT — frozen v1.2 cuTAMP Kinova trajectories executed in KinDER (2026-11-18)

Spec: `sessions/2026-11-18_spec_g3-execute-v1-2-trajectory-in-kinder.md` v1, committed and pushed before the run (workspace `6fcc1d8`). Ran 07:14–07:19 EST, CPU only, $0, wall 3 min 50 s. Code: `code/homeostasis_s2/experiments/w09/s2/g3_execute.py` on `w09-s2-cutamp`. Read-only repos clean before and after (`logs/`). The npz sha256 values match `S2/smoke/manifest.json` for seeds 0/1/2.

Command (`command.txt`): `code/homeostasis/.venv/bin/python code/homeostasis_s2/experiments/w09/s2/g3_execute.py --workspace . --plans …/S2/smoke/G2/cutamp_v1.2 --manifest …/S2/smoke/manifest.json --pick_state …/G2/g2a_pick_state.json --p3_root …/P3/dev --out …/S2/g3`

Labels: **hybrid** (shared KinDER R1 navigation, 2 env steps, then cuTAMP Kinova-local manipulation). **Privileged** dev-seed-0 scene, 3 solver seeds of the same scene. Default `KinematicShelf3D-o1-v0` config (`max_action_mag` 0.2).

## Results
| seed | start ok | env steps | silent reverts | max track err (rad) | KinDER grasp | carry: attach drift / max lift | release (predicted: rejected) | pick / carry |
|---|---|---|---|---|---|---|---|---|
| 0 | ✓ base err 3e-9, q err 9e-8 | 260 | 0 | 8.1e-10 | ✓ (robot & cube grasp_active = 1) | 1.1e-7 m / 5.78 cm | rejected; cube bottom **7.4 mm** above floor | **PASS / PASS** |
| 1 | ✓ | 259 | 0 | 9.3e-10 | ✓ | 1.3e-7 m / 5.67 cm | rejected; **6.7 mm** | **PASS / PASS** |
| 2 | ✓ | 235 | 0 | 9.3e-10 | ✓ | 2.1e-7 m / 5.82 cm | rejected; **6.1 mm** | **PASS / PASS** |

No waypoint needed splitting: every |Δ| was ≤ 0.2 rad. At grasp, cube-in-EE = (≈0, ≈0, +15.3 mm), matching the cuTAMP grasp (S2-smoke G2-lite(d)). Videos: `seed*/overview.mp4` (master) and `overview.gif` (every 3rd frame, 0.5×). Per-step logs: `seed*/steps.jsonl`.

**Verdict (pre-registered):** 3/3 → "cuTAMP Kinova-local pick + carry executes in KinDER (shared KinDER navigation, privileged scene)".

## Findings
- [verified] The cuRobo sphere model and KinDER's exact pybullet geometry did not disagree anywhere along 3 × ~230 executed steps: 0 reverts. That covers both the free motion and the motion with the held cube.
- [verified] The release was rejected in 3/3, as predicted, because Shelf3D surfaces = {"shelf"} (`shelf3d.py:220`).
- **[verified, new: F6, placement-tolerance mismatch]** At "open" the cube sits 6.1–7.4 mm above the floor. That is beyond KinDER's 5 mm release threshold (`min_placement_dist`), so the release would fail **even on a valid KinDER surface**.
  - Source: `place_4dof_sampler` draws z_offset ∈ [1, 10] mm above the surface, and cuTAMP's `StablePlacement *_support` tolerance is 1 cm (`scripts/utils.py:77-86`).
  - [interpretation] The split of the 6–7 mm between z_offset and sphere padding is unmeasured.
  - Implication: a shelf-placement demo needs a tighter support tolerance and/or z-offset range. The tolerance is a config dict we pass ourselves; the sampler range is hard-coded, so changing it would be a 4th patch.

## Deviations
None from the spec. Note: the navigation phase was only 2 env steps, because P3's post-scan base is already near the pick pose.

## [verified] vs not
- [verified] Start-state equality; per-step joint tracking; KinDER grasp acquisition; rigid carry; release rejection and its cause; F6 heights.
- [not verified]
  - A completed place in KinDER;
  - shelf placement or insertion (F2), base motion between pick and place (F1), goal-layer semantics (F3);
  - perceived (R2) scenes;
  - other dev/held-out seeds;
  - gripper yaw about the approach axis (KinDER's marker rule ignores it);
  - collisions with the floor (KinDER has no floor object, so floor contact is unchecked in execution).
