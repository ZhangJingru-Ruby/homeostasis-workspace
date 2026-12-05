#!/usr/bin/env bash
# ACT I media: convert the two genuine simulation recordings used in ACT I to GIF (Ruby's ACT I brief §3: GIF only,
# no default 10 fps reduction). Source resolution (1920x1080) and source cadence are kept. Run from the workspace root:
#   bash weeks/W11_2026-12-07_closing-the-human-loop/slides/act1_build/make_media.sh
# Writes act1_build/media/*.gif; PROVENANCE.json is written by make_provenance.py (ffprobe + frame checks).
set -euo pipefail
W=weeks/W11_2026-12-07_closing-the-human-loop
SRC=$W/experiments/P4/media
OUT=$W/slides/act1_build/media
mkdir -p "$OUT"

# Slide 1-2: V6 full recording. Drop the 8.0 s pipeline card and the first 3.6 s of the episode (empty kitchen, the
# resident walking into view) so the first frame shows the resident; keep everything after it to the end of the run
# (11.6 s -> 66.667 s, contiguous). mpdecimate with near-zero thresholds removes only repeated frames (encoder-identical
# holds); -fps_mode vfr keeps every remaining frame's timestamp, so holds become longer GIF delays and moving parts keep
# the source 30 fps cadence. final_delay 20 cs: the last kept frame holds to the end of the source (55.07 s total). One global palette (stats over the whole segment), rectangle diff mode for stable dithering.
ffmpeg -v error -y -ss 11.6 -to 66.667 -i "$SRC/V6_sensor_prpl_full.mp4" -filter_complex \
  "[0:v]mpdecimate=hi=64:lo=32:frac=0.001,split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle" \
  -fps_mode vfr -loop 0 -final_delay 20 "$OUT/V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif"

# Slide 1-7: V1 observation comparison = a slideshow of 10 still moments held 3.0 s each (MEDIA_MANIFEST: 900 frames,
# 10 distinct). Keep the 10 moments in source order at the source hold time (one frame per moment, 3.0 s delay).
# final_delay 300 cs: the 10th moment also holds 3.0 s (ffmpeg otherwise ends on a 30 ms frame).
# The slide shows only the external-corner panel through a non-destructive srcRect crop.
ffmpeg -v error -y -i "$SRC/V1_observation_comparison.mp4" -filter_complex \
  "[0:v]select='eq(mod(n\,90)\,45)',setpts=N/(1/3)/TB,split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];[b][p]paletteuse=dither=sierra2_4a" \
  -fps_mode vfr -loop 0 -final_delay 300 "$OUT/V1_observation_comparison_m00-m09_1080p_3s.gif"
ls -la "$OUT"
