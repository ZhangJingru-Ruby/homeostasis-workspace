# E1: Camera Frame Capture — Implementation Proposal

**Date:** 2026-11-12  
**Prerequisite:** E0 dependency installation complete  
**Scope:** Capture real robot camera frames with full provenance from KinematicShelf3D-o1-v0

## Objective

Produce the first evidence artifact: a same-seed **overview/base/wrist image grid** with exact environment and camera provenance, demonstrating that:
1. The official KinDER camera APIs exist and work
2. RGB images are available (depth availability TBD)
3. Camera parameters (intrinsics, extrinsics) can be extracted
4. No privileged object state is used as estimator input

## API Contract (from kindergarden @ 3f57bb6)

**Source:** `src/kinder/envs/kinematic3d/base_env.py:756-766`

```python
def render_all_cameras(self) -> dict[str, NDArray[np.uint8]]:
    """Render from all cameras and return as a dictionary.
    
    Returns:
        Dictionary with keys "overview", "base", "wrist" mapping to images.
    """
    return {
        "overview": self.render(),           # overview camera (default render)
        "base": self.render_base_camera(),   # base-mounted camera
        "wrist": self.render_ee_camera(),    # end-effector/wrist camera
    }
```

**Individual camera methods:**
- `render_base_camera()` → RGB (H, W, 3) uint8, mounted on robot base
- `render_ee_camera()` → RGB (H, W, 3) uint8, mounted on end-effector/wrist
- `render()` → RGB (H, W, 3) uint8, overview camera

**Camera configuration (from base_env.py:104-108):**
```python
base_camera_offset: tuple[float, float, float] = (0.2525, 0.0, 0.335)
base_camera_euler: tuple[float, float, float] = (0, -np.pi / 4, -np.pi / 2)
base_camera_fov: float = 52.23384539951277
base_camera_image_width: int = 640
base_camera_image_height: int = 360
```

Similar fields exist for `ee_camera_*` (wrist camera).

**Camera-to-world transform computation:**
- Base camera: `env.robot.get_base()` → base SE2 pose, then apply `base_camera_offset` and `base_camera_euler`
- Wrist camera: `env.robot.arm.get_end_effector_pose()` → EE pose, then apply `ee_camera_offset` and `ee_camera_euler`
- Frame convention: uses PyBullet conventions, euler angles in "zyx" order (MuJoCo convention per comments)

## Unknown: Depth and Intrinsics

**Not yet verified:**
1. Whether `capture_image()` supports depth output (requires reading `pybullet_helpers` source)
2. Whether intrinsics matrix is computable from FOV + image dimensions
3. Whether kinematic3d envs expose depth at all (W07 E0-A found no depth/RGBD references)

**Assumption for E1:** RGB-only. If depth exists, it is a bonus; if not, document explicitly.

## Minimal E1 Implementation

**File:** `src/homeostasis/adapters/kinder.py`

```python
"""KinDER environment adapter for W08 perception-first experiments."""

from typing import Optional
import numpy as np
from numpy.typing import NDArray

from homeostasis.core.types import ObservedFrame


class KinderEnvironmentAdapter:
    """Adapter for KinDER kinematic3d environments.
    
    Wraps kinder.make() and provides sensor observation acquisition following
    the W08 provenance contract. Only imports kinder when actually used.
    """
    
    def __init__(self, env_id: str):
        """Initialize adapter. Does not create environment until reset() called.
        
        Args:
            env_id: e.g. "kinder/KinematicShelf3D-o1-v0"
        """
        self.env_id = env_id
        self.env = None
        self._current_step = 0
    
    def reset(self, seed: int):
        """Reset environment with given seed.
        
        Args:
            seed: Random seed for reproducibility
            
        Returns:
            Initial observation from environment (privileged, not for perception)
        """
        import kinder
        
        if self.env is None:
            kinder.register_all_environments()
            self.env = kinder.make(self.env_id, render_mode="rgb_array")
        
        obs, info = self.env.reset(seed=seed)
        self._current_step = 0
        return obs, info
    
    def acquire_camera_frames(self) -> dict[str, ObservedFrame]:
        """Acquire RGB frames from all available cameras.
        
        Returns:
            Dictionary mapping camera_id → ObservedFrame.
            Keys: "overview", "base", "wrist" (if available).
            
        Raises:
            RuntimeError: if environment not initialized (call reset() first)
        """
        if self.env is None:
            raise RuntimeError("Environment not initialized; call reset() first")
        
        # Use official render_all_cameras() API
        raw_frames = self.env.render_all_cameras()
        
        frames = {}
        for camera_id, rgb_array in raw_frames.items():
            frames[camera_id] = ObservedFrame(
                image_rgb=rgb_array,
                depth=None,  # TODO E1: check if depth available from capture_image
                camera_id=camera_id,
                intrinsics=None,  # TODO E1: compute from FOV + image dimensions if available
                cam_to_world=None,  # TODO E1: extract from robot base/EE pose
                cam_to_world_source="kinder_kinematic3d_not_yet_extracted",
                timestamp=float(self._current_step),  # step count as proxy timestamp
                frame_convention="PyBullet",  # per kindergarden source comments
            )
        
        return frames
    
    def close(self):
        """Clean up environment resources."""
        if self.env is not None:
            self.env.close()
            self.env = None
```

**File:** `experiments/w08/run_e1_camera_capture.py`

```python
"""E1: capture and save camera frames from KinematicShelf3D-o1-v0.

Usage:
    python experiments/w08/run_e1_camera_capture.py --seed 0 --out-dir outputs/e1
"""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image

# Add src to path for local imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from homeostasis.adapters.kinder import KinderEnvironmentAdapter


def main():
    parser = argparse.ArgumentParser(description="E1 camera capture")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--env", type=str, default="kinder/KinematicShelf3D-o1-v0")
    parser.add_argument("--out-dir", type=Path, default=Path("outputs/e1"))
    args = parser.parse_args()
    
    args.out_dir.mkdir(parents=True, exist_ok=True)
    
    # Provenance record
    provenance = {
        "env_id": args.env,
        "seed": args.seed,
        "kindergarden_commit": "3f57bb6e07f89f8701e6b86410c773860ea9db2d",
        "camera_api": "render_all_cameras()",
        "frame_convention": "PyBullet",
    }
    
    # Initialize adapter and reset environment
    adapter = KinderEnvironmentAdapter(args.env)
    obs, info = adapter.reset(seed=args.seed)
    print(f"Environment reset with seed {args.seed}")
    
    # Acquire camera frames
    frames = adapter.acquire_camera_frames()
    print(f"Captured {len(frames)} camera frames: {list(frames.keys())}")
    
    # Save individual frames
    saved_frames = {}
    for camera_id, frame in frames.items():
        if frame.image_rgb is not None:
            img_path = args.out_dir / f"{camera_id}_seed{args.seed}.png"
            Image.fromarray(frame.image_rgb).save(img_path)
            saved_frames[camera_id] = {
                "path": str(img_path),
                "shape": frame.image_rgb.shape,
                "has_depth": frame.depth is not None,
                "has_intrinsics": frame.intrinsics is not None,
                "has_extrinsics": frame.cam_to_world is not None,
            }
            print(f"  {camera_id}: {frame.image_rgb.shape} → {img_path}")
    
    # Create grid visualization
    grid_path = args.out_dir / f"camera_grid_seed{args.seed}.png"
    create_camera_grid(frames, grid_path)
    print(f"Grid saved to {grid_path}")
    
    # Save provenance + frame metadata
    provenance["frames"] = saved_frames
    provenance["grid_path"] = str(grid_path)
    
    manifest_path = args.out_dir / f"e1_manifest_seed{args.seed}.json"
    with open(manifest_path, "w") as f:
        json.dump(provenance, f, indent=2)
    print(f"Manifest saved to {manifest_path}")
    
    adapter.close()


def create_camera_grid(frames: dict, out_path: Path):
    """Create a horizontal grid of all camera views."""
    camera_order = ["overview", "base", "wrist"]
    images = [frames[k].image_rgb for k in camera_order if k in frames and frames[k].image_rgb is not None]
    
    if not images:
        raise ValueError("No images to grid")
    
    # Stack horizontally
    grid = np.hstack(images)
    Image.fromarray(grid).save(out_path)


if __name__ == "__main__":
    main()
```

## Expected Outputs

**After running E1:**
```
outputs/e1/
  overview_seed0.png         # overview camera RGB
  base_seed0.png             # base-mounted camera RGB
  wrist_seed0.png            # wrist-mounted camera RGB
  camera_grid_seed0.png      # horizontal grid of all 3
  e1_manifest_seed0.json     # provenance + frame metadata
```

**Validation criteria:**
1. ✅ All 3 frames captured without error
2. ✅ Grid shows distinct viewpoints (overview wide, base close, wrist object-level)
3. ✅ Provenance records exact environment, seed, commit, API used
4. ✅ Depth/intrinsics/extrinsics status explicitly recorded (likely all None for E1)

## Open Questions for E1

1. **Depth availability:** Does `capture_image()` in pybullet_helpers support returning depth? Check source.
2. **Intrinsics computation:** Can we compute camera intrinsics matrix from FOV + width/height? Standard formula: fx = fy = (width/2) / tan(fov/2).
3. **Extrinsics extraction:** The render methods already compute `camera_pose` internally; can we expose it?
4. **Frame convention:** Confirm whether "PyBullet" or "OpenCV" is the correct label (PyBullet uses OpenGL conventions internally).

## Stop Conditions

**Proceed to E2 if:**
- ✅ 3 camera frames captured and saved
- ✅ Grid visualization shows distinct views
- ✅ Manifest records exact provenance

**Block and report if:**
- ❌ `render_all_cameras()` does not exist or fails
- ❌ Any camera returns None or errors
- ❌ Images are all black or identical (rendering broken)

## Non-Goals for E1

- ❌ Do NOT implement perception/estimation yet (that's E2)
- ❌ Do NOT use depth even if available (validate RGB-only path first)
- ❌ Do NOT extract privileged object poses
- ❌ Do NOT run TAMP or planning (that's E3)
- ❌ Do NOT test on PrplLab3D yet (KinematicShelf3D only)

## Estimated Scope

- Implementation: ~50 lines adapter + ~100 lines runner
- Execution time: <5 seconds (no planning, only env reset + 3 renders)
- Output size: ~3 PNG files, <1 MB total

## Next Steps After E1

Once E1 camera evidence is verified:
1. **E2:** Implement minimal SceneEstimator (oracle passthrough for first iteration)
2. **E3:** Bridge SceneEstimate → TAMP input contract
3. **E4:** Run one manipulation attempt with estimated scene
4. **E5:** Compare oracle vs estimated TAMP outcomes
