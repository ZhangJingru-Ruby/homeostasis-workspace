#!/usr/bin/env bash
# Static previews of the ACT III draft and the full draft on the LibreOffice render host (prpl-ws-0).
# For the full draft (contains ACT I's 1,058-frame V6 GIF) a TEMPORARY copy gets that GIF replaced by its own first frame
# (LibreOffice GIF import limit), exactly as for ACT I / ACT I-II; the deliverables are untouched. The V9 MP4 renders
# as its poster. Static renders never show video, GIF animation or Morph motion.
# Usage (workspace root): bash "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT III/act3_build/render_preview.sh" [dpi]
set -euo pipefail
W=weeks/W11_2026-12-07_closing-the-human-loop
D="$W/slides/ACT III"
DPI="${1:-150}"
R=.claude/skills/ruby-research-slides/scripts/render_deck.sh
S3="20261207 - Homeostasis 11.0 - ZJR - ACT III draft"
SF="20261207 - Homeostasis 11.0 - ZJR - full draft"
GIF=V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif
bash "$R" "$D/$S3.pptx" "$D/render/$S3" "$DPI" >/dev/null
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/u" "$TMP/p"
unzip -q "$D/$SF.pptx" -d "$TMP/u"
ffmpeg -v error -y -i "$TMP/u/ppt/media/$GIF" -frames:v 1 "$TMP/first.gif"
cp "$TMP/first.gif" "$TMP/u/ppt/media/$GIF"
(cd "$TMP/u" && zip -qXrDy "$TMP/p/$SF.pptx" .)
bash "$R" "$TMP/p/$SF.pptx" "$D/render/$SF" "$DPI" >/dev/null
{
  echo "deliverable_deck: $D/$SF.pptx"
  echo "deliverable_sha256: $(sha256sum "$D/$SF.pptx" | cut -d' ' -f1)"
  echo "preview_substitution: slide 3 (1-2) V6 GIF -> its own first frame as a 1-frame GIF (LibreOffice GIF import limit)."
  echo "video: slide 12 (2-1) V9 MP4 renders as its poster frame. Static renders never show video, GIF animation or Morph."
} >> "$D/render/$SF/render-receipt.txt"
(cd "$D/render/$S3" && montage slide-*.png -tile 4x2 -geometry 640x360+6+6 -background '#3a3a3a' contact-sheet-act3.png)
(cd "$D/render/$SF" && montage slide-*.png -tile 6x5 -geometry 400x225+4+4 -background '#3a3a3a' contact-sheet-full.png)
echo "$D/render"
