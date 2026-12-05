"""Write "slides/ACT II/media/PROVENANCE.json" for the ACT II media (run after make_media.sh; needs ffmpeg/ffprobe).

    python3 "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/act2_build/make_provenance.py"

Records source + output hashes, ffprobe of each source, what is embedded unchanged, the exact extraction commands,
and a check that each extracted still equals the decoded source frame at the stated instant (PSNR = inf expected).
"""
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[4]
W = WS / "weeks/W11_2026-12-07_closing-the-human-loop"
SRC = W / "experiments/P4/media"
OUT = HERE.parent / "media"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                          "stream=codec_name,width,height,r_frame_rate,avg_frame_rate,nb_frames,duration,pix_fmt",
                          "-of", "json", str(p)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def psnr_vs_source(src, select, still):
    with tempfile.TemporaryDirectory() as tmp:
        ref = Path(tmp) / "ref.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *select(str(src)), "-frames:v", "1", str(ref)], check=True)
        r = subprocess.run(["ffmpeg", "-i", str(ref), "-i", str(still), "-lavfi", "psnr", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        return r.split("average:")[1].split()[0]


def rel(p):
    return str(Path(p).relative_to(WS))


def main():
    v9, v1 = SRC / "V9_matched_pairs_grid.mp4", SRC / "V1_observation_comparison.mp4"
    poster, still = OUT / "V9_matched_pairs_grid_poster_t22.0s.png", OUT / "V1_observation_comparison_m02_f225.png"
    rows = [
        {"slide": "2-1 (deck slide 11) Same MOVE, Different Consequences",
         "embedded": "ORIGINAL MP4, bytes unchanged (draw.Deck.add_video: p:pic + videoFile link + p14:media embed, "
                     "click-to-play)",
         "source": rel(v9), "source_sha256": sha(v9), "source_ffprobe": probe(v9),
         "why_not_gif": "source is 1920x1080 at 30 fps for 68 s (2,040 frames, 923 distinct; MEDIA_MANIFEST machine QA). A "
                        "GIF at source resolution and cadence would be roughly twice the ACT I V6 GIF (1,058 frames, "
                        "26.8 MB) and beyond LibreOffice's GIF import budget; lowering frames or resolution is not "
                        "allowed without Ruby (skill rule 6), so the original MP4 is embedded (Ruby 2026-12-05).",
         "segment": "full recording 0-68 s incl. the 6 s outcome card (no trim: the card states the independent idle "
                    "compression and the paired outcomes)",
         "temporal_compression_in_source": "each quadrant compresses its own idle household time ('+N min household "
                                           "time compressed'), resident walks at 1.2x and robot execution at 3x; "
                                           "quadrants are NOT synchronised (MEDIA_MANIFEST limits). Kept as rendered.",
         "poster": {"file": rel(poster), "sha256": sha(poster), "source_instant_s": 22.0,
                    "command": "ffmpeg -ss 22.0 -i V9_matched_pairs_grid.mp4 -frames:v 1 <poster>.png (make_media.sh)",
                    "psnr_db_vs_decoded_source_frame": psnr_vs_source(v9, lambda s: ["-ss", "22.0", "-i", s], poster),
                    "shows": "Never quadrants: resident takes the spice (12.8 min); MOVE quadrants: robot carries the "
                             "spice (10.0 min)"},
         "playback": "NOT verified in Microsoft PowerPoint (prpl-ws-0 has no PowerPoint); set Start = Automatically "
                     "in the Playback tab if Ruby prefers autoplay"},
        {"slide": "2-5 (deck slide 16) Seeing the Human Is Not Enough",
         "embedded": "one lossless PNG of a single decoded source frame, shown as three non-destructive srcRect crops",
         "source": rel(v1), "source_sha256": sha(v1), "source_ffprobe": probe(v1),
         "frame": {"index": 225, "source_t_s": 7.5,
                   "moment": "m02 of 10 (slideshow source: 10 replay moments held 3.0 s each, frames 180-269 = m02); "
                             "household t = 2.4 min, resident 'take spice'"},
         "command": "ffmpeg -i V1_observation_comparison.mp4 -vf \"select='eq(n\\,225)'\" -frames:v 1 <out>.png "
                    "(make_media.sh)",
         "output": rel(still), "output_sha256": sha(still),
         "psnr_db_vs_decoded_source_frame": psnr_vs_source(v1, lambda s: ["-i", s, "-vf", "select='eq(n\\,225)'"],
                                                           still),
         "crops_px_1920x1080": {"evaluator overview (simulator truth)": [0, 90, 1280, 810],
                                "onboard P_back wrist + detector label bar": [8, 818, 478, 1059],
                                "external corner + detector label bar": [964, 818, 1434, 1059]},
         "note": "the pre-encode keyframe experiments/P4/media/keyframes/V1_observation_comparison_m02.png shows the "
                 "same instant (PSNR 38.4 dB vs this decoded frame = encoding loss only); the MP4-decoded frame is used "
                 "so provenance points at the hashed evidence file"},
        {"slide": "2-7B (deck slide 20) reference only, not embedded",
         "source": rel(SRC / "V2_observation_motion_missed_events.mp4"),
         "source_sha256": sha(SRC / "V2_observation_motion_missed_events.mp4"),
         "use": "inspected (micro panel keyframe): 120 s / 180 s spice on its prep slot, 5 s stream sees the spice "
                "leave the counter; the slide's timeline is native and drawn from obs_study.py#micro_use_and_return"},
    ]
    (OUT / "PROVENANCE.json").write_text(json.dumps({"generated_by": "act2_build/make_provenance.py",
                                                     "media": rows}, indent=1, ensure_ascii=False))
    for r in rows:
        print(r["slide"], r.get("poster", {}).get("psnr_db_vs_decoded_source_frame"),
              r.get("psnr_db_vs_decoded_source_frame"))


if __name__ == "__main__":
    main()
