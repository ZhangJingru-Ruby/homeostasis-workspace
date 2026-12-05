"""W11 ACT II ("What We Discovered: Helping Requires More Than Manipulation"), appended to a COPY of the approved ACT I deck.

Design authority: weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/ACT II Slides Instruction.md (Ruby, 2026-12-05).
Built with the ruby-research-slides v0.3.1 helpers (template editing only). ACT I's own build module is imported
read-only so ACT II reuses the exact ACT I vocabulary (kitchen strip, top-down plan geometry, spice jar, bowl, resident,
mobile manipulator, camera, red sketched pointer). Every diagram, the scatter plot and the bar chart are native shapes
computed from receipt numbers; genuine media = V9 original MP4 (2-1) and one decoded V1 frame shown as three crops (2-5).

    .claude/skills/pptx/.venv/bin/python "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/act2_build/build_act2.py"

The approved ACT I file is never written: the script unpacks a copy, appends ten slides, and verifies afterwards that every
ACT I slide part (slide XML, slide rels, notes, media) is byte-identical to the approved deck.
"""
import hashlib
import importlib.util
import json
import math
import re
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # slides/ACT II/act2_build
ACT2 = HERE.parent
SLIDES = ACT2.parent
WEEK = SLIDES.parent
WS = WEEK.parents[1]
RS = WS / ".claude/skills/ruby-research-slides"
PPTX = WS / ".claude/skills/pptx"
PY = PPTX / ".venv/bin/python"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402  (must be imported before build_act1, which then reuses this module)
from draw import text, shape, line, highlight, cross, pic, group, esc, e  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_act1", SLIDES / "ACT I/act1_build/build_act1.py")
a1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(a1)                              # read-only reuse; ACT I main() is never called
poly, jar, bowl, robot, resident, ghost_resident, camera_icon, Strip = (a1.poly, a1.jar, a1.bowl, a1.robot, a1.resident,
                                                                        a1.ghost_resident, a1.camera_icon, a1.Strip)

ACT1_STEM = "20261207 - Homeostasis 11.0 - ZJR - ACT I draft"
ACT1_PPTX = SLIDES / "ACT I" / f"{ACT1_STEM}.pptx"
STEM = "20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft"
OUT = ACT2 / f"{STEM}.pptx"
P4 = WEEK / "experiments/P4/media"
V9 = P4 / "V9_matched_pairs_grid.mp4"
MEDIA = ACT2 / "media"
V9_POSTER = MEDIA / "V9_matched_pairs_grid_poster_t22.0s.png"
V1_FRAME = MEDIA / "V1_observation_comparison_m02_f225.png"

INK, MUTED, RED = d.INK, d.MUTED, d.RED
BLUE, BLUE_DARK = d.SESSION["blue"], d.DARK["blue"]          # ACT II session colour (titles, big numbers)
SPICE, SPICE_LID, SPICE_FADE = a1.SPICE, a1.SPICE_LID, a1.SPICE_FADE
BOWL, BOWL_LINE = a1.BOWL, a1.BOWL_LINE
ROBOT, ROBOT_PALE, RESIDENT = a1.ROBOT, a1.ROBOT_PALE, a1.RESIDENT
COUNTER, COUNTER_LINE, SINK = a1.COUNTER, a1.COUNTER_LINE, a1.SINK
GREEN, GHOST = a1.GREEN, a1.GHOST
BAR_GREY = "A6A6A6"


# ------------------------------------------------------------------ small additions (native, editable)
def _run(t, size, color, bold=False, baseline=0, italic=False):
    b = ' b="1"' if bold else ""
    i = ' i="1"' if italic else ""
    bl = f' baseline="{baseline}"' if baseline else ""
    return (f'<a:r><a:rPr lang="en-US" sz="{int(size * 100)}"{b}{i}{bl} dirty="0">{d._fill(color)}<a:latin typeface='
            f'"Consolas"/><a:cs typeface="Consolas"/></a:rPr><a:t>{esc(t)}</a:t></a:r>')


def math_runs(s, size, color=INK, bold=False):
    """'M_h = (1/T) ∫_0^T D_h(t) dt' -> runs; _x / ^x = one subscript / superscript token (letters/digits)."""
    out, i = [], 0
    for m in re.finditer(r"([_^])([A-Za-z0-9]+)", s):
        if m.start() > i:
            out.append(_run(s[i:m.start()], size, color, bold))
        out.append(_run(m.group(2), size, color, bold, -25000 if m.group(1) == "_" else 30000))
        i = m.end()
    if i < len(s):
        out.append(_run(s[i:], size, color, bold))
    return "".join(out)


def mtext(name, x, y, w, h, s, size=20, color=INK, bold=False, align="l"):
    """One line of native text with sub/superscripts (equations, ΔM_h)."""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(d._ids)}" name="{esc(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/>'
            f'</p:nvSpPr><p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>'
            f'</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/>'
            f'</a:bodyPr><a:lstStyle/><a:p><a:pPr algn="{align}"/>{math_runs(s, size, color, bold)}</a:p></p:txBody>'
            f'</p:sp>')


def tint(name, x, y, w, h, color, alpha):
    """Filled rectangle with transparency (subtle quadrant shading); alpha in 0..1."""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(d._ids)}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr '
            f'val="{color}"><a:alpha val="{int(alpha * 100000)}"/></a:srgbClr></a:solidFill><a:ln><a:noFill/></a:ln>'
            f'</p:spPr></p:sp>')


def big(name, x, y, w, number, unit, size=66, color=BLUE, align="l"):
    """W09 big-number style: number + smaller unit in the session colour."""
    return text(name, x, y, w, size / 72 * 1.25, [[(number, size, color, True), (unit, int(size * 0.48), color, True)]],
                align=align)


class Plan:
    """Top-down plan of the PRPL kitchen counter run (wall at the top), same geometry as ACT I 1-4 (prpl_kitchen_p4.toml
    AABBs): main counter x -0.19..0.72 (COUNTER_LEFT -0.05..0.30, COUNTER_RIGHT 0.30..0.65), sink unit 0.72..1.64, side
    counter 1.64..2.25 (SIDE_COUNTER 1.70..2.20); counter depth y 1.39..2.02 (wall at 2.02). (x0, y0) = plan origin of
    world (xmin, 2.02); s = inches per metre."""

    def __init__(self, x0, y0, s, xmin=-0.19):
        self.x0, self.y0, self.s, self.xmin = x0, y0, s, xmin

    def X(self, m):
        return self.x0 + (m - self.xmin) * self.s

    def Y(self, yw):
        return self.y0 + (2.02 - yw) * self.s

    def counters(self, p, xmax=2.25):
        X, Y = self.X, self.Y
        out = [line(f"{p} wall", X(max(self.xmin, -0.19)) - 0.05, Y(2.02), X(min(xmax, 2.25)) + 0.05, Y(2.02), "4D4D4D",
                    3.0, tail=None)]
        for u, a, b in (("main", -0.19, 0.72), ("sink", 0.72, 1.64), ("side", 1.64, 2.25)):
            b = min(b, xmax)
            if b <= a:
                continue
            out.append(shape(f"{p} {u}", X(a), Y(2.02), X(b) - X(a), Y(1.39) - Y(2.02), "rect", COUNTER, COUNTER_LINE,
                             1.25))
        if xmax > 0.85:
            out.append(shape(f"{p} basin", X(0.85), Y(1.92), X(min(1.51, xmax - 0.04)) - X(0.85), Y(1.50) - Y(1.92),
                             "roundRect", SINK, None))
        out.append(line(f"{p} region divider", X(0.30), Y(1.80), X(0.30), Y(1.40), COUNTER_LINE, 0.75, "dash",
                        tail=None))
        return out

    def acceptable(self, p, region):
        a, b = {"COUNTER_RIGHT": (0.30, 0.65), "SIDE_COUNTER": (1.70, 2.20)}[region]
        X, Y = self.X, self.Y
        return shape(f"{p} acceptable {region}", X(a) + 0.03, Y(1.80), X(b) - X(a) - 0.06, Y(1.40) - Y(1.80), "rect",
                     None, GREEN, 2.0, "dash")

    def dot(self, p, xm, ym, r_m, fill, line_c):
        return shape(p, self.X(xm) - r_m * self.s, self.Y(ym) - r_m * self.s, 2 * r_m * self.s, 2 * r_m * self.s,
                     "ellipse", fill, line_c, 1.25)

    def resident_top(self, p, xm, ym):
        """Resident seen from above: shoulders + head (same grey as ACT I)."""
        s = self.s
        sh = shape(f"{p} shoulders", self.X(xm) - 0.23 * s, self.Y(ym) - 0.12 * s, 0.46 * s, 0.24 * s, "ellipse",
                   RESIDENT, None)
        hd = shape(f"{p} head", self.X(xm) - 0.10 * s, self.Y(ym) - 0.10 * s, 0.20 * s, 0.20 * s, "ellipse", "5E5E5E",
                   None)
        return group(p, [sh, hd], self.X(xm) - 0.23 * s, self.Y(ym) - 0.12 * s, 0.46 * s, 0.24 * s)

    def robot_top(self, p, xm, ym, heading, ghost=False):
        """Mobile manipulator from above: base footprint + arm towards its heading (same blue as ACT I)."""
        s = self.s
        fill, lc, dash = (None, GHOST, "dash") if ghost else (ROBOT, None, None)
        base = shape(f"{p} base", self.X(xm) - 0.25 * s, self.Y(ym) - 0.25 * s, 0.5 * s, 0.5 * s, "roundRect", fill, lc,
                     1.25, dash)
        ex, ey = xm + 0.33 * math.cos(heading), ym + 0.33 * math.sin(heading)
        arm = line(f"{p} arm", self.X(xm), self.Y(ym), self.X(ex), self.Y(ey), GHOST if ghost else ROBOT,
                   2.0 if ghost else 4.5, dash, tail=None)
        return group(p, [base, arm], self.X(xm) - 0.25 * s, self.Y(ym) - 0.25 * s, 0.5 * s, 0.5 * s)

    def fov(self, p, xm, ym, heading, fov_deg, length, dashed=False):
        a = math.radians(fov_deg) / 2
        pts = [(self.X(xm), self.Y(ym))]
        for sgn in (-1, 1):
            pts.append((self.X(xm + length * math.cos(heading + sgn * a)), self.Y(ym + length * math.sin(heading + sgn * a))))
        xml = poly(p, pts, ROBOT, 0.75, "dash" if dashed else None, fill=ROBOT_PALE, closed=True)
        return xml.replace(f'<a:srgbClr val="{ROBOT_PALE}"/></a:solidFill>',             # semi-transparent field of view
                           f'<a:srgbClr val="{ROBOT_PALE}"><a:alpha val="60000"/></a:srgbClr></a:solidFill>', 1)


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "act2_notes.md").read_text(), flags=re.M)
    table = {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}
    return table[key]


# ================================================================== 2-1 Same MOVE, different consequences (V9 MP4)
VW = 8.6
VH = VW * 1080 / 1920
VX, VY = 0.45, 1.72
RC, RW = 9.3, 3.65            # right column x, width


def s21_shapes():
    k = Strip(RC + RW / 2 - 0.91 * 2.4 / 2, 1.98, 2.4, 0.2)
    parts = [
        text("s21 col never", VX, 1.3, VW / 2, 0.36, "Never", 18, INK, bold=True, align="ctr"),
        text("s21 col move", VX + VW / 2, 1.3, VW / 2, 0.36, "MOVE", 18, INK, bold=True, align="ctr"),
        text("s21 compression", VX, VY + VH + 0.07, VW, 0.3, "Independently time-compressed", 14, MUTED, italic=True),
        # tiny spatial reminder of the one physical MOVE (prep -> resting), same strip vocabulary as ACT I
        text("s21 move label", RC, 1.2, RW, 0.3, "MOVE(spice, COUNTER_RIGHT)", 14, INK, bold=True, align="ctr"),
    ]
    parts += k.draw("s21 mini", ("main",), regions=True)
    parts += [jar("s21 mini from", k.X(0.12) - 0.07, k.top, 0.8, None, None, "dash", SPICE_LID),
              jar("s21 mini spice", k.X(0.475) - 0.07, k.top, 0.8),
              poly("s21 mini path", [(k.X(0.12), k.top - 0.24), ((k.X(0.12) + k.X(0.475)) / 2, k.top - 0.44),
                                     (k.X(0.475), k.top - 0.24)], INK, 1.25, "dash", tail="triangle", curve=True),
              k.label("s21 mini", 0.125, "prep", 14, MUTED, 1.0, 0.02),
              k.label("s21 mini", 0.475, "storage", 14, MUTED, 1.2, 0.02)]   # V9 = P3 binding: COUNTER_RIGHT = storage
    for key, y0, fut, need, num in (("A", 2.55, "Future A", "Spice needed again", "−7.0"),
                                    ("B", 4.55, "Future B", "Preparation space needed", "+2.0")):
        parts += [text(f"s21 {key} future", RC, y0, RW, 0.34, fut, 18, INK, bold=True, align="ctr"),
                  text(f"s21 {key} need", RC, y0 + 0.31, RW, 0.32, need, 16, INK, align="ctr"),
                  big(f"!!s21 {key} number", RC, y0 + 0.62, RW, num, " s", 60, BLUE, align="ctr")]
    parts.append(text("s21 metric", RC, 6.2, RW, 0.6, ["Paired simulated", "human effort saved"], 14, MUTED,
                      align="ctr"))
    return parts


# ================================================================== 2-2 What does helpful mean?
def s22():
    parts = [line("s22 separator", 6.67, 1.4, 6.67, 5.6, "C9C3B5", 0.75, tail=None)]
    for side, x0, title in (("effort", 0.45, "Human Effort"), ("burden", 6.95, "Preference Burden")):
        parts.append(text(f"s22 {side} title", x0, 1.28, 5.9, 0.42, title, 22, INK, bold=True, align="ctr"))
    # ---- left: the resident does work after a MOVE (failed look, search, retrieval)
    k = Strip(1.2, 2.95, 2.0, 0.38)
    top = k.top
    parts += k.draw("s22 effort kitchen")
    parts.append(resident("s22 effort resident", 0.5, top + k.h, 1.15))
    mem_x, sp_x = k.X(0.16) - 0.09, k.X(1.80) - 0.09
    path_y = top - 0.95
    parts += [jar("s22 effort remembered", mem_x, top, 1.0, None, None, "dash", SPICE_LID),
              jar("s22 effort spice", sp_x, top, 1.0),
              text("s22 effort remembered label", mem_x - 0.56, top + k.h + 0.04, 1.3, 0.3, "remembered", 14, MUTED,
                   align="ctr"),
              poly("s22 effort path out", [(0.98, path_y), (mem_x + 0.09, path_y), (mem_x + 0.09, top - 0.36)], INK,
                   2.0, "dash", tail="triangle"),
              cross("s22 effort not here", mem_x - 0.07, top - 0.3, 0.32),
              text("s22 effort not here label", mem_x + 0.32, top - 0.64, 1.6, 0.34, "Not here", 16, RED, bold=True),
              poly("s22 effort path search", [(mem_x + 0.32, top - 0.13), (sp_x - 0.08, top - 0.13)], RED, 2.0, "dash",
                   tail="triangle"),
              text("s22 effort found", sp_x - 0.45, top - 0.62, 1.0, 0.34, "Found", 16, INK, bold=True, align="ctr")]
    # action-time illustration: the four counted categories
    bx, by, bh = 1.2, 3.92, 0.28
    parts.append(mtext("s22 C_H", 0.45, by - 0.04, 0.7, 0.36, "C_H", 18, INK, bold=True))
    for name, w, c in (("Find", 0.95, "8C8C8C"), ("Retrieve", 1.2, "A6A6A6"), ("Clear", 0.9, "8C8C8C"),
                       ("Recover", 1.15, "A6A6A6")):
        parts.append(shape(f"s22 seg {name}", bx, by, w, bh, "rect", c, None))
        parts.append(text(f"s22 seg {name} label", bx - 0.2, by + bh + 0.04, w + 0.4, 0.3, name, 14, INK,
                          align="ctr"))
        bx += w + 0.05
    parts.append(line("s22 time axis", 1.2, by + bh + 0.01, bx + 0.25, by + bh + 0.01, MUTED, 1.0))
    parts += [mtext("s22 effort eq", 0.45, 4.78, 5.9, 0.45, "ΔE_H = C_H(Never) − C_H(π)", 22, INK, align="ctr"),
              text("s22 effort better", 0.45, 5.27, 5.9, 0.32, "Higher is better", 16, MUTED, align="ctr")]
    # ---- right: an unwanted arrangement that lasts
    k2 = Strip(7.45, 2.95, 2.0, 0.38)
    parts += k2.draw("s22 burden kitchen")
    a0, a1_ = k2.X(1.70), k2.X(2.20)
    parts += [shape("s22 burden acceptable", a0, top - 0.5, a1_ - a0, 0.48, "rect", None, GREEN, 2.0, "dash"),
              text("s22 burden acceptable label", a0 - 0.3, top - 0.84, a1_ - a0 + 0.6, 0.3, "acceptable", 14, GREEN,
                   bold=True, align="ctr"),
              jar("s22 burden spice", k2.X(0.475) - 0.09, top, 1.0),
              text("s22 burden spice label", k2.X(0.475) - 1.0, top - 0.62, 2.0, 0.3, "not acceptable", 14, MUTED,
                   align="ctr")]
    # piecewise-constant violation over time, area shaded
    ax0, ax1, ay, hy = 7.45, 12.45, 4.45, 0.5
    t1, t2 = 8.35, 11.15
    parts += [shape("s22 burden area", t1, ay - hy, t2 - t1, hy, "rect", SPICE_FADE, None),
              poly("s22 burden D", [(ax0, ay), (t1, ay), (t1, ay - hy), (t2, ay - hy), (t2, ay), (ax1 - 0.3, ay)],
                   SPICE_LID, 2.0),
              line("s22 burden t axis", ax0, ay, ax1, ay, MUTED, 1.0),
              line("s22 burden y axis", ax0, ay, ax0, ay - 0.8, MUTED, 1.0),
              mtext("s22 burden D label", ax0 + 0.1, ay - 0.86, 1.2, 0.3, "D_h", 14, INK),
              text("s22 burden T label", ax1 - 0.45, ay + 0.02, 0.4, 0.3, "T", 14, MUTED, align="r"),
              mtext("s22 burden eq", 6.95, 4.78, 5.9, 0.45, "M_h = 1/T ∫_0^T D_h(t) dt", 22, INK, align="ctr"),
              text("s22 burden better", 6.95, 5.27, 5.9, 0.32, "Lower is better", 16, MUTED, align="ctr"),
              text("s22 takeaway", 0.67, 6.05, 12.0, 0.5, "Less human work ≠ better personalized arrangement", 24, INK,
                   bold=True, align="ctr")]
    return parts


# ================================================================== 2-3 Controlled intervention probes
def s23():
    parts = [text("s23 comparison", 0.67, 1.2, 12.0, 0.4, "Never vs one controlled MOVE", 20, INK, bold=True,
                  align="ctr")]
    # ---- WHEN: object requirement (spice row) and activity (activity row), activity-relative triggers
    x0, x_rel, x_end, x_del, x1 = 1.75, 5.95, 8.7, 11.35, 12.6
    yo, ya, bh = 2.22, 2.79, 0.3
    parts += [jar("s23 spice glyph", 0.6, yo + 0.13, 0.9),
              text("s23 spice row", 0.82, yo - 0.13, 0.95, 0.3, "spice", 14, MUTED),
              text("s23 activity row", 0.45, ya - 0.13, 1.25, 0.3, "activity", 14, MUTED),
              shape("s23 still needed", x0, yo - bh / 2, x_rel - x0, bh, "rect", SPICE_FADE, SPICE_LID, 1.0),
              text("s23 still needed label", x0, yo - bh / 2 - 0.36, 2.6, 0.32, "Still needed", 16, INK, bold=True),
              shape("s23 released bar", x_rel, yo - bh / 2, x1 - x_rel, bh, "rect", None, SPICE_LID, 1.0, "dash"),
              line("s23 released tick", x_rel, yo - 0.27, x_rel, yo + 0.27, SPICE_LID, 3.0, tail=None),
              text("s23 released label", x_rel + 0.08, yo - bh / 2 - 0.36, 1.6, 0.32, "Released", 16, INK, bold=True),
              shape("s23 activity bar", x0 - 0.35, ya - bh / 2, x_end - x0 + 0.35, bh, "rect", "C8C2B4", None),
              line("s23 ended line", x_end, yo - 0.3, x_end, ya + 0.3, INK, 1.25, "dash", tail=None),
              text("s23 ended label", x_end + 0.08, yo - bh / 2 - 0.36, 2.2, 0.32, "Activity ended", 16, INK,
                   bold=True),
              line("s23 delay bracket", x_end, ya + 0.33, x_del, ya + 0.33, MUTED, 1.0, head="triangle"),
              text("s23 delay label", x_end, ya + 0.37, x_del - x_end, 0.3, "20 min", 14, MUTED, align="ctr")]
    for key, x, sub in (("Premature", 3.85, "resident away"), ("Timely", x_rel + 0.35, "before cleanup"),
                        ("Delayed", x_del, "habitual only")):
        parts += [line(f"s23 trigger {key}", x, 3.66, x, ya + bh / 2 + 0.04, INK, 1.5),
                  text(f"s23 trigger {key} label", x - 1.2, 3.68, 2.4, 0.34, key, 18, INK, bold=True, align="ctr"),
                  text(f"s23 trigger {key} sub", x - 1.3, 3.99, 2.6, 0.3, sub, 14, MUTED, align="ctr")]
    # ---- WHERE: the same two households as ACT I 1-4; class of each robot destination
    for key, x0p, title, acc, cls in (
            ("A", 0.95, "Stores it away", ["SIDE_COUNTER"], {"COUNTER_RIGHT": "Non-acceptable",
                                                             "SIDE_COUNTER": "Habitual"}),
            ("B", 7.25, "Keeps it handy", ["COUNTER_RIGHT", "SIDE_COUNTER"], {"COUNTER_RIGHT": "Habitual",
                                                                              "SIDE_COUNTER": "Acceptable non-habitual"})):
        P = Plan(x0p, 4.78, 1.7)
        parts.append(text(f"s23 {key} title", P.X(-0.19), 4.36, P.X(2.25) - P.X(-0.19), 0.34, title, 16, INK,
                          bold=True, align="ctr"))
        parts += P.counters(f"s23 {key}")
        parts += [P.acceptable(f"s23 {key}", r) for r in acc]
        parts.append(P.dot(f"s23 {key} spice", 0.125, 1.6, 0.07, SPICE, SPICE_LID))
        for r, xm in (("COUNTER_RIGHT", 0.475), ("SIDE_COUNTER", 1.95)):
            sx, sy, ex = P.X(0.125) + 0.1, P.Y(1.6) - 0.06, P.X(xm)
            lift = P.Y(1.98)
            mid_y = P.Y(1.80) if xm < 1 else lift - 0.3
            parts.append(poly(f"s23 {key} move {r}", [(sx, sy), ((sx + ex) / 2, mid_y), (ex - 0.04, P.Y(1.62))], INK,
                              1.25, "dash", tail="triangle", curve=True))
            parts.append(text(f"s23 {key} class {r}", ex - 1.45, P.Y(1.39) + 0.06, 2.9, 0.3, cls[r], 14,
                              GREEN if cls[r] != "Non-acceptable" else INK, bold=True, align="ctr"))
    parts += [text("s23 matching", 0.67, 6.4, 12.0, 0.34, "Same intentions · Same household · Same horizon", 16, INK,
                   align="ctr"),
              text("s23 scale", 0.67, 6.77, 12.0, 0.3, "4 households × 40 development seeds · Symbolic diagnostic probes",
                   14, MUTED, align="ctr")]
    return parts


# ================================================================== 2-4 WHEN, WHERE and awareness (scatter, then awareness)
POINTS = [  # key, label, dE_H [s], dM_h  (receipt_table.json, context_v1, cleanup reaction "search")
    ("early", "Too early", -8.93, 0.0001),
    ("timely", "Timely + habitual", 7.65, 0.0577),
    ("nonacc", "Non-acceptable", 9.60, -0.0723),
    ("unaware", "Unaware", -3.65, 0.0504),
]
XR, YR = (-11.0, 12.0), (-0.09, 0.08)


def scatter(px0, py0, pw, ph, small):
    X = lambda v: px0 + (v - XR[0]) / (XR[1] - XR[0]) * pw  # noqa: E731
    Y = lambda v: py0 + (YR[1] - v) / (YR[1] - YR[0]) * ph  # noqa: E731
    parts = [tint("!!s24 better quadrant", X(0), Y(YR[1]), X(XR[1]) - X(0), Y(0) - Y(YR[1]), GREEN, 0.09),
             line("!!s24 x axis", X(XR[0]), Y(0), X(XR[1]), Y(0), INK, 1.25),
             line("!!s24 y axis", X(0), Y(YR[0]), X(0), Y(YR[1]), INK, 1.25)]
    r = 0.09 if small else 0.14
    for key, lab, dx, dy in POINTS:
        parts.append(shape(f"!!s24 point {key}", X(dx) - r, Y(dy) - r, 2 * r, 2 * r, "ellipse", BLUE_DARK, None))
    if small:
        parts.append(text("!!s24 label unaware", X(-3.65) - 1.47, Y(0.0504) - 0.16, 1.13, 0.3, "Unaware", 14, INK,
                          bold=True, align="r"))
        return parts
    minus = lambda s: s.replace("-", "−")  # noqa: E731  (typographic minus, as in the receipts' tables)
    for v in (-10, -5, 5, 10):
        parts += [line(f"s24 xtick {v}", X(v), Y(0) - 0.05, X(v), Y(0) + 0.05, INK, 1.0, tail=None),
                  text(f"s24 xtick {v} label", X(v) - 0.4, Y(0) + 0.08, 0.8, 0.3, minus(f"{v:+d}"), 14, MUTED,
                       align="ctr")]
    for v in (-0.05, 0.05):
        parts += [line(f"s24 ytick {v}", X(0) - 0.05, Y(v), X(0) + 0.05, Y(v), INK, 1.0, tail=None),
                  text(f"s24 ytick {v} label", X(0) - 0.85, Y(v) - 0.15, 0.75, 0.3, minus(f"{v:+.2f}"), 14, MUTED,
                       align="r")]
    parts += [text("s24 x title", X(XR[1]) - 3.3, Y(0) + 0.38, 3.3, 0.34, "Human effort saved (s)", 16, INK, bold=True,
                   align="r"),
              text("s24 y title", X(0) + 0.15, Y(YR[1]) - 0.05, 3.9, 0.34, "Preference burden reduction", 16, INK,
                   bold=True),
              text("s24 better", X(XR[1]) - 2.0, Y(0) - 0.4, 2.0, 0.3, "better on both", 14, GREEN, bold=True,
                   align="r"),
              text("s24 qualification", px0, Y(YR[1]) - 0.05, 3.6, 0.3, "Selected symbolic probe means", 14, MUTED)]
    for key, lab, dx, dy in POINTS:          # direct labels: left of the point (right-aligned), "Too early" above it
        if key == "early":
            parts.append(text("s24 label early", X(dx) - 0.05, Y(dy) - 0.52, 2.2, 0.34, lab, 18, INK, bold=True))
            continue
        w = {"timely": 3.2, "nonacc": 3.0, "unaware": 1.45}[key]
        parts.append(text("!!s24 label unaware" if key == "unaware" else f"s24 label {key}", X(dx) - 0.22 - w,
                          Y(dy) - 0.17, w, 0.34, lab, 18, INK, bold=True, align="r"))
    return parts


def s24a():
    return scatter(1.9, 1.55, 10.4, 5.2, small=False)


def s24b():
    parts = scatter(0.6, 1.38, 3.5, 1.6, small=True)
    ux, uy = 0.6 + (-3.65 - XR[0]) / (XR[1] - XR[0]) * 3.5, 1.38 + (YR[1] - 0.0504) / (YR[1] - YR[0]) * 1.6
    parts.append(highlight("s24 focus unaware", ux - 0.27, uy - 0.24, 0.54, 0.48, 4.5))
    parts += [text("s24 message", 4.55, 1.5, 8.35, 0.45, "Same intervention, different human knowledge", 22, INK,
                   bold=True),
              mtext("s24 both", 4.55, 2.1, 8.35, 0.4, "Both: ΔM_h = +0.0504", 20, INK)]
    for key, x0, title in (("unaware", 0.6, "Unaware"), ("informed", 7.1, "Informed")):
        k = Strip(x0, 4.62, 1.95, 0.38)
        top = k.top
        parts += k.draw(f"s24 {key} kitchen")
        parts.append(text(f"s24 {key} title", x0, 3.22, 3.0, 0.4, title, 20, INK, bold=True))
        rx = k.X(2.25) + 0.22
        parts.append(resident(f"s24 {key} resident", rx, top + k.h, 1.15))
        mem_x, sp_x = k.X(0.16) - 0.09, k.X(1.80) - 0.09
        path_y = top - 0.95
        parts.append(jar(f"s24 {key} spice", sp_x, top, 1.0))
        if key == "unaware":
            parts += [jar("s24 unaware remembered", mem_x, top, 1.0, None, None, "dash", SPICE_LID),
                      text("s24 unaware remembered label", mem_x - 0.56, top + k.h + 0.04, 1.3, 0.3, "remembered", 14,
                           MUTED, align="ctr"),
                      poly("s24 unaware path out", [(rx - 0.08, path_y), (mem_x + 0.09, path_y),
                                                    (mem_x + 0.09, top - 0.36)], INK, 2.0, "dash", tail="triangle"),
                      cross("s24 unaware not here", mem_x - 0.07, top - 0.3, 0.32),
                      text("s24 unaware not here label", mem_x + 0.32, top - 0.64, 1.6, 0.34, "Not here", 16, RED,
                           bold=True),
                      poly("s24 unaware search", [(mem_x + 0.32, top - 0.13), (sp_x - 0.08, top - 0.13)], RED, 2.0,
                           "dash", tail="triangle"),
                      text("s24 unaware found", sp_x - 0.45, top - 0.62, 1.0, 0.34, "Found", 16, INK, bold=True,
                           align="ctr")]
        else:
            parts += [jar("s24 informed remembered", sp_x - 0.03, top + 0.0, 1.17, None, None, "dash", SPICE_LID),
                      text("s24 informed remembered label", sp_x - 0.56, top + k.h + 0.04, 1.3, 0.3, "remembered", 14,
                           MUTED, align="ctr"),
                      text("s24 informed found", sp_x - 0.45, top - 0.62, 1.0, 0.34, "Found", 16, INK, bold=True,
                           align="ctr"),
                      poly("s24 informed path", [(rx - 0.08, path_y), (sp_x + 0.09, path_y),
                                                 (sp_x + 0.09, top - 0.66)], INK, 2.0, "dash", tail="triangle")]
        num = "−3.65" if key == "unaware" else "0.0"
        parts.append(big(f"s24 {key} number", x0, 5.18, k.X(2.25) - x0 + 0.7, num, " s", 60, BLUE, align="ctr"))
    parts += [text("s24 metric", 0.6, 6.28, 12.1, 0.32, "Mean simulated effort saved", 16, MUTED, align="ctr"),
              text("s24 conceptual", 0.6, 6.82, 6.0, 0.3, "Search paths are conceptual", 14, MUTED)]
    return parts


# ================================================================== 2-5 Seeing the human is not enough (one genuine V1 instant)
SRC_W, SRC_H = 1920, 1080
EVAL = (0, 90, 1280, 810)              # evaluator overview (simulator truth; label inside the frame)
ONBOARD = (8, 818, 478, 1059)          # onboard P_back wrist panel + its detector label bar (frame footer excluded)
EXTERNAL = (964, 818, 1434, 1059)      # external corner panel + its detector label bar (frame footer excluded)


def crop_of(r):
    l, t, rr, b = r
    return (l / SRC_W, t / SRC_H, (SRC_W - rr) / SRC_W, (SRC_H - b) / SRC_H)


def s25(rid):
    ex, ey, ew = 0.45, 1.65, 7.55
    eh = ew * (EVAL[3] - EVAL[1]) / (EVAL[2] - EVAL[0])
    rx, rw = 8.4, 4.45
    rh = rw * (ONBOARD[3] - ONBOARD[1]) / (ONBOARD[2] - ONBOARD[0])
    oy, xy = 1.65, 1.65 + rh + 0.5
    k = rw / (ONBOARD[2] - ONBOARD[0])
    # occluded bowl in the onboard view (resident's arm in front of it): source px box (222..352, 880..985)
    hx0, hy0 = rx + (222 - ONBOARD[0]) * k, oy + (880 - ONBOARD[1]) * k
    parts = [
        text("s25 eval label", ex, 1.25, 5.0, 0.36, "Evaluator view", 18, INK, bold=True),
        pic("s25 evaluator view", rid, ex, ey, ew, eh, crop_of(EVAL)),
        text("s25 onboard label", rx, 1.25, 4.4, 0.36, "Onboard view", 18, INK, bold=True),
        pic("s25 onboard view", rid, rx, oy, rw, rh, crop_of(ONBOARD)),
        text("s25 external label", rx, xy - 0.4, 4.4, 0.36, "External view", 18, INK, bold=True),
        pic("s25 external view", rid, rx, xy, rw, rh, crop_of(EXTERNAL)),
        highlight("s25 focus occlusion", hx0, hy0, 130 * k, 105 * k, 4.5),
        text("s25 takeaway", ex, ey + eh + 0.28, ew, 0.5, "Person ≠ Object ≠ Interaction", 28, INK, bold=True,
             align="ctr"),
    ]
    return parts


# ================================================================== 2-6 The cost of obtaining evidence
PANEL_XMIN, PANEL_XMAX = -0.75, 1.25
P_BACK, P_LEFT, P_RIGHT = (0.30, 0.20, math.pi / 2), (-0.45, 0.65, 0.85), (0.95, 0.75, 2.45)   # obs_configs.POSES
CORNER = (-0.12, 1.05)                                    # obs_configs.EXTERNAL corner eye (x, y); z = 1.95 m
CORNER_HEADING = math.atan2(1.60 - 1.05, 0.30 + 0.12)      # towards the declared target (0.30, 1.60)
RES_XY = (0.15, 1.02)                                     # declared COUNTER_FRONT standing position


EXT_XMIN, EXT_YMIN = -0.5, 0.72        # the external panel has no robot: crop the empty floor (enlarged on 2-6B)


def obs_panel(p, cx, y0, s, kind, title, title_name=None):
    xmin, ymin = (EXT_XMIN, EXT_YMIN) if kind == "external" else (PANEL_XMIN, -0.05)
    P = Plan(cx - (PANEL_XMAX - xmin) * s / 2, y0, s, xmin)
    inner = P.counters(p, xmax=PANEL_XMAX)
    if kind == "fixed":
        inner += [P.fov(f"{p} fov", P_BACK[0], P_BACK[1], P_BACK[2], 42, 1.5)]
    elif kind == "moving":
        inner += [P.fov(f"{p} fov right", P_RIGHT[0], P_RIGHT[1], P_RIGHT[2], 42, 1.15, dashed=True),
                  P.fov(f"{p} fov left", P_LEFT[0], P_LEFT[1], P_LEFT[2], 42, 1.15)]
    else:
        inner += [P.fov(f"{p} fov", CORNER[0], CORNER[1], CORNER_HEADING, 60, 0.95)]
    inner += [P.dot(f"{p} bowl", 0.0, 1.62, 0.06, BOWL, BOWL_LINE), P.dot(f"{p} spice", 0.14, 1.62, 0.05, SPICE,
                                                                         SPICE_LID)]
    inner.append(P.resident_top(f"{p} resident", *RES_XY))
    if kind == "fixed":
        inner.append(P.robot_top(f"{p} robot", *P_BACK))
    elif kind == "moving":
        inner += [P.robot_top(f"{p} robot right", *P_RIGHT, ghost=True), P.robot_top(f"{p} robot left", *P_LEFT),
                  poly(f"{p} viewpoint change", [(P.X(-0.30), P.Y(0.42)), (P.X(0.25), P.Y(0.02)),
                                                 (P.X(0.80), P.Y(0.50))], INK, 1.25, "dash", head="triangle",
                       tail="triangle", curve=True)]
    else:   # camera body drawn just left of its declared eye point, which is 1.95 m high on the pantry side
        cw = 0.30 * s
        inner += [camera_icon(f"{p} camera", P.X(CORNER[0]) - cw, P.Y(CORNER[1]) - 0.28 * cw, cw),
                  text(f"{p} elevated", P.X(CORNER[0]) - cw - 0.3, P.Y(CORNER[1]) + 0.32 * cw, cw + 0.6, 0.3,
                       "elevated", 14, MUTED, align="ctr")]
    gx0, gy0 = P.X(xmin), P.Y(2.02) - 0.05
    gw, gh = (PANEL_XMAX - xmin) * s, (2.02 - ymin) * s + 0.1
    return [group(p, inner, gx0, gy0, gw, gh),
            text(title_name or f"{p} title", cx - 1.8, y0 - 0.45, 3.6, 0.36, title, 18, INK, bold=True, align="ctr")]


def s26a():
    s = 1.2
    parts = []
    for p, cx, kind, title in (("s26 fixed", 2.25, "fixed", "Fixed onboard"),
                               ("s26 moving", 6.67, "moving", "Moving onboard"),
                               ("!!s26 external", 11.08, "external", "Fixed external RGB-D")):
        parts += obs_panel(p, cx, 1.68, s, kind, title, "!!s26 external title" if kind == "external" else None)
    parts.append(highlight("s26 focus external", 9.42, 1.14, 3.32, 2.42, 4.5))
    # matched non-use events (common maximum 48) + estimated observation travel
    bx, bmax = 3.75, 5.3
    parts += [text("s26 bar header", bx, 4.33, 5.6, 0.32, "Matched non-use events (of 48)", 14, INK, bold=True),
              text("s26 travel header", 10.2, 4.18, 2.7, 0.55, ["Estimated travel", "per 80-min session"], 14, INK,
                   bold=True, align="r")]
    rows = (("onboard", "Fixed onboard", 32, "0 m"), ("routine", "Two-view routine", 23, "114 m"),
            ("adaptive", "Bounded adaptive", 32, "19 m"), ("external", "External RGB-D", 40, "0 m"))
    for i, (key, lab, n, travel) in enumerate(rows):
        y = 4.82 + i * 0.47
        ext = key == "external"
        parts += [text(f"s26 row {key}", 0.45, y - 0.02, 3.2, 0.34, lab, 16, INK, bold=ext, align="r"),
                  shape(f"s26 track {key}", bx, y, bmax, 0.28, "rect", None, "C9C3B5", 0.75),
                  shape(f"s26 bar {key}", bx, y, bmax * n / 48, 0.28, "rect", BLUE_DARK if ext else BAR_GREY, None),
                  text(f"s26 value {key}", bx + bmax + 0.12, y - 0.02, 1.0, 0.34, f"{n}/48", 16, INK, bold=ext),
                  text(f"s26 travel {key}", 10.2, y - 0.02, 2.7, 0.34, travel, 16, INK, bold=ext, align="r")]
    parts.append(text("s26 experiment", 0.67, 6.78, 12.0, 0.3, "60 s sampling · RGB-D replay", 14, MUTED, align="ctr"))
    return parts


def s26b():
    parts = obs_panel("!!s26 external", 6.67, 1.66, 2.25, "external", "Same external camera", "!!s26 external title")
    for key, cx, cap, num in (("60", 3.0, "Every 60 s", "40/48"), ("5", 10.33, "Every 5 s", "48/48")):
        parts += [text(f"s26b caption {key}", cx - 2.0, 4.95, 4.0, 0.4, cap, 20, INK, bold=True, align="ctr"),
                  big(f"s26b number {key}", cx - 2.2, 5.3, 4.4, num, "", 72, BLUE, align="ctr")]
    parts += [line("s26b arrow", 5.3, 5.88, 8.03, 5.88, INK, 1.25),
              text("s26b metric", 0.67, 6.65, 12.0, 0.34, "Matched non-use events", 16, MUTED, align="ctr")]
    return parts


# ================================================================== 2-7 What happens between observations?
T0, T1 = 120.0, 180.0
AX0, AX1, AXY = 2.1, 11.2, 4.2


def tx(t):
    return AX0 + (t - T0) / (T1 - T0) * (AX1 - AX0)


def snapshot(p, cx, top, s=3.0, held=False):
    """Main counter (prep | resting), bowl on its park slot and spice on its prep slot (micro-trace S0)."""
    k = Strip(cx - 0.91 * s / 2, top, s, 0.5)
    out = k.draw(f"{p} counter", ("main",), regions=True)
    out.append(bowl(f"{p} bowl", k.X(-0.06) - 0.18 * 1.6, top, 1.6))
    if held:
        out.append(jar(f"{p} slot", k.X(0.17) - 0.09 * 1.6, top, 1.6, None, None, "dash", SPICE_LID))
    else:
        out.append(jar(f"{p} spice", k.X(0.17) - 0.09 * 1.6, top, 1.6))
    return out, k


def s27(state):
    top = 2.85
    parts = []
    for key, t in (("left", T0), ("right", T1)):
        sh, k = snapshot(f"!!s27 {key}", tx(t), top)
        parts.append(group(f"!!s27 {key} snapshot", sh, k.X(-0.19), top - 0.4, 0.91 * 3.0, 0.9))
        parts.append(text(f"!!s27 {key} time", tx(t) - 1.0, 1.45, 2.0, 0.5, f"{int(t)} s", 28, INK, bold=True,
                          align="ctr"))
        parts.append(line(f"!!s27 {key} drop", tx(t), top + 0.55, tx(t), AXY - 0.05, MUTED, 0.75, "sysDot", tail=None))
    parts.append(line("!!s27 axis", AX0 - 0.25, AXY, AX1 + 0.35, AXY, MUTED, 1.25))
    for t in (T0, T1):
        parts.append(line(f"!!s27 tick {int(t)}", tx(t), AXY - 0.07, tx(t), AXY + 0.07, MUTED, 1.25, tail=None))
    if state == "A":
        cap_y = AXY - 0.09
        parts += [shape(f"!!s27 cap60 {int(t)}", tx(t) - 0.09, cap_y, 0.18, 0.18, "rect", INK, None) for t in (T0, T1)]
        parts += [text("s27 unknown", tx(150) - 0.5, 2.55, 1.0, 0.8, "?", 44, MUTED, bold=True, align="ctr"),
                  text("s27 question", 0.67, 5.15, 12.0, 0.6, "Was the spice used?", 30, INK, bold=True, align="ctr")]
        return parts
    # ---- B: the actual simulated interaction between the two captures, and two sampling rows
    mid_t = 145.0
    sh, k = snapshot("s27 mid", tx(mid_t) + 0.35, top, 3.0, held=True)
    rx = k.X(-0.19) - 0.62
    sh += [resident("s27 mid resident", rx, top + 0.5, 1.35),
           jar("s27 mid spice", rx + 0.4, top - 0.3, 1.6)]
    parts.append(group("s27 mid snapshot", sh, rx, top - 0.85, k.X(0.72) - rx, 1.35))
    parts.append(line("s27 mid drop", tx(mid_t), top + 0.55, tx(mid_t), AXY - 0.25, MUTED, 0.75, "sysDot", tail=None))
    parts.append(text("s27 mid time", tx(mid_t) - 1.3, 1.45, 3.3, 0.5, [[("145 s", 22, INK, True),
                                                                          ("  simulated", 16, MUTED, False)]],
                      align="ctr"))
    for key, a, b, fill in (("Take", 133, 136, SPICE_LID), ("Use", 136, 156, SPICE), ("Put down", 156, 159, SPICE_LID)):
        parts.append(shape(f"s27 iv {key}", tx(a), AXY - 0.2, tx(b) - tx(a), 0.2, "rect", fill, None))
    parts += [text("s27 iv Take label", tx(133) - 0.75, AXY - 0.52, 0.8, 0.3, "Take", 14, INK, align="r"),
              text("s27 iv Use label", tx(136), AXY - 0.52, tx(156) - tx(136), 0.3, "Use", 14, INK, align="ctr"),
              text("s27 iv Put label", tx(159) + 0.05, AXY - 0.52, 1.2, 0.3, "Put down", 14, INK)]
    y60, y5 = 4.85, 5.4
    parts += [text("s27 row 60", 0.3, y60 - 0.16, 1.65, 0.3, "60 s sampling", 14, INK, bold=True, align="r"),
              text("s27 row 5", 0.3, y5 - 0.16, 1.65, 0.3, "5 s sampling", 14, INK, bold=True, align="r"),
              line("s27 row 60 line", AX0, y60, AX1, y60, "C9C3B5", 0.75, tail=None),
              line("s27 row 5 line", AX0, y5, AX1, y5, "C9C3B5", 0.75, tail=None),
              text("s27 row 60 gap", tx(133), y60 - 0.36, tx(159) - tx(133), 0.3, "no capture", 14, MUTED,
                   align="ctr")]
    parts += [shape(f"!!s27 cap60 {int(t)}", tx(t) - 0.09, y60 - 0.09, 0.18, 0.18, "rect", INK, None) for t in (T0, T1)]
    for t in range(120, 181, 5):
        held = 136 <= t < 159
        parts.append(shape(f"s27 cap5 {t}", tx(t) - 0.07, y5 - 0.07, 0.14, 0.14, "rect", RED if held else INK, None))
    parts += [highlight("s27 focus held", tx(140) - 0.22, y5 - 0.24, tx(155) - tx(140) + 0.44, 0.48, 4.5),
              text("s27 held label", tx(140) - 0.6, y5 + 0.27, tx(155) - tx(140) + 1.2, 0.3, "captures while held", 14,
                   RED, bold=True, align="ctr"),
              text("s27 use note", tx(140) - 0.6, y5 + 0.55, tx(155) - tx(140) + 1.2, 0.3, "use itself not recognized",
                   14, MUTED, align="ctr"),
              text("s27 takeaway", 0.67, 6.45, 12.0, 0.5, "Identical object snapshots ≠ no interaction", 26, INK,
                   bold=True, align="ctr")]
    return parts


# ================================================================== assembly
SLIDES = [  # key, visible title, builder kind
    ("2-1", "2.1 Same MOVE, Different Consequences"),
    ("2-2", "2.2 What Does Helpful Mean?"),
    ("2-3", "2.3 Controlled Intervention Probes"),
    ("2-4A", "2.4 WHEN, WHERE and Awareness"),
    ("2-4B", "2.4 WHEN, WHERE and Awareness"),
    ("2-5", "2.5 Seeing the Human Is Not Enough"),
    ("2-6A", "2.6 The Cost of Obtaining Evidence"),
    ("2-6B", "2.6 The Cost of Obtaining Evidence"),
    ("2-7A", "2.7 What Happens Between Observations?"),
    ("2-7B", "2.7 What Happens Between Observations?"),
]


def slide_order(work):
    pres = (work / "ppt/presentation.xml").read_text()
    rels = (work / "ppt/_rels/presentation.xml.rels").read_text()
    tgt = {m.group(1): m.group(2) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', rels)}
    tgt.update({m.group(2): m.group(1) for m in re.finditer(r'Target="slides/(slide\d+\.xml)"[^>]*Id="(rId\d+)"', rels)})
    return [tgt[r] for r in re.findall(r'<p:sldId id="\d+" r:id="(rId\d+)"/>', pres)]


def part_hashes(pptx, parts):
    """sha256 of every package part that belongs to the given slides (slide XML, rels, notes + rels, media)."""
    out = {}
    with zipfile.ZipFile(pptx) as z:
        names = set(z.namelist())
        for p in parts:
            for n in (f"ppt/slides/{p}", f"ppt/slides/_rels/{p}.rels"):
                out[n] = hashlib.sha256(z.read(n)).hexdigest()
            rels = z.read(f"ppt/slides/_rels/{p}.rels").decode()
            for t in re.findall(r'Target="\.\./([^"]+)"', rels):
                n = f"ppt/{t}"
                if n in names:
                    out[n] = hashlib.sha256(z.read(n)).hexdigest()
                    if n.startswith("ppt/notesSlides/"):
                        r = n.replace("notesSlides/", "notesSlides/_rels/") + ".rels"
                        out[r] = hashlib.sha256(z.read(r)).hexdigest()
    return out


def main():
    tpl_canvas = zipfile.ZipFile(RS / "assets/ruby-template.pptx").read("ppt/slides/slide3.xml")
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(ACT1_PPTX, Path(tmp) / "u", PPTX, PY)
        act1 = slide_order(deck.work)
        assert len(act1) == 10, act1
        before = part_hashes(ACT1_PPTX, act1)
        new, after = [], act1[-1]
        for _ in SLIDES:
            p = deck.duplicate(act1[0], after)          # 1-1 has no media; its XML is replaced by the clean canvas
            deck.slide(p).write_bytes(tpl_canvas)
            new.append(p)
            after = p
        deck.order(act1 + new)
        parts = dict(zip([k for k, _ in SLIDES], new))
        for (key, title), part in zip(SLIDES, new):
            deck.set_title(part, title, BLUE)
        # 2-1: original V9 MP4, click-to-play, poster = source frame at t = 22.0 s
        deck.add_video(parts["2-1"], V9, V9_POSTER, V9.name, VX, VY, VW, VH, poster_name=V9_POSTER.name)
        deck.add_shapes(parts["2-1"], s21_shapes())
        deck.add_shapes(parts["2-2"], s22())
        deck.add_shapes(parts["2-3"], s23())
        deck.add_shapes(parts["2-4A"], s24a())
        deck.add_shapes(parts["2-4B"], s24b())
        rid = deck.add_media(parts["2-5"], V1_FRAME, V1_FRAME.name)
        deck.add_shapes(parts["2-5"], s25(rid))
        deck.add_shapes(parts["2-6A"], s26a())
        deck.add_shapes(parts["2-6B"], s26b())
        deck.add_shapes(parts["2-7A"], s27("A"))
        deck.add_shapes(parts["2-7B"], s27("B"))
        for key, part in parts.items():
            deck.add_notes(part, notes_for(key))
        out = deck.save(OUT)
    after_h = part_hashes(out, act1)
    changed = sorted(n for n in before if before[n] != after_h.get(n))
    assert not changed, f"ACT I parts changed: {changed}"
    order = slide_order_from_zip(out)
    print(out)
    print(f"ACT I parts verified byte-identical: {len(before)} parts; slide order: {order}")


def slide_order_from_zip(pptx):
    with zipfile.ZipFile(pptx) as z, tempfile.TemporaryDirectory() as tmp:
        for n in ("ppt/presentation.xml", "ppt/_rels/presentation.xml.rels"):
            z.extract(n, tmp)
        return slide_order(Path(tmp))


if __name__ == "__main__":
    main()
