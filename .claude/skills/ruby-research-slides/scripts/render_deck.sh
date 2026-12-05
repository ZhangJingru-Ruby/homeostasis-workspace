#!/usr/bin/env bash
# Render a deck to PDF + one PNG per slide on a LibreOffice render host, with a receipt that
# records renderer version, deck hash and the fonts actually embedded (font substitution).
# Usage: bash render_deck.sh deck.pptx <out_dir> [dpi=150]
# Static render only: no Morph interpolation, no GIF animation.
set -euo pipefail

DECK="$(realpath "${1:?usage: render_deck.sh deck.pptx out_dir [dpi]}")"
OUT="${2:?usage: render_deck.sh deck.pptx out_dir [dpi]}"
DPI="${3:-150}"
WS="$(git -C "$(dirname "$(realpath "$0")")" rev-parse --show-toplevel)"
P="$WS/.claude/skills/pptx"
command -v soffice >/dev/null || { echo "soffice not on PATH: sudo apt install libreoffice-impress (or, without sudo, scripts/install_render_host.sh)" >&2; exit 1; }
command -v pdftoppm >/dev/null || { echo "pdftoppm (poppler-utils) missing" >&2; exit 1; }

mkdir -p "$OUT"
OUT="$(realpath "$OUT")"
STEM="$(basename "${DECK%.*}")"
PDF="$OUT/$STEM.pdf"
rm -f "$PDF" "$OUT"/slide-*.png
"$P/.venv/bin/python" "$P/scripts/office/soffice.py" --headless --convert-to pdf --outdir "$OUT" "$DECK" >/dev/null
[ -s "$PDF" ] || { echo "LibreOffice conversion produced no PDF" >&2; exit 1; }
pdftoppm -png -r "$DPI" "$PDF" "$OUT/slide"

FONTS="$(pdffonts "$PDF" | tail -n +3 | awk '{print $1}' | sed 's/^[A-Z]*+//' | sort -u | tr '\n' ' ')"
{
  echo "deck: $DECK"
  echo "deck_sha256: $(sha256sum "$DECK" | cut -d' ' -f1)"
  echo "renderer: $(soffice --version | head -1)"
  echo "host: $(hostname)  dpi: $DPI  slides: $(ls "$OUT"/slide-*.png | wc -l)"
  echo "embedded_fonts: $FONTS"
  if grep -q "Consolas" <<<"$FONTS"; then
    echo "body_typography: real Consolas"
  elif grep -q "DejaVuSansMono" <<<"$FONTS"; then
    echo "body_typography: APPROXIMATE - Consolas substituted by DejaVu Sans Mono (0.602 em vs ~0.550 em advance, ~9.5% wider):" \
         "horizontal fit is conservative; line breaks and line heights differ. Exact typography needs PowerPoint."
  else
    echo "body_typography: APPROXIMATE - Consolas substituted; substitute metrics unknown"
  fi
  if grep -q "LiberationSerif" <<<"$FONTS"; then
    echo "cover_typography: Times New Roman substituted by metric-compatible Liberation Serif"
  fi
  echo "not_shown: Morph interpolation, GIF animation (a PDF shows one static frame)"
} > "$OUT/render-receipt.txt"
cat "$OUT/render-receipt.txt"
ls -1 "$OUT"/slide-*.png
