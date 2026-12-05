#!/usr/bin/env bash
# Static preview of the ACT I-II deck on the LibreOffice render host (prpl-ws-0), same method as ACT I's render_preview.sh.
# LibreOffice 24.2 drops a 1080p GIF with ~1,000 frames (ACT I V6 GIF on slide 2), so FOR THE PREVIEW ONLY a temporary copy
# gets that GIF replaced by a one-frame GIF of its own first frame (same name, size, position). The deliverable is untouched.
# The V9 MP4 on slide 11 (2-1) renders as its poster frame; a static render never shows video, GIF animation or Morph.
# Usage (workspace root): bash "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/act2_build/render_preview.sh" [dpi]
set -euo pipefail
W=weeks/W11_2026-12-07_closing-the-human-loop
STEM="20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft"
DECK="$W/slides/ACT II/$STEM.pptx"
OUT="$W/slides/ACT II/render/$STEM"
GIF=V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif
DPI="${1:-150}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/u" "$TMP/p" "$OUT"
unzip -q "$DECK" -d "$TMP/u"
ffmpeg -v error -y -i "$TMP/u/ppt/media/$GIF" -frames:v 1 "$TMP/first.gif"
cp "$TMP/first.gif" "$TMP/u/ppt/media/$GIF"
(cd "$TMP/u" && zip -qXrDy "$TMP/p/$STEM.pptx" .)
bash .claude/skills/ruby-research-slides/scripts/render_deck.sh "$TMP/p/$STEM.pptx" "$OUT" "$DPI" >/dev/null
{
  echo "deliverable_deck: $DECK"
  echo "deliverable_sha256: $(sha256sum "$DECK" | cut -d' ' -f1)"
  echo "preview_substitution: slide 2 (1-2) V6 GIF -> its own first frame as a 1-frame GIF (LibreOffice GIF import limit)."
  echo "video: slide 11 (2-1) V9 MP4 renders as its poster frame (source t = 22.0 s). Static renders never show video,"
  echo "  GIF animation or Morph motion."
} >> "$OUT/render-receipt.txt"
cd "$OUT"
montage slide-1[1-9].png slide-20.png -tile 4x3 -geometry 640x360+6+6 -background '#3a3a3a' contact-sheet-act2.png
montage slide-*.png -tile 5x4 -geometry 480x270+5+5 -background '#3a3a3a' contact-sheet-act1-2.png
echo "$OUT"
