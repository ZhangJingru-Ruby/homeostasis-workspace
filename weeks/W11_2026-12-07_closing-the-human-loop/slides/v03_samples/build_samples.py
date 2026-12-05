"""Gate C evaluation samples for ruby-research-slides v0.3 (NOT the W11 deck).

Four native, editable slides from real W11 content, each a different visual challenge:
  1  household modelling + conditional human behaviour   spatial mechanism + aligned comparison
  2  perception -> planning -> physical MOVE              information flow on the physical layout
  3  observation bottleneck                              experimental evidence + minimal annotation
  4  (Morph continuation of 3) sampling between snapshots temporal mechanism

    .claude/skills/pptx/.venv/bin/python weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/build_samples.py

Numbers come from experiments/P4/WP1-WP3 receipts (cited per slide in the notes). The only medium is a
full-resolution GIF converted from experiments/P4/media/V1_observation_comparison.mp4 (media/PROVENANCE.json).
"""
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[3]
RS = WS / ".claude/skills/ruby-research-slides"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402
from draw import text, shape, line, person, robot, cube, camera, highlight, cross, big_number, pic  # noqa: E402

STEM = "2026-12-05_v03-gateC-samples"
PINK, BLUE = d.SESSION["pink"], d.SESSION["blue"]
SPICE, BOWL, HABIT = "E07B39", "3F6E93", d.DARK["pink"]
GIF = HERE / "media/V1_four_cameras_1080p_3s.gif"
# V1 frame 1920x1080: bottom-strip camera views (pixel bounds measured on the frame; label bars included)
VIEW_Y = (812, 1063)
VIEWS = {"onboard_back": (8, 478), "external_corner": (964, 1434)}


def crop(view):
    x0, x1 = VIEWS[view]
    return (x0 / 1920, VIEW_Y[0] / 1080, (1920 - x1) / 1920, (1080 - VIEW_Y[1]) / 1080)


def counter(prefix, x0, y, widths, names, labels=True, dash=None, sink_index=2):
    """Front elevation of the wall-run counter: outline body, region dividers, sink notch."""
    out, x = [], x0
    total = sum(widths)
    out.append(shape(f"{prefix} counter", x0, y, total, 0.55, "rect", None, d.MUTED, 1.25, dash))
    for i, (w, n) in enumerate(zip(widths, names)):
        if i:
            out.append(line(f"{prefix} divider {i}", x, y, x, y + 0.55, d.MUTED, 0.75, dash, tail=None))
        if i == sink_index:
            out.append(shape(f"{prefix} sink", x + 0.25, y, w - 0.5, 0.18, "rect", "D9D6CC", None))
        if labels:
            out.append(text(f"{prefix} label {n}", x, y + 0.62, w, 0.32, n, 14, d.MUTED, align="ctr"))
        x += w
    return out


# ------------------------------------------------------------------ slide 1: where does the resident look first?
def slide_search():
    X0, W = 1.55, [1.55, 1.55, 2.35, 2.05]           # prep | resting | sink | side counter (schematic widths)
    names = ["prep", "resting", "sink", "side counter"]
    habit_x, spice_x = X0 + 1.55 + 0.66, X0 + 1.55 * 2 + 2.35 + 0.9
    parts = [text("Setup", 1.55, 1.3, 11.2, 0.4,
                  [[("household B", 18, d.INK, True), (" · spice left on the side counter: ", 18, d.INK, False),
                    ("acceptable, not habitual", 18, d.INK, True)]])]
    rows = [("row1", 2.05, "remembers where it is"), ("row2", 4.3, "goes to the habit first")]
    for key, y0, label in rows:
        cy = y0 + 1.05                                   # counter top
        parts += counter(key, X0, cy, W, names, labels=(key == "row1"))
        parts.append(text(f"{key} label", X0, y0 + 0.05, 5.0, 0.35, label, 18, d.INK, bold=True))
        parts.append(person(f"!!{key} resident", 0.6, y0 + 0.35, 1.25))
        parts.append(cube(f"{key} habit spot", habit_x, cy - 0.24, 0.22, None, HABIT, "dash"))
        parts.append(cube(f"!!{key} spice", spice_x, cy - 0.24, 0.22, SPICE))
    parts.append(text("habit tag", habit_x + 0.35, 4.3 + 0.45, 1.2, 0.3, "habit", 14, HABIT))
    # paths: row 1 straight to the remembered place (passing above the habit spot); row 2 habit first, then search
    parts.append(line("row1 path", 1.25, 2.6, spice_x - 0.05, 2.92, d.INK, 2.25))
    parts.append(line("row2 path 1", 1.25, 5.1, habit_x - 0.03, 5.2, d.RED, 2.25))
    parts.append(cross("row2 empty", habit_x - 0.03, 4.72, 0.28))
    parts.append(line("row2 path 2", habit_x + 0.3, 5.2, spice_x - 0.05, 5.2, d.RED, 2.25, dash="dash"))
    parts.append(big_number("row1 result", 9.7, 2.1, 3.5, "0.0", "s", PINK, caption="80/80 pairs"))
    parts.append(big_number("row2 result", 9.7, 4.35, 3.5, "−7.5", "s", d.RED, caption="73/80 pairs slower"))
    parts.append(text("Qualifier", 1.55, 6.85, 11.0, 0.3,
                      "scripted resident · search model = hypothesis · simulated seconds",
                      14, d.MUTED))
    return parts


# ------------------------------------------------------------------ slide 2: the planner's kitchen
def slide_planning():
    X0, W = 1.9, [2.0, 2.0, 2.6]                     # left counter | right counter | sink (P3 binding, schematic)
    names = ["left counter", "right counter", "sink"]
    parts = []
    # top: the simulated kitchen (truth)
    ty = 2.35
    parts.append(text("Truth label", 1.9, 1.35, 6.0, 0.35, "simulator", 18, d.INK, bold=True))
    parts += counter("truth", X0, ty, W, names, labels=True, sink_index=2)
    parts.append(cube("!!truth spice", X0 + 0.7, ty - 0.24, 0.22, SPICE))
    parts.append(cube("!!truth bowl", X0 + 1.1, ty - 0.24, 0.22, BOWL))
    parts.append(robot("!!truth robot", 0.55, ty - 0.55, 0.9))
    parts.append(cube("truth goal", X0 + 2.9, ty - 0.24, 0.22, None, d.MUTED, "dash"))
    parts.append(line("!!executed move", X0 + 0.95, ty - 0.13, X0 + 2.85, ty - 0.13, d.INK, 2.25))
    parts.append(text("move tag", X0 + 1.1, ty - 0.55, 1.6, 0.3, "MOVE", 14, d.INK, bold=True, align="ctr"))
    # bottom: the planner's world, every element tagged by where it came from
    by = 5.0
    parts.append(text("Plan label", 1.9, 3.95, 6.0, 0.35, "planner input", 18, d.INK, bold=True))
    parts += counter("plan", X0, by, W, names, labels=False, dash="dash", sink_index=2)
    parts.append(text("declared tag", X0 + 4.15, by + 0.62, 2.4, 0.3, "declared model", 14, d.MUTED, align="ctr"))
    parts.append(cube("plan spice", X0 + 0.7, by - 0.24, 0.22, None, SPICE))
    parts.append(cube("plan bowl", X0 + 1.1, by - 0.24, 0.22, None, BOWL))
    parts.append(robot("plan robot", 0.55, by - 0.55, 0.9, color="BDBDBD"))
    parts.append(text("joints tag", 0.35, by + 0.62, 1.4, 0.3, "own joints", 14, d.MUTED, align="ctr"))
    parts.append(text("spice tag", X0, by + 0.65, 4.0, 0.3, [[("spice: wrist look ±1.9 mm", 14, SPICE, False)]]))
    parts.append(text("bowl tag", X0, by + 0.95, 4.0, 0.3, [[("bowl: seen now", 14, BOWL, False)]]))
    # the boundary: true state never flows down
    parts.append(line("no copy", X0 + 4.75, ty + 0.95, X0 + 4.75, by - 0.15, d.RED, 2.0))
    parts.append(cross("no copy cross", X0 + 4.61, (ty + by) / 2 - 0.05, 0.3))
    parts.append(text("no copy tag", X0 + 5.0, (ty + by) / 2 - 0.25, 2.6, 0.75,
                      ["true poses perturbed", "→ planner input unchanged"], 14, d.RED))
    parts.append(big_number("result", 9.75, 1.6, 3.4, "7/7", "strict", PINK,
                            caption="MOVEs, human outcome = true state"))
    parts.append(text("lookalike", 9.75, 4.45, 3.3, 0.9,
                      [[("0/7", 28, d.INK, True)], [("identical-looking cubes: refuses", 14, d.MUTED, False)]]))
    parts.append(text("Qualifier", 1.9, 6.85, 11.0, 0.3,
                      "two cube proxies · one transition · 3 dev seeds", 14, d.MUTED))
    return parts


# ------------------------------------------------------------------ slide 3: who can see the resident?
def slide_cameras(rid):
    w = 5.85
    h = w * (VIEW_Y[1] - VIEW_Y[0]) / (VIEWS["onboard_back"][1] - VIEWS["onboard_back"][0])
    return [
        pic("!!onboard view", rid, 0.65, 1.45, w, h, crop("onboard_back")),
        pic("!!wall view", rid, 6.85, 1.45, w, h, crop("external_corner")),
        big_number("!!onboard result", 0.65, 4.75, w, "0/55", "seen", BLUE,
                   caption="robot camera, parked behind the resident"),
        big_number("!!wall result", 6.85, 4.75, w, "55/55", "seen", BLUE, caption="one wall camera, every capture"),
        highlight("!!focus", 0.42, 4.72, 2.85, 1.15),
        text("Qualifier", 0.65, 6.85, 12.0, 0.3, "replay of cooking traces · same instant · "
             "counts = captures with the resident present", 14, d.MUTED),
    ]


# ------------------------------------------------------------------ slide 4: between two snapshots (Morph from 3)
def slide_snapshots(rid):
    t0, t1, ax0, ax1, ay = 100, 200, 1.3, 12.3, 4.65
    X = lambda t: ax0 + (t - t0) * (ax1 - ax0) / (t1 - t0)  # noqa: E731
    w = 2.3
    h = w * (VIEW_Y[1] - VIEW_Y[0]) / (VIEWS["external_corner"][1] - VIEWS["external_corner"][0])
    parts = [pic("!!wall view", rid, 10.35, 5.35, w, h, crop("external_corner")),
             line("axis", ax0, ay, ax1, ay, d.INK, 1.5),
             shape("visit", X(130), ay - 0.5, X(175) - X(130), 0.32, "rect", "F7DCC8", None),
             text("visit label", X(130), ay - 0.95, X(175) - X(130), 0.35, "take · use 20 s · put back",
                  16, d.INK, align="ctr")]
    for t in (100, 200):
        parts.append(text(f"tick {t}", X(t) - 0.4, ay + 0.45, 0.8, 0.3, f"{t} s", 14, d.MUTED, align="ctr"))
    for t in range(100, 201, 5):
        inside = 130 <= t <= 175
        parts.append(line(f"stream {t}", X(t), ay + 0.08, X(t), ay + 0.3, BLUE if inside else "C9C6BC",
                          2.0 if inside else 1.0, tail=None))
    parts.append(text("stream label", X(130), ay + 0.4, X(175) - X(130), 0.3, "5 s stream", 14, d.DARK["blue"],
                      align="ctr"))
    for t in (120, 180):
        x = X(t)
        parts.append(line(f"snap {t}", x, ay - 1.25, x, ay, d.INK, 1.5, tail=None))
        parts.append(shape(f"snap {t} frame", x - 0.6, ay - 2.15, 1.2, 0.85, "rect", None, d.INK, 1.25))
        parts.append(shape(f"snap {t} counter", x - 0.5, ay - 1.6, 1.0, 0.06, "rect", d.MUTED, None))
        parts.append(cube(f"snap {t} spice", x - 0.1, ay - 1.84, 0.2, SPICE))
        parts.append(text(f"snap {t} label", x - 0.9, ay - 2.7, 1.8, 0.3, f"{t} s", 14, d.INK, align="ctr"))
    parts.append(text("identical", X(150) - 1.0, ay - 2.05, 2.0, 0.4, "identical", 20, d.RED, bold=True, align="ctr"))
    parts.append(highlight("!!focus", X(120) - 0.72, ay - 2.27, X(180) - X(120) + 1.44, 1.07))
    parts.append(big_number("events", 1.3, 5.25, 8.6, "40 → 48", "/48", BLUE,
                            caption="events recognised · same wall camera, 60 s → 5 s"))
    parts.append(text("Qualifier", 1.3, 6.95, 8.8, 0.3,
                      "replay · 'use' itself never recognised", 14, d.MUTED))
    return parts


NOTES = json.loads((HERE / "notes.json").read_text())
SLIDES = [  # (key, title, colour, beat, builder)
    ("search", "1.3 Where does the resident look first?", PINK),
    ("planning", "1.5 It plans in the kitchen it sees", PINK),
    ("cameras", "2.6 Who can see the resident?", BLUE),
    ("snapshots", "2.7 What happens between snapshots?", BLUE),
]


def main():
    py = WS / ".claude/skills/pptx/.venv/bin/python"
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "u", WS / ".claude/skills/pptx", py)
        parts = ["slide3.xml"]
        for _ in SLIDES[1:]:
            parts.append(deck.duplicate("slide3.xml", parts[-1]))
        deck.order(parts)
        for part, (key, title, color) in zip(parts, SLIDES):
            deck.set_title(part, title, color)
            if key in ("cameras", "snapshots"):
                rid = deck.add_media(part, GIF, GIF.name)
                content = slide_cameras(rid) if key == "cameras" else slide_snapshots(rid)
            else:
                content = slide_search() if key == "search" else slide_planning()
            deck.add_shapes(part, content)
            deck.add_notes(part, NOTES[key])
        out = deck.save(HERE / f"{STEM}.pptx")
    print(out)


if __name__ == "__main__":
    main()
