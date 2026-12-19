"""Contact sheet + side-by-side comparison (W09 reference, W12 redesign, W13 Idea 01 module) from rendered PNGs.

    .claude/skills/pptx/.venv/bin/python -I compose_sheets.py <w09_render_dir> <w12_redesign_render_dir> <idea01_render_dir>

W09 renders are not kept in the repo; produce them with
    bash .claude/skills/ruby-research-slides/scripts/render_deck.sh "weeks/W09_2026-11-23_perception-integration/slides/20261123 - Homeostasis 9.0- ZJR.pptx" <dir> 60
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TW, TH, PAD, LAB = 480, 270, 12, 30


def load(p):
    return Image.open(p).convert("RGB").resize((TW, TH), Image.LANCZOS)


def main():
    w09, w12, w13 = map(Path, sys.argv[1:4])
    rows = [("W09 (approved reference): slides 2, 10, 11, 13", [w09 / f"slide-{n:02d}.png" for n in (2, 10, 11, 13)]),
            ("W12 redesign (Idea 1 = Part 2, blue): slides 5, 6, 7, 8",
             [w12 / f"slide-{n:02d}.png" for n in (5, 6, 7, 8)]),
            ("W13 Idea 01 module: slides 1, 2a, 2b, 2c", [w13 / f"slide-{n}.png" for n in (1, 2, 3, 4)]),
            ("W13 Idea 01 module: slides 2d, 3, 4", [w13 / f"slide-{n}.png" for n in (5, 6, 7)])]
    sheet = Image.new("RGB", (4 * TW + 5 * PAD, len(rows) * (TH + LAB + PAD) + PAD), (60, 60, 60))
    dr = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    except OSError:
        font = ImageFont.load_default()
    y = PAD
    for title, paths in rows:
        dr.text((PAD, y + 4), title, fill=(235, 235, 235), font=font)
        for k, p in enumerate(paths):
            sheet.paste(load(p), (PAD + k * (TW + PAD), y + LAB))
        y += TH + LAB + PAD
    sheet.save(w13 / "compare-w09-w12-vs-idea01.png")
    n = len(list(w13.glob("slide-*.png")))
    cs = Image.new("RGB", (4 * TW + 5 * PAD, ((n + 3) // 4) * (TH + PAD) + PAD), (60, 60, 60))
    for k in range(n):
        cs.paste(load(w13 / f"slide-{k + 1}.png"), (PAD + (k % 4) * (TW + PAD), PAD + (k // 4) * (TH + PAD)))
    cs.save(w13 / "contact-sheet.png")


if __name__ == "__main__":
    main()
