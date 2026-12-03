# P3 WP2 — Scientific Visualization v2 (receipt)
2026-12-03 · app `w11-p3` · pipeline `experiments/w11/p3/hdvideo/{record,render,run_trace,make_suite,make_extra,qa}.py`, `experiments/w11/p3/gif06_v2.py` · $0.
- Media: `experiments/P3/media/` (pushed: presentation MP4s, V06 inspection MP4, GIF06 v2, keyframes) plus `media/MEDIA_MANIFEST.json`, with sha256, source trace, code SHA, configuration, tier, claim, limits and QA for every asset.

## 1. Diagnosis of the v1 GIFs (recorded before changes) [verified: decoded files + code]
| Cause | Evidence |
|---|---|
| Downsampling | v1 GIFs are 640×343: the 1400×750 canvas scaled ×0.457 (`make_gifs.py`, `R.save_gif gif_scale=0.5`) |
| Low-resolution, aliased rendering | scene rendered at 900×560 with pybullet `ER_TINY_RENDERER` (software, no AA) |
| Sparse execution sampling | robot MOVE snapshot every 10th env step (`Demo.move_frame`); walks 4–6 snapshots each |
| Long holds / low cadence | effective cadence 1.4–1.9 distinct frames/s; holds of up to 1.8–2.2 s; per-frame durations 100–1800 ms |
| Palette quantization | 160-colour adaptive palette per frame |
| Truncated text | panel lines cut at 52 characters (`R._panel`: `str(txt)[:52]`), hence the cut provenance in GIF06 |

## 2. Pipeline v2 (record-then-render)
- **Record (episode process, protocol unchanged).**
  - A read-only tap stores the full kinematic state after every env step: observation driving and MOVE execution.
  - Keyframes carry the P2 panel and timeline content (ROBOT vs EVAL fields as before).
  - Walks are stored as route segments.
  - The robot's own camera images are stored at decision epochs.
  - No EGL and no visualization writes during the episode.
  - Why separate: the EGL plugin reroutes *every* `getCameraImage` in a client, including the robot's sensor renders that drive decisions. Rendering in the episode process could therefore change observations.
- **Render (separate process).**
  - A process-scoped `pybullet.connect` wrapper loads the eglRenderer plugin; `ER_BULLET_HARDWARE_OPENGL` on the RTX 5090 takes about 0.15 s per 1080p frame, against 0.68 s for TINY.
  - Recorded states are replayed into a fresh env with the same seed.
  - Visualization-only additions: object colours and projected 3D labels (spice / bowl / book / mug / resident / robot), plus two close-ups.
- **Timing (declared, shown on screen):**
  - robot execution: 1 env step per frame (3×);
  - observation driving: shown at stride 2 (6×) only for the first epoch and before a MOVE decision, otherwise compressed;
  - walks: interpolated along the declared route at 30 fps, long walks capped at about 4 s with the speed shown — a visualization of the kinematic model, not validated locomotion;
  - keyframe holds: 0.5–3 s;
  - idle gaps over 90 s: "+N min household time compressed" badge.
  - Event order, outcomes and durations are unchanged. No generative or optical-flow interpolation.
- **Encoding.** ffmpeg libx264, preset slow, CRF 18, yuv420p, constant 30 fps, `+faststart`, native 1920×1080 (no upscaling). GIF previews come from the same MP4: 1280 px wide, 15 fps, `palettegen stats_mode=diff` + `paletteuse` (Bayer 4).
- **Modes.**
  - presentation: 1440×810 scene + 2 close-ups + status card + caption + minimal timeline;
  - inspection: 1280×720 scene + the robot's decision-time base/wrist images + the full panel (ROBOT yellow / EVAL purple) + MOVE execution record + timeline.

## 3. Reproduction of the depicted rollouts [verified]
- The Shelf3D+ segments of V01–V04 are re-runs under the current code with the P2 configurations. All 8 equal the frozen P2 G6 episodes (C_H, M_h, intentions sha, MOVE list) — `suite_manifest.json`.
- V05 (new countertop binding) has no P2 reference. It equals the stage-F matrix runs exactly.
- GIF06 v2 re-runs the Phase I sg_full+recon case: MOVEs, history and A4 vector equal the frozen RECON demo.

## 4. Frame-level QA (machine checks; **no human visual QA claimed**)
`qa.py` decodes each MP4 and reports metadata, the distinct-frame cadence (> 25 pixels changing by > 6/255 at 480×270 grayscale) and the longest static hold. Results for the suite are below; V06–V08 are in `MEDIA_MANIFEST.json`.
| Video | Format | Duration | Distinct frames | Median distinct fps in motion | Longest hold |
|---|---|---|---|---|---|
| V01 human mechanism | 1920×1080 · 30 fps · yuv420p | 44 s | 496 | 26 | 3.0 s |
| V02 reading (3 timelines) | same | 100 s | 1048 | 23 | 3.0 s |
| V03 cooking (2 futures, robot waits) | same | 143 s | 1510 | 21 | 3.0 s |
| V04 same MOVE, two futures | same | 183 s | 2337 | 28 | 3.0 s |
| V05 PrplLab3D countertop cooking | same | 179 s | 1447 | 28 | 3.0 s |
| V06 sensor loop (vf/privileged vs T3-sg) | 1920×1080 · 30 fps · yuv420p | 190 s | 2229 | 30 | 3.0 s |
| V06 T3-sg inspection (robot's own views) | 1920×1080 · 30 fps · yuv420p | 90 s | 986 | 26 | 3.0 s |
| V07 WP5 leftovers pair | 1920×1080 · 30 fps · yuv420p | 243 s | 3206 | 29 | 3.0 s |
| V08 countertop MOVE | 1920×1080 · 30 fps · yuv420p | 64 s | 535 | 25 | 3.0 s |
| GIF06 v2 sensor-grounded reference loop | **1400×750 native** (P2 canvas; not HD) | 24 s | 52 | 10 | 1.6 s |
v1 for comparison: 640×343 GIFs with about 1.5 distinct frames/s.

Frames I inspected myself (agent inspection of extracted frames, not human QA):
- presentation 1080p frames from V04/V05;
- the V05 countertop MOVE sequence: approach, grasp, carry, place, "strict=True" caption;
- a V06 inspection keyframe;
- GIF06 v2 (wrapped provenance verified).
Checked: labels legible at 1080p, no cropping, human / robot / objects visible and labelled.

Found and fixed during QA:
- tiny unlabelled cube proxies: added colours and labels;
- poor first camera framing: new cameras chosen from 3–5 candidates;
- overlapping labels: de-overlap;
- V07 status card showed activity #1's variant during the second activity (inherited P2 label logic): the label now follows the current activity (`0c0f478`); V07 re-recorded (identical outcomes, same intentions sha) and re-rendered.

Remaining known issues:
- The long V07 activity name is cut with "…" in the 480-px status card; the full text is in inspection mode.
- In inspection mode the OBJECTS header ("placement = sim truth") is labelled as truth in text but not tinted in the EVAL colour.
- The resident proxy is a visual-only kinematic figure.
- GIF previews of the long videos are 6–23 MB, so they are kept local; the MP4 is the primary asset.

## Mentor Lens
- 2 Provenance — **PASS**: every frame states its tier; robot-visible and evaluator fields are distinguished; robot camera views are the actual decision-time images.
- 6 Causal validity — **PASS**: rendering cannot affect the episode (separate process; read-only tap); depicted outcomes reproduce frozen runs.
- 8 One sentence — "the videos now show every robot step and the resident's walk at 30 fps in full HD, and every label says whether it is what the robot knew or what only the evaluator knows."
