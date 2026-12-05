#!/usr/bin/env bash
# Static preview of the ACT I deck on the LibreOffice render host (prpl-ws-0).
# LibreOffice 24.2 drops an animated GIF whose decoded frames exceed its import budget: measured here, a 1080p GIF
# renders with 300 frames and disappears with 600 (the V6 GIF has 1,058). PowerPoint is not affected by this limit
# (not verified: Mac check pending). For the PREVIEW ONLY, a temporary copy of the deck gets the V6 GIF replaced by a
# one-frame GIF of its own first frame (same file name, same size, same position); the deliverable .pptx is untouched.
# Usage (workspace root): bash weeks/W11_2026-12-07_closing-the-human-loop/slides/act1_build/render_preview.sh [dpi]
set -euo pipefail
W=weeks/W11_2026-12-07_closing-the-human-loop
STEM="20261207 - Homeostasis 11.0 - ZJR - ACT I draft"
DECK="$W/slides/$STEM.pptx"
OUT="$W/slides/render/$STEM"
GIF=V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif
DPI="${1:-150}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/u" "$TMP/p"
unzip -q "$DECK" -d "$TMP/u"
ffmpeg -v error -y -i "$TMP/u/ppt/media/$GIF" -frames:v 1 "$TMP/first.gif"
cp "$TMP/first.gif" "$TMP/u/ppt/media/$GIF"
(cd "$TMP/u" && zip -qXrDy "$TMP/p/$STEM.pptx" .)
bash .claude/skills/ruby-research-slides/scripts/render_deck.sh "$TMP/p/$STEM.pptx" "$OUT" "$DPI" >/dev/null
{
  echo "deliverable_deck: $DECK"
  echo "deliverable_sha256: $(sha256sum "$DECK" | cut -d' ' -f1)"
  echo "preview_substitution: slide 2 (1-2) V6 GIF -> its own first frame as a 1-frame GIF (LibreOffice GIF import limit;"
  echo "  1,058 frames at 1920x1080). Static renders never show GIF animation or Morph motion."
} >> "$OUT/render-receipt.txt"
cd "$OUT" && montage slide-*.png -tile 4x3 -geometry 640x360+6+6 -background '#3a3a3a' contact-sheet.png
echo "$OUT"
