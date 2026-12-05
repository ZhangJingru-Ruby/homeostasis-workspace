"""W11 ACT III ("Where We Should Go: Learning from Limited Human Evidence") + the integrated full draft.

Design authority: weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT III/ACT III Slides Instruction.md (Ruby, 2026-12-05).
Template editing with ruby-research-slides v0.3.1 draw.py; ACT I and ACT II build modules are imported read-only for the
shared vocabulary (kitchen strip, top-down plan, spice, bowl, resident, robot, camera + field of view, red pointer).
All ACT III graphics are native shapes; no media.

    .claude/skills/pptx/.venv/bin/python "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT III/act3_build/build_act3.py"

Writes (slides/ACT III/):
  20261207 - Homeostasis 11.0 - ZJR - ACT III draft.pptx   standalone ACT III (8 slides)
  20261207 - Homeostasis 11.0 - ZJR - full draft.pptx      template cover + ACT I-II draft (byte-identical parts) + ACT III
"""
import importlib.util
import math
import re
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent                    # slides/ACT III/act3_build
ACT3 = HERE.parent
SLIDES = ACT3.parent
WS = SLIDES.parents[2]
RS = WS / ".claude/skills/ruby-research-slides"
PPTX = WS / ".claude/skills/pptx"
PY = PPTX / ".venv/bin/python"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402
from draw import text, shape, line, highlight, cross, group, esc  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_act2", SLIDES / "ACT II/act2_build/build_act2.py")
a2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(a2)                              # read-only reuse (also loads ACT I's module as a2.a1)
a1 = a2.a1
poly, jar, bowl, robot, resident, ghost_resident, camera_icon, Strip = (a1.poly, a1.jar, a1.bowl, a1.robot, a1.resident,
                                                                        a1.ghost_resident, a1.camera_icon, a1.Strip)
Plan, mtext, big, code = a2.Plan, a2.mtext, a2.big, a1.code

ACT12 = SLIDES / "ACT II" / "20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft.pptx"
STEM3 = "20261207 - Homeostasis 11.0 - ZJR - ACT III draft"
STEMF = "20261207 - Homeostasis 11.0 - ZJR - full draft"

INK, MUTED, RED = d.INK, d.MUTED, d.RED
GREEN_S, GREEN_D = d.SESSION["green"], d.DARK["green"]    # ACT III session colour + text-safe partner
BLUE_S, BLUE_D = d.SESSION["blue"], d.DARK["blue"]
SPICE, SPICE_LID, BOWL, BOWL_LINE = a1.SPICE, a1.SPICE_LID, a1.BOWL, a1.BOWL_LINE
ROBOT, GHOST, RESIDENT = a1.ROBOT, a1.GHOST, a1.RESIDENT
COUNTER, COUNTER_LINE = a1.COUNTER, a1.COUNTER_LINE
LIGHT = "C9C3B5"


def bubble(name, x, y, w, h, txt, size=18, adj1=-32000, adj2=88000):
    """Speech bubble (native callout); the tail tip points at the speaker."""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(d._ids)}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="wedgeRoundRectCallout"><a:avLst><a:gd name="adj1" '
            f'fmla="val {adj1}"/><a:gd name="adj2" fmla="val {adj2}"/><a:gd name="adj3" fmla="val 16667"/></a:avLst>'
            f'</a:prstGeom>{d._fill("FBFAF6")}{d._ln(INK, 1.25)}</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="45720" '
            f'tIns="18288" rIns="45720" bIns="18288" anchor="ctr"><a:noAutofit/></a:bodyPr><a:lstStyle/><a:p><a:pPr '
            f'algn="ctr"/>{d._run(txt, size, INK, False, True)}</a:p></p:txBody></p:sp>')


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "act3_notes.md").read_text(), flags=re.M)
    table = {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}
    return table[key]


# ================================================================== 3-1 A focused research setting
def s31():
    parts = [text("s31 household label", 0.5, 1.3, 3.6, 0.36, "Household", 18, INK, bold=True)]
    rooms = [("Living", 0.5, 1.75, 2.5, 3.25), ("Kitchen", 2.5, 1.75, 4.1, 2.9), ("Bath", 0.5, 3.25, 1.5, 4.45),
             ("Hall", 1.5, 3.25, 2.5, 4.45), ("Bedroom", 2.5, 2.9, 4.1, 4.45)]
    for name, x0, y0, x1, y1 in rooms:
        k = name == "Kitchen"
        parts += [shape(f"s31 room {name}", x0, y0, x1 - x0, y1 - y0, "rect", "E2DCCD" if k else None, INK, 1.25),
                  text(f"s31 room {name} label", x0, (y0 + y1) / 2 - 0.15, x1 - x0, 0.3, name, 14,
                       INK if k else MUTED, bold=k, align="ctr")]
    parts.append(line("s31 kitchen counter", 2.6, 1.83, 4.0, 1.83, COUNTER_LINE, 4.0, tail=None))
    parts.append(highlight("s31 focus kitchen", 2.42, 1.67, 1.76, 1.31, 4.5))
    # zoom: the same kitchen at true PRPL geometry (top-down, prpl_kitchen_p4), proposed observation setup
    P = Plan(5.45, 1.62, 2.2, -0.8)
    kx0, kx1, ky0, ky1 = P.X(-0.8), P.X(2.4), P.Y(2.02), 6.0
    cw = 0.3 * P.s
    look = (0.70, 0.98, math.pi / 2 + 0.2)               # pre-MOVE look from just in front of the counter
    park = (1.95, 0.42, math.pi / 2)                     # candidate idle pose away from the resident's standing position
    parts += [line("s31 zoom top", 4.18, 1.7, kx0 - 0.05, ky0, MUTED, 0.75, "dash", tail=None),
              line("s31 zoom bottom", 4.18, 2.95, kx0 - 0.05, ky1, MUTED, 0.75, "dash", tail=None),
              shape("s31 kitchen room", kx0, ky0, kx1 - kx0, ky1 - ky0, "rect", None, MUTED, 1.0)]
    parts += P.counters("s31 k")
    parts += [P.fov("s31 camera fov", a2.CORNER[0], a2.CORNER[1], a2.CORNER_HEADING, 60, 0.95),
              P.fov("s31 local look fov", look[0], look[1], look[2], 42, 0.55, dashed=True)]
    for xm, lab in ((0.125, "prep"), (0.475, "resting"), (1.18, "sink"), (1.95, "open storage")):
        parts.append(text(f"s31 region {lab}", P.X(xm) - 0.8, P.Y(1.39) - 0.34, 1.6, 0.3, lab, 14, MUTED,
                          align="ctr"))
    parts += [P.dot("s31 bowl", 0.0, 1.66, 0.06, BOWL, BOWL_LINE), P.dot("s31 spice", 0.14, 1.66, 0.05, SPICE, SPICE_LID),
              P.resident_top("s31 resident", *a2.RES_XY),
              camera_icon("s31 camera", P.X(a2.CORNER[0]) - cw - 0.12, P.Y(a2.CORNER[1]) - 0.28 * cw, cw),
              poly("s31 robot path", [(P.X(park[0]) - 0.55, P.Y(park[1]) - 0.1), (P.X(1.25), P.Y(0.62)),
                                      (P.X(look[0]) + 0.12, P.Y(look[1]) + 0.12)], ROBOT, 1.25, "dash", tail="triangle",
                   curve=True),
              P.robot_top("s31 robot park", *park),
              text("s31 park label", P.X(park[0]) - 1.1, P.Y(park[1]) + 0.6, 2.2, 0.3, "candidate park pose", 14,
                   MUTED, align="ctr")]
    parts += [text("s31 label objects", P.X(-0.19), 1.2, 3.6, 0.3, "Distinguishable objects", 14, INK, bold=True),
              line("s31 leader objects", P.X(0.05), 1.5, P.X(0.06), P.Y(1.66) - 0.2, INK, 0.75, tail=None),
              text("s31 label camera", kx0 + 0.08, P.Y(a2.CORNER[1]) + 0.4, 2.6, 0.6,
                   [[("Fixed external RGB-D ", 14, INK, True)], [("proposed ", 14, MUTED, False)]]),
              text("s31 label local look", P.X(1.05), P.Y(look[1]) - 0.2, 2.6, 0.3, "Onboard local look", 14,
                   ROBOT, bold=True),
              text("s31 takeaway", 0.67, 6.35, 12.0, 0.5, "Narrow the workspace, not the research question.", 26, INK,
                   bold=True, align="ctr")]
    return parts


# ================================================================== 3-2 What can the robot learn from?
def column32(key, c, top=3.45, s=1.4, h=0.34):
    k = Strip(c - 1.5, top, s, h)
    out = k.draw(f"s32 {key} kitchen")
    rx = c - 1.95
    prep, side = k.X(0.12) - 0.07, k.X(1.95) - 0.07
    if key == "observe":
        out += [resident(f"s32 {key} resident", rx, top + h, 1.0),
                jar(f"s32 {key} from", prep, top, 0.8, None, None, "dash", SPICE_LID),
                jar(f"s32 {key} spice", side, top, 0.8),
                poly(f"s32 {key} carry", [(prep + 0.07, top - 0.24), ((prep + side) / 2 + 0.07, top - 0.8),
                                          (side + 0.07, top - 0.24)], INK, 1.5, "dash", tail="triangle", curve=True),
                poly(f"s32 {key} camera fov", [(c - 0.33, top - 1.18), (k.X(-0.1), top - 0.02), (k.X(2.2), top - 0.02)],
                     ROBOT, 0.75, None, fill=a1.ROBOT_PALE, closed=True)
                .replace(f'<a:srgbClr val="{a1.ROBOT_PALE}"/></a:solidFill>',
                         f'<a:srgbClr val="{a1.ROBOT_PALE}"><a:alpha val="55000"/></a:srgbClr></a:solidFill>', 1),
                camera_icon(f"s32 {key} camera", c - 0.55, top - 1.45, 0.36)]
    elif key == "react":
        out += [resident(f"s32 {key} resident", rx, top + h, 1.0),
                jar(f"s32 {key} spice", prep, top, 0.8),
                jar(f"s32 {key} moved", side, top, 0.8, None, None, "dash", SPICE_LID),
                poly(f"s32 {key} robot move", [(prep + 0.07, top - 0.24), ((prep + side) / 2 + 0.07, top - 0.95),
                                               (side + 0.07, top - 0.24)], ROBOT, 1.5, "dash", tail="triangle",
                     curve=True),
                poly(f"s32 {key} resident move", [(side, top - 0.2), ((prep + side) / 2 + 0.07, top - 0.5),
                                                  (prep + 0.14, top - 0.2)], INK, 1.5, "dash", tail="triangle",
                     curve=True),
                robot(f"s32 {key} robot", c + 1.25, top + h, 0.5, ROBOT, facing="left")]
    else:
        out += [resident(f"s32 {key} resident", rx, top + h, 1.0),
                jar(f"s32 {key} from", prep, top, 0.8, None, None, "dash", SPICE_LID),
                jar(f"s32 {key} spice", side, top, 0.8),
                bubble("!!s3 bubble", rx - 0.1, top - 1.75, 3.45, 0.5, "I was still using it.", 16, -40000, 95000)]
    return out


def s32():
    parts = []
    cols = (("observe", 2.25, "Natural behavior", "passive observation"),
            ("react", 6.67, "Reaction to a MOVE", "implicit interaction"),
            ("say", 11.09, "Resident's statement", "explicit feedback"))
    target = (6.67, 5.5)
    for key, c, lab, sub in cols:
        parts += column32(key, c)
        parts += [text(f"s32 {key} label", c - 2.0, 3.95, 4.0, 0.36, lab, 18, INK, bold=True, align="ctr"),
                  text(f"s32 {key} sub", c - 2.0, 4.27, 4.0, 0.3, sub, 14, MUTED, align="ctr"),
                  line(f"s32 {key} stream", c, 4.63, target[0] + (c - 6.67) * 0.08, target[1] - 0.02, MUTED, 1.0)]
    parts += [text("s32 target", 0.67, 5.52, 12.0, 0.45, "Household-specific WHEN & WHERE", 22, INK, bold=True,
                   align="ctr"),
              text("s32 incomplete", 0.67, 6.3, 12.0, 0.34, "Complementary, incomplete evidence", 16, MUTED,
                   align="ctr")]
    return parts


# ================================================================== 3-3 Sparse feedback (actual WP4 trace, K_AA s140)
def s33():
    k = Strip(2.3, 3.3, 4.0, 0.42)
    top = k.top
    parts = [text("s33 trace label", 7.2, 1.25, 5.7, 0.3, "K_AA · Seed 140 · symbolic trace", 14, MUTED, align="r")]
    parts += k.draw("s33 kitchen", ("main", "sink"), regions=True)
    prep, rest = k.X(0.03) - 0.18, k.X(0.47) - 0.18
    parts += [bowl("s33 bowl left", prep, top, 1.0, None, BOWL_LINE, "dash"),
              bowl("s33 bowl", rest, top, 1.0),
              k.label("s33", 0.12, "prep", 14, MUTED, 1.2), k.label("s33", 0.47, "resting", 14, MUTED, 1.2),
              robot("s33 robot", k.X(1.64) + 0.25, top + k.h, 0.8, ROBOT, facing="left"),
              poly("s33 robot move", [(prep + 0.18, top - 0.22), ((prep + rest) / 2 + 0.18, top - 1.15),
                                      (rest + 0.18, top - 0.22)], ROBOT, 1.75, "dash", tail="triangle", curve=True),
              resident("s33 resident", 1.35, top + k.h, 1.3),
              poly("s33 resident look", [(1.95, top - 0.62), (prep + 0.18, top - 0.62), (prep + 0.18, top - 0.36)], INK,
                   1.75, "dash", tail="triangle"),
              cross("s33 not here", prep + 0.04, top - 0.3, 0.3),
              text("s33 not here label", prep - 0.25, top - 1.0, 1.4, 0.3, "Not here", 16, RED, bold=True),
              poly("s33 resident find", [(prep + 0.4, top - 0.12), (rest - 0.06, top - 0.12)], RED, 1.75, "dash",
                   tail="triangle"),
              text("s33 found label", rest - 0.2, top - 0.55, 1.0, 0.3, "Found", 16, INK, bold=True, align="ctr"),
              bubble("!!s3 bubble", 0.4, 1.42, 4.0, 0.5, "I was still using that.", 18, -33000, 105000)]
    # proportional event timeline (0-1150 s): 360 s MOVE, 1043.7 s failed resume access, 1080 s delivery
    ax0, ax1, ay, T = 1.0, 12.6, 4.55, 1150.0
    X = lambda t: ax0 + t / T * (ax1 - ax0)  # noqa: E731
    parts += [line("s33 axis", ax0, ay, ax1, ay, MUTED, 1.25),
              line("s33 tick 0", X(0), ay - 0.06, X(0), ay + 0.06, MUTED, 1.0, tail=None),
              text("s33 tick 0 label", X(0) - 0.3, ay + 0.1, 0.6, 0.3, "0 s", 14, MUTED, align="ctr")]
    for t, col in ((360.0, ROBOT), (1043.7, INK), (1080.0, GREEN_D)):
        parts.append(shape(f"s33 event {t}", X(t) - 0.07, ay - 0.07, 0.14, 0.14, "ellipse", col, None))
    parts += [text("s33 event 360 label", X(360) - 1.2, ay + 0.12, 2.4, 0.62,
                   [[("360 s", 16, INK, True)], [("Robot MOVE", 14, ROBOT, False)]], align="ctr"),
              text("s33 event 1043 label", X(1043.7) - 3.25, ay - 0.72, 3.2, 0.62,
                   [[("1043.7 s", 16, INK, True)], [("Failed resume access", 14, INK, False)]], align="r"),
              text("s33 event 1080 label", X(1080) - 3.0, ay + 0.12, 3.25, 0.62,
                   [[("1080 s", 16, INK, True)], [("Feedback delivered", 14, GREEN_D, False)]], align="r")]
    cl, _ = code("s33 code", 5.15, 5.62, 4.6, ['when_hold["bowl"] += 1'], 20, 24)
    parts += [text("s33 code label", 0.9, 5.66, 4.1, 0.3, "Robot-side reference evidence", 14, MUTED, align="r"), cl,
              text("s33 takeaway", 0.67, 6.3, 12.0, 0.5, "Silence ≠ consent", 28, INK, bold=True, align="ctr")]
    return parts


# ================================================================== 3-4 Learning across days (dep-v1)
def s34():
    w, gap, y, h = 0.62, 0.2, 2.1, 0.42
    x0 = (13.333 - (14 * w + 13 * gap)) / 2
    parts = []
    for i in range(14):
        x = x0 + i * (w + gap)
        obs = i < 7
        parts += [shape(f"s34 day {i + 1}", x, y, w, h, "roundRect", BLUE_S if obs else GREEN_S, None),
                  text(f"s34 day {i + 1} label", x - 0.1, y + h + 0.04, w + 0.2, 0.3, str(i + 1), 14, MUTED,
                       align="ctr")]
    mid_obs = x0 + 3.5 * (w + gap) - gap / 2
    mid_exe = x0 + 10.5 * (w + gap) - gap / 2
    xe = x0 + 14 * (w + gap) - gap
    parts += [text("s34 obs phase", mid_obs - 2.6, 1.28, 5.2, 0.36, "Observation phase", 18, BLUE_D, bold=True,
                   align="ctr"),
              text("s34 obs rule", mid_obs - 2.6, 1.62, 5.2, 0.3, "WAIT only", 14, INK, align="ctr"),
              text("s34 exe phase", mid_exe - 2.6, 1.28, 5.2, 0.36, "Execution phase", 18, GREEN_D, bold=True,
                   align="ctr"),
              text("s34 exe rule", mid_exe - 2.6, 1.62, 5.2, 0.3, "WAIT / MOVE", 14, INK, align="ctr"),
              line("s34 persistent arrow", x0, 2.98, xe + 0.15, 2.98, INK, 1.75),
              text("s34 persistent label", 0.67, 3.05, 12.0, 0.4, "One persistent household", 18, INK, bold=True,
                   align="ctr")]
    # the same arrangement across a day boundary (WP5 example: bowl left on the prep counter)
    for key, xs, lab in (("end", 0.75, "Day k · End"), ("start", 6.35, "Day k+1 · Start")):
        k = Strip(xs, 4.65, 1.75, 0.38)
        parts += k.draw(f"s34 {key} kitchen", ("main", "sink"), regions=True)
        parts += [bowl(f"s34 {key} bowl", k.X(0.05) - 0.16, k.top, 0.9),
                  jar(f"s34 {key} spice", k.X(0.47) - 0.08, k.top, 0.9),
                  text(f"s34 {key} label", xs, 3.85, 3.3, 0.36, lab, 16, INK, bold=True)]
    parts += [line("s34 carry", 4.1, 4.84, 6.2, 4.84, INK, 1.5),
              text("s34 carried", 4.05, 5.0, 2.2, 0.95, ["Object arrangement", "Resident memory", "Robot experience"],
                   14, INK, align="ctr")]
    parts += [big("s34 symbolic number", 9.6, 3.62, 3.2, "96/96", "", 48, GREEN_S, align="ctr"),
              text("s34 symbolic caption", 9.5, 4.45, 3.4, 0.6, ["Symbolic deployments", "continuous"], 14, INK,
                   align="ctr"),
              big("s34 embodied number", 9.6, 5.05, 3.2, "3/3", "", 48, GREEN_S, align="ctr"),
              text("s34 embodied caption", 9.5, 5.88, 3.4, 0.6, [[("Embodied continuity sessions", 14, INK, False)],
                                                                   [("Privileged planning", 14, MUTED, False)]],
                   align="ctr")]
    return parts


# ================================================================== 3-5 Interventions change learning evidence
def vignette35(p, cx, top, kind):
    k = Strip(cx - 0.91 * 2.2 / 2, top, 2.2, 0.38)
    out = k.draw(f"{p} counter", ("main",), regions=True)
    rx = k.X(-0.19) - 0.62
    slot = k.X(0.12) - 0.09
    if kind == "parked":
        out += [ghost_resident(f"{p} resident", rx, top + k.h, 1.15), jar(f"{p} spice", slot, top, 1.0)]
    elif kind == "interact":
        out += [resident(f"{p} resident", rx, top + k.h, 1.15), jar(f"{p} spice", rx + 0.42, top - 0.25, 1.0)]
    elif kind == "moved":
        tip = a1.robot_tip(k.X(0.72) + 0.12, top + k.h, 0.8, "left")
        out += [jar(f"{p} slot", slot, top, 1.0, None, None, "dash", SPICE_LID),
                robot(f"{p} robot", k.X(0.72) + 0.12, top + k.h, 0.8, ROBOT, facing="left"),
                jar(f"{p} spice", tip[0] - 0.09, tip[1] + 0.2, 1.0)]
    else:
        out += [ghost_resident(f"{p} resident", rx, top + k.h, 1.15),
                jar(f"{p} spice", slot, top, 1.0, None, None, "dash", GHOST),
                text(f"{p} unknown", k.X(0.27) - 0.5, top - 0.85, 1.0, 0.7, "?", 40, MUTED, bold=True, align="ctr")]
    return out, k


def wait_row(top):
    parts = []
    sh, kl = vignette35("!!s35 wait left", 2.3, top, "parked")
    parts += sh
    sh, kr = vignette35("!!s35 wait right", 11.15, top, "interact")
    parts += sh
    y = top + 0.19
    parts += [text("!!s35 wait label", 3.55, top - 0.75, 2.0, 0.36, "WAIT", 18, INK, bold=True),
              line("!!s35 wait arrow", kl.X(0.72) + 0.2, y, kr.X(-0.19) - 0.75, y, INK, 1.75),
              text("!!s35 tau", 6.35, y - 0.55, 0.8, 0.5, "τ", 28, INK, bold=True, align="ctr"),
              text("!!s35 parked label", kl.X(-0.19) - 0.5, top + 0.45, 3.0, 0.32, "Parked", 16, INK, align="ctr"),
              text("!!s35 next label", kr.X(-0.19) - 0.9, top + 0.45, 3.5, 0.32, "Next interaction", 16, INK,
                   align="ctr")]
    return parts


def s35a():
    parts = wait_row(3.35)
    parts.append(text("s35 natural", 4.35, 3.35 + 0.33, 4.8, 0.32, "Natural interaction time", 16, MUTED, align="ctr"))
    return parts


def s35b():
    parts = wait_row(2.35)
    top = 4.65
    sh, kl = vignette35("s35 move left", 2.3, top, "parked")
    parts += sh
    sh, km = vignette35("s35 move mid", 5.3, top, "moved")
    parts += sh
    sh, kr = vignette35("s35 move right", 11.15, top, "unknown")
    parts += sh
    y = top + 0.19
    gx0, gx1 = km.X(0.72) + 1.0, kr.X(-0.19) - 0.75    # the lost no-touch continuation
    parts += [text("s35 move label", 3.55, top - 0.75, 2.0, 0.36, "MOVE", 18, INK, bold=True),
              line("s35 move arrow", kl.X(0.72) + 0.2, y, km.X(-0.19) - 0.08, y, INK, 1.75),
              text("s35 m", 3.45, y - 0.52, 0.7, 0.45, "m", 24, INK, bold=True, align="ctr"),
              line("s35 counterfactual", gx0, y, gx1, y, MUTED, 1.75, "sysDot"),
              text("s35 move mid label", km.X(-0.19) - 0.3, top + 0.45, 2.6, 0.32, "Robot MOVE", 16, ROBOT, bold=True,
                   align="ctr"),
              text("s35 counterfactual label", kr.X(-0.19) - 0.9, top + 0.45, 3.5, 0.32, "Counterfactual", 16, MUTED,
                   align="ctr"),
              text("s35 bound", (gx0 + gx1) / 2 - 1.1, y - 0.62, 2.2, 0.45, "τ > m", 24, INK, bold=True, align="ctr"),
              text("s35 coverage", (gx0 + gx1) / 2 - 1.4, y + 0.14, 2.8, 0.6, ["With sufficient",
                                                                              "observation coverage"], 14, MUTED,
                   align="ctr"),
              text("s35 takeaway", 0.67, 6.35, 12.0, 0.5, "Assistance changes what we can learn.", 26, INK, bold=True,
                   align="ctr")]
    return parts


# ================================================================== 3-6 Towards the learning problem
def framework(T, k, small):
    """Physical scene -> three evidence streams -> unresolved household-specific learning -> WHEN? / WHERE?
    Coordinates are written for the full-size state (3-6A); T maps them into the slide, k scales sizes."""
    def P(x, y):
        return T(x, y)

    fs = (lambda a, b: b) if small else (lambda a, b: a)   # font size full / small (never < 12 pt)
    x0, top = P(3.9, 2.45)
    ks = Strip(x0, top, 2.2 * k, 0.36 * k)
    parts = ks.draw("!!s36 kitchen")
    cx, cy = P(4.15, 1.42)
    parts += [camera_icon("!!s36 camera", cx, cy, 0.42 * k),
              poly("!!s36 camera fov", [P(4.45, 1.66), P(4.55, 2.43), P(6.0, 2.43)], ROBOT, 0.75, None,
                   fill=a1.ROBOT_PALE, closed=True),
              resident("!!s36 resident", P(3.15, 0)[0], top + 0.36 * k, 1.15 * k),
              bowl("!!s36 bowl", ks.X(0.0) - 0.18 * k, top, k),
              jar("!!s36 spice", ks.X(0.14) - 0.09 * k, top, k),
              robot("!!s36 robot", P(9.45, 0)[0], top + 0.36 * k, 0.75 * k, ROBOT, facing="left")]
    if not small:          # the reduced framework on 3-6B keeps only what the discussion needs (density)
        parts.append(text("!!s36 storage", ks.X(1.95) - 0.8, top + 0.36 * k + 0.03, 1.6, 0.3, "storage", 14, MUTED,
                          align="ctr"))
    node_c = P(6.6, 4.05)
    for key, xb, lab in (("obs", 3.6, "Observations"), ("int", 6.6, "Interactions"), ("fb", 9.6, "Feedback")):
        lx, ly = P(xb, 3.22)
        parts += [text(f"!!s36 stream {key}", lx - 1.3, ly, 2.6, 0.36, lab, fs(18, 13), INK, bold=True, align="ctr"),
                  line(f"!!s36 stream {key} line", lx, ly + (0.36 if not small else 0.24), node_c[0] + (xb - 6.6) * 0.1 * k,
                       node_c[1] - 0.02, MUTED, 1.0)]
    nx, ny = P(4.3, 4.05)
    nw, nh = 4.6 * k, 0.62 * k
    parts += [shape("!!s36 node", nx, ny, nw, nh, "roundRect", None, INK, 1.25, "dash"),
              text("!!s36 node label", nx, ny + nh / 2 - (0.17 if not small else 0.12), nw, 0.36,
                   "Household-specific learning", fs(18, 12), INK, bold=True, align="ctr"),
              text("!!s36 node open", nx, ny + nh + 0.03, nw, 0.3, "method: open question ", fs(14, 12), MUTED,
                   align="ctr")]
    for key, xo, q, sub in (("when", 4.3, "WHEN?", "Wait or intervene"), ("where", 8.9, "WHERE?", "Choose a placement")):
        ox, oy = P(xo, 5.15)
        parts += [line(f"!!s36 out {key} line", node_c[0] + (xo - 6.6) * 0.15 * k, ny + nh + (0.4 if not small else 0.3),
                       ox, oy - 0.03, INK, 1.25),
                  text(f"!!s36 out {key}", ox - 1.6, oy, 3.2, 0.62 if not small else 0.4, q, fs(36, 20), GREEN_D,
                       bold=True, align="ctr")]
        if not small:
            parts.append(text(f"!!s36 out {key} sub", ox - 1.6, oy + 0.6, 3.2, 0.3, sub, 16, INK, align="ctr"))
    return parts


RQ = ["How can a robot learn when and where to intervene", "from limited human observations and interactions?"]


def s36a():
    parts = framework(lambda x, y: (x, y), 1.0, small=False)
    parts.append(text("!!s36 question", 0.67, 6.2, 12.0, 0.8, RQ, 20, INK, bold=True, align="ctr"))
    return parts


def s36b():
    k = 0.6
    parts = framework(lambda x, y: (0.35 + (x - 2.9) * k, 1.7 + (y - 1.4) * k), k, small=True)
    parts.append(text("!!s36 question", 0.35, 5.45, 5.6, 0.95,
                      ["How can a robot learn when and where", "to intervene from limited human",
                       "observations and interactions?"], 14, INK, bold=True))
    qs = (("01", "Physical scope", "A bounded kitchen workspace as the first setting?"),
          ("02", "Information assumptions", "What is the minimum useful human evidence?"),
          ("03", "Learning formulation", "How should intervention-dependent evidence be used?"))
    for i, (num, title, q) in enumerate(qs):
        y = 1.55 + i * 1.6
        parts += [text(f"s36 q{num} number", 6.55, y - 0.08, 1.2, 0.75, num, 40, GREEN_S, bold=True),
                  text(f"s36 q{num} title", 7.8, y, 5.2, 0.4, title, 20, INK, bold=True),
                  text(f"s36 q{num} text", 7.8, y + 0.45, 5.2, 0.7, q, 18, INK)]
    return parts


SLIDES3 = [  # key, visible title, builder
    ("3-1", "3.1 A Focused Research Setting", s31),
    ("3-2", "3.2 What Can the Robot Learn From?", s32),
    ("3-3", "3.3 Sparse Feedback as Additional Evidence", s33),
    ("3-4", "3.4 Learning Across Days", s34),
    ("3-5A", "3.5 Interventions Change Learning Evidence", s35a),
    ("3-5B", "3.5 Interventions Change Learning Evidence", s35b),
    ("3-6A", "3.6 Towards the Learning Problem", s36a),
    ("3-6B", "3.6 Towards the Learning Problem", s36b),
]


def fill_act3(deck, parts):
    for (key, title, build), part in zip(SLIDES3, parts):
        deck.set_title(part, title, GREEN_S)
        deck.add_shapes(part, build())
        deck.add_notes(part, notes_for(key))


def build_standalone(tmp):
    deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "s", PPTX, PY)
    parts = ["slide3.xml"]
    for _ in SLIDES3[1:]:
        parts.append(deck.duplicate("slide3.xml", parts[-1]))
    deck.order(parts)
    fill_act3(deck, parts)
    return deck.save(ACT3 / f"{STEM3}.pptx")


def build_full(tmp):
    tpl = zipfile.ZipFile(RS / "assets/ruby-template.pptx")
    canvas, cover = tpl.read("ppt/slides/slide3.xml"), tpl.read("ppt/slides/slide1.xml").decode()
    cover_rels = tpl.read("ppt/slides/_rels/slide1.xml.rels")
    deck = d.Deck(ACT12, Path(tmp) / "f", PPTX, PY)
    act12 = a2.slide_order(deck.work)
    assert len(act12) == 20, act12
    before = a2.part_hashes(ACT12, act12)
    # cover: the template's cover slide (subtitle and date only), as the skill prescribes
    cv = deck.duplicate(act12[0], act12[-1])
    cover = cover.replace("<a:t>Weekly research topic</a:t>", "<a:t>Closing the Human Loop</a:t>", 1)
    cover = cover.replace("<a:t>YYYY-MM-DD</a:t>", "<a:t>2026-12-07</a:t>", 1)
    deck.slide(cv).write_text(cover)
    (deck.work / f"ppt/slides/_rels/{cv}.rels").write_bytes(cover_rels)
    new, after = [], cv
    for _ in SLIDES3:
        p = deck.duplicate(act12[0], after)
        deck.slide(p).write_bytes(canvas)
        new.append(p)
        after = p
    deck.order([cv] + act12 + new)
    fill_act3(deck, new)
    out = deck.save(ACT3 / f"{STEMF}.pptx")
    after_h = a2.part_hashes(out, act12)
    changed = sorted(n for n in before if before[n] != after_h.get(n))
    assert not changed, f"ACT I-II parts changed: {changed}"
    print(f"ACT I-II parts verified byte-identical in the full draft: {len(before)} parts")
    return out


def main():
    with tempfile.TemporaryDirectory() as tmp:
        print(build_standalone(tmp))
        print(build_full(tmp))


if __name__ == "__main__":
    main()
