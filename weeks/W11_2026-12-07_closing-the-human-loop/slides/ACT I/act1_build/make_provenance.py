"""Write act1_build/media/PROVENANCE.json for the two ACT I GIFs (run with the pptx venv python; needs Pillow + ffmpeg).

    .claude/skills/pptx/.venv/bin/python weeks/W11_2026-12-07_closing-the-human-loop/slides/act1_build/make_provenance.py

Records source + output hashes, ffprobe of the source, the exact segment and command (make_media.sh), output
resolution / frame count / per-frame delays / loop length, temporal compression already present in the source, and a
PSNR spot check of GIF frames against the source frame at the same instant (timing + quality check).
"""
import collections
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
WS = HERE.parents[3]
W = WS / "weeks/W11_2026-12-07_closing-the-human-loop"
SRC = W / "experiments/P4/media"
OUT = HERE / "media"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                          "stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration",
                          "-of", "json", str(p)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def delays(p):
    im = Image.open(p)
    d = []
    for i in range(im.n_frames):
        im.seek(i)
        d.append(int(im.info.get("duration", 0)))
    return im.size, d, im.info.get("loop")


def psnr(src, t_src, gif, t_gif):
    with tempfile.TemporaryDirectory() as tmp:
        a, b = Path(tmp) / "a.png", Path(tmp) / "b.png"
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t_src:.3f}", "-i", str(src), "-frames:v", "1", "-y", str(a)],
                       check=True)
        _, d, _ = delays(gif)                 # the GIF frame on screen at t_gif (cumulative delays)
        acc, idx = 0, len(d) - 1
        for i, ms in enumerate(d):
            if acc + ms > t_gif * 1000 + 1e-6:
                idx = i
                break
            acc += ms
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(gif), "-vf", f"select='eq(n\\,{idx})'", "-frames:v",
                        "1", "-y", str(b)], check=True)
        r = subprocess.run(["ffmpeg", "-i", str(a), "-i", str(b), "-lavfi", "psnr", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        return float(r.split("average:")[1].split()[0])


def entry(src_name, gif_name, segment, slide, trim, compression, checks):
    src, gif = SRC / src_name, OUT / gif_name
    size, d, loop = delays(gif)
    total = sum(d) / 1000
    return {
        "slide": slide,
        "source": str(src.relative_to(WS)), "source_sha256": sha(src), "source_ffprobe": probe(src),
        "segment": segment, "trim": trim,
        "command": "bash weeks/W11_2026-12-07_closing-the-human-loop/slides/act1_build/make_media.sh (see the comment "
                   "above each ffmpeg call)",
        "output": str(gif.relative_to(WS)), "output_sha256": sha(gif), "output_bytes": gif.stat().st_size,
        "output_resolution": list(size), "frames": len(d), "loop": loop, "loop_length_s": round(total, 3),
        "delay_histogram_ms": dict(collections.Counter(d).most_common()),
        "effective_mean_fps": round(len(d) / total, 2),
        "playback_speed": "1.0x relative to the source recording (no speed change in conversion)",
        "temporal_compression_in_source": compression,
        "event_order": "unchanged (contiguous source instants in source order; no splice)",
        "checks": [{"gif_t_s": g, "source_t_s": s, "psnr_db": round(psnr(src, s, gif, g), 2)} for g, s in checks],
        "human_visual_qa": "frames inspected by the agent (contact sheets); playback in Microsoft PowerPoint NOT run",
    }


def main():
    rows = [
        entry("V6_sensor_prpl_full.mp4", "V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif",
              {"start_s": 11.6, "end_s": 66.667, "source_frames": "348-1999 (1652 frames at 30 fps)"},
              "1-2 (What We Have Built)",
              {"dropped": ["0.0-8.0 s: V6 pipeline card (still; = V6_pipeline_card.png content, excluded per brief)",
                           "8.0-11.6 s: episode start, empty kitchen while the resident walks into view (the first "
                           "frame must show the subject)"],
               "kept": "11.6 s to the last source frame: resident fetches/uses spice + bowl, leaves, robot decides "
                       "MOVE spice -> COUNTER_RIGHT and executes it, resident returns (future B), later cleanup "
                       "inspects COUNTER_LEFT -> NOT FOUND -> finds the spice at COUNTER_RIGHT"},
              "present in the source and labelled in its overlay: idle household time skipped ('+N min household time "
              "compressed' cards), resident walks at 1.2x and robot execution at 3x presentation speed; the overlay "
              "clock shows household minutes. The GIF keeps these exactly as rendered.",
              [(0.0, 11.6), (5.0, 16.6), (18.4, 30.0), (30.0, 41.6), (45.0, 56.6), (54.5, 66.1)]),
        entry("V1_observation_comparison.mp4", "V1_observation_comparison_m00-m09_1080p_3s.gif",
              {"start_s": 0.0, "end_s": 30.0, "source_frames": "0-899; one frame per 3.0 s hold (frame 45 + 90k)"},
              "1-7 (What the Robot Actually Sees), external-corner panel via srcRect crop",
              {"dropped": [], "kept": "all 10 moments m00-m09 in source order",
               "slideshow_check": "scene-change detection on the source: changes at 3, 6, ..., 27 s (+ one 8.33 s "
                                  "encoder-noise event, 47 dB, no pixel > 24 levels) -> 10 stills x 3.0 s holds"},
              "source is a slideshow of 10 REPLAY moments (household t = 2.3-79.5 min) held 3 s each; the GIF keeps "
              "the 3 s holds. Replay: the resident does not react to the observation (MEDIA_MANIFEST limits).",
              [(1.5, 1.5), (10.5, 10.5), (28.5, 28.5)]),
    ]
    (OUT / "PROVENANCE.json").write_text(json.dumps({"generated_by": "act1_build/make_provenance.py",
                                                     "media": rows}, indent=1))
    for r in rows:
        print(r["output"], r["frames"], r["loop_length_s"], r["effective_mean_fps"], [c["psnr_db"] for c in r["checks"]])


if __name__ == "__main__":
    main()
