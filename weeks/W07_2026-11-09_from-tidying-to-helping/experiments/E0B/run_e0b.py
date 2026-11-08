"""E0-B: single-episode KinematicShelf3D-o1 TAMP smoke test.

Public API only. No planner logic is modified. One seed, one attempt, no retry.
Outcome class: A success | B planner failure/timeout | C env or render error.
"""

import json
import os
import platform
import sys
import time
import traceback

import kinder
from kinder_bilevel_planning.agent import AgentFailure, BilevelPlanningAgent
from kinder_bilevel_planning.env_models import create_bilevel_planning_models

OUT_DIR = os.environ.get(
    "E0B_RUN_DIR",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs", "unnamed"),
)
RUN_DIR = OUT_DIR
FRAMES = os.path.join(RUN_DIR, "frames")
os.makedirs(FRAMES, exist_ok=True)

ENV_ID = "kinder/KinematicShelf3D-o1-v0"
NUM_OBJECTS = 1
SEED = 0
MAX_EVAL_STEPS = 500
AGENT_KWARGS = dict(
    seed=SEED,
    max_abstract_plans=10,
    samples_per_step=3,
    max_skill_horizon=1000,
    heuristic_name="hff",
    planning_timeout=60.0,
)
FRAME_EVERY = 25

CONFIG = dict(
    env_id=ENV_ID,
    num_objects=NUM_OBJECTS,
    seed=SEED,
    max_eval_steps=MAX_EVAL_STEPS,
    agent=AGENT_KWARGS,
    frame_every=FRAME_EVERY,
    render_mode="rgb_array",
    n_episodes=1,
)

with open(os.path.join(RUN_DIR, "config.json"), "w") as f:
    json.dump(CONFIG, f, indent=2)

VERSIONS = dict(
    python=sys.version.split()[0],
    executable=sys.executable,
    platform=platform.platform(),
    machine=platform.machine(),
)
with open(os.path.join(RUN_DIR, "versions.txt"), "w") as f:
    for k, v in VERSIONS.items():
        f.write(f"{k}: {v}\n")

result = dict(status=None, env_created=False, plan_found=None, frame_errors=[])


def save_frame(env, tag):
    """Save one rgb_array frame; on failure record the error verbatim."""
    try:
        img = env.render()
        if img is None:
            raise RuntimeError("render() returned None")
        import numpy as np

        from PIL import Image

        arr = np.asarray(img)
        if arr.dtype != np.uint8:
            arr = arr.astype("uint8")
        Image.fromarray(arr).save(os.path.join(FRAMES, f"{tag}.png"))
        result["frame_errors"].append({"tag": tag, "error": None})
    except BaseException as e:  # noqa: BLE001 - record, never abort the episode
        result["frame_errors"].append(
            {"tag": tag, "error": f"{type(e).__name__}: {e}"}
        )


t_start = time.time()
env = None
try:
    # Registration is required before kinder.make; pybullet-backed envs trigger
    # no asset download (that path is MuJoCo-only, see kinder __init__.py).
    kinder.register_all_environments()
    env = kinder.make(ENV_ID, render_mode="rgb_array")
    result["env_created"] = True

    env_models = create_bilevel_planning_models(
        "shelf3d",
        env.observation_space,
        env.action_space,
        num_objects=NUM_OBJECTS,
    )
    agent = BilevelPlanningAgent(env_models, **AGENT_KWARGS)

    obs, info = env.reset(seed=SEED)
    save_frame(env, "reset")

    t_plan = time.time()
    try:
        # AgentFailure derives from BaseException, so catch broadly on purpose.
        agent.reset(obs, info)
        result["plan_found"] = True
    except BaseException as e:  # noqa: BLE001
        result["plan_found"] = False
        result["status"] = "B"
        result["planning_time"] = round(time.time() - t_plan, 3)
        result["exception_type"] = type(e).__name__
        result["exception_msg"] = str(e)
        result["traceback"] = traceback.format_exc()
    else:
        result["planning_time"] = round(time.time() - t_plan, 3)
        n_steps = 0
        total_reward = 0.0
        terminated = truncated = False
        reason = "max_eval_steps"
        t_exec = time.time()
        for n_steps in range(1, MAX_EVAL_STEPS + 1):
            try:
                action = agent.step()
            except AgentFailure as e:
                reason = f"agent_plan_exhausted: {e}"
                break
            obs, reward, terminated, truncated, info = env.step(action)
            total_reward += float(reward)
            agent.update(obs, reward, terminated or truncated, info)
            if n_steps % FRAME_EVERY == 0:
                save_frame(env, f"step_{n_steps:04d}")
            if terminated or truncated:
                reason = "terminated" if terminated else "truncated"
                break
        result["execution_time"] = round(time.time() - t_exec, 3)
        result["steps"] = n_steps
        result["total_reward"] = round(total_reward, 4)
        result["terminated"] = bool(terminated)
        result["truncated"] = bool(truncated)
        result["loop_exit_reason"] = reason
        result["status"] = "A" if (terminated or truncated) else "B"
        save_frame(env, "final")

except BaseException as e:  # noqa: BLE001
    result["status"] = result["status"] or "C"
    result["exception_type"] = type(e).__name__
    result["exception_msg"] = str(e)
    result["traceback"] = traceback.format_exc()

finally:
    result["wall_clock_s"] = round(time.time() - t_start, 3)
    if env is not None:
        try:
            env.close()
        except BaseException as e:  # noqa: BLE001
            result["close_error"] = f"{type(e).__name__}: {e}"
    with open(os.path.join(RUN_DIR, "result.json"), "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: v for k, v in result.items() if k != "traceback"}, indent=2))
    if result.get("traceback"):
        print(result["traceback"], file=sys.stderr)
