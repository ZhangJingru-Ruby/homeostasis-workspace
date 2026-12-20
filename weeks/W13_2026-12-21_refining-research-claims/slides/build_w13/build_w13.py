"""W13 deck: one idea (Maintain the Home, Not Just the Next Task) from problem to approach.

17 messages / 23 physical slides. Content authority: sessions/2026-12-20_research_idea02-approach-logic.md (fill-in v2.1)
and the Idea 01 module (build_idea01.py, reused for the book example and the formulation slide). Template editing with
ruby-research-slides v0.3.1 draw.py; no python-pptx.

    .claude/skills/pptx/.venv/bin/python "weeks/W13_2026-12-21_refining-research-claims/slides/build_w13/build_w13.py" [--samples]
"""
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SLIDES = HERE.parent
WS = SLIDES.parents[2]
RS = WS / ".claude/skills/ruby-research-slides"
PPTX = WS / ".claude/skills/pptx"
PY = PPTX / ".venv/bin/python"
sys.path.insert(0, str(RS / "scripts"))
sys.path.insert(0, str(SLIDES / "build_idea01"))
import draw as d  # noqa: E402
from draw import shape, line  # noqa: E402
import build_idea01 as b1  # noqa: E402
from build_idea01 import run, box, eq, brace  # noqa: E402

STEM = "20261221 - Homeostasis 13.0 - ZJR"
INK, MUTED, RULE, RED = d.INK, d.MUTED, "B9B3A6", d.RED
BOOK = b1.BOOK
PART = {  # pastel title colour, text-safe dark colour
    "logic": (d.SESSION["pink"], d.DARK["pink"]),
    "problem": (d.SESSION["blue"], d.DARK["blue"]),
    "approach": (d.SESSION["green"], d.DARK["green"]),
}
DB, DG, DP = d.DARK["blue"], d.DARK["green"], d.DARK["pink"]
ZONE = "F4C7C9"  # light red zone fill (no text inside)
CX = 13.333 / 2


# ------------------------------------------------------------------ recurring elements
def set_title(deck, part, title, pastel):
    """Spec title, one line; template title box widened symmetrically (W12 grammar)."""
    p = deck.slide(part)
    xml = p.read_text()
    m = re.search(r"<a:r>(<a:rPr[^>]*>.*?</a:rPr>)<a:t>Finding title</a:t></a:r>", xml, re.S)
    assert m, part
    rpr = re.sub(r'(<a:srgbClr val=")[0-9A-F]{6}(")', rf"\g<1>{pastel}\2", m.group(1))
    xml = xml.replace(m.group(0), f"<a:r>{rpr}<a:t>{d.esc(title)}</a:t></a:r>", 1)
    old = '<a:off x="457200" y="442649"/><a:ext cx="11277600" cy="646331"/>'
    assert xml.count(old) == 1, part
    xml = xml.replace(old, '<a:off x="228600" y="400000"/><a:ext cx="11734800" cy="646331"/>', 1)
    xml = xml.replace('<a:bodyPr wrap="square" rtlCol="0"><a:spAutoFit/>',
                      '<a:bodyPr wrap="square" lIns="0" rIns="0" rtlCol="0"><a:spAutoFit/>', 1)
    p.write_text(xml)


def module(heading, dark, tag=None):
    runs = [run(heading, 22, dark, True)] + ([run(f"   ({tag})", 16, MUTED)] if tag else [])
    return box("!!module heading", 0.5, 1.22, 12.333, 0.45, [runs])


def T(name, x, y, w, h, t, size=18, color=INK, bold=False, align="l"):
    return box(name, x, y, w, h, [[run(t, size, color, bold)]], align=align)


def rule(name, x1, x2, y, color=RULE, lw=0.75):
    return line(name, x1, y, x2, y, color, lw, tail=None)


def tick_axis(name, x1, x2, y, hours, xf, color=MUTED, label_size=14, labels=None, dy=0.1):
    """Axis line with hour ticks and clock labels (labels: subset of hours to print)."""
    out = [line(f"{name} axis", x1, y, x2, y, color, 1.5, tail=None)]
    for h in hours:
        x = xf(h)
        out.append(line(f"{name} tick {h}", x, y - 0.06, x, y + 0.06, color, 1.0, tail=None))
        if labels is None or h in labels:
            out.append(T(f"{name} label {h}", x - 0.5, y + dy, 1.0, 0.28, f"{int(h):02d}:00", label_size, MUTED,
                         align="ctr"))
    return out


def fill_cover(deck, part):
    p = deck.slide(part)
    xml = p.read_text()
    tnr = ('<a:latin typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>'
           '<a:cs typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>')
    xml = xml.replace("<a:t>Weekly research topic</a:t></a:r>",
                      "<a:t>Maintain the Home, Not Just the Next Task</a:t></a:r>"
                      f'<a:br><a:rPr lang="en-US" sz="2800" dirty="0">{tnr}</a:rPr></a:br>'
                      f'<a:r><a:rPr lang="en-US" sz="2200" dirty="0">{tnr}</a:rPr>'
                      "<a:t>One idea, from problem to approach</a:t></a:r>", 1)

    def para(t, sz=2000):
        if not t:
            return f'<a:p><a:endParaRPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:endParaRPr></a:p>'
        return f'<a:p><a:r><a:rPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:rPr><a:t>{d.esc(t)}</a:t></a:r></a:p>'

    sub = "".join([para("", 1400), para("W13 · Refining the research claim"), para("", 1400),
                   para("Jingru Zhang · December 21, 2026")])
    xml, k = re.subn(r'(<p:ph type="subTitle" idx="1"/>.*?<a:lstStyle/>).*?(</p:txBody>)',
                     lambda m: m.group(1) + sub + m.group(2), xml, count=1, flags=re.S)
    assert k == 1
    p.write_text(xml)


# ------------------------------------------------------------------ logic line (L1 / L2 / L3)
CHAIN = [("PROBLEM", "what exists → what is missing → why it matters → what we want"),
         ("CLAIM", "reference formulation → what it misses → our change → the claim"),
         ("APPROACH", "existing → what they miss → why they fail → ours → why better"),
         ("NEXT", "")]
LY = [2.3, 3.3, 4.3, 5.3]


def logic(state):
    out = []
    for (lab, chain), y in zip(CHAIN, LY):
        out.append(T(f"!!L {lab}", 0.6, y, 2.0, 0.5, lab, 22, DP, True))
        if chain:
            out.append(T(f"!!L {lab} chain", 2.7, y + 0.06, 10.3, 0.5, chain, 18))
    idx = {"problem": 0, "approach": 2, "next": 3}[state]
    h = 0.7 if state != "next" else 1.45
    out.append(d.highlight("!!L focus", 0.4, LY[idx] - 0.12, 12.5, h, lw=4.5))
    if state == "approach":
        out.append(T("!!L note", 0.6, 6.3, 12.2, 0.5, "Idea 02 is not a second claim. It is how Idea 01 decides.",
                     22, INK, True))
    if state == "next":
        qs = ["1. Commit to this direction?", "2. Decision-value asking: paper 1 or paper 2?",
              "3. Comparing the pair: which policy rule?"]
        for k, q_ in enumerate(qs):
            out.append(T(f"!!L q{k + 1}", 2.7, 5.36 + 0.42 * k, 10.3, 0.4, q_, 18, INK))
    return out


# ------------------------------------------------------------------ Part 1
def s11():
    xs, W = [0.45, 4.72, 8.99], 3.9
    cols = [
        ("Proactive assistance", "Patel & Chernova, 2022–2026",
         eq([("V", ""), ("goal", "sub"), (" = Σ", ""), ("G", "sub"), ("c", "subsub"), (" v(g, s, h)", "")], 20),
         "scores completed goals only"),
        ("Anticipatory planning", "Stein's group, 2023–2026",
         eq([("C", ""), ("ant", "sub"), ("(s) = Σ", ""), ("τ", "sub"), (" P(τ) V", ""), ("*", "sup"), ("τ", "sub"),
             ("(s)", "")], 20),
         "acts without a task, to cut future task cost"),
        ("Tidying preferences", "placement-centred lines", None, "learns where things go · once · no time"),
    ]
    out = []
    for k, (x, (head, cite, e_, desc)) in enumerate(zip(xs, cols)):
        out += [T(f"s11 c{k} heading", x, 2.3, W, 0.45, head, 20, INK, True, "ctr"),
                T(f"s11 c{k} cite", x, 2.82, W, 0.35, cite, 16, MUTED, align="ctr"),
                T(f"s11 c{k} desc", x, 4.5, W, 0.8, desc, 18, INK, align="ctr")]
        if e_:
            out.append(box(f"s11 c{k} eq", x, 3.6, W, 0.55, [e_]))
    out += [line("s11 div1", 4.5, 2.35, 4.5, 5.2, RULE, 0.75, tail=None),
            line("s11 div2", 8.78, 2.35, 8.78, 5.2, RULE, 0.75, tail=None)]
    return out


def s12():
    x1, x2 = 1.3, 12.2
    xf = lambda t: x1 + (t - 12) * (x2 - x1) / 9  # noqa: E731
    out = [T("s12 three", 0.5, 1.95, 12.333, 0.4,
             "accumulates over time   ·   differs per household   ·   depends on the current activity", 16, DB, True,
             "ctr")]
    ay = 4.55
    out += tick_axis("s12", x1, x2, ay, range(12, 22), xf, labels=(12, 14, 15, 18, 21))
    out += [shape("s12 reading", xf(12.5), 3.9, xf(14) - xf(12.5), 0.32, "rect", None, DB, 1.5, dash="sysDash"),
            T("s12 reading label", xf(12.5) - 0.6, 3.55, xf(14) - xf(12.5) + 1.2, 0.3, "reading · not wrong", 16, DB, align="ctr")]
    for key, y, t_end, lab in (("A", 5.0, 15, "1 h"), ("B", 5.58, 21, "7 h")):
        out += [shape(f"s12 bar {key}", xf(14), y, xf(t_end) - xf(14), 0.3, "rect", None, BOOK, 1.5),
                shape(f"s12 book {key}", xf(14) + 0.06, y + 0.07, 0.34, 0.16, "rect", BOOK, "A0521F", 0.75),
                box(f"s12 label {key}", 0.3, y - 0.08, xf(14) - 0.5, 0.45,
                    [[run(lab, 22, INK, True), run("  on the table", 14, MUTED)]], align="r")]
    out += [d.highlight("s12 focus", xf(14) - 0.1, 5.48, xf(21) - xf(14) + 0.2, 0.5, lw=4.5),
            T("s12 takeaway", 0.5, 6.5, 12.333, 0.45, "The state of the home between two tasks has value.", 22, INK,
              True, "ctr")]
    return out


def s14():
    return [T("s14 task", 0.6, 2.9, 5.9, 0.8, "Task benefit", 36, INK, True, "ctr"),
            line("s14 rule", CX, 2.85, CX, 3.85, RULE, 1.0, tail=None),
            T("s14 state", 6.85, 2.9, 5.9, 0.8, "Household state", 36, DB, True, "ctr"),
            T("s14 line1", 0.5, 4.6, 12.333, 0.4, "one decision · two values", 22, INK, align="ctr"),
            T("s14 line2", 0.5, 5.15, 12.333, 0.4, "compared as a pair, never summed", 22, INK, True, "ctr")]


# ------------------------------------------------------------------ Part 2
def eq_patel(y1, y2):
    """Patel's two lines, Morph-paired between 2.1 and 2.2 (same names)."""
    return [
        box("!!eq1 a", 0.8, y1, 4.1, 0.6, [eq([("V", ""), ("goal", "sub"), ("(ξ) = Σ", "")], 26)], align="r"),
        box("!!eq1 b", 4.98, y1 + 0.02, 1.3, 0.6, [eq([("g", ""), ("t", "sub"), ("∈G", ""), ("c", "sub")], 19, DB)],
            align="l"),
        box("!!eq1 c", 6.5, y1, 3.3, 0.6,
            [eq([("v(g", ""), ("t", "sub"), (", s", ""), ("t", "sub"), (", h", ""), ("t", "sub"), (")", "")], 26)],
            align="l"),
        box("!!eq2", 0.8, y2, 8.9, 0.6,
            [eq([("π", ""), ("r", "sub"), (" = argmax E[ΔV", ""), ("goal", "sub"), (" − ΔC]", "")], 26)], align="ctr"),
    ]


def s21():
    y1, y2 = 2.25, 3.25
    out = eq_patel(y1, y2)
    out += [T("!!eq1 note", 9.95, y1 + 0.02, 3.2, 0.6, "sums over completed goals only", 16, MUTED),
            T("!!eq2 note", 9.95, y2 + 0.02, 3.2, 0.6, "Δ = with robot − without robot", 16, MUTED),
            d.highlight("!!eq focus", 4.88, y1 - 0.1, 1.5, 0.78, lw=4.5),
            rule("s21 sep", 1.0, 12.33, 4.45)]
    legend = [("ξ", "a household trajectory"), ("s", "t", "the scene"), ("h", "t", "the human's hidden state"),
              ("ΔC", "extra human actions")]
    pos = [(1.3, 4.75), (7.0, 4.75), (1.3, 5.35), (7.0, 5.35)]
    for k, (item, (x, y)) in enumerate(zip(legend, pos)):
        if len(item) == 3:
            runs = eq([(item[0], ""), (item[1], "sub")], 18, INK, True) + [run("   " + item[2], 16, MUTED)]
        else:
            runs = [run(item[0], 18, INK, True), run("   " + item[1], 16, MUTED)]
        out.append(box(f"s21 legend {k}", x, y, 5.6, 0.4, [runs], align="l"))
    return out


def s22():
    y1, y2 = 1.95, 2.65
    out = eq_patel(y1, y2)
    out += [T("!!eq1 note", 9.95, y1 + 0.02, 3.2, 0.6, "sums over completed goals only", 16, MUTED),
            T("s22 constant", 0.5, 3.5, 12.333, 0.45, "between two completions, V_goal is constant", 20, DB, True,
              "ctr")]
    x1, x2, ay = 1.3, 12.2, 5.35
    done = [3.0, 6.5, 10.0]
    out.append(line("s22 axis", x1, ay, x2, ay, MUTED, 1.5, tail=None))
    for k, x in enumerate(done):
        out += [line(f"s22 done tick {k}", x, ay - 0.1, x, ay + 0.1, INK, 1.5, tail=None),
                T(f"s22 done label {k}", x - 0.6, ay + 0.12, 1.2, 0.28, "goal done", 14, MUTED, align="ctr")]
    levels = [4.95, 4.7, 4.45, 4.2]
    xs = [x1] + done + [x2]
    for k in range(4):
        out.append(line(f"s22 step flat {k}", xs[k], levels[k], xs[k + 1], levels[k], DB, 2.25, tail=None))
        if k < 3:
            out.append(line(f"s22 step up {k}", xs[k + 1], levels[k], xs[k + 1], levels[k + 1], DB, 2.25, tail=None))
    out += [box("s22 vlabel", 0.2, 4.7, 1.0, 0.35, [eq([("V", ""), ("goal", "sub")], 16, DB)], align="r"),
            d.highlight("!!eq focus", 6.4, 4.5, 3.7, 0.4, lw=4.5),
            T("s22 three", 0.5, 5.95, 12.333, 0.4, "how long misplaced   ·   which household   ·   during which activity",
              18, INK, align="ctr"),
            T("s22 not", 0.5, 6.4, 12.333, 0.45, "→ not scored", 22, INK, True, "ctr")]
    return out


def s23():
    return b1.s3() + [d.highlight("s23 focus", 2.2, 3.9, 8.95, 0.78, lw=4.5)]


def s24():
    out = [T("s24 type", 0.5, 2.0, 12.333, 0.5, "Type 2 · problem variation + proposed approach", 24, PART["problem"][0],
             True, "ctr")]
    rows = [("Limitation", 3.05, [("task-driven assistance overlooks valuable maintenance, ", False),
                                  ("even with perfect task prediction", True)]),
            ("Hypothesis", 4.45, [("explicit state-aware reasoning improves the trade-off ", False),
                                  ("where task benefit and maintenance diverge", True)])]
    for lab, y, parts in rows:
        out += [T(f"s24 {lab} label", 0.9, y, 2.6, 0.4, lab, 20, INK, True),
                box(f"s24 {lab}", 3.7, y, 9.0, 0.9, [[run(t_, 20, INK, b_) for t_, b_ in parts]], align="l")]
    return out


# ------------------------------------------------------------------ Part 3
def s31():
    rows = [("GAP", "Patel & Chernova 2026", "passive logs → routine → candidates → act"),
            ("SLaTe-PRO", "Patel et al. 2023", None),
            ("Anticipatory", "Dhakal, Stein 2023–2026", "expected future task cost"),
            ("Non-intrusive", "Zhang et al. 2026", "never interrupt · a hard constraint")]
    out = []
    for k, (name, cite, chain) in enumerate(rows):
        y = 2.3 + 0.9 * k
        out += [T(f"s31 r{k} name", 0.6, y, 3.2, 0.45, name, 20, INK, True),
                T(f"s31 r{k} cite", 3.9, y + 0.05, 2.5, 0.4, cite, 16, MUTED)]
        if chain:
            out.append(T(f"s31 r{k} chain", 6.5, y + 0.03, 6.6, 0.45, chain, 18))
        else:
            out += [T(f"s31 r{k} chain", 6.5, y + 0.03, 3.1, 0.45, "+ ask · chosen by", 18, align="r"),
                    T(f"s31 r{k} entropy", 9.75, y + 0.03, 1.6, 0.45, "entropy", 18, DG, True),
                    d.highlight("s31 focus", 9.6, y - 0.1, 1.75, 0.65, lw=4.5)]
    return out


def grid(prefix, cols, header, rows, y0, rh, first_dark=None, size=16):
    """Rule-separated text grid. cols: [(x, w)], header: [str], rows: [[cell runs or str]]."""
    out = []
    for k, (x, w) in enumerate(cols):
        if header[k]:
            out.append(T(f"{prefix} h{k}", x, y0, w, 0.3, header[k], 14, MUTED, True))
    out.append(rule(f"{prefix} rule h", cols[0][0], cols[-1][0] + cols[-1][1], y0 + 0.36))
    for i, row in enumerate(rows):
        y = y0 + 0.5 + i * rh
        for k, ((x, w), cell) in enumerate(zip(cols, row)):
            if isinstance(cell, str):
                out.append(T(f"{prefix} r{i}c{k}", x, y, w, rh - 0.1, cell, size, INK))
            else:
                out.append(box(f"{prefix} r{i}c{k}", x, y, w, rh - 0.1, cell, align="l"))
        if i < len(rows) - 1:
            out.append(rule(f"{prefix} rule {i}", cols[0][0], cols[-1][0] + cols[-1][1], y + rh - 0.08))
    return out


def s32():
    cols = [(0.5, 2.4), (3.0, 3.1), (6.35, 2.4), (8.85, 4.1)]

    def name(t, sym, color):
        return [[run(t, 18, color, True)], sym]

    rows = [
        [name("Patel needs", eq([("g", ""), ("t+1", "sub"), (", ℓ", ""), ("t", "sub")], 16, MUTED), INK),
         "next task, its time, object location", "the scene · the routine", "look · learn from logs"],
        [name("we add · WHEN", eq([("z", ""), ("t", "sub")], 16, MUTED), DG),
         "reading paused or finished?", "intention", "invisible · waiting costs hours · ask"],
        [name("we add · WHERE", eq([("Θ", ""), ("θ", "sub")], 16, MUTED), DG),
         "accepted resting place", "preference", "rarely demonstrated · ask once"],
        [name("we add · care", eq([("θ", "")], 16, MUTED), DG),
         "does it bother them?", "preference strength", "no trace in trajectories · ask"],
    ]
    out = grid("s32", cols, ["", "what", "where it lives", "how to get it"], rows, 2.0, 0.95)
    out += [d.highlight("s32 focus", 6.25, 3.4, 2.55, 2.75, lw=4.5),
            T("s32 takeaway", 0.5, 6.5, 12.333, 0.45, "Scene facts can be seen. Mental facts must be asked.", 22, INK,
              True, "ctr")]
    return out


def s33():
    x1, x2 = 2.8, 12.3
    xf = lambda t: x1 + (t - 13) * (x2 - x1) / 4  # noqa: E731
    out = [T("s33 routine", 0.5, 1.95, 12.333, 0.4, 'routine: "usually 14:00–15:00"   ·   today?', 18, INK, align="ctr")]
    end = 15.33
    for key, ay, lab, color in (("A", 3.75, "Patel scoring", INK), ("B", 5.45, "our scoring", DG)):
        out += [T(f"s33 {key} name", 0.4, ay - 0.2, 2.3, 0.4, lab, 16, color, True)]
        out += tick_axis(f"s33 {key}", x1, x2, ay, range(13, 18), xf, dy=0.1 if key == "A" else 0.36)
        out += [shape(f"s33 {key} reading", xf(14), ay - 0.42, xf(15) - xf(14), 0.28, "rect", None, DB, 1.5),
                shape(f"s33 {key} reading tail", xf(15), ay - 0.42, xf(16) - xf(15), 0.28, "rect", None, DB, 1.5,
                      dash="sysDash"),
                T(f"s33 {key} reading label", xf(14), ay - 0.75, 1.5, 0.3, "reading", 14, DB),
                line(f"s33 {key} end", xf(end), ay - 0.55, xf(end), ay + (0.08 if key == "A" else 0.3), INK, 1.5, tail=None),
                T(f"s33 {key} end label", xf(end) + 0.08, ay - 0.72, 1.4, 0.3, "actual end", 14, INK)]
    # A: one wrong guess, corrected by the user
    gx = xf(14.67)
    out += [d.cross("s33 A cross", gx - 0.13, 3.75 - 1.32, 0.26),
            T("s33 A text", gx + 0.25, 3.75 - 1.38, 6.0, 0.4, "guess wrong → user corrects · one error", 16, INK)]
    # B: two penalty zones, per hour (below the axis; tick labels moved further down)
    ay = 5.45
    out += [shape("s33 B early", xf(14), ay + 0.04, xf(end) - xf(14), 0.22, "rect", ZONE, None),
            shape("s33 B late", xf(end), ay + 0.04, xf(17) - xf(end), 0.22, "rect", ZONE, None),
            box("s33 B early label", xf(14), ay + 0.62, xf(end) - xf(14), 0.6,
                [[run("too early:", 16, INK, True)], [run("search + interruption", 16, INK)]]),
            box("s33 B late label", xf(end), ay + 0.62, xf(17) - xf(end), 0.6,
                [[run("too late:", 16, INK, True)], [run("state value lost, per hour", 16, INK)]]),
            d.highlight("s33 focus", xf(14) - 0.1, ay - 0.1, xf(17) - xf(14) + 0.2, 0.45, lw=4.5),
            T("s33 takeaway", 0.5, 6.75, 12.333, 0.45, "Same randomness, higher price: both directions, per hour.", 20,
              INK, True, "ctr")]
    return out


def s34():
    px, F = b1.PANEL_X[0], b1.F
    out = b1.furniture(0)
    out += [T("s34 label shelf", px + 0.0, F + 0.05, 1.25, 0.28, "shelf", 14, MUTED, align="ctr"),
            T("s34 label table", px + 1.7, F + 0.05, 1.0, 0.28, "table", 14, MUTED, align="ctr"),
            T("s34 label sideboard", px + 2.86, F + 0.05, 1.2, 0.28, "sideboard", 14, MUTED, align="ctr")]
    bx, by, bw, bh = b1.book_at(0, "table")
    out.append(shape("s34 book", bx + 0.35, by, bw, bh, "rect", BOOK, "A0521F", 0.75))
    gx = px + 1.5
    out += [shape("s34 glasses L", gx, by - 0.02, 0.14, 0.12, "ellipse", None, "4D4D4D", 1.25),
            shape("s34 glasses R", gx + 0.17, by - 0.02, 0.14, 0.12, "ellipse", None, "4D4D4D", 1.25),
            line("s34 glasses bridge", gx + 0.14, by + 0.04, gx + 0.17, by + 0.04, "4D4D4D", 1.25, tail=None)]
    out += [T("s34 q glasses", gx - 0.25, F - 2.3, 0.8, 0.5, "?", 28, DG, True, "ctr"),
            T("s34 n glasses", gx - 0.45, F - 1.6, 1.2, 0.3, "glasses", 14, MUTED, align="ctr"),
            T("s34 q book", bx + 0.13, F - 2.3, 0.8, 0.5, "?", 28, DG, True, "ctr"),
            T("s34 n book", bx - 0.07, F - 1.6, 1.2, 0.3, "book", 14, MUTED, align="ctr"),
            d.highlight("s34 focus", bx + 0.15, F - 2.37, 0.76, 0.6, lw=4.5)]
    # aligned 2 x 2 on the right
    lx, c1, c2, cw = 5.4, 7.6, 10.3, 2.3
    out += [T("s34 h glasses", c1, 2.2, cw, 0.4, "glasses", 20, INK, True, "ctr"),
            T("s34 h book", c2, 2.2, cw, 0.4, "book", 20, INK, True, "ctr"),
            T("s34 r1", lx, 2.9, 2.1, 0.4, "finished →", 18, INK),
            T("s34 r1 g", c1, 2.9, cw, 0.4, "stay", 18, INK, align="ctr"),
            T("s34 r1 b", c2, 2.9, cw, 0.4, "→ shelf", 18, DG, True, "ctr"),
            T("s34 r2", lx, 3.5, 2.1, 0.4, "paused →", 18, INK),
            T("s34 r2 g", c1, 3.5, cw, 0.4, "stay", 18, INK, align="ctr"),
            T("s34 r2 b", c2, 3.5, cw, 0.4, "stay", 18, INK, align="ctr"),
            rule("s34 rule", lx, c2 + cw, 4.1),
            T("s34 r3", lx, 4.3, 2.1, 0.4, "entropy", 18, MUTED),
            T("s34 r3 g", c1, 4.3, cw, 0.4, "1 bit", 18, INK, align="ctr"),
            T("s34 r3 b", c2, 4.3, cw, 0.4, "1 bit", 18, INK, align="ctr"),
            T("s34 r4", lx, 4.95, 2.1, 0.5, "VOI", 18, MUTED),
            T("s34 r4 g", c1, 4.85, cw, 0.6, "0", 32, DG, True, "ctr"),
            T("s34 r4 b", c2, 4.85, cw, 0.6, "> 0", 32, DG, True, "ctr"),
            box("s34 takeaway", 0.5, 6.2, 12.333, 0.85,
                [[run("Watching cannot tell paused from finished. One question can.", 20, INK, True)],
                 [run("But asking interrupts.", 20, INK, True)]])]
    return out


def ours_row(y):
    return [T("!!c ours", 0.6, y, 2.0, 0.5, "Ours", 20, DG, True),
            box("!!c ours f", 2.7, y + 0.02, 7.3, 0.5,
                [eq([("ASK q  iff  E", ""), ("ans", "sub"), ("[J(a*(ans))] − J(a*)  >  c", ""), ("ask", "sub")], 18)],
                align="l")]


def s35():
    y1, y2 = 2.05, 2.95
    out = [T("!!c slate", 0.6, y1, 2.0, 0.5, "SLaTe-PRO", 20, INK, True),
           box("!!c slate f", 2.7, y1 + 0.02, 7.3, 0.5,
               [eq([("q* = argmax", ""), ("q", "sub"), ("  H[P(ℓ)] − E", ""), ("ans", "sub"), (" H[P(ℓ | ans)]", "")],
                   18)], align="l"),
           box("!!c slate n", 10.1, y1 - 0.02, 3.1, 0.6, [[run("uncertainty about", 16, MUTED)], [run("WHERE things go", 16, MUTED)]], align="l")]
    out += ours_row(y2)
    out += [T("!!c ours n1", 10.1, y2 - 0.02, 3.1, 0.4, "asks about", 16, MUTED),
            box("!!c ours n2", 10.15, y2 + 0.3, 1.8, 0.45, [eq([("z", ""), ("t", "sub"), (" or θ", "")], 18, DG, True)],
                align="l"),
            box("!!c ours n3", 10.1, y2 + 0.78, 3.1, 0.4, [[run("a* ∈ {WAIT, MOVE}", 16, MUTED)]], align="l"),
            d.highlight("!!c focus", 10.02, y2 + 0.2, 1.75, 0.56, lw=4.5),
            rule("s35 sep", 1.0, 12.33, 4.3),
            box("s35 J", 0.5, 4.45, 12.333, 0.4,
                [eq([("J = the pair ( E[ΔV", ""), ("goal", "sub"), (" − ΔC] , E[ΔV", ""), ("state", "sub"),
                     ("] )   ·   c", ""), ("ask", "sub"), (" = one interruption", "")], 16, MUTED)]),
            T("s35 J2", 0.5, 4.83, 12.333, 0.35, "how the pair is compared: deferred policy rule", 16, MUTED, align="ctr"),
            box("s35 rule words", 0.5, 5.4, 12.333, 0.9,
                [[run("Ask iff the answer can flip WAIT / MOVE", 20, INK, True)],
                 [run("and the state-hours or search cost at stake exceed one interruption.", 20, INK, True)]]),
            T("s35 delta", 0.5, 6.6, 12.333, 0.4,
              "asking: SLaTe-PRO · VOI: Howard 1966 · our delta: the variable and the yardstick", 16, MUTED,
              align="ctr")]
    return out


def s35b():
    out = ours_row(1.95)
    out += [T("s35b kinds", 0.5, 2.75, 12.333, 0.45, "one-time   ·   recurring, rationed   ·   timing", 20, DG, True,
              "ctr")]
    x1, x2, ay = 1.0, 12.3, 5.0
    dw = (x2 - x1) / 7
    out.append(line("s35b axis", x1, ay, x2, ay, MUTED, 1.5, tail=None))
    widths = [0.6, 0.8, 0.5, 0.7, 0.9, 0.45, 0.7]
    for k in range(7):
        dx = x1 + k * dw
        out += [line(f"s35b day tick {k}", dx, ay - 0.08, dx, ay + 0.08, MUTED, 1.0, tail=None),
                T(f"s35b day label {k}", dx, ay + 0.12, dw, 0.3, f"Day {k + 1}", 14, MUTED, align="ctr")]
        if k == 5:
            out += [shape(f"s35b read {k}a", dx + 0.25, ay - 0.42, 0.45, 0.28, "rect", None, DB, 1.25),
                    shape(f"s35b read {k}b", dx + 0.95, ay - 0.42, 0.45, 0.28, "rect", None, DB, 1.25)]
        else:
            out.append(shape(f"s35b read {k}", dx + 0.3, ay - 0.42, widths[k], 0.28, "rect", None, DB, 1.25))
    out.append(line("s35b day end", x2, ay - 0.08, x2, ay + 0.08, MUTED, 1.0, tail=None))
    d4 = x1 + 3 * dw
    out += [line("s35b task", d4 + 1.35, ay - 0.55, d4 + 1.35, ay + 0.08, INK, 1.5, tail=None),
            T("s35b task label", d4 + 1.0, ay + 0.42, 1.3, 0.3, "task 18:00", 14, INK, align="ctr")]
    asks = [(x1 + 0.08, [("WHERE Θ · care θ · once", "")], 0.9, 3.4, ay - 1.45),
            (d4 + 1.05, [("WHEN z", ""), ("t", "sub"), (" · only when stakes are high", "")], 4.75, 5.0, ay - 1.45),
            (x1 + 5 * dw + 0.78, [("at a transition", "")], x1 + 5 * dw + 1.0, 2.4, ay - 1.0)]
    for k, (ax, lab, lx, lw_, ly) in enumerate(asks):
        out += [shape(f"s35b ask {k}", ax - 0.12, ay - 0.95, 0.24, 0.24, "triangle", DG, None),
                line(f"s35b ask stem {k}", ax, ay - 0.71, ax, ay - 0.45, DG, 1.5, tail=None),
                box(f"s35b ask label {k}", lx, ly, lw_, 0.4, [eq(lab, 16, DG, True)], align="l")]
    out.append(d.highlight("!!c focus", d4 + 0.7, ay - 1.1, 0.7, 0.55, lw=4.5))
    return out


def s36():
    rows = [("question value comes from state value", " → a direct continuation of Idea 01"),
            ("never ask = GAP + maintenance candidates", " → the first baseline is a special case"),
            ("preferences come from the resident, not our model", " → no circularity"),
            ("perceive-then-decide ties?", " → this layer is unnecessary: a test we can lose")]
    out = []
    for k, (lead, rest) in enumerate(rows):
        y = 2.4 + 0.95 * k
        out.append(box(f"s36 r{k}", 0.7, y, 12.1, 0.5, [[run(lead, 18, INK, True), run(rest, 18, INK)]], align="l"))
    out.append(d.highlight("s36 focus", 0.5, 2.4 + 0.95 * 3 - 0.12, 12.4, 0.65, lw=4.5))
    return out


def s37():
    cols = [(0.5, 2.9), (3.5, 4.3), (8.0, 4.9)]
    rows = [
        ["never ask", "passive GAP + maintenance candidates", "cannot tell paused from finished · slow WHERE"],
        ["ask by entropy", "SLaTe-PRO", "interrupts for answers that change nothing · asks ℓ, not z"],
        ["always ask", "every uncertainty", "interruption explodes"],
        ["timer", "wait N min after the last touch", "too early or too late"],
        [[[run("decision-value asking", 18, DG, True)]],
         [[run("ask only when the answer flips WAIT/MOVE and stakes > c", 16, INK), run("ask", 16, INK, base=-25)]],
         [[run("more state value · less search · same or fewer questions", 16, INK)]]],
    ]
    rows = [[[[run(c, 18, INK, True)]] if k == 0 and isinstance(c, str) else c for k, c in enumerate(r)] for r in rows]
    out = grid("s37", cols, ["method", "does", "expected"], rows, 1.95, 0.8)
    y_last = 1.95 + 0.5 + 4 * 0.8
    out.append(d.highlight("s37 focus", 0.4, y_last - 0.1, 12.5, 0.8, lw=4.5))
    return out


# ------------------------------------------------------------------ registry
REG1 = "weeks/W13_2026-12-21_refining-research-claims/slides/2026-12-19_source-register-idea01.md"
REG12 = "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register.md"
REG12R = "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register-redesign.md"
FILL = "weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-20_research_idea02-approach-logic.md"
CKPT = "weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md"
LIT = ["declared prior"]
B1 = b1.SL
# key: (title, module heading, tag, part, builder, manifest fields)
SL = {
    "L1": ("One Idea, One Line of Argument", "Logic Line", None, "logic", lambda: logic("problem"), dict(
        role="recap", visual="map", beat="logic", focal_points=1,
        message="One idea runs from problem to claim to approach to next steps")),
    "1.1": ("1. What Existing Work Considers", "Existing Work", None, "problem", s11, dict(
        role="comparison", visual="comparison", beat="existing", focal_points=0, claim_status="verified",
        info_source=LIT, evidence=[REG1 + " P-1, D-1, D-2", REG12R + " (tidying lines)"],
        message="Patel scores completed goals, Stein cuts future task cost, tidying lines learn placement once")),
    "1.2": ("1. What They Do Not Consider", "The Gap", "proposed", "problem", s12, dict(
        role="mechanism", visual="temporal", beat="gap", focal_points=1, claim_status="hypothesis", info_source=LIT,
        evidence=[FILL + " §1a"],
        message="The state of the home between two tasks has value that accumulates over time, per household and per activity")),
    "2a": ("1. The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", "problem", lambda: b1.s2("a"),
           dict(B1["2a"][4], beat="example")),
    "2b": ("1. The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", "problem", lambda: b1.s2("b"),
           dict(B1["2b"][4], beat="example")),
    "2c": ("1. The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", "problem", lambda: b1.s2("c"),
           dict(B1["2c"][4], beat="example")),
    "2d": ("1. The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", "problem", lambda: b1.s2("d"),
           dict(B1["2d"][4], beat="example")),
    "1.4": ("1. What We Want to Design", "Design Goal", None, "problem", s14, dict(
        role="section", visual="statement", beat="design-goal", focal_points=1,
        message="One decision weighs task benefit and household state as a pair, never a sum")),
    "2.1": ("2. The Reference Formulation", "Robots That Take Initiative · Patel & Chernova 2026", None, "problem", s21,
            dict(role="mechanism", visual="statement", beat="reference", focal_points=1, claim_status="verified",
                 info_source=LIT, evidence=[REG1 + " P-1 (Eq. 2, 5-6, §III-A3)"],
                 message="Patel's objective sums value over completed goals and compares against the no-robot trajectory")),
    "2.2": ("2. What It Does Not Score", "The Gap, in Their Terms", None, "problem", s22, dict(
        role="mechanism", visual="temporal", beat="ref-gap", focal_points=1, claim_status="interpretation",
        info_source=LIT, evidence=[REG1 + " P-1 (Eq. 2)", FILL + " §1a"],
        message="Between two completions V_goal is constant, so duration, household and activity are not scored")),
    "2.3": ("2. Our Key Change: Add State Value", "What We Do · only the value term changes", "proposed", "problem", s23,
            dict(B1["3"][4], beat="change")),
    "2.4": ("2. Our Claim", "Type of Claim", "hypothesis", "problem", s24, dict(
        role="science", visual="statement", beat="claim", focal_points=0, claim_status="hypothesis",
        message="Type 2: task-driven assistance overlooks maintenance even with perfect prediction, and state-aware reasoning helps where the two diverge",
        evidence=[FILL + " §1a", CKPT])),
    "L2": ("One Idea, One Line of Argument", "Logic Line", None, "logic", lambda: logic("approach"), dict(
        role="recap", visual="map", beat="logic", focal_points=1,
        message="Idea 02 is not a second claim but the way Idea 01 decides")),
    "3.1": ("3. Existing Approaches", "Existing Approaches", None, "approach", s31, dict(
        role="comparison", visual="flow", beat="approaches", focal_points=1, claim_status="verified", info_source=LIT,
        evidence=[REG12 + " L1-2, L1-3, L3-1", REG1 + " D-1, D-2"],
        message="GAP acts from passive logs, SLaTe-PRO asks by entropy, anticipation uses future cost, Line 3 never interrupts")),
    "3.2": ("3. What They Miss", "The hidden quantities moved into the human's head", "proposed", "approach", s32, dict(
        role="mechanism", visual="comparison", beat="missing", focal_points=1, claim_status="interpretation",
        info_source=LIT, evidence=[FILL + " §1b table", REG12 + " L1-3 (Fig. 1 fully observed)"],
        message="The quantities our extension needs live in the human's head, not in the scene")),
    "3.3": ("3. Why Routine Is Not Enough", "Why they fail · randomness got expensive", "illustrative", "approach", s33,
            dict(role="mechanism", visual="temporal", beat="fail-random", focal_points=1, claim_status="interpretation",
                 info_source=LIT, evidence=[FILL + " §1b", REG12 + " L1-3 (§IV-A1 closed-loop user)"],
                 message="Routine predicts usually rather than today, and our scoring penalises early and late per hour")),
    "3.4": ("3. Same Entropy, Different Value", "Why they fail · the book and the glasses", "illustrative", "approach",
            s34, dict(role="comparison", visual="spatial", beat="fail-example", focal_points=1,
                      claim_status="interpretation", info_source=LIT, evidence=[FILL + " §1b example"],
                      message="Book and glasses share one bit of entropy but only the book's answer changes the decision")),
    "3.5": ("3. Our Approach: Decision-Value Asking", "What We Propose", "proposed", "approach", s35, dict(
        role="mechanism", visual="comparison", beat="approach", focal_points=1, claim_status="hypothesis",
        info_source=LIT, evidence=[FILL + " §1b", REG12 + " L1-2 (§5.2 queries)", REG12 + " R-6 (Howard 1966)"],
        message="Ask about z or θ when the answer flips WAIT/MOVE and the stake exceeds one interruption")),
    "3.5b": ("3. Our Approach: Decision-Value Asking", "What We Propose", "proposed", "approach", s35b, dict(
        role="morph", visual="build", beat="approach", focal_points=1, claim_status="hypothesis", info_source=LIT,
        evidence=[FILL + " §1b"],
        message="One-time questions are asked once, recurring WHEN questions are rationed, timing follows transitions")),
    "3.6": ("3. Why This Approach", "Why it fits Idea 01", "proposed", "approach", s36, dict(
        role="science", visual="statement", beat="why", focal_points=1, claim_status="hypothesis",
        message="The approach continues Idea 01, contains the first baseline, avoids circularity and can lose a test",
        evidence=[FILL + " §1b"])),
    "3.7": ("3. Why Existing Methods Should Lose", "Expected Outcome", "hypothesis · not tested", "approach", s37, dict(
        role="limitations", visual="comparison", beat="lose", focal_points=1, claim_status="hypothesis", info_source=LIT,
        evidence=[FILL + " §1b table"],
        message="Against never-ask, entropy, always-ask and timer, decision-value asking should gain state value at equal or fewer questions")),
    "L3": ("One Idea, One Line of Argument", "Next", None, "logic", lambda: logic("next"), dict(
        role="next", visual="map", beat="next", focal_points=1,
        message="Three questions: commit, which paper, which policy rule")),
}
ORDER = ["cover", "L1", "1.1", "1.2", "2a", "2b", "2c", "2d", "1.4", "2.1", "2.2", "2.3", "2.4", "L2",
         "3.1", "3.2", "3.3", "3.4", "3.5", "3.5b", "3.6", "3.7", "L3"]
BEATS = ["logic", "existing", "gap", "example", "design-goal", "reference", "ref-gap", "change", "claim", "approaches",
         "missing", "fail-random", "fail-example", "approach", "why", "lose", "next"]
KEY = {"example", "change", "claim", "missing", "fail-example", "approach"}
BUDGET = {"logic": 3, "example": 4, "approach": 2}
LENS = {
    "2": {"verdict": "PASS", "note": "Equations verified against arXiv PDF text (Idea 01 register P-1, D-1, D-2; W12 "
                                     "register L1-2, L1-3, L3-1). Renamed symbols stated in notes. Every unproven "
                                     "slide carries a visible tag (illustrative / proposed / hypothesis)."},
    "3": {"verdict": "NA", "note": "No planning world, simulation or experimental result is shown."},
    "7": {"verdict": "PASS", "note": "Slide 13 states one Type 2 claim against Patel & Chernova 2026; slides 19-22 "
                                     "state the approach hypothesis with its baselines (slide 22)."},
    "8": {"verdict": "PASS", "note": "Mechanism in one sentence (same goals, different state occupancy; mental facts "
                                     "must be asked). Slide 22 is the limitations slide: the hypothesis against four "
                                     "opponents, tagged not tested; slide 21 names the losable test. Strongest "
                                     "alternatives for Idea 01 remain in the notes of slides 12-13."},
}


def notes_for(key):
    if key in ("2a", "2b", "2c", "2d"):
        return b1.notes_for(key)
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "notes.md").read_text(), flags=re.M)
    table = {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}
    if key == "2.3":
        return table["2.3"] + "\n\n" + b1.notes_for("3")
    return table[key]


def manifest(keys, scope):
    rows = []
    for n, k in enumerate(keys, 1):
        if k == "cover":
            rows.append({"number": n, "key": k, "role": "cover", "visual": "statement", "focal_points": 1,
                         "message": "One idea, from problem to approach"})
            continue
        title, head, tag, part, _, f = SL[k]
        f = dict(f)
        if "build_of" in f or k == "3.5b":
            base = "2a" if k.startswith("2") else "3.5"
            f["build_of"] = keys.index(base) + 1
        rows.append({"number": n, "key": k, "title": title, "module": head, "session": part,
                     "session_color": PART[part][0], **f})
    return {"deck": f"{STEM}.pptx" if scope == "deck" else f"{STEM} - samples.pptx", "scope": scope,
            "status": "Deck draft for Ruby's review. Content authority: fill-in v2.1 (APPROVED logic skeleton) and the "
                      "Idea 01 module (framing frozen 2026-12-19). Scientific claims PROPOSED. Gates A-E run autonomously "
                      "on Ruby's 2026-12-20 authorisation.",
            "notes": ["Slides 6-8 are Morph control states of slide 5 (Idea 01 spec); slide 20 builds on 19.",
                      "Slides 2, 14 and 23 are one logic-line map whose red outline moves (W09 map + highlight).",
                      "info_source 'declared prior' = the cited paper's formalism or an authored illustrative example."],
            "narrative": {"main_slide_budget": 23,
                          "beats": [dict(id=b, slide_budget=BUDGET.get(b, 1), **({"key": True} if b in KEY else {}))
                                    for b in BEATS]},
            "mentor_lens": LENS, "slides": rows}


def build(keys, out, man_out, scope):
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "w", PPTX, PY)
        canv = [k for k in keys if k != "cover"]
        mapping, after = {}, "slide3.xml"
        for i, k in enumerate(canv):
            mapping[k] = "slide3.xml" if i == 0 else deck.duplicate("slide3.xml", after)
            after = mapping[k]
        deck.order((["slide1.xml"] if "cover" in keys else []) + [mapping[k] for k in canv])
        if "cover" in keys:
            fill_cover(deck, "slide1.xml")
            deck.add_notes("slide1.xml", notes_for("cover"))
        for k in canv:
            title, head, tag, part, builder, _ = SL[k]
            pastel, dark = PART[part]
            p = mapping[k]
            set_title(deck, p, title, pastel)
            deck.add_shapes(p, [module(head, dark, tag)] + builder())
            deck.add_notes(p, notes_for(k))
        deck.save(out)
    man_out.write_text(json.dumps(manifest(keys, scope), indent=1, ensure_ascii=False) + "\n")
    return out


def main():
    if "--samples" in sys.argv:
        sd = SLIDES / "samples_w13"
        sd.mkdir(exist_ok=True)
        print(build(["L1", "1.2", "3.4"], sd / f"{STEM} - samples.pptx", sd / f"{STEM} - samples-manifest.json",
                    "sample"))
    else:
        print(build(ORDER, SLIDES / f"{STEM}.pptx", SLIDES / f"{STEM}-manifest.json", "deck"))


if __name__ == "__main__":
    main()
