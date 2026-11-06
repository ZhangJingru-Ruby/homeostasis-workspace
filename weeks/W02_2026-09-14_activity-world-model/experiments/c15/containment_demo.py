import numpy as np
from PIL import Image
from homeostasis.integrations.kinder.grounding import PrplLab3DGrounder, PrplLab3DGroundingConfig
from homeostasis.world.state import (
    Entity, EntityKind, ObjectPlacement, PlacementRelation, WorldState,
)
ON, INSIDE = PlacementRelation.ON, PlacementRelation.INSIDE
CNT_CAM = dict(camera_target=(1.8, 1.52, 0.83), camera_yaw=-118.0,
               camera_distance=1.3, camera_pitch=-16.0)

def render(state, cam):
    g = PrplLab3DGrounder(state, PrplLab3DGroundingConfig(camera=cam))
    try:
        return g.render()
    finally:
        g.close()

def pair(obj_type, obj_id, fix_type, fix_id, in_cam):
    ents = (
        Entity("counter_01", "counter", EntityKind.FIXTURE),
        Entity(fix_id, fix_type, EntityKind.FIXTURE),
        Entity(obj_id, obj_type, EntityKind.MOVABLE_OBJECT),
    )
    inside = WorldState(ents, (ObjectPlacement(obj_id, INSIDE, fix_id),))
    on = WorldState(ents, (ObjectPlacement(obj_id, ON, "counter_01"),))
    return render(inside, in_cam), render(on, CNT_CAM)

mug_in, mug_on = pair("mug", "mug_01", "cupboard", "cupboard_01",
    dict(camera_target=(-1.00, -2.25, 0.70), camera_yaw=8.0,
         camera_distance=0.95, camera_pitch=-12.0))
bowl_in, bowl_on = pair("bowl", "bowl_01", "dishwasher", "dishwasher_01",
    dict(camera_target=(-0.52, -2.25, 0.32), camera_yaw=330.0,
         camera_distance=0.95, camera_pitch=-16.0))

grid = np.vstack([np.hstack([mug_in, mug_on]), np.hstack([bowl_on, bowl_in])])
Image.fromarray(grid).resize((grid.shape[1] // 2, grid.shape[0] // 2), Image.LANCZOS).save(
    "/home/jingru/.claude/jobs/eefda185/tmp/c15_demo3.png")
print("row1: H07 mug INSIDE cupboard -> mug ON counter")
print("row2: H09 bowl ON counter -> bowl INSIDE dishwasher")
