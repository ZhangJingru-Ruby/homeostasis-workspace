# Spec P0-unblock · 2026-11-17 · W09 plan §3 P0 (a–c)
**Goal:** On prpl-ws-0, remove the three blockers for the perception loop: (a) TiPToP pixi env + SAM-2 on RTX 5090, cuRobo/cuTAMP build attempt; (b) headless RGB-D re-render from KinDER with validated metric depth; (c) privileged KinDER bilevel-planner baseline reproduced on ws-0.
**Scientific question served:** Can a perceived (camera + depth) Shelf3D state replace the privileged one for KinDER TAMP? P0 only establishes the sensor channel (D1: sim depth = idealized sensor) and the privileged reference row of the 2×2 table; it makes no perception claim.
**Mode:** IMPLEMENTATION in `code/homeostasis` on new branch `w09-perception` from `main` (expect HEAD `4b35cf3`); commit locally, do not push. READ-ONLY for `code/kindergarden`, `code/kinder-baselines`, `references/tiptop` source (pixi may create untracked `.pixi/`, `curobo/`, `cutamp/` inside `references/tiptop`).

## Inputs
- Workspace `~/Ruby/homeostasis-workspace`; venv `code/homeostasis/.venv` (py3.11; kinder 3f57bb6, kinder-baselines 0c13d8b, bilevel_planning 0.1.4).
- Env `kinder/Kinematic3DShelf3D-o1` (exact id as used in `homeostasis/src/homeostasis/adapters/kinder.py`); dev seeds **0, 1, 2** only. Held-out seeds 10–19 must NOT be run or viewed.
- Camera code: `.venv/.../pybullet_helpers/camera.py:capture_image` (discards depth); camera configs `kinder/envs/kinematic3d/base_env.py:96-117`; existing FK/intrinsics `homeostasis/adapters/kinder_proprioception.py`.
- Privileged reference: `weeks/W07_2026-11-09_from-tidying-to-helping/experiments/E0B/run_e0b.py` + `sessions/2026-11-08_session_E0B_shelf3d_smoke.md` (seed 0: success, 210 steps, 41.6 s planning on Mac).
- TiPToP `references/tiptop@d8f5afd`: `pixi.toml` (tasks install-curobo / install-cutamp), `tiptop/perception/sam2.py`.

## Tasks
1. Branch check: `git -C code/homeostasis status` clean and HEAD == 4b35cf3 → create `w09-perception`.
2. **(a, background)** In `references/tiptop`: `pixi install`. Then `pixi run python -c` check: `torch.__version__`, `torch.cuda.get_device_capability()`, `torch.cuda.get_arch_list()` contains sm_120, one GPU matmul. Run TiPToP `sam2_segment_objects` on one W08 `experiments/E1dB` PNG with a hand-written box (download public SAM-2 weights as tiptop expects; no API). Then `TORCH_CUDA_ARCH_LIST=12.0 pixi run install-curobo` and `pixi run install-cutamp`; test `import curobo, cutamp`. Time-box cuRobo/cuTAMP to 60 min total.
3. **(b)** Add `src/homeostasis/adapters/kinder_rgbd.py`: re-issue `p.getCameraImage` with the identical view/projection/renderer arguments `capture_image` uses for base and wrist cameras; return RGB, linear metric depth (`d = far*near/(far-(far-near)*z)`, near 0.1, far 100 — verify values from code), intrinsics K, camera pose from **whitelisted proprioception FK only**. Segmentation mask returned only through an evaluator-only function (oracle). Record which renderer is actually active under `p.DIRECT` on ws-0.
4. Script `experiments/w09/p0_render_check.py` (seeds 0–2, reset view + 4 yaw steps via `env.step`): (i) our RGB vs `render_base_camera()`/`render_ee_camera()` pixel diff; (ii) back-project cube pixels (oracle seg mask, evaluator only) to world, distance to GT cube box surface; (iii) same for shelf. Save PNG overlays + depth colormaps + `metrics.json`.
5. Tests `tests/test_kinder_rgbd.py`: shapes/dtypes, finite depth, K from fov matches existing calibration, estimator-facing API exposes no seg/oracle fields. Run full `pytest`.
6. **(c)** `experiments/w09/p0_privileged_baseline.py`: port `run_e0b.py` logic (no kinder edits); seeds 0–2; record success, steps, planning time, env success flag; save overview-camera MP4 per seed.
7. Write `REPORT.md`; commit code on `w09-perception` with message referencing this spec.

## Constraints
No paid API calls (no Gemini/OpenAI). No edits/patches to kinder, kinder-baselines, tiptop tracked files. No data deletion; never run an install script path that would `rm -rf` an existing `curobo/`/`cutamp/` — stop instead. W08 frozen code/artifacts untouched. No tuning; seeds fixed. No sudo/system CUDA installs.

## Acceptance criteria
- A: pixi env built; torch sees sm_120 capability (12,0) and GPU matmul OK; SAM-2 returns a non-empty mask. cuRobo/cuTAMP = PASS/FAIL with log (FAIL does not fail P0).
- B: RGB re-render identical to KinDER (max abs diff 0) or diff explained; cube-pixel back-projection median distance to GT box surface ≤ 5 mm and p95 ≤ 10 mm on seeds 0–2; shelf likewise reported; pytest all pass.
- C: seed 0 privileged run succeeds (env success flag); steps compared to W07 (210); seeds 1–2 outcomes reported whatever they are.

## Outputs
- Code: `code/homeostasis` branch `w09-perception` (adapter, 2 scripts, test).
- `weeks/W09_2026-11-23_perception-integration/experiments/P0/`: `tiptop_env/` (versions, logs, SAM-2 mask PNG), `render_check/` (PNGs, metrics.json), `baseline/` (MP4s, results.json), `REPORT.md` (≤40 lines: commands, results table, deviations, [verified] vs not, commit SHA).

## Stop conditions
HEAD ≠ 4b35cf3 or dirty tree; pixi install fails on dependency resolution; torch lacks sm_120; a step would require editing upstream source, sudo, a paid API, or a private repo (M2T2/FoundationStereo — not needed here); depth back-projection error > 2 cm (frame/linearization bug: report, don't patch around); privileged seed 0 fails. On stop: write REPORT.md with what was observed and halt.
