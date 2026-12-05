"""W11 ACT I deck ("Closing the Human Loop"): native, editable implementation of Ruby's ACT I brief.

Source of the design: weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT I Slides Instruction.md (authoritative
storyboard, Ruby 2026-12-05). Built from the ruby-research-slides v0.3.1 template with draw.py (template editing only).
Only genuine simulation GIFs are embedded (act1_build/media, PROVENANCE.json); every diagram is native shapes/text.

    .claude/skills/pptx/.venv/bin/python weeks/W11_2026-12-07_closing-the-human-loop/slides/act1_build/build_act1.py

Visual vocabulary (one kitchen, consistent objects): beige counters, muted-pink spice jar, muted-blue bowl, grey
resident, blue mobile manipulator. Dashed boundaries carry exactly one meaning each: green = acceptable placement,
dark pink + "Private" = private household information, grey = reconstructed (robot-built) world. Red C00000 sketched
outline / cross = the single focal pointer. Morph pairs (1-5A->1-5B, 1-8A->1-8B, 1-3->1-4 private boundary) share
'!!' names. Notes come from act1_notes.md (SAY / UNDERSTAND / ASSUMPTIONS / ADVISOR QUESTIONS / SOURCES).
Kitchen geometry: x order and proportions from configs/prpl_kitchen_p4.toml and prpl_lab3d_p3_counter.toml.
"""
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
WS = HERE.parents[3]
RS = WS / ".claude/skills/ruby-research-slides"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402
from draw import text, shape, line, person, highlight, cross, pic, group, esc, e  # noqa: E402

STEM = "20261207 - Homeostasis 11.0 - ZJR - ACT I draft"
OUT = HERE.parent / f"{STEM}.pptx"
MEDIA = HERE / "media"
GIF_V6 = MEDIA / "V6_sensor_prpl_full_11.6-66.7s_1080p_src-cadence.gif"
GIF_V1 = MEDIA / "V1_observation_comparison_m00-m09_1080p_3s.gif"

PINK, RED, INK, MUTED = d.SESSION["pink"], d.RED, d.INK, d.MUTED
SPICE, SPICE_LID, SPICE_FADE = "D9919A", "B5525A", "EBCFD2"
BOWL, BOWL_LINE = "93B7D2", "3F6E93"
ROBOT, ROBOT_PALE = "4A78A8", "DCE6F0"
RESIDENT = "7A7A7A"
COUNTER, COUNTER_LINE, SINK = "DCD3C1", "A79E8A", "C2BFB5"
GREEN, PRIVATE, GHOST = "4E7F35", "B5525A", "8C8C8C"
PREP_HI = "F7D3D6"


def _id():
    return next(d._ids)


# ------------------------------------------------------------------ extra primitives (native, editable)
def poly(name, pts, line_color=INK, lw=1.5, dash=None, fill=None, closed=False, head=None, tail=None, curve=False):
    """Freeform path through points (inches). curve=True: smooth quadratic segments through midpoints."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0 = min(xs), min(ys)
    w, h = max(max(xs) - x0, 0.01), max(max(ys) - y0, 0.01)
    P = [(e(x - x0), e(y - y0)) for x, y in pts]
    segs = [f'<a:moveTo><a:pt x="{P[0][0]}" y="{P[0][1]}"/></a:moveTo>']
    if curve and len(P) > 2:
        for i in range(1, len(P) - 1):
            mx, my = (P[i][0] + P[i + 1][0]) // 2, (P[i][1] + P[i + 1][1]) // 2
            if i == len(P) - 2:
                mx, my = P[i + 1]
            segs.append(f'<a:quadBezTo><a:pt x="{P[i][0]}" y="{P[i][1]}"/><a:pt x="{mx}" y="{my}"/></a:quadBezTo>')
    else:
        segs += [f'<a:lnTo><a:pt x="{x}" y="{y}"/></a:lnTo>' for x, y in P[1:]]
    if closed:
        segs.append("<a:close/>")
    fill_xml = d._fill(fill)
    ln = d._ln(line_color, lw, dash, head, tail)
    nofill = "" if (closed or fill) else 'fill="none" '
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{_id()}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr>'
            f'<a:xfrm><a:off x="{e(x0)}" y="{e(y0)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm><a:custGeom><a:avLst/>'
            f'<a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/><a:pathLst><a:path w="{e(w)}" h="{e(h)}" '
            f'{nofill}>{"".join(segs)}</a:path></a:pathLst></a:custGeom>'
            f'{fill_xml}{ln}</p:spPr></p:sp>')


def code(name, x, y, w, lines, size=16, pitch=None, color=INK):
    """Monospace code block with an exact line pitch (points) so annotations can be placed on lines."""
    pitch = pitch or round(size * 1.25)
    paras = []
    for ln_ in lines:
        body = (f'<a:r><a:rPr lang="en-US" sz="{int(size * 100)}" dirty="0">{d._fill(color)}<a:latin typeface='
                f'"Consolas"/><a:cs typeface="Consolas"/></a:rPr><a:t>{esc(ln_)}</a:t></a:r>'
                if ln_ else f'<a:endParaRPr lang="en-US" sz="{int(size * 100)}" dirty="0"/>')
        paras.append(f'<a:p><a:pPr algn="l"><a:lnSpc><a:spcPts val="{pitch * 100}"/></a:lnSpc></a:pPr>{body}</a:p>')
    h = len(lines) * pitch / 72 + 0.1
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{_id()}" name="{esc(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr>'
            f'<a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>'), pitch / 72


def jar(name, x, ybot, s=1.0, fill=SPICE, lid=SPICE_LID, dash=None, outline=None):
    """Spice jar (front elevation); (x, ybot) = left / bottom; width 0.18 s."""
    w, h = 0.18 * s, 0.24 * s
    body = shape(name + " body", x, ybot - h * 0.8, w, h * 0.8, "roundRect", fill, outline, 1.25, dash,
                 adj='<a:gd name="adj" fmla="val 22000"/>')
    cap = shape(name + " lid", x + w * 0.15, ybot - h, w * 0.7, h * 0.22, "rect", lid, outline, 1.0, dash)
    return group(name, [body, cap], x, ybot - h, w, h)


def bowl(name, x, ybot, s=1.0, fill=BOWL, outline=BOWL_LINE, dash=None):
    """Bowl (front elevation): wide rim, narrow foot; (x, ybot) = left / bottom; width 0.36 s."""
    w, h = 0.36 * s, 0.17 * s
    return shape(name, x, ybot - h, w, h, "flowChartManualOperation", fill, outline, 1.0, dash)


def robot_geom(x, ybot, w, facing, pose):
    h = 1.2 * w
    y = ybot - h
    sx = x + w * 0.48
    if pose == "observe":              # arm raised: wrist camera looks down at the counter
        el, tp = (x + w * 0.80, y - h * 0.12), (x + w * 1.30, y + h * 0.02)
    else:
        el, tp = (x + w * 0.95, y + h * 0.10), (x + w * 1.25, y + h * 0.34)
    if facing == "left":
        el, tp = (2 * sx - el[0], el[1]), (2 * sx - tp[0], tp[1])
    return h, y, sx, el, tp


def robot(name, x, ybot, w=0.9, color=ROBOT, facing="right", dash=None, fill=True, pose="reach"):
    """Blue mobile manipulator (side view): base, mast, two-link arm, gripper; (x, ybot) = left / floor."""
    h, y, sx, el, tp = robot_geom(x, ybot, w, facing, pose)
    f, lc = (color, None) if fill else (None, color)
    base = shape(name + " base", x, y + h * 0.74, w, h * 0.26, "roundRect", f, lc, 1.25, dash)
    mast = shape(name + " mast", x + w * 0.40, y + h * 0.18, w * 0.16, h * 0.58, "rect", f, lc, 1.25, dash)
    arm = poly(name + " arm", [(sx, y + h * 0.2), el, tp], color, 5 if fill else 2.0, dash)
    grip = shape(name + " gripper", tp[0] - 0.05, tp[1] - 0.03, 0.10, 0.08, "rect", f, lc, 1.0, dash)
    gx0, gx1 = min(x, tp[0] - 0.05, el[0]), max(x + w, tp[0] + 0.05, el[0])
    gy0 = min(y, el[1], tp[1] - 0.03)
    return group(name, [base, mast, arm, grip], gx0, gy0, gx1 - gx0, ybot - gy0)


def robot_tip(x, ybot, w=0.9, facing="right", pose="reach"):
    return robot_geom(x, ybot, w, facing, pose)[4]


def resident(name, x, ybot, h=1.25, color=RESIDENT):
    return person(name, x, ybot - h, h, color)


def ghost_resident(name, x, ybot, h=1.25):
    """The resident is away: dashed outline at the usual place, no fill."""
    w = 0.42 * h
    y = ybot - h
    head = shape(name + " head", x + w * 0.3, y, w * 0.4, w * 0.4, "ellipse", None, GHOST, 1.25, "dash")
    body = shape(name + " body", x, y + w * 0.45, w, h - w * 0.45, "roundRect", None, GHOST, 1.25, "dash",
                 adj='<a:gd name="adj" fmla="val 45000"/>')
    return group(name, [head, body], x, y, w, h)


def camera_icon(name, x, y, w=0.42, color="4D4D4D"):
    """Fixed RGB-D camera (body + lens pointing down-left)."""
    body = shape(name + " body", x, y, w, w * 0.55, "roundRect", color, None)
    lens = shape(name + " lens", x + w * 0.3, y + w * 0.12, w * 0.4, w * 0.4, "ellipse", "BFC8D2", color, 2.0)
    mount = shape(name + " mount", x + w * 0.42, y - w * 0.25, w * 0.16, w * 0.25, "rect", color, None)
    return group(name, [mount, body, lens], x, y - w * 0.25, w, w * 0.8)


class Strip:
    """One kitchen in front elevation, true left-to-right order and proportions (prpl_kitchen_p4.toml /
    prpl_lab3d_p3_counter.toml AABBs): main counter x -0.19..0.72 m (COUNTER_LEFT -0.05..0.30, COUNTER_RIGHT
    0.30..0.65), sink unit 0.72..1.64, side counter 1.64..2.25 (SIDE_COUNTER 1.70..2.20)."""

    def __init__(self, x0, top, s, h=0.45, m0=-0.19):
        self.x0, self.top, self.s, self.h, self.m0 = x0, top, s, h, m0

    def X(self, m):
        return self.x0 + (m - self.m0) * self.s

    def draw(self, p, units=("main", "sink", "side"), dash=None, line_c=COUNTER_LINE, fill=COUNTER, regions=False):
        out = []
        span = {"main": (-0.19, 0.72), "sink": (0.72, 1.64), "side": (1.64, 2.25)}
        for u in units:
            a, b = span[u]
            out.append(shape(f"{p} {u}", self.X(a), self.top, self.X(b) - self.X(a), self.h, "rect", fill, line_c,
                             1.25, dash))
            if u == "sink":
                out.append(shape(f"{p} basin", self.X(a) + 0.18 * self.s, self.top, self.X(b) - self.X(a) - 0.36 *
                                 self.s, 0.14, "rect", SINK, None))
        if regions and "main" in units:
            out.append(line(f"{p} region divider", self.X(0.30), self.top, self.X(0.30), self.top + self.h, line_c,
                            0.75, "dash", tail=None))
        return out

    def label(self, p, m, txt, size=14, color=MUTED, w=1.9, dy=0.07):
        return text(f"{p} label {txt}", self.X(m) - w / 2, self.top + self.h + dy, w, 0.3, txt, size, color, align="ctr")


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "act1_notes.md").read_text(), flags=re.M)
    table = {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}
    return table[key]


# ================================================================== slide 1-1: roadmap
def s11():
    cx, lx, rx = 6.67, 3.75, 9.6
    return [
        text("s11 root", cx - 3.0, 1.55, 6.0, 0.5, "Homeostasis at Home", 26, INK, bold=True, align="ctr"),
        line("s11 trunk", cx, 2.15, cx, 2.6, MUTED, 1.25, tail=None),
        line("s11 bar", lx, 2.6, rx, 2.6, MUTED, 1.25, tail=None),
        line("s11 drop robot", lx, 2.6, lx, 3.2, MUTED, 1.25),
        line("s11 drop human", rx, 2.6, rx, 3.2, MUTED, 1.25),
        text("s11 robot branch", lx - 2.2, 3.4, 4.4, 0.8, ["Robot perception", "& manipulation"], 20, INK,
             align="ctr"),
        text("s11 human branch", rx - 2.2, 3.4, 4.4, 0.8, ["Human observation", "& interaction"], 20, INK,
             align="ctr"),
        text("s11 w09", lx - 2.0, 4.5, 4.0, 0.35, "W09 foundation", 16, MUTED, align="ctr"),
        highlight("!!s11 focus", rx - 2.25, 3.25, 4.5, 1.15),
        text("s11 w11", rx - 2.0, 4.5, 4.0, 0.35, "W11 focus", 16, RED, bold=True, align="ctr"),
        text("s11 takeaway", cx - 4.0, 5.55, 8.0, 0.6, "Close the human loop.", 30, INK, bold=True, align="ctr"),
    ]


# ================================================================== slide 1-2: genuine simulation GIF
def s12(rid):
    w = 9.3
    h = w * 1080 / 1920
    x = (13.333 - w) / 2
    return [
        pic("s12 V6 sensor-derived loop", rid, x, 1.18, w, h),
        text("s12 caption", 0.8, 6.5, 11.73, 0.38, "Human activity → Robot intervention → Human response", 20, INK,
             bold=True, align="ctr"),
        text("s12 qualification", 0.8, 6.9, 11.73, 0.3, "Scripted resident · Diagnostic policy · Simulated execution",
             14, MUTED, align="ctr"),
    ]


# ================================================================== slide 1-3: architecture on the physical world
def s13():
    k = Strip(3.0, 4.75, 2.85)                      # 2.44 m -> 6.95 in (x 3.0 .. 9.95)
    bot = k.top + k.h
    parts = k.draw("s13 world")
    parts += [jar("s13 spice", k.X(0.12) - 0.09, k.top), bowl("s13 bowl", k.X(0.00) - 0.18, k.top),
              resident("s13 resident", 2.2, bot, 1.25),
              robot("s13 robot", 10.2, bot, 0.85, facing="left"),
              camera_icon("s13 camera", 7.79, 3.98),
              text("s13 world label", k.X(1.0) - 2.0, bot + 0.08, 4.0, 0.33, "Shared execution world", 16, MUTED,
                   align="ctr")]
    # human mechanism (upper left): private profile -> intentions, then behaviour in the shared world
    hx = 2.45
    parts += [
        shape("!!private", 0.45, 1.35, 4.0, 1.5, "rect", None, PRIVATE, 1.25, "dash"),
        text("!!private label", 0.55, 1.4, 1.2, 0.3, "Private", 14, PRIVATE, bold=True),
        text("s13 profile", 0.45, 1.62, 4.0, 0.35, "Household profile", 18, INK, align="ctr"),
        line("s13 arrow profile", hx, 2.0, hx, 2.28, MUTED, 1.25),
        text("s13 intentions", 0.45, 2.32, 4.0, 0.35, "Sampled intentions", 18, INK, align="ctr"),
        line("s13 arrow intentions", hx, 2.72, hx, 3.1, MUTED, 1.25),
        text("s13 behaviour", 0.45, 3.13, 4.0, 0.35, "Resident behavior", 18, INK, bold=True, align="ctr"),
        line("s13 behaviour<->world", hx, 3.55, hx, 3.88, MUTED, 1.5, head="triangle", tail="triangle"),
    ]
    # robot mechanism (upper right), a loop: camera -> perception + public history -> WAIT/MOVE -> planning -> robot
    parts += [
        text("s13 perception", 6.65, 2.68, 2.7, 0.62, ["Perception +", "public history"], 18, INK, align="ctr"),
        text("s13 decision", 8.75, 1.45, 2.6, 0.36, "WAIT / MOVE", 20, INK, bold=True, align="ctr"),
        text("s13 planning", 10.3, 2.68, 2.85, 0.62, ["Physical planning", "& execution"], 18, INK, align="ctr"),
        line("s13 observe", 8.0, 3.85, 8.0, 3.36, MUTED, 1.5),
        poly("s13 to decision", [(8.2, 2.62), (8.35, 1.75), (8.8, 1.63)], MUTED, 1.5, tail="triangle", curve=True),
        poly("s13 to planning", [(11.3, 1.63), (11.7, 1.75), (11.75, 2.6)], MUTED, 1.5, tail="triangle", curve=True),
        line("s13 execute", 11.45, 3.36, 10.85, 4.12, MUTED, 1.5),
        # unobtrusive resident-initiated feedback into public history (detailed mechanism: later acts)
        poly("s13 feedback", [(3.9, 3.33), (5.3, 3.25), (6.6, 3.02)], GHOST, 1.0, "sysDot", tail="triangle",
             curve=True),
        text("s13 feedback label", 4.6, 2.95, 1.5, 0.3, "feedback", 14, GHOST),
        # evaluator (below): execution world + private household state
        text("s13 evaluation", 5.07, 6.48, 2.8, 0.38, "Evaluation", 20, INK, bold=True, align="ctr"),
        line("s13 world->eval", k.X(1.0), 5.65, k.X(1.0), 6.42, MUTED, 1.5),
        poly("s13 private->eval", [(0.75, 2.85), (0.75, 6.67), (5.05, 6.67)], PRIVATE, 1.25, "dash",
             tail="triangle"),
    ]
    return parts


# ================================================================== slide 1-4: two households, same kitchen (top-down)
def plan_kitchen(p, x0, y0, s, spice_at, acceptable):
    """Top-down plan of the same counter run (wall at the top). y_world 2.02 (wall) .. 1.39 (front edge)."""
    X = lambda m: x0 + (m + 0.19) * s  # noqa: E731
    Y = lambda yw: y0 + (2.02 - yw) * s  # noqa: E731
    out = [line(f"{p} wall", X(-0.19) - 0.05, y0, X(2.25) + 0.05, y0, "4D4D4D", 3.0, tail=None)]
    for u, a, b in (("main", -0.19, 0.72), ("sink", 0.72, 1.64), ("side", 1.64, 2.25)):
        out.append(shape(f"{p} {u}", X(a), y0, X(b) - X(a), Y(1.39) - y0, "rect", COUNTER, COUNTER_LINE, 1.25))
    out.append(shape(f"{p} basin", X(0.85), Y(1.92), X(1.51) - X(0.85), Y(1.50) - Y(1.92), "roundRect", SINK, None))
    out.append(line(f"{p} region divider", X(0.30), Y(1.80), X(0.30), Y(1.40), COUNTER_LINE, 0.75, "dash", tail=None))
    rect = {"COUNTER_RIGHT": (0.30, 0.65), "SIDE_COUNTER": (1.70, 2.20)}
    for r in acceptable:
        a, b = rect[r]
        out.append(shape(f"{p} acceptable {r}", X(a) + 0.03, Y(1.80), X(b) - X(a) - 0.06, Y(1.40) - Y(1.80),
                         "rect", None, GREEN, 2.0, "dash"))
    sx = {"SIDE_COUNTER": 1.95, "COUNTER_RIGHT": 0.475}[spice_at]
    out.append(shape(f"{p} spice", X(sx) - 0.12, Y(1.60) - 0.12, 0.24, 0.24, "ellipse", SPICE, SPICE_LID, 1.25))
    out.append(text(f"{p} habitual", X(sx) - 0.6, Y(1.80) - 0.36, 1.2, 0.3, "habitual", 14, INK, align="ctr"))
    for m, lab in ((0.125, "prep"), (0.475, "resting"), (1.18, "sink"), (1.95, "side counter")):
        out.append(text(f"{p} label {lab}", X(m) - 0.8, Y(1.39) + 0.06, 1.6, 0.3, lab, 14, MUTED, align="ctr"))
    return out


def s14():
    s, y0 = 2.27, 2.0
    parts = [text("s14 A title", 0.55, 1.4, 5.55, 0.4, "Stores it away", 20, INK, bold=True, align="ctr"),
             text("s14 B title", 7.2, 1.4, 5.55, 0.4, "Keeps it handy", 20, INK, bold=True, align="ctr")]
    parts += plan_kitchen("s14 A", 0.98, y0, s, "SIDE_COUNTER", ["SIDE_COUNTER"])
    parts += plan_kitchen("s14 B", 7.63, y0, s, "COUNTER_RIGHT", ["COUNTER_RIGHT", "SIDE_COUNTER"])
    a = ["[placement.A]", "theta.spice = { default = [", '    "SIDE_COUNTER"', "] }"]
    b = ["[placement.B]", "theta.spice = { default = [", '    "COUNTER_RIGHT", "SIDE_COUNTER"', "] }"]
    ca, _ = code("s14 toml A", 0.95, 4.2, 5.4, a, 18, 23)
    cb, _ = code("s14 toml B", 7.25, 4.2, 5.4, b, 18, 23)
    parts += [
        shape("!!private", 0.55, 4.0, 12.25, 1.6, "rect", None, PRIVATE, 1.25, "dash"),
        text("!!private label", 11.45, 4.05, 1.25, 0.3, "Private", 14, PRIVATE, bold=True, align="r"),
        ca, cb,
        text("s14 takeaway", 2.67, 5.9, 8.0, 0.5, [[("Acceptable", 26, GREEN, True), (" ≠ habitual", 26, INK, True)]],
             align="ctr"),
        text("s14 qualification", 2.67, 6.45, 8.0, 0.3, "Authored symbolic kitchen profiles", 14, MUTED, align="ctr"),
    ]
    return parts


# ================================================================== slide 1-5: Interrupted Cooking timeline (A) + code (B)
def vignette(p, ox, oy, k, state):
    """One physical state: main counter (prep | storage), resident, spice + bowl. (ox, oy) = counter top-left."""
    W, H = 2.3 * k, 0.4 * k
    out = [shape(f"{p} counter", ox, oy, W, H, "rect", COUNTER, COUNTER_LINE, 1.0),
           line(f"{p} divider", ox + W / 2, oy, ox + W / 2, oy + H, COUNTER_LINE, 0.75, "dash", tail=None)]
    rh, rx = 1.15 * k, ox - 0.6 * k
    prep_spice, prep_bowl = (ox + 0.6 * k, oy), (ox + 0.14 * k, oy)
    if state == "acquire":
        out += [resident(f"{p} resident", rx, oy + H, rh),
                jar(f"{p} spice", ox + 1.4 * k, oy, k), bowl(f"{p} bowl", ox + 1.7 * k, oy, k),
                poly(f"{p} fetch", [(ox + 1.65 * k, oy - 0.36 * k), (ox + 1.05 * k, oy - 0.66 * k),
                                    (ox + 0.4 * k, oy - 0.36 * k)], MUTED, 1.25, "dash", tail="triangle", curve=True)]
    elif state == "use":
        out += [resident(f"{p} resident", rx, oy + H, rh),
                jar(f"{p} spice", *prep_spice, k), bowl(f"{p} bowl", *prep_bowl, k)]
    elif state == "suspend":
        out += [ghost_resident(f"{p} resident", rx, oy + H, rh),
                jar(f"{p} spice", *prep_spice, k), bowl(f"{p} bowl", *prep_bowl, k)]
    elif state == "resume":
        out += [resident(f"{p} resident", rx, oy + H, rh),
                jar(f"{p} spice", *prep_spice, k), bowl(f"{p} bowl", *prep_bowl, k)]
    elif state == "futureA":
        out += [resident(f"{p} resident", rx, oy + H, rh),
                jar(f"{p} spice", *prep_spice, k), bowl(f"{p} bowl", *prep_bowl, k),
                shape(f"{p} needed", ox + 0.06 * k, oy - 0.36 * k, 0.82 * k, 0.33 * k, "roundRect", None, INK, 1.25)]
    elif state == "futureB":
        out += [resident(f"{p} resident", rx, oy + H, rh),
                shape(f"{p} prep region", ox + 0.08 * k, oy - 0.3 * k, 0.64 * k, 0.3 * k, "rect", PREP_HI, PINK, 1.25),
                bowl(f"{p} bowl", ox + 0.22 * k, oy, k),
                jar(f"{p} spice", ox + 1.45 * k, oy, k, SPICE_FADE, SPICE_FADE, "dash", SPICE)]
    return out


def cooking_figure(T, k, lab_pt, compact=False):
    """Timeline Acquire -> Use -> Suspend -> Resume (upper), branching at Resume into Future A / Future B (lower).
    T(x, y) maps 1-5A inches into the slide; k = scale. Group names are shared by 1-5A and 1-5B (Morph)."""
    parts = []
    xs = [1.15, 4.3, 7.45, 10.6]
    for name, x in zip(("acquire", "use", "suspend", "resume"), xs):
        ox, oy = T(x, 2.25)
        parts.append(group(f"!!s15 {name}", vignette(f"s15 {name}", ox, oy, k, name), ox - 0.6 * k, oy - 1.05 * k,
                           2.9 * k, 1.45 * k))
    ax0, ay = T(0.55, 2.98)
    ax1 = T(12.85, 0)[0]
    parts.append(line("!!s15 axis", ax0, ay, ax1, ay, MUTED, 1.25))
    for name, x in zip(("Acquire", "Use", "Suspend", "Resume"), xs):
        cx = T(x + 1.15, 0)[0]
        parts.append(line(f"!!s15 tick {name}", cx, ay - 0.06, cx, ay + 0.06, MUTED, 1.25, tail=None))
        parts.append(text(f"!!s15 label {name}", cx - 1.0, ay + 0.1, 2.0, 0.35, name, lab_pt, INK, bold=True,
                          align="ctr"))
    # the branch at Resume: one origin under the label, two futures below
    rcx = T(xs[3] + 1.15, 0)[0]
    by = ay + 0.5
    fut = {"futureA": (5.0, "Future A", ["Spice + bowl"]),
           "futureB": (9.6, "Future B", ["Bowl + clear preparation space"] if not compact else
                       ["Bowl + clear", "preparation space"])}
    for key, (x, title, req) in fut.items():
        ox, oy = T(x, 5.35)
        cx = T(x + 1.15, 0)[0]
        ty = oy - 1.05 * k - 0.42
        parts.append(group(f"!!s15 {key}", vignette(f"s15 {key}", ox, oy, k, key), ox - 0.6 * k, oy - 1.05 * k,
                           2.9 * k, 1.45 * k))
        parts.append(text(f"!!s15 {key} title", cx - 1.3, ty, 2.6, 0.35, title, lab_pt + 2, INK, bold=True,
                          align="ctr"))
        parts.append(text(f"!!s15 {key} req", cx - 2.3, oy + 0.4 * k + 0.08, 4.6, 0.6, req, lab_pt, INK,
                          align="ctr"))
        end = (cx, ty - 0.04)
        pts = [(rcx, by), ((rcx + cx) / 2 + 0.6 * k, by + (end[1] - by) * 0.2), end] if key == "futureA" else \
            [(rcx, by), end]
        parts.append(poly(f"!!s15 branch {key}", pts, INK, 1.75, tail="triangle", curve=key == "futureA"))
    return parts


def s15a():
    parts = cooking_figure(lambda x, y: (x, y), 1.0, 16)
    parts.append(text("s15 caption", 1.67, 6.75, 10.0, 0.38, "Same initial activity, different future requirements",
                      18, MUTED, align="ctr"))
    return parts


S15_CODE = ['def cooking(intent):', '    acquire("spice", "bowl")', '    use("spice", "bowl")', '',
            '    suspend(intent.away_s)', '', '    if intent.variant == "future_A":', '        acquire("spice", "bowl",',
            '                ctx="RESUME")', '    else:', '        acquire("bowl", ctx="RESUME")',
            '        clear_region("PREP")']


def s15b():
    k = 0.5

    def T(x, y):  # scale into the left portion; the lower row gets extra room for the fixed-size labels
        return 0.35 + (x - 0.55) * k, 1.75 + (y - 1.3) * k + (0.75 if y > 4.0 else 0.0)

    parts = cooking_figure(T, k, 14, compact=True)
    cx, cy = 6.95, 1.95
    block, lh = code("s15 code", cx, cy, 6.1, S15_CODE, 16, 21)
    parts += [text("s15 code label", cx, 1.45, 5.0, 0.3, "Simplified ActivityProgram", 14, MUTED),
              block,
              highlight("!!s15 focus", cx - 0.15, cy + 6 * lh - 0.06, 5.85, 6 * lh + 0.1, 4.5),
              text("s15 takeaway", 0.4, 6.35, 12.5, 0.45, "Authored intentions, world-dependent behavior", 22, INK,
                   bold=True, align="ctr")]
    return parts


# ================================================================== slide 1-6: START vs RESUME search paths
def s16():
    parts = []
    for key, y0, title in (("start", 1.35, "START a new activity"), ("resume", 3.95, "RESUME an activity")):
        k = Strip(1.15, y0 + 1.4, 3.85, 0.45)
        top = k.top
        parts += k.draw(f"s16 {key}")
        parts.append(text(f"s16 {key} title", 1.15, y0, 6.0, 0.4, title, 20, INK, bold=True))
        parts.append(resident(f"s16 {key} resident", 11.55, top + k.h, 1.3))
        mem_x, spice_x = k.X(0.16) - 0.09, k.X(1.80) - 0.09
        parts.append(jar(f"s16 {key} remembered", mem_x, top, 1.0, None, None, "dash", SPICE_LID))
        parts.append(jar(f"s16 {key} spice", spice_x, top, 1.0))
        path_y = top - 0.95
        parts.append(text(f"s16 {key} found", spice_x - 1.15, top - 0.6, 1.05, 0.35, "Found", 18, INK, bold=True,
                          align="r"))
        if key == "start":
            parts.append(text("s16 remembered label", mem_x - 0.7, top - 0.6, 1.6, 0.3, "remembered", 14, MUTED,
                              align="ctr"))
            parts.append(poly("s16 start path", [(11.45, path_y), (spice_x + 0.09, path_y),
                                                 (spice_x + 0.09, top - 0.3)], INK, 2.0, "dash", tail="triangle"))
            for m, lab in ((0.125, "prep"), (0.475, "resting"), (1.18, "sink"), (1.95, "side counter")):
                parts.append(k.label("s16", m, lab))
        else:
            parts.append(poly("s16 resume path out", [(11.45, path_y), (mem_x + 0.09, path_y),
                                                      (mem_x + 0.09, top - 0.3)], INK, 2.0, "dash", tail="triangle"))
            parts.append(cross("s16 not here", mem_x - 0.07, top - 0.3, 0.32))
            parts.append(text("s16 not here label", mem_x + 0.32, top - 0.62, 1.8, 0.35, "Not here", 18, RED,
                              bold=True))
            parts.append(poly("s16 resume path back", [(mem_x + 0.32, top - 0.13), (spice_x - 0.08, top - 0.13)],
                              RED, 2.0, "dash", tail="triangle"))
    parts.append(text("s16 caption", 1.67, 6.6, 10.0, 0.35, "Context-dependent search · Configurable behavior "
                      "hypothesis", 16, INK, align="ctr"))
    return parts


# ================================================================== slide 1-7: RGB-D -> instances -> identity -> history
V1_PANEL = (964, 812, 1434, 1061)   # external-corner panel in the 1920x1080 V1 frame (label bar included)


def dots(name, cx, cy, w, h, n=7, m=4, color="7D7D7D", r=0.045):
    pts = []
    for i in range(n):
        for j in range(m):
            jitter = ((i * 37 + j * 17) % 7 - 3) * 0.006
            pts.append(shape(f"{name} p{i}{j}", cx - w / 2 + i * w / (n - 1) - r / 2 + jitter,
                             cy - h / 2 + j * h / (m - 1) - r / 2 - jitter, r, r, "ellipse", color, None))
    return group(name, pts, cx - w / 2 - r, cy - h / 2 - r, w + 2 * r, h + 2 * r)


def s17(rid):
    l, t, r, b = V1_PANEL
    crop = (l / 1920, t / 1080, (1920 - r) / 1920, (1080 - b) / 1080)
    gw = 4.0
    gh = gw * (b - t) / (r - l)
    parts = [
        text("s17 rgbd label", 0.5, 1.35, 4.0, 0.35, "RGB-D", 18, INK, bold=True),
        pic("s17 camera view", rid, 0.5, 1.75, gw, gh, crop),
        line("s17 arrow 1", 4.65, 2.75, 5.3, 2.75, MUTED, 1.5),
        text("s17 instances label", 5.45, 1.35, 3.0, 0.35, "3D instances", 18, INK, bold=True),
        shape("s17 plane", 5.45, 3.05, 2.6, 0.05, "rect", COUNTER_LINE, None),
        dots("s17 cluster a", 6.05, 2.75, 0.5, 0.22),
        dots("s17 cluster b", 7.35, 2.75, 0.5, 0.22),
        text("s17 illustrative", 5.45, 3.25, 2.6, 0.3, "illustrative points", 14, MUTED, align="ctr", italic=True),
        line("s17 arrow 2", 8.25, 2.75, 8.9, 2.75, MUTED, 1.5),
        text("s17 identity label", 9.05, 1.35, 3.8, 0.35, "Object identity", 18, INK, bold=True),
        jar("s17 spice", 9.4, 2.85), text("s17 spice name", 9.0, 2.92, 1.0, 0.3, "spice", 14, INK, align="ctr"),
        bowl("s17 bowl", 10.6, 2.85), text("s17 bowl name", 10.28, 2.92, 1.0, 0.3, "bowl", 14, INK, align="ctr"),
        shape("s17 look a", 11.55, 2.63, 0.22, 0.22, "rect", "9A9A9A", None),
        shape("s17 look b", 12.05, 2.63, 0.22, 0.22, "rect", "9A9A9A", None),
        text("s17 look q", 11.4, 2.25, 1.2, 0.35, "?   ?", 18, RED, bold=True, align="ctr"),
        text("s17 ambiguous", 11.15, 2.92, 1.6, 0.3, "ambiguous", 14, INK, align="ctr"),
        highlight("!!s17 focus", 8.85, 1.95, 4.15, 1.45, 4.5),
        text("s17 takeaway", 6.3, 3.6, 4.4, 0.4, "Detection ≠ identity", 20, INK, bold=True, align="r"),
        line("s17 arrow down", 10.9, 3.45, 10.9, 4.7, MUTED, 1.5),
    ]
    # public history: actual typed events of the V6 run (runs/wp2/sens_distinct, H_AA future B ProbeMove s100)
    ax0, ax1, ay = 1.15, 12.7, 5.15
    X = lambda t: ax0 + t / 25.0 * (ax1 - ax0)  # noqa: E731
    parts += [text("s17 history label", 0.5, 4.05, 4.0, 0.35, "Public history", 18, INK, bold=True),
              line("s17 axis", ax0, ay, ax1, ay, INK, 1.25)]
    for t in (0, 10, 20):
        parts.append(line(f"s17 tick {t}", X(t), ay - 0.05, X(t), ay + 0.05, INK, 1.0, tail=None))
    parts.append(text("s17 axis unit", X(20) - 0.6, ay + 0.06, 1.2, 0.28, "20 min", 12, MUTED, align="ctr"))
    for t, lab in ((3, "arrived"), (9, "left"), (13, "arrived"), (19, "left")):
        parts.append(shape(f"s17 human {t}", X(t) - 0.07, ay - 0.36, 0.14, 0.14, "ellipse", RESIDENT, None))
        parts.append(text(f"s17 human {t} label", X(t) - 0.75, ay - 0.7, 1.5, 0.3, lab, 14, INK, align="ctr"))
    for t, lab, c, al in ((3, "spice, bowl: right → left", INK, "ctr"), (10, "robot MOVE spice → right", ROBOT, "ctr"),
                          (24, "spice, bowl: not identified", INK, "r")):
        parts.append(shape(f"s17 obj {t}", X(t) - 0.07, ay + 0.22, 0.14, 0.14, "rect", ROBOT if c == ROBOT else SPICE,
                           None))
        x = X(t) - 1.6 if al == "ctr" else 12.85 - 3.6
        parts.append(text(f"s17 obj {t} label", x, ay + 0.42, 3.2 if al == "ctr" else 3.6, 0.3, lab, 14, c, align=al))
    parts += [text("s17 legend human", 0.5, 6.25, 6.5, 0.3, "Human:   detected / not detected / unobserved", 14,
                   MUTED),
              text("s17 legend objects", 0.5, 6.55, 6.5, 0.3, "Objects: identified / ambiguous / unobserved", 14,
                   MUTED)]
    return parts


# ================================================================== slide 1-8: execution world vs reconstructed world
L18A = dict(k=1.45, s=4.0, rw=1.2, ch=0.6, ex=(0.4, 1.85), px=(7.55, 9.0), top=4.85, title_y=2.0, ann_y=2.55,
            title_pt=18, gap=(5.55, 7.5), in_y=3.25, fwd_y=4.05, back_y=4.65, reg=True, skills_y=5.62)
L18B = dict(k=0.95, s=2.7, rw=0.8, ch=0.4, ex=(1.25, 2.4), px=(7.85, 9.0), top=3.2, title_y=1.72, ann_y=2.07,
            title_pt=16, gap=(5.0, 7.7), in_y=2.08, fwd_y=2.92, back_y=3.35, reg=False, skills_y=3.68)


def worlds(L):
    """Execution world (left, solid) and reconstructed planning world (right, dashed grey), same geometry."""
    parts, k = [], L["k"]
    for side in ("exec", "plan"):
        recon = side == "plan"
        rx, cx = L["ex"] if side == "exec" else L["px"]
        st = Strip(cx, L["top"], L["s"], L["ch"])
        bot = st.top + st.h
        dash = "dash" if recon else None
        parts.append(group(f"!!s18 {side} counter", st.draw(f"s18 {side}", ("main",), dash,
                                                            GHOST if recon else COUNTER_LINE,
                                                            None if recon else COUNTER, True),
                           st.X(-0.19), st.top, 0.91 * st.s, st.h))
        if L["reg"] and not recon:
            parts.append(text("!!s18 COUNTER_LEFT", st.X(-0.05), bot + 0.05, 1.4, 0.28, "COUNTER_LEFT", 13, MUTED))
            parts.append(text("!!s18 COUNTER_RIGHT", st.X(0.65) - 1.5, bot + 0.05, 1.5, 0.28, "COUNTER_RIGHT", 13,
                              MUTED, align="r"))
        sx_, bx_, dx_ = st.X(0.16) - 0.09 * k, st.X(0.03) - 0.18 * k, st.X(0.55) - 0.09 * k
        if recon:
            pose = "reach"
            parts.append(robot(f"!!s18 {side} robot", rx, bot, L["rw"], GHOST, "right", "dash", fill=False))
            parts.append(jar(f"!!s18 {side} spice", sx_, st.top, k, None, None, "dash", SPICE_LID))
            parts.append(bowl(f"!!s18 {side} bowl", bx_, st.top, k, None, BOWL_LINE, "dash"))
            parts.append(jar(f"!!s18 {side} goal", dx_, st.top, k, None, None, "sysDot", GHOST))
            tip = robot_tip(rx, bot, L["rw"], "right", pose)
            gx, gy = st.X(0.16), st.top - 0.24 * k
            dx = st.X(0.55)
            lift = st.top - 0.95 * k
            parts.append(poly("!!s18 path pick", [(tip[0] + 0.06, tip[1]), (gx - 0.25 * k, lift + 0.1 * k),
                                                  (gx, gy - 0.05)], INK, 1.75, "dash", tail="triangle", curve=True))
            parts.append(poly("!!s18 path place", [(gx + 0.05, gy - 0.12), (gx + 0.2 * k, lift), (dx - 0.2 * k, lift),
                                                   (dx, gy - 0.05)], INK, 1.75, "dash", tail="triangle", curve=True))
            parts.append(poly("!!s18 path retreat", [(dx + 0.17 * k, gy - 0.08), (dx + 0.17 * k, lift + 0.05)], INK,
                              1.75, "dash", tail="triangle"))
        else:
            pose = "observe"
            tip = robot_tip(rx, bot, L["rw"], "right", pose)
            parts.append(poly("!!s18 exec fov", [(tip[0], tip[1] + 0.05), (st.X(0.07), st.top - 0.02),
                                                 (st.X(0.27), st.top - 0.02)], ROBOT, 1.0, "dash", fill=ROBOT_PALE,
                              closed=True))
            parts.append(robot(f"!!s18 {side} robot", rx, bot, L["rw"], ROBOT, "right", pose=pose))
            parts.append(jar(f"!!s18 {side} spice", sx_, st.top, k))
            parts.append(bowl(f"!!s18 {side} bowl", bx_, st.top, k))
    (ex_r, ex_c), (px_r, px_c) = L["ex"], L["px"]
    parts += [text("!!s18 exec title", ex_r, L["title_y"], 4.6, 0.4, "Execution world", L["title_pt"], INK,
                   bold=True),
              text("!!s18 plan title", px_r, L["title_y"], 5.4, 0.4, "Reconstructed planning world", L["title_pt"],
                   INK, bold=True),
              text("!!s18 local look", ex_r, L["ann_y"], 3.0, 0.3, "Onboard local look", 14, ROBOT, bold=True),
              text("!!s18 bilevel", px_r, L["ann_y"], 3.0, 0.3, "Bilevel planning", 14, INK, bold=True),
              text("!!s18 skills", px_c, L["skills_y"], 4.6, 0.3, "CounterPick → Place → Retreat", 14, INK)]
    g0, g1 = L["gap"]
    parts += [text("!!s18 inputs", g0, L["in_y"], g1 - g0, 0.72, ["Observed poses", "Proprioception",
                                                                  "Declared geometry"], 13, MUTED, align="ctr"),
              line("!!s18 reconstruct", g0 + 0.05, L["fwd_y"], g1 - 0.05, L["fwd_y"], INK, 1.5),
              line("!!s18 execute", g1 - 0.05, L["back_y"], g0 + 0.05, L["back_y"], INK, 1.5),
              text("!!s18 execute label", g0, L["back_y"] + 0.05, g1 - g0, 0.3, "execute plan", 13, MUTED,
                   align="ctr")]
    return parts


def s18a():
    return [text("!!s18 move", 2.67, 1.25, 8.0, 0.45, "MOVE(spice, COUNTER_RIGHT)", 22, INK, bold=True,
                 align="ctr")] + worlds(L18A)


def s18b():
    parts = [text("!!s18 move", 2.67, 1.2, 8.0, 0.4, "MOVE(spice, COUNTER_RIGHT)", 20, INK, bold=True,
                  align="ctr")]
    parts += worlds(L18B)
    for key, x, num, word, cap in (("strict", 1.0, "7/7", "Strict MOVEs", "Distinguishable objects"),
                                   ("lookalike", 7.15, "0/7", "MOVE attempts", "Unresolved lookalike identities")):
        parts.append(text(f"s18 {key} number", x, 4.35, 5.9, 1.25,
                          [[(num, 72, PINK, True), ("  " + word, 28, PINK, True)]]))
        parts.append(text(f"s18 {key} caption", x + 0.05, 5.55, 5.8, 0.35, cap, 18, INK))
    parts.append(text("s18 qualification", 1.67, 6.4, 10.0, 0.3, "PRPLLab3D · Two-object development cases", 14,
                      MUTED, align="ctr"))
    return parts


SLIDES = [  # key, title, builder, media
    ("1-1", "1.1 Where We Left Off", s11, None),
    ("1-2", "1.2 What We Have Built", s12, GIF_V6),
    ("1-3", "1.3 How the Loop Works", s13, None),
    ("1-4", "1.4 Modeling Different Households", s14, None),
    ("1-5A", "1.5 From Intentions to Activities", s15a, None),
    ("1-5B", "1.5 From Intentions to Activities", s15b, None),
    ("1-6", "1.6 The Resident Reacts to the World", s16, None),
    ("1-7", "1.7 What the Robot Actually Sees", s17, GIF_V1),
    ("1-8A", "1.8 From Perception to Action", s18a, None),
    ("1-8B", "1.8 From Perception to Action", s18b, None),
]


def main():
    py = WS / ".claude/skills/pptx/.venv/bin/python"
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "u", WS / ".claude/skills/pptx", py)
        parts = ["slide3.xml"]
        for _ in SLIDES[1:]:
            parts.append(deck.duplicate("slide3.xml", parts[-1]))
        deck.order(parts)
        for part, (key, title, build, media) in zip(parts, SLIDES):
            deck.set_title(part, title, PINK)
            if media is not None:
                rid = deck.add_media(part, media, media.name)
                content = build(rid)
            else:
                content = build()
            deck.add_shapes(part, content)
            deck.add_notes(part, notes_for(key))
        out = deck.save(OUT)
    print(out)


if __name__ == "__main__":
    main()
