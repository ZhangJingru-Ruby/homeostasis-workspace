#!/usr/bin/env bash
# ACT II media (Ruby's ACT II brief §3, §5; ruby-research-slides v0.3.1 media rules). Run from the workspace root:
#   bash "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/act2_build/make_media.sh"
# Nothing here re-encodes a video. Outputs go to "slides/ACT II/media"; PROVENANCE.json is written by make_provenance.py.
set -euo pipefail
W=weeks/W11_2026-12-07_closing-the-human-loop
SRC=$W/experiments/P4/media
OUT="$W/slides/ACT II/media"
mkdir -p "$OUT"

# Slide 2-1: V9 is embedded in the deck as the ORIGINAL MP4 (unchanged bytes, 1920x1080, 30 fps, 68 s incl. the 6 s
# outcome card). A GIF at source resolution and cadence would be ~2,040 frames (V6 at 1,058 frames was 26.8 MB and is
# already beyond LibreOffice's GIF import budget), so the skill's MP4 rule applies. Only the poster frame is extracted:
# source t = 22.0 s (never quadrants: resident takes the spice; MOVE quadrants: robot carries the spice), lossless PNG.
ffmpeg -v error -y -ss 22.0 -i "$SRC/V9_matched_pairs_grid.mp4" -frames:v 1 "$OUT/V9_matched_pairs_grid_poster_t22.0s.png"

# Slide 2-5: V1 is a slideshow of 10 REPLAY moments held 3.0 s each (900 frames, 10 distinct). Moment m02 (household
# t = 2.4 min, resident "take spice") is held over source frames 180-269; frame 225 (t = 7.5 s, mid-hold) is decoded to a
# lossless PNG. The slide shows three non-destructive srcRect crops of this one frame (evaluator overview, onboard P_back
# wrist panel, external corner panel), so all three views are the same instant.
ffmpeg -v error -y -i "$SRC/V1_observation_comparison.mp4" -vf "select='eq(n\,225)'" -frames:v 1 "$OUT/V1_observation_comparison_m02_f225.png"
ls -la "$OUT"
