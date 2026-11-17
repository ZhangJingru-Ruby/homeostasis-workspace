# P0-unblock REPORT · 2026-11-17 · prpl-ws-0
Spec: `../../sessions/2026-11-17_spec_p0-unblock.md`. Code: `code/homeostasis` branch `w09-perception` @ `4b4746f` (from `4b35cf3`; runs used this exact working tree before commit, so `metrics.json`/`results.json` record HEAD 4b35cf3). KinDER 3f57bb6, kinder-baselines 0c13d8b. Dev seeds 0–2 only; held-out 10–19 untouched. No paid API calls.

## (a) TiPToP env — PASS (subagent; logs in `tiptop_env/`, spot-checked by main thread)
| item | result |
|---|---|
| `pixi install` (references/tiptop) | PASS, ~15 min, `.pixi` 16 GB |
| torch / sm_120 | torch 2.7.1 + CUDA 12.9; capability (12,0); arch list incl. sm_120; 1024² GPU matmul OK |
| SAM-2 (`sam2_segment_objects`, local, sam2.1_hiera_large) | non-empty mask 6,352 px on W08 E1dB `base_seed0_yaw07.png`, hand box; overlay covers the object (`sam2_mask.png`) |
| cuRobo (`TORCH_CUDA_ARCH_LIST=12.0 pixi run install-curobo`, pixi nvcc) | PASS, built in 4 m 12 s |
| cuTAMP (`pixi run install-cutamp`) | v0.0.6; `import curobo, cutamp` OK |
- `git status` in references/tiptop clean (only untracked `.pixi/`, `curobo/`, `cutamp/`).
- Order note [verified]: `tiptop.perception.sam2` imports `tiptop.utils` → `cutamp`; SAM-2 only runs after cuTAMP is installed.
- [not verified] cuRobo motion generation, any cuTAMP solve, SAM-2 quality beyond one image. M2T2 / Gemini not attempted (out of scope).

## (b) Idealized RGB-D sensor — PASS
Cmd: `.venv/bin/python experiments/w09/p0_render_check.py --out <P0>/render_check` (19.8 s). 3 seeds × (5 base-yaw checkpoints × 2 cams + 4 wrist look-up views) = 42 views.
| check | result | criterion |
|---|---|---|
| our RGB vs KinDER `render_*_camera` | max abs diff **0** (all 42 views) | identical |
| FK (whitelist) vs simulator camera pose | ≤ 6.3e-8 m, ≤ 2.9e-7 rad | — |
| cube pixels → world, dist. to GT box surface | n=7,456; median **0.63 mm**, p95 0.78, max 1.06 | ≤5 / ≤10 mm |
| shelf pixels (~3 m) → GT link boxes | n=116,883; median **2.54 mm**, p95 3.09, max 4.10 | ≤5 / ≤10 mm |
| pytest | **14/14** pass (10 old + 4 new) | all pass |
- [verified] Renderer flag `ER_BULLET_HARDWARE_OPENGL` under `p.DIRECT` works headless on ws-0; which backend PyBullet actually used was not instrumented (byte-identical RGB makes it irrelevant for P0).
- [interpretation] Shelf error > cube error is consistent with float32 z-buffer quantization growing ~d² (shelf ~3 m vs cube ~1 m).
- [verified] Wrist views contain pixels at depth = near plane 0.100 m (gripper inside the near clip). P1 must mask depth ≤ near+ε.

## (b′) Finding that changes plan D6 — scan coverage
- [verified] Base-yaw 0→π: cube visible in 1/10 views per seed; **shelf visible in 0/30 views**. Full 360° diagnostic (16 × 22.5°, base+wrist, not saved as artifact): shelf never visible from base camera at any yaw; cube bearing differs by seed (seed 1 ≈ 68–112°, seed 2 ≈ 202–248°, seed 0 ≈ 270–338°).
- Cause [verified]: shelf at (2.0, 2.4), 3.12 m from robot; base camera pitched −45° (sees floor ≲ 1 m). Already in W08 E1d-B receipt (shelf only via wrist look-up). Plan D6 overlooked it.
- Wrist look-up branch (base +45°, joint idx 5 +0.15 rad × 6–9) sees shelf in 4/4 views per seed (identical across seeds: fixed shelf, same motion). This uses a known bearing — **not admissible as a scan protocol** (shelf location is privileged).
- ⇒ D6 needs revision (Ruby): e.g. full 2π base sweep for floor objects + wrist look-up pose with its own 2π sweep for far fixtures; then approach + re-scan.

## (c) Privileged KinDER bilevel baseline — PASS
Cmd: `LAPACK_DIR=$SHIM BLAS_DIR=$SHIM .venv/bin/python experiments/w09/p0_privileged_baseline.py --out <P0>/baseline` (agent params identical to W07 E0-B; agent seed = env seed).
| seed | success (env `terminated`) | steps | planning s | exec s |
|---|---|---|---|---|
| 0 | ✅ | 210 (= W07) | 44.35 cold / **0.61 warm** | 60.7 |
| 1 | ✅ | 217 | 8.20 | 61.8 |
| 2 | ✅ | 190 | 0.66 | 53.4 |
- Videos `baseline/seed{0,1,2}_overview_base_wrist.mp4` (overview | base | wrist, 20 fps) + reset/final PNGs; warm rerun in `baseline/seed0_warm_rerun/`.
- [interpretation] Seed-0 cold planning time is dominated by one-time IKFast (Kinova) compilation; W07's 41.6 s on Mac likely had the same confound. Use warm timings for comparisons.
- Deviation: first attempt failed for all seeds — IKFast build needs static `liblapack.a`/`libblas.a`, absent on ws-0 (only `.so.3`). No sudo: used the documented `LAPACK_DIR`/`BLAS_DIR` env vars pointing to a scratch shim dir with `lib*.a → lib*.so.3` symlinks (ld detects ELF shared objects by content). One-time build; compiled module now in the venv. Fresh setups need the same or `apt install liblapack-dev libblas-dev`.
- [verified, visual] The "cube0" renders with a **book texture** (wrist view, seed 1 final). P2 detector prompts must not assume "red cube".

## Not verified / open
cuRobo/cuTAMP beyond import; renderer backend identity; whether privileged success holds on held-out seeds (P3 runs it matched).
