"""Build '20261207 - Homeostasis 11.0 - ZJR - draft v2.pptx' — viewer-first rewrite of draft v1 (Ruby 2026-12-04:
v1 had too many words and slides; follow the W09 deck's density and the narrative).

    DECK_BUILD_TMP=<scratch dir> .claude/skills/pptx/.venv/bin/python \
        weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/build_deck_v2.py

Budget: ~25 main slides, <= ~35 visible words per main slide (W09: 20 slides, ~26 words/slide). Caveats, sources,
mechanisms and Q&A live in the speaker notes (notes_v2.md, which pulls detailed sections from notes_v1.md).
Numbers are the same verified receipt numbers as v1 (see the v1 storyboard / evidence map).
"""
from __future__ import annotations

import json
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from deck_lib import *  # noqa: E402,F401,F403

WS = HERE.parents[3]
SLIDES_DIR = HERE.parent
STEM = "20261207 - Homeostasis 11.0 - ZJR - draft v2"
MEDIA = HERE / "media"
TMP = Path(os.environ.get("DECK_BUILD_TMP", Path(tempfile.gettempdir()) / "w11_deck_draft_v2"))
G1, G2, G3 = (str(MEDIA / n) for n in ("G1_sensor_loop_futureB.gif", "G2_same_move_two_futures.gif",
                                       "G3_four_cameras_one_instant.gif"))
C1, C2, C3, CB = PINK, BLUE, GREEN, ORANGE
LH, LX, LB, LO = "D9E8CF", "F0D2CE", "D6E3EE", "F7DCC8"
SPICE = "E8833A"
slides, manifest = [], []


def add(s, role, message, focal, session, claim=None, info=None, evidence=None):
    slides.append(s)
    r = {"number": len(slides), "role": role, "message": message, "focal_points": focal}
    if session:
        r.update(session=session, session_color=s.color)
    if claim:
        r["claim_status"] = claim
    if info:
        r["info_source"] = info
    if evidence:
        r["evidence"] = evidence
    manifest.append(r)


def gif(key, title, path, color):
    w = 10.84
    s = Slide(key, "content", title, color)
    s.add(Pic("GIF", path, (SLIDE_W - w) / 2, 1.2, w, w * 900 / 1600))
    return s


def lbl(name, x, y, w, h, t, sz=16, color=MUTED, align="c", b=False):
    return text(name, x, y, w, h, [t], sz=sz, color=color, align=align, anchor="ctr", b=b)


E_WP2 = "experiments/P4/WP2/REPORT.md"
E_WP1 = "experiments/P4/WP1/REPORT.md"
E_WP6 = "experiments/P4/WP6/receipt_table.json"

# ================================================================== cover + recap
add(Slide("V00", "cover", cover={"topic": "W11 · Closing the Human Loop", "date": "2026-12-07"}), "cover",
    "Homeostasis-at-home W11: closing the human loop", 1, None)

s = Slide("V01", "content", "Recap", C1)
s.add(text("Goal", 0.9, 1.6, 11.6, 1.0, ["Goal: put things away **when** and **where** this person wants."], sz=26),
      box("W09", 0.9, 3.1, 4.6, 2.1, ["**W09**", "perception → manipulation"], sz=22, fill=PANEL, line=None),
      arrow("RA", 5.7, 4.15, 6.75, 4.15, lw=3),
      box("Ask", 6.95, 3.1, 5.5, 2.1, ["**You asked**", "close the human loop,", "with people who want",
                                       "different things"], sz=22, fill=LB, line=None))
add(s, "science", "Goal: learn this person's WHEN and WHERE — W09 asked us to close the human loop first", 2, "act1")

# ================================================================== 1. What we built
s = gif("V02", "1.1 Closing the human loop", G1, C1)
add(s, "gif", "One simulated episode: the resident cooks, the robot moves the spice, the resident reacts", 1, "act1",
    "verified", ["real observation", "simulator truth"],
    ["experiments/P4/media/V6_sensor_prpl_full.mp4 sha256:8f3c97038235e574827f16158093138f49fa48fbe15729d2a7c8c54d70b808f6",
     "slides/draft_v1_build/media/G1_sensor_loop_futureB.gif", E_WP2])


def loop(locked):
    s = Slide("V04" if locked else "V03", "content", "1.2 One loop, two sides", C1)
    s.add(box("Resident", 0.7, 2.0, 3.1, 2.6, ["**Resident**", "preferences,", "plan, memory", "{5A5A5A:scripted}"],
              sz=19, fill="C4BFB3" if locked else PANEL, line=None),
          box("Kitchen", 4.95, 2.0, 3.4, 2.6, ["**Kitchen**", "shared, simulated"], sz=20, fill="FFFFFF",
              line=LINEC, lw=1.5),
          box("Robot", 9.2, 2.0, 3.4, 2.6, ["**Robot**", "sees, decides, acts", "{5A5A5A:decision: a probe,}",
                                            "{5A5A5A:not learned}"], sz=19, fill=LB, line=None),
          arrow("A1", 3.8, 2.95, 4.95, 2.95, lw=2.5), lbl("A1L", 3.72, 2.45, 0.97, 0.45, "acts", 14),
          arrow("A2", 4.95, 3.75, 3.8, 3.75, lw=2.5), lbl("A2L", 3.72, 3.8, 0.97, 0.45, "finds?", 14),
          arrow("A3", 8.35, 2.95, 9.2, 2.95, lw=2.5), lbl("A3L", 8.25, 2.45, 1.05, 0.45, "RGB-D", 15),
          arrow("A4", 9.2, 3.75, 8.35, 3.75, lw=2.5), lbl("A4L", 8.25, 3.8, 1.05, 0.45, "MOVE", 15),
          box("Eval", 3.3, 5.35, 6.7, 0.85, ["Evaluator: effort, burden (private)"], sz=18, fill="DEDACF",
              line=MUTED, dash="dash"),
          arrow("AE", 6.65, 4.6, 6.65, 5.35, dash="dash", color=MUTED))
    if locked:
        s.add(seg("Boundary", 4.72, 1.55, 4.72, 5.05, color=HARM, lw=3.5, dash="dash"),
              lbl("BoundaryL", 0.5, 1.38, 3.95, 0.55, "robot can't read this side", 15, HARM, b=True))
    return s


add(loop(False), "finding", "A private scripted resident and a public robot interact only through a shared "
    "simulated kitchen", 2, "act1", "verified", ["declared prior", "real observation", "simulator truth"],
    ["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/ (episode.py, resident.py, history.py, prpl_sensor.py)",
     "docs/2026-12-04_pipeline_explainer.md"])
add(loop(True), "morph", "The robot never reads the resident's preferences, plan or memory", 1, "act1")

# ---------------------------------------------------------------- households
s = Slide("V05", "content", "1.3 Households differ", C1)
regions = [("prep", 3.9, 2.6), ("resting", 6.65, 2.6), ("side counter", 9.4, 3.2)]
for i, (hh, sub, marks) in enumerate([("Household A", "stores away", {"side counter": ("habit", GREEN)}),
                                      ("Household B", "keeps handy", {"resting": ("habit", GREEN),
                                                                      "side counter": ("also OK", LH)})]):
    y = 1.75 + i * 2.25
    s.add(text(f"H{i}", 0.7, y, 3.0, 1.6, [f"**{hh}**", sub], sz=20, anchor="ctr"))
    for j, (r, x, w) in enumerate(regions):
        m = marks.get(r)
        s.add(box(f"R{i}{j}", x, y, w, 1.6, [r, m[0] if m else ""], sz=18, fill=m[1] if m else PANEL,
                  line="B5B0A5", b=False))
        if m:
            s.add(Shape(f"S{i}{j}", x + w - 0.45, y + 0.15, 0.3, 0.3, fill=SPICE, line=None))
s.add(text("Msg", 0.7, 6.1, 12.0, 0.7, ["Authored profiles: an acceptable place is a set, not one answer."], sz=20,
           align="c"))
add(s, "finding", "Households differ in which places are acceptable for the same object, and which one is habitual",
    2, "act1", "verified", "declared prior",
    ["code/homeostasis_p4_worktree/experiments/w11/p2/configs/households_kitchen_p4.toml"])

# ---------------------------------------------------------------- scripted plan, real consequences
s = Slide("V06", "content", "1.4 Scripted plan, real consequences", C1)
s.add(box("Cook", 0.7, 3.05, 2.2, 1.1, ["cook"], sz=22, fill=LO, line=None),
      arrow("C1", 2.9, 3.6, 3.35, 3.6, lw=2.5),
      box("Away", 3.35, 3.05, 2.3, 1.1, ["step away"], sz=22, fill="E4E1D9", line=None),
      arrow("C2", 5.65, 3.6, 6.1, 3.6, lw=2.5),
      box("Decide", 6.1, 3.05, 2.3, 1.1, ["**robot**", "**decides**"], sz=20, fill=LB, line=BLUE_D, lw=1.5),
      lbl("Unknown", 5.9, 4.25, 2.7, 0.8, "doesn't know A or B", 15, BLUE_D),
      arrow("CA", 8.4, 3.35, 8.95, 2.35, lw=2.5, color=HARM), arrow("CB", 8.4, 3.85, 8.95, 4.85, lw=2.5, color=HELP),
      box("FA", 8.95, 1.75, 3.7, 1.2, ["**A** · needs the", "spice again"], sz=20, fill=LX, line=None),
      box("FB", 8.95, 4.25, 3.7, 1.2, ["**B** · needs a", "clear counter"], sz=20, fill=LH, line=None),
      text("Msg", 0.7, 6.05, 12.0, 0.7, ["The plan is scripted. What a MOVE costs is not."], sz=22, b=True,
           align="c"))
add(s, "finding", "The resident's plan is scripted with two hidden futures, but the cost of a MOVE comes from the "
    "world", 2, "act1", "verified", "declared prior",
    ["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/activity.py#cooking",
     "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py"])

# ---------------------------------------------------------------- pixels to a MOVE
s = Slide("V07", "content", "1.5 From pixels to a MOVE", C1)
steps = [("see", LB), ("identify", LB), ("decide", LH), ("look closer", LB), ("plan + act", PANEL)]
for i, (t_, f) in enumerate(steps):
    x = 0.7 + i * 2.45
    s.add(box(f"St{i}", x, 1.7, 2.1, 1.1, [t_], sz=22, b=True, fill=f, line=None))
    if i:
        s.add(arrow(f"StA{i}", x - 0.35, 2.25, x, 2.25, lw=2.5))
s.add(lbl("Kinder", 10.5, 2.85, 2.5, 0.45, "KinDER planner", 15),
      text("N", 0.7, 3.65, 3.0, 1.4, ["7 / 7"], sz=54, b=True, color=HELP, align="c", anchor="ctr"),
      text("NT", 3.85, 3.7, 8.9, 1.3, ["strict MOVEs from camera data, same human outcome as true state"], sz=22,
           anchor="ctr"),
      text("L", 3.85, 5.05, 8.9, 0.7, ["identical-looking cubes → it refuses (0 / 7)"], sz=20, color=BLUE_D),
      text("Scope", 3.85, 5.8, 8.9, 0.5, ["two cubes, simulated"], sz=15, color=MUTED))
add(s, "finding", "From camera data the robot executed 7/7 strict MOVEs with the same human outcomes as with true "
    "state", 2, "act1", "verified", ["real observation", "declared prior"],
    [E_WP2, "experiments/P4/WP2/loop_sens_distinct.json", "experiments/P4/WP2/loop_sens_lookalike.json"])

# ---------------------------------------------------------------- planning world
s = Slide("V08", "content", "1.6 It plans in its own world", C1)
s.add(box("Real", 0.7, 1.8, 4.4, 3.6, ["**Kitchen**", "true poses", "", "{A63A3A:robot never reads them}"],
          sz=20, fill=PANEL, line=LINEC, lw=1.5),
      arrow("See", 5.1, 2.5, 7.75, 2.5, lw=2.5), lbl("SeeL", 5.3, 2.0, 2.3, 0.45, "see", 16),
      arrow("Act", 7.75, 4.7, 5.1, 4.7, lw=2.5), lbl("ActL", 5.2, 4.75, 2.5, 0.45, "act, open-loop", 16),
      box("Plan", 7.75, 1.6, 4.9, 4.0, ["**Robot's planning world**"], sz=20, fill="FFFFFF", line=BLUE_D,
          lw=1.5, anchor="t"))
for i, (f, t_) in enumerate([(LB, "seen by cameras"), (LO, "declared kitchen + model"), (LH, "own joints"),
                             (LX, "unknown → refuse")]):
    y = 2.35 + i * 0.75
    s.add(Shape(f"Ch{i}", 8.05, y + 0.08, 0.42, 0.42, fill=f, line="9A958A"),
          text(f"ChT{i}", 8.6, y, 3.95, 0.6, [t_], sz=18, anchor="ctr"))
s.add(text("Msg", 0.7, 6.1, 12.0, 0.6, ["Shuffle the true poses: planner input unchanged."], sz=20, align="c"))
add(s, "finding", "The planner's world is rebuilt from observations and declared priors, never copied from the "
    "simulator", 2, "act1", "verified", ["real observation", "declared prior"],
    ["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/prpl_sensor.py#build_prpl_planning_obs",
     "experiments/P4/WP2/wp2_controls.json"])

# ================================================================== 2. What we discovered
s = gif("V09", "2.1 Same MOVE, two futures", G2, C2)
add(s, "gif", "PrplLab3D: Never vs the same sensor-derived MOVE under future A and future B", 1, "act2",
    "verified", ["real observation", "simulator truth"],
    ["experiments/P4/media/V9_matched_pairs_grid.mp4 sha256:ccaaf341351babe38ec9df28c587bac6816765d6ce0eb81846d7b185b2a6bad2",
     "slides/draft_v1_build/media/G2_same_move_two_futures.gif"])

s = Slide("V10", "content", "2.2 One MOVE: −7 s or +2 s", C2)
Y0, SC = 3.4, 0.33
s.add(seg("Zero", 0.9, Y0, 7.6, Y0, color=LINEC, lw=1.5),
      Shape("BarA", 1.8, Y0, 2.0, 7.0 * SC, fill=HARM, line=None),
      Shape("BarB", 4.9, Y0 - 2.0 * SC, 2.0, 2.0 * SC, fill=HELP, line=None),
      lbl("VA", 1.55, Y0 + 7.0 * SC + 0.05, 2.5, 0.6, "−7.0 s", 26, HARM, b=True),
      lbl("VB", 4.65, Y0 - 2.0 * SC - 0.65, 2.5, 0.6, "+2.0 s", 26, HELP, b=True),
      lbl("CA", 1.55, Y0 - 0.55, 2.5, 0.5, "Future A", 18, INK, b=True),
      lbl("CB", 4.65, Y0 + 0.08, 2.5, 0.5, "Future B", 18, INK, b=True),
      text("RA", 8.2, 1.9, 4.6, 1.6, ["**A** needs the spice again → searches 7 s"], sz=20),
      text("RB", 8.2, 3.7, 4.6, 1.6, ["**B** one cleanup saved, one search added"], sz=20),
      text("Unit", 8.2, 5.6, 4.6, 0.5, ["effort saved, simulated seconds"], sz=15, color=MUTED))
add(s, "finding", "The same countertop relocation costs 7 s in future A and saves 2 s in future B", 2, "act2",
    "verified", "simulator truth", [E_WP2, "experiments/P4/WP2/loop_priv.json"])

s = Slide("V11", "content", "2.3 Two outcomes, never one score", C2)
for i, (h, q, c) in enumerate([("Human Effort", "Did the person have to find, fetch, clear or redo more?", BLUE_D),
                               ("Preference Burden", "How long did things sit where this person doesn't want "
                                                     "them?", ORANGE_D)]):
    x = 0.8 + i * 6.2
    s.add(text(f"H{i}", x, 2.0, 5.6, 0.8, [h], sz=30, b=True, color=c),
          seg(f"HL{i}", x, 2.85, x + 5.4, 2.85, color=c, lw=2.5),
          text(f"Q{i}", x, 3.1, 5.6, 2.2, [q], sz=24))
add(s, "finding", "Human effort and preference burden are two separate outcomes, never merged into a score", 2,
    "act2", "verified", "simulator truth",
    ["CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md",
     "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/meter.py"])

# ---------------------------------------------------------------- scatter
s = Slide("V12", "content", "2.4 Effort sees WHEN, burden sees WHERE", C2)
PX0, PY0, XS, YS = 5.0, 3.95, 0.3, 21.0


def pt(dE, dM):
    return PX0 + dE * XS, PY0 - dM * YS


s.add(seg("XAx", 1.2, PY0, 8.8, PY0, color=LINEC, lw=1.5), seg("YAx", PX0, 1.6, PX0, 6.3, color=LINEC, lw=1.5),
      lbl("XL", 6.3, PY0 + 0.05, 2.6, 0.45, "effort saved →", 15, align="r"),
      lbl("YL", PX0 + 0.1, 1.45, 2.8, 0.45, "↑ burden reduced", 15, align="l"))
for i, (dE, dM, c, t_, lx, ly, al) in enumerate([
        (-8.93, 0.0001, HARM, "too early", 0.9, 3.2, "l"),
        (7.65, 0.0577, HELP, "on time · right place", 5.55, 2.98, "l"),
        (9.6, -0.0723, ORANGE_D, "on time · wrong place", 5.3, 5.85, "l")]):
    x, y = pt(dE, dM)
    s.add(Shape(f"P{i}", x - 0.17, y - 0.17, 0.34, 0.34, geom="ellipse", fill=c, line=None),
          lbl(f"PL{i}", lx, ly, 3.5, 0.5, t_, 17, c, align=al, b=True))
xa, ya = pt(0, 0.0742)
_, yb = pt(0, 0.0879)
s.add(seg("Late", xa, ya, xa, yb, color=BLUE_D, lw=7),
      lbl("LateL", xa - 3.0, yb - 0.1, 2.85, 0.5, "too late", 17, BLUE_D, align="r", b=True),
      text("Read", 9.25, 2.3, 3.8, 2.4, ["WHEN errors → effort", "", "WHERE errors → burden"], sz=19, b=True),
      text("Scope", 9.3, 5.6, 3.6, 0.8, ["probe MOVEs, symbolic kitchen"], sz=15, color=MUTED))
add(s, "finding", "Effort registers WHEN errors and burden registers WHERE errors", 2, "act2", "verified",
    "simulator truth", [E_WP6, "experiments/P4/WP6/REPORT.md"])

# ---------------------------------------------------------------- human model sensitivity
s = Slide("V13", "content", "2.5 Same MOVE, different person", C2)
s.add(text("Ctx", 0.8, 1.6, 12.0, 0.6, ["Spice moved to an acceptable, non-habitual place:"], sz=20, color=MUTED),
      text("L0", 0.8, 2.7, 6.0, 0.8, ["looks where they remember"], sz=22, anchor="ctr"),
      seg("B0", 11.8, 2.75, 11.8, 3.45, color=NEUTRAL, lw=4),
      lbl("V0", 10.0, 2.7, 1.7, 0.8, "0 s", 24, NEUTRAL, align="r", b=True),
      text("L1", 0.8, 4.0, 6.0, 0.8, ["looks at the habit first"], sz=22, anchor="ctr"),
      Shape("B1", 11.8 - 7.5 * 0.5, 4.05, 7.5 * 0.5, 0.7, fill=HARM, line=None),
      lbl("V1", 6.2, 4.0, 1.8, 0.8, "−7.5 s", 24, HARM, align="r", b=True),
      text("Msg", 0.8, 5.5, 12.0, 1.0, ["How people search is an assumption: the learner must handle it."],
           sz=22, b=True, color=BLUE_D))
add(s, "comparison", "The same acceptable MOVE costs nothing or 7.5 s depending on the assumed search behaviour", 2,
    "act2", "verified", "simulator truth",
    ["experiments/P4/WP3/two_session_matrix.json", "experiments/P4/WP3/REPORT.md §C"])

s = gif("V14", "2.6 What each camera sees", G3, C2)
add(s, "gif", "The same instant from onboard and external cameras: detections differ by viewpoint", 1, "act2",
    "verified", ["real observation", "simulator truth"],
    ["experiments/P4/media/V1_observation_comparison.mp4 sha256:8ebdb15b83a703ced25ef71acd8dae8cd838f7107a680f67ea862d68e65c31b2",
     "slides/draft_v1_build/media/G3_four_cameras_one_instant.gif"])

s = Slide("V15", "content", "2.7 Person ≠ object ≠ interaction", C2)
for i, (h, lines, x, y, hh, f) in enumerate([
        ("Person?", ["wall camera 55/55", "robot behind 0/55"], 0.7, 4.3, 2.3, LB),
        ("Which object?", ["distinct: 82–100 %", "identical: 1–5 %"], 4.75, 3.2, 3.4, "C8DAE8"),
        ("What did they do?", ["'use': never recognised"], 8.8, 2.1, 4.5, BLUE)]):
    s.add(box(f"Lv{i}", x, y, 3.85, hh, [f"**{h}**", ""] + lines, sz=19, fill=f, line=None, align="l",
              anchor="t"))
add(s, "finding", "Detecting the person, identifying the object and recognising the interaction are three "
    "different problems", 1, "act2", "verified", "real observation", [E_WP1, "experiments/P4/WP1/wp1_table.json"])

s = Slide("V16", "content", "2.8 Moving to look didn't help", C2)
s.add(lbl("Head", 5.4, 1.45, 5.8, 0.45, "events seen (of 48)", 15, align="l"))
rows = [("robot parked behind", 32, "", BLUE_D), ("robot tours two views", 23, "114 m", BLUE_D),
        ("robot looks when unsure", 32, "19 m", BLUE_D), ("wall camera, 60 s", 40, "", BLUE_D),
        ("wall camera, 5 s", 48, "", HELP)]
for i, (lab, v, tr, c) in enumerate(rows):
    y = 2.0 + i * 0.82
    s.add(text(f"RL{i}", 0.7, y, 4.6, 0.65, [lab], sz=19, anchor="ctr"),
          Shape(f"RB{i}", 5.4, y + 0.1, v * 0.115, 0.45, fill=c, line=None),
          lbl(f"RV{i}", 5.45 + v * 0.115, y, 0.8, 0.65, f"{v}", 19, INK, align="l", b=True),
          lbl(f"RT{i}", 6.25 + v * 0.115, y, 1.4, 0.65, tr, 16, MUTED, align="l"))
s.add(text("Scope", 0.7, 6.3, 12.0, 0.5, ["replay, distinct cubes"], sz=15, color=MUTED))
add(s, "finding", "In these configurations moving the robot to look did not add evidence, while faster sampling did",
    2, "act2", "verified", "real observation", [E_WP1, "experiments/P4/WP1/wp1_table.json"])

s = Slide("V17", "content", "2.9 20 s between two snapshots", C2)
TX0, TX1 = 1.2, 12.1


def ts(t):
    return TX0 + (TX1 - TX0) * (t - 100) / 100.0


for j, t_ in enumerate((120, 180)):
    s.add(box(f"Snap{j}", ts(t_) - 1.05, 1.6, 2.1, 1.1, ["60 s", "snapshot"], sz=17, fill=PANEL, line=ORANGE_D),
          Shape(f"SO{j}", ts(t_) + 0.62, 1.72, 0.3, 0.3, fill=SPICE, line=None),
          seg(f"Cap{j}", ts(t_), 2.7, ts(t_), 4.7, color=ORANGE_D, lw=3))
s.add(lbl("Same", ts(150) - 1.5, 1.85, 3.0, 0.6, "identical", 22, ORANGE_D, b=True),
      box("Visit", ts(133), 3.35, ts(159) - ts(133), 0.75, ["take · use 20 s · put back"], sz=16, fill=LO,
          line=None),
      seg("TAx", TX0, 4.7, TX1, 4.7, color=LINEC, lw=1.5),
      lbl("T120", ts(120) - 0.6, 4.75, 1.2, 0.4, "120 s", 15),
      lbl("T180", ts(180) - 0.6, 4.75, 1.2, 0.4, "180 s", 15),
      text("Msg", 0.8, 5.55, 12.0, 0.9, ["Same arrangement: the interaction left no trace."], sz=24, b=True,
           color=BLUE_D, align="c"))
add(s, "finding", "A 20 s use-and-return between two 60 s snapshots leaves identical snapshots", 2, "act2",
    "verified", "real observation", [E_WP1, "code/homeostasis_p4_worktree/experiments/w11/p4/obs_study.py"])

# ================================================================== 3. Where next
s = Slide("V18", "content", "3.1 Proposed: one kitchen, one camera", C3)
s.add(seg("Wall", 1.3, 1.7, 11.9, 1.7, color=LINEC, lw=3.5),
      box("KP", 1.4, 1.78, 2.5, 1.25, ["prep"], sz=20, fill=LH, line=HELP),
      box("KR", 4.0, 1.78, 2.2, 1.25, ["resting"], sz=20, fill=LH, line=HELP),
      box("KS", 6.3, 1.78, 2.0, 1.25, ["sink"], sz=18, fill="D2CEC4", line=None, color=MUTED),
      box("KD", 8.4, 1.78, 3.4, 1.25, ["side counter"], sz=20, fill=LO, line=ORANGE_D),
      box("KRes", 2.3, 3.6, 0.75, 0.75, ["R"], sz=18, b=True, geom="ellipse", fill=PINK, line=None),
      Shape("Cam", 0.9, 3.55, 0.42, 0.34, fill=BLUE_D, line=None),
      seg("CamA", 1.32, 3.6, 4.5, 3.03, color=BLUE_D, lw=1.25, dash="dash"),
      seg("CamB", 1.32, 3.8, 11.0, 3.03, color=BLUE_D, lw=1.25, dash="dash"),
      lbl("CamL", 0.5, 3.95, 2.2, 0.5, "wall RGB-D", 16, BLUE_D),
      box("Rob", 6.6, 4.7, 1.3, 0.85, ["robot"], sz=16, fill=LH, line=HELP),
      lbl("RobL", 8.0, 4.75, 3.5, 0.75, "parks away from the person", 16, MUTED, align="l"),
      text("Msg", 0.8, 6.1, 12.0, 0.7, ["Same Homeostasis problem, smaller world."], sz=22, b=True, align="c"))
add(s, "next", "Proposed first setting: a wall-run kitchen workspace observed by one elevated camera", 2, "act3",
    "hypothesis", "declared prior", [E_WP1 + " (recommendation)", "experiments/P4/WP1/side_counter_audit.json"])

s = Slide("V19", "content", "3.2 What the robot can learn from", C3)
for i, (h, body, f) in enumerate([("Watching", ["habits, timing"], LB),
                                  ("After it acts", ["fetched back? moved?", "{A63A3A:cause unclear}"], LO),
                                  ("Sparse feedback", ["\"I was still", "using that.\""], LH)]):
    x = 0.7 + i * 4.15
    s.add(box(f"CH{i}", x, 1.8, 3.85, 0.9, [f"**{h}**"], sz=22, fill=f, line=None),
          text(f"CB{i}", x, 2.95, 3.85, 2.2, body, sz=22, align="c"))
s.add(text("Status", 0.7, 5.9, 12.0, 0.6, ["all three logged · no learner yet"], sz=18, color=MUTED, align="c"))
add(s, "finding", "Three legitimate channels: passive observation, what happens after a MOVE, and sparse feedback",
    2, "act3", "interpretation", ["real observation", "estimated belief"],
    ["experiments/P4/WP4/REPORT.md", "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/feedback.py"])

s = Slide("V20", "content", "3.3 Days, not episodes", C3)
for d in range(14):
    x = 0.7 + d * 0.86
    obs = d < 7
    s.add(box(f"D{d}", x, 2.0, 0.78, 0.95, [f"{d + 1}"], sz=18, b=True, fill=LB if obs else LH,
              line=BLUE_D if obs else HELP))
s.add(lbl("ObsL", 0.7, 3.05, 5.95, 0.6, "watch only", 20, BLUE_D),
      lbl("ExeL", 6.72, 3.05, 5.95, 0.6, "WAIT or MOVE", 20, HELP),
      arrow("Carry", 0.7, 4.15, 12.7, 4.15, lw=3),
      text("CarryL", 0.7, 4.35, 12.0, 0.7, ["arrangement · memory · experience carry over"], sz=20, align="c"),
      text("Status", 0.7, 5.8, 12.0, 0.6, ["96 symbolic deployments run · no learning yet"], sz=16, color=MUTED,
           align="c"))
add(s, "finding", "The data unit is now a persistent 7+7-day household deployment instead of reset episodes", 2,
    "act3", "verified", "simulator truth", ["experiments/P4/WP5/REPORT.md", "experiments/P4/WP5/wp5_aggregate.json"])

s = Slide("V21", "content", "3.4 Acting hides the answer", C3)
CX0, CXM, CXR = 2.4, 6.4, 10.4
for i, (lab, y) in enumerate([("WAIT", 2.3), ("MOVE", 4.0)]):
    s.add(text(f"RL{i}", 0.7, y - 0.35, 1.5, 0.7, [f"**{lab}**"], sz=22, anchor="ctr"),
          Shape(f"S{i}", CX0 - 0.17, y - 0.17, 0.34, 0.34, geom="ellipse", fill=ORANGE_D, line=None))
s.add(seg("W", CX0, 2.3, CXR, 2.3, color=LINEC, lw=3),
      Shape("WR", CXR - 0.17, 2.13, 0.34, 0.34, geom="ellipse", fill=HELP, line=None),
      lbl("WRL", CXR + 0.25, 2.0, 2.65, 0.6, "comes back: seen", 16, HELP, align="l"),
      seg("M1", CX0, 4.0, CXM, 4.0, color=LINEC, lw=3),
      seg("M2", CXM, 4.0, CXR, 4.0, color=MUTED, lw=2.5, dash="dash"),
      Shape("Cut", CXM - 0.07, 3.6, 0.14, 0.8, fill=HARM, line=None),
      lbl("CutL", CXM - 1.0, 4.45, 2.0, 0.5, "MOVE", 17, HARM, b=True),
      lbl("Q", CXR + 0.15, 3.7, 2.6, 0.6, "never observed", 17, MUTED, align="l"),
      lbl("ParkL", CX0 - 1.0, 2.65, 2.0, 0.45, "parked", 15, ORANGE_D),
      text("Msg", 0.8, 5.5, 12.0, 0.9, ["Its own MOVEs censor what it can learn about WHEN."], sz=22, b=True,
           color=BLUE_D, align="c"))
add(s, "science", "Once the robot puts something away it cannot learn whether the person would have come back", 2,
    "act3")

s = Slide("V22", "content", "3.5 Next question", C3)
s.add(seg("QBar", 0.9, 2.0, 0.9, 4.6, color=GREEN_D, lw=5),
      text("Q", 1.2, 1.9, 11.4, 2.9, ["How can a robot learn this household's **WHEN** and **WHERE** from partial, "
                                      "intervention-dependent evidence and sparse feedback?"], sz=30))
add(s, "science", "Next question: learn household WHEN/WHERE from partial, intervention-dependent evidence and "
    "sparse feedback", 1, "act3")

s = Slide("V23", "content", "3.6 Three decisions (proposed)", C3)
for i, (q, a) in enumerate([("Scope", "start with one bounded kitchen"),
                            ("Sensing", "one wall RGB-D + wrist look, distinct objects"),
                            ("Learning", "7+7 days, censoring-aware WHEN, feedback optional")]):
    y = 1.8 + i * 1.5
    s.add(box(f"Q{i}", 0.8, y, 2.8, 1.1, [f"**{q}**"], sz=24, fill=LH, line=None),
          text(f"A{i}", 3.9, y, 8.8, 1.1, [f"{{3E7A34*:Proposed:}} {a}"], sz=22, anchor="ctr"))
add(s, "next", "Three decisions for Tom and Yixuan, each with a proposed answer", 3, "act3", "hypothesis")

# ================================================================== backup
s = Slide("B1", "content", "Backup · What 'strict' means", CB)
s.add(text("SH", 0.7, 1.5, 6.0, 0.5, ["**Strict MOVE**"], sz=20),
      text("SL", 0.7, 2.1, 6.0, 4.0, ["only the target grasped", "ends in the intended region",
                                     "no other object moves ≥ 5 mm", "hand empty, no reverted step, full retreat"],
           sz=18, bullet=True, spc=8),
      text("PH", 6.9, 1.5, 6.0, 0.5, ["**Still privileged**"], sz=20),
      text("PL", 6.9, 2.1, 5.9, 4.0, ["empty-kitchen depth", "start identities", "kitchen, object and camera "
                                      "geometry", "the strict check itself"], sz=18, bullet=True, spc=8))
add(s, "finding", "The strict MOVE contract and the remaining privileged inputs of the sensor tier", 2, "backup",
    "verified", ["declared prior", "simulator truth"], [E_WP2, "docs/2026-12-04_pipeline_explainer.md"])

s = Slide("B2", "content", "Backup · Observation configurations", CB)
s.add(Table("ObsTbl", 0.7, 1.6, [3.9, 1.9, 1.9, 1.8, 2.4],
            [["configuration", "person", "objects", "events / 48", "travel / 80 min"],
             ["robot parked behind", "0/55", "82 %", "32", "0"],
             ["robot tours two views", "54/108", "59 %", "23", "114 m"],
             ["robot looks when unsure", "0/61", "76 %", "32", "19 m"],
             ["wall camera, 60 s", "55/55", "82 %", "40", "0"],
             ["wall camera, 5 s", "644/644", "100 %", "48", "0"]],
            row_h=0.62, sz=16, body_fill="F7F5F0"),
      text("Note", 0.7, 5.6, 12.0, 0.6, ["Identical cubes: 0 wrong reports, but identity lost after handling."],
           sz=16, color=MUTED))
add(s, "finding", "Full observation-study numbers for questions", 1, "backup", "verified", "real observation",
    ["experiments/P4/WP1/wp1_table.json"])

s = Slide("B3", "content", "Backup · Probe cells", CB)
s.add(Table("ProbeTbl", 0.7, 1.6, [3.3, 1.2, 2.3, 1.0, 2.0, 2.3],
            [["probe", "future", "resident", "n", "effort (s)", "burden"],
             ["too early → habitual", "A", "unaware", "86", "−8.9 ± 1.8", "≈ 0"],
             ["on time → habitual", "B", "informed", "74", "+7.7 ± 1.8", "+0.058"],
             ["on time → habitual", "A", "unaware", "86", "−3.7 ± 2.3", "+0.050"],
             ["on time → not acceptable", "B", "informed", "34", "+9.6", "−0.072"],
             ["too late → habitual", "A / B", "any", "22 / 4", "0.0", "+0.088 / +0.074"]],
            row_h=0.6, sz=15, body_fill="F7F5F0"),
      text("Note", 0.7, 5.5, 12.0, 0.6, ["Evaluator probes, not policies · symbolic kitchen · simulated seconds"],
           sz=16, color=MUTED))
add(s, "finding", "Probe cells behind the effort/burden plot, with sample counts", 1, "backup", "verified",
    "simulator truth", [E_WP6])

s = Slide("B4", "content", "Backup · Known limits", CB)
s.add(text("Lim", 0.7, 1.6, 12.0, 5.0, ["scripted resident, authored households", "simulated seconds, not human time",
                                        "two cube proxies, one kitchen", "observation study is a replay",
                                        "identical cubes fail closed, not re-identified",
                                        "no learning method yet"], sz=22, bullet=True, spc=10))
add(s, "limitations", "What the current evidence does not show", 1, "backup")


# ================================================================== notes: v2 speaking drafts + v1 detail sections
V1_TO_V2 = {"S03": 2, "S04": 3, "S05": 3, "S06": 4, "S07": 5, "S08": 6, "S09": 6, "S10": 7, "S11": 7, "S12": 7,
            "S13": 14, "S14": 14, "S15": 14, "S17": 8, "S18": 8, "S19": 9, "S20": 9, "S21": 8, "S23": 11,
            "S24": 10, "S25": 11, "S26": 12, "S27": 12, "S28": 13, "S29": 13, "S30": 14, "S31": 28, "S32": 16,
            "S33": 15, "S34": 16, "S35": 17, "S36": 18, "S38": 19, "S39": 19, "S40": 20, "S41": 20, "S42": 21,
            "S43": 22, "S44": 23, "S45": 28, "S46": 24, "S48": 25, "S49": 28, "S50": 26, "S51": 27}
SKIP = {"Objective", "Say"}


def v1_detail(v1: dict, key: str) -> str:
    """All subsections of v1 notes[key] except Objective/Say; slide refs remapped to v2 numbers."""
    out, keep = [], False
    for ln in v1.get(key, "").split("\n"):
        m = re.match(r"^### (.*)", ln)
        if m:
            keep = not any(m.group(1).startswith(k) for k in SKIP)
        if keep or (not m and not v1[key].lstrip().startswith("###")):
            out.append(ln)
    txt = "\n".join(out).strip("\n")

    def rm(mo):
        n = V1_TO_V2.get(mo.group(0))
        return f"slide {n}" if n else "v1 deck"
    return re.sub(r"\bS\d\d\b", rm, txt)


def compose_notes() -> dict:
    v1 = load_notes(HERE / "notes_v1.md")
    v2 = load_notes(HERE / "notes_v2.md")
    out = {}
    for k, body in v2.items():
        lines = []
        for ln in body.split("\n"):
            m = re.match(r"^@v1 (.+)$", ln.strip())
            if m:
                for key in m.group(1).split():
                    det = v1_detail(v1, key)
                    if det:
                        lines += ["", f"### Detail (from v1 notes {key})", det]
            else:
                lines.append(ln)
        out[k] = "\n".join(lines)
    return out


def visible_words(s) -> int:
    n = len(s.title.split()) if s.kind != "cover" else 0
    for e in s.elements:
        if isinstance(e, Shape):
            n += sum(len("".join(r.text for r in p.runs).split()) for p in e.paras)
        elif isinstance(e, Table):
            for row in e.rows:
                for c in row:
                    t = c["text"] if isinstance(c, dict) else c
                    n += len(" ".join(t if isinstance(t, list) else [t]).split())
    return n


MENTOR = {
    "2": {"verdict": "CONCERN", "note": "On-slide provenance reduced to essential qualifiers ('simulated', 'probe, not "
          "learned', 'replay', 'symbolic kitchen', 'Proposed'); tiers, seeds and sources are in every slide's notes. "
          "GIF overlays (evaluator overview, 'its own decision', P3 region names) are qualified verbally only."},
    "3": {"verdict": "PASS", "note": "Slide 9: planning world rebuilt from observations + declared priors; truth "
          "shuffle leaves planner input unchanged; open-loop execution stated."},
    "7": {"verdict": "PASS", "note": "Slides 2, 22, 23 carry the science thread (goal, censoring, next question)."},
    "8": {"verdict": "PASS", "note": "One-sentence mechanisms on slides 7, 18, 22; slide 24 gives three proposed, "
          "evidence-based decisions."},
}

if __name__ == "__main__":
    notes = compose_notes()
    out = SLIDES_DIR / f"{STEM}.pptx"
    build(slides, WS / ".claude/skills/ruby-research-slides/assets/ruby-template.pptx", out, TMP / "unpacked",
          WS / ".claude/skills/pptx/scripts", sys.executable, notes)
    (SLIDES_DIR / f"{STEM}-manifest.json").write_text(json.dumps({"deck": out.name, "slides": manifest,
                                                                  "mentor_lens": MENTOR}, indent=1,
                                                                 ensure_ascii=False))
    words = [visible_words(s) for s in slides]
    acts = {"act1": "1 built", "act2": "2 discovered", "act3": "3 next", "backup": "backup"}
    lines = [f"# {STEM} — storyboard and evidence map",
             "Written for: Ruby (author) and anyone checking the deck's claims. Status: DRAFT v2 for collaborative "
             "review (viewer-first rewrite of v1; v1 kept). Not frozen; W11 not REVIEWED. App ref: "
             "ZhangJingru-Ruby/homeostasis w11-p4-observation-interaction @ 0dca140. Paths are relative to "
             "weeks/W11_2026-12-07_closing-the-human-loop/ unless they start with code/ or CONTEXT/. Speaker notes "
             "(speaking draft + v1 detail sections per slide) are embedded in the PPTX; source: "
             "slides/draft_v1_build/notes_v2.md + notes_v1.md.", "",
             f"Visible words: {sum(words)} on {len(slides)} slides (main deck: "
             f"{sum(w for w, r in zip(words, manifest) if r.get('session') != 'backup')} words). W09 reference: "
             "511 words on 20 slides.", "",
             "| # | section | role | message | claim | words | evidence |", "|---|---|---|---|---|---|---|"]
    for r, w in zip(manifest, words):
        ev = "; ".join(e.split(" sha256:")[0] for e in r.get("evidence", [])) or "—"
        lines.append(f"| {r['number']} | {acts.get(r.get('session'), '—')} | {r['role']} | {r['message']} | "
                     f"{r.get('claim_status', '—')} | {w} | {ev} |")
    lines += ["", (HERE / "evidence_review_v2.md").read_text()]
    (SLIDES_DIR / f"{STEM}-storyboard.md").write_text("\n".join(lines) + "\n")
    files, warns = render_previews(slides, TMP / "preview_v2")
    print(json.dumps({"pptx": str(out), "slides": len(slides), "notes": len(notes),
                      "missing_notes": [s.key for s in slides if s.key not in notes],
                      "words": dict(zip([s.key for s in slides], words)), "total_words": sum(words),
                      "preview_warnings": warns, "preview_dir": str(TMP / "preview_v2")}, ensure_ascii=False))
