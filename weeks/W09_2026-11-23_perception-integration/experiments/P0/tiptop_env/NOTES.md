# P0 (a) TiPToP env on prpl-ws-0 (RTX 5090, driver 580) - 2026-11-17
Repo references/tiptop @ d8f5afd; tracked files untouched (git status --short empty; .pixi/curobo/cutamp untracked/ignored).
Commands (cwd references/tiptop):
1. pixi install                                   -> PASS (15 min)
2. pixi run python -c (torch checks)              -> PASS: torch 2.7.1 (cuda 12.9), capability (12,0), arch list has sm_120, 1024x1024 GPU matmul ok
3. TORCH_CUDA_ARCH_LIST=12.0 pixi run install-curobo -> PASS (4 min; pixi cuda-toolkit nvcc, no system nvcc needed)
   pixi run install-cutamp                        -> PASS (cuTAMP v0.0.6); import curobo, cutamp -> OK
4. SAM-2: tiptop.perception.sam2.sam2_segment_objects (local mode; sam2.1_hiera_large.pt auto-downloaded, 898MB)
   input E1dB/base_seed0_yaw07.png, hand box x385-500,y155-262 -> mask (1,1,360,640), 6352 px, overlay sam2_mask.png (visually covers the cube) -> PASS
Notes:
- Import of tiptop.perception.sam2 pulls tiptop.utils -> cutamp, so SAM-2 only runs after install-cutamp (first attempt failed with ModuleNotFoundError: cutamp; reordered, no patching).
- curobo/cutamp dirs were confirmed absent before installers. Scripts clone from GitHub (public) at main / tag v0.0.6.
- Disk: .pixi 16G, curobo 242M, cutamp 15M, SAM-2 ckpt in tiptop cache dir.
[verified] all above (logs here). [not verified] cuRobo kernels beyond import (no motion-gen run), cuTAMP solve, SAM-2 accuracy (one image only).
