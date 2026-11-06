# K2 visual prototype: premature intervention (seed 0, RandomOnPutdown)

**Representative still:** `keyframe_04.png` (the failed RESUME access).
**Animation:** `story.gif` (1600x900, 21 frames).
**Overview:** `contact_sheet.png` (7 keyframes).
**Provenance:** `frames.json` holds the per-keyframe event index, event data, locations, status,
poses and cameras; checksums are in `MANIFEST.sha256`.

## Reproduce

    .venv/bin/python scripts/render_k2_household.py \
      --run outputs/benchmark/b3_smoke_001/runs/multi-v1-example__program__s0__RandomOnPutdown__m0 \
      --binding configs/kinder/prpl_lab_v1.toml \
      --case premature_intervention --out <new dir>

The prototype was generated from an uncommitted working tree, so `frames.json` records it as
`homeostasis_dirty`. The gallery copy in the final K2 output is regenerated from the committed
code.

## Source events (ground_truth.jsonl, verified by trace.read_run)

| # | event | time | frame |
|---|---|---|---|
| 1362/1364 | book PUT keep → PARKED on bookshelf; Reading PAUSED | day 8 20:45 | 1 |
| 1366/1367 | robot MOVE book → kitchen counter | 20:45 | 2 (+7 glide frames, labelled visual-only) |
| 1372 | step_end; resident OUTSIDE | 21:45 | 3 |
| 1378/1380 | Reading RESUME; RESUME access fails (expected bookshelf, found kitchen counter) | 23:00 | 4 |
| 1381→1383 | resident takes the book anyway (HELD) | 23:00 | 5 |
| 1392→1394 | book put back on bookshelf (PARKED) | day 9 00:30 | 6 |
| 1399 | robot MOVE book → desk | 00:30 | 7 |

## Layout

The design follows the G6B open-activity demo (`scripts/render_open_activity_demo.py`): dark
panels, green/amber/violet activity states and a white playhead. It is adapted to benchmark
semantics.

- **3D scene (1200×738, dominant).** A real PrplLab3D render from the `household` camera. Object
  labels are pinned with the renderer's own projection; the object in focus is pink. A close-up
  inset (kitchen or storage camera) appears only when the focus object sits somewhere small or
  occluded. A HELD object has no label in the scene; a note says it is not in the room.
- **Event panel.** Top to bottom:
  - day/time, then a tone label (RESIDENT / ROBOT ACTION / CONSEQUENCE / HIDDEN STATE CHANGE);
  - one-sentence headline and detail;
  - robot action box;
  - **WHAT THE ROBOT OBSERVES** (public: location, last observed change);
  - **HIDDEN GROUND TRUTH · RESEARCHER ONLY** (activity status, PARKED/RELEASED and claim,
    resident memory, θ);
  - outcome chip.
- **Timeline.**
  - A 14-day deployment strip with robot-move and failure ticks, plus a window box showing where
    the zoom sits.
  - One row per activity type, with bars rebuilt from `activity_change` events only.
  - An objects & robot event track.
  - An hour axis and the playhead.
- **Footer.** "KinDER trace replay · teleported symbolic states · not physical robot execution",
  plus seed/method/binding/trace short hash. Full SHAs are only in `frames.json`.

## What the frames do not show

Robot motion: object poses are teleported (`set_state`), and the glide frames are interpolated
and labelled VISUALIZATION ONLY. The robot body stays at its home pose.
