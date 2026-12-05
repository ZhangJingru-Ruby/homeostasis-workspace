"""Mac playback test for ruby-research-slides v0.3 embedded MP4 (Ruby 2026-12-05: allow MP4 when a GIF would drop
frames). NOT a W11 slide. One slide embeds experiments/P4/media/V6_sensor_prpl_clip.mp4 unchanged (1920x1080, 30 fps)
with draw.Deck.add_video; the poster is the clip's first frame.

    .claude/skills/pptx/.venv/bin/python weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/build_video_test.py

Ruby's Mac check: open in PowerPoint (no repair prompt?), Slide Show, click the video: does it play at full rate?
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[3]
RS = WS / ".claude/skills/ruby-research-slides"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402

SRC = WS / "weeks/W11_2026-12-07_closing-the-human-loop/experiments/P4/media/V6_sensor_prpl_clip.mp4"


def main():
    with tempfile.TemporaryDirectory() as tmp:
        poster = Path(tmp) / "poster.png"
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-frames:v", "1", str(poster)], check=True)
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "u", WS / ".claude/skills/pptx",
                      WS / ".claude/skills/pptx/.venv/bin/python")
        deck.order(["slide1.xml", "slide3.xml"])
        deck.set_title("slide3.xml", "Video playback test (click to play)", d.SESSION["pink"])
        w = 10.13
        deck.add_video("slide3.xml", SRC, poster, SRC.name, (13.333 - w) / 2, 1.45, w, w * 9 / 16)
        deck.add_notes("slide3.xml", "Mac check: no repair prompt; Slide Show; click the video; full 30 fps playback; "
                       "Playback tab -> Start: Automatically also works. Source embedded unchanged.")
        print(deck.save(HERE / "2026-12-05_v03-video-embed-test.pptx"))


if __name__ == "__main__":
    main()
