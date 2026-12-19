"""W13 Idea 01 module: 4 logical / 7 physical slides (slide 2 = base + 3 Morph control states).

Content authority: weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_spec_idea01-slides-v1.md (v1.0)
and the adjacent research checkpoint. Visual language: W12 redesign (title + module heading, text on background) plus
a Ruby-approved native book schematic. Template editing with ruby-research-slides v0.3.1 draw.py; no python-pptx.

    .claude/skills/pptx/.venv/bin/python "weeks/W13_2026-12-21_refining-research-claims/slides/build_idea01/build_idea01.py" [--samples]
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
import draw as d  # noqa: E402
from draw import text, shape, line  # noqa: E402

STEM = "20261221 - Homeostasis 13.0 - ZJR - Idea01"
INK, MUTED, RULE = d.INK, d.MUTED, "B9B3A6"
PASTEL, DARK = d.SESSION["blue"], d.DARK["blue"]
BOOK, WOOD, FURN, SHELFBOOK = "E07B39", "8C8474", "6B6B6B", "CFC8BA"
BG = "EBE8DF"
CX = 13.333 / 2


# ------------------------------------------------------------------ runs with baselines (editable maths)
def run(t, size, color=INK, bold=False, base=0, scale=1.0, strike=False):
    """One DrawingML run. base: baseline offset in % (sub -25, sup +30). scale: explicit size factor."""
    sz = int(round(size * scale * 100))
    a = (' b="1"' if bold else "") + (' strike="sngStrike"' if strike else "") + \
        (f' baseline="{int(base * 1000)}"' if base else "")
    return (f'<a:r><a:rPr lang="en-US" sz="{sz}"{a} dirty="0"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="Consolas"/><a:cs typeface="Consolas"/></a:rPr><a:t>{d.esc(t)}</a:t></a:r>')


def box(name, x, y, w, h, paras, align="ctr", anchor="t"):
    """Transparent text box from pre-built paragraphs (each a list of run XML strings)."""
    ps = "".join(f'<a:p><a:pPr algn="{align}"/>{"".join(p)}</a:p>' for p in paras)
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(d._ids)}" name="{d.esc(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/>'
            f'</p:nvSpPr><p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>'
            f'</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}">'
            f'<a:noAutofit/></a:bodyPr><a:lstStyle/>{ps}</p:txBody></p:sp>')


def eq(spec, size, color=INK, bold=False):
    """Maths mini-language: list of (text, kind) with kind in '', 'sub', 'sup', 'subsub'."""
    out = []
    for t, k in spec:
        if k == "sub":
            out.append(run(t, size, color, bold, base=-25))
        elif k == "sup":
            out.append(run(t, size, color, bold, base=30))
        elif k == "subsub":
            out.append(run(t, size, color, bold, base=-40, scale=0.75))
        else:
            out.append(run(t, size, color, bold))
    return out


def veil(name, x, y, w, h, alpha=72):
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(d._ids)}" name="{d.esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{d._xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill>'
            f'<a:srgbClr val="{BG}"><a:alpha val="{alpha * 1000}"/></a:srgbClr></a:solidFill><a:ln><a:noFill/></a:ln>'
            f'</p:spPr></p:sp>')


def brace(name, x, y, w, h, color=MUTED, lw=1.5, down=False):
    """Native preset brace. down=False: right-pointing brace in box (x, y, w, h).
    down=True: underbrace centred in box (x, y, w, h), drawn as rightBrace rotated 90 degrees clockwise."""
    if not down:
        return shape(name, x, y, w, h, "rightBrace", None, color, lw)
    cx, cy = x + w / 2, y + h / 2
    return shape(name, cx - h / 2, cy - w / 2, h, w, "rightBrace", None, color, lw, rot=90,
                 adj='<a:gd name="adj1" fmla="val 8333"/><a:gd name="adj2" fmla="val 50000"/>')


# ------------------------------------------------------------------ recurring elements
def set_title(deck, part, title):
    """Spec title, one line, pastel blue; template title box widened symmetrically (W12 grammar), zero side insets."""
    p = deck.slide(part)
    xml = p.read_text()
    m = re.search(r"<a:r>(<a:rPr[^>]*>.*?</a:rPr>)<a:t>Finding title</a:t></a:r>", xml, re.S)
    assert m, part
    rpr = re.sub(r'(<a:srgbClr val=")[0-9A-F]{6}(")', rf"\g<1>{PASTEL}\2", m.group(1))
    xml = xml.replace(m.group(0), f"<a:r>{rpr}<a:t>{d.esc(title)}</a:t></a:r>", 1)
    old = '<a:off x="457200" y="442649"/><a:ext cx="11277600" cy="646331"/>'
    assert xml.count(old) == 1, part
    xml = xml.replace(old, '<a:off x="228600" y="400000"/><a:ext cx="11734800" cy="646331"/>', 1)
    xml = xml.replace('<a:bodyPr wrap="square" rtlCol="0"><a:spAutoFit/>',
                      '<a:bodyPr wrap="square" lIns="0" rIns="0" rtlCol="0"><a:spAutoFit/>', 1)
    p.write_text(xml)


def module(heading, tag=None):
    runs = [run(heading, 22, DARK, True)] + ([run(f"   ({tag})", 16, MUTED)] if tag else [])
    return box("!!module heading", 0.5, 1.22, 12.333, 0.45, [runs])


# ------------------------------------------------------------------ slide 1: Existing Work
def s1():
    L, R_ = 0.45, 6.88
    W = 6.0
    left_eq = eq([("V", ""), ("goal", "sub"), ("(ξ) = Σ", ""), ("g", "sub"), ("t", "subsub"), ("∈G", "sub"),
                  ("c", "subsub"), (" v(g", ""), ("t", "sub"), (", s", ""), ("t", "sub"), (", h", ""), ("t", "sub"),
                  (")", "")], 24)
    right_eq = eq([("C", ""), ("ant", "sub"), ("(s) = Σ", ""), ("τ", "sub"), (" P(τ) V", ""), ("*", "sup"),
                   ("τ", "sub"), ("(s)", "")], 24)
    out = []
    for key, x, head, cite, e_, desc in (
            ("pa", L, "Proactive Assistance", "Patel & Chernova, 2026", left_eq, "Help humans achieve valuable goals."),
            ("ap", R_, "Anticipatory Planning", "Dhakal et al., 2023–2026", right_eq,
             "Reduce expected future task costs.")):
        out += [box(f"s1 {key} heading", x, 2.2, W, 0.5, [[run(head, 26, INK, True)]]),
                box(f"s1 {key} citation", x, 2.78, W, 0.4, [[run(cite, 18, MUTED)]]),
                box(f"s1 {key} equation", x, 3.55, W, 0.55, [e_]),
                box(f"s1 {key} description", x, 4.45, W, 0.45, [[run(desc, 20)]])]
    out += [line("s1 divider", CX, 2.3, CX, 4.85, RULE, 0.75, tail=None),
            box("s1 question", 0.5, 5.75, 12.333, 0.55,
                [[run("What if the environment itself is something the human values?", 24, INK, True)]])]
    return out


# ------------------------------------------------------------------ slide 2: the book schematic
PANEL_X = [0.467, 4.717, 8.967]
PW = 3.9
F = 5.25  # floor y


def furniture(i):
    """Identical room in every panel and state: bookshelf | dining table | sideboard (front elevation)."""
    px = PANEL_X[i]
    n = f"!!p{i + 1}"
    sx, sw, sh = px + 0.15, 0.95, 2.0
    out = [line(f"{n} floor", px + 0.05, F, px + PW - 0.05, F, RULE, 1.5, tail=None),
           shape(f"{n} shelf", sx, F - sh, sw, sh, "rect", None, FURN, 1.5)]
    for k, yb in enumerate((F - 0.5, F - 1.0, F - 1.5)):
        out.append(line(f"{n} shelf board {k + 1}", sx, yb, sx + sw, yb, FURN, 1.25, tail=None))
    # stored books (upright), per compartment: (board y, [x offsets], height); slot gap in compartment 3
    rows = [(F, [0.07, 0.17, 0.27, 0.37, 0.55, 0.65], 0.40), (F - 0.5, [0.07, 0.17, 0.27, 0.62, 0.72], 0.38),
            (F - 1.0, [0.07, 0.17, 0.27, 0.62, 0.72], 0.36), (F - 1.5, [0.07, 0.17], 0.34)]
    k = 0
    for yb, xs, h in rows:
        for xo in xs:
            k += 1
            out.append(shape(f"{n} stored book {k}", sx + xo, yb - h, 0.085, h, "rect", SHELFBOOK, "B0A898", 0.5))
    tx0, tx1, ty = px + 1.45, px + 2.95, F - 0.92
    out += [shape(f"{n} table top", tx0, ty, tx1 - tx0, 0.07, "rect", WOOD, None),
            line(f"{n} table leg L", tx0 + 0.1, ty + 0.07, tx0 + 0.1, F, WOOD, 2.25, tail=None),
            line(f"{n} table leg R", tx1 - 0.1, ty + 0.07, tx1 - 0.1, F, WOOD, 2.25, tail=None)]
    bx, bw, bh = px + 3.1, 0.72, 0.82
    out += [shape(f"{n} sideboard", bx, F - bh, bw, bh, "rect", None, FURN, 1.5),
            line(f"{n} sideboard door", bx + bw / 2, F - bh + 0.08, bx + bw / 2, F - 0.08, FURN, 1.0, tail=None)]
    return out


def book_at(i, where):
    """(x, y, w, h) of the book in panel i: 'table' (flat), 'sideboard' (flat), 'shelf' (upright in the slot)."""
    px = PANEL_X[i]
    return {"table": (px + 2.0, F - 1.02, 0.36, 0.1), "sideboard": (px + 3.28, F - 0.92, 0.36, 0.1),
            "shelf": (px + 0.15 + 0.445, F - 1.0 - 0.38, 0.1, 0.38)}[where]


def slot_at(i, where):
    px = PANEL_X[i]
    return {"shelf": (px + 0.15 + 0.43, F - 1.0 - 0.415, 0.13, 0.415),
            "sideboard": (px + 3.26, F - 0.945, 0.40, 0.145)}[where]


ARROW = {"sideboard": ((2.42, -1.10), (3.36, -0.97)), "shelf": ((1.96, -1.10), (0.76, -1.25))}


def panel_state(i, book, pref, plates=True, paused=False, faded_pref=False):
    """Per-state objects of panel i (Morph-paired by name across 2a-2d)."""
    px = PANEL_X[i]
    n = f"!!p{i + 1}"
    out = []
    if plates:
        for k, xo in enumerate((1.52, 2.49)):
            out.append(shape(f"{n} plate {k + 1}", px + xo, F - 0.995, 0.38, 0.07, "ellipse", None, WOOD, 1.0,
                             dash="sysDash"))
    sx, sy, sw, sh = slot_at(i, pref)
    out.append(shape(f"{n} preferred slot", sx, sy, sw, sh, "rect", None, RULE if faded_pref else DARK, 1.5,
                     dash="sysDash"))
    if book != "table":
        gx, gy, gw, gh = book_at(i, "table")
        out.append(shape(f"{n} book origin", gx, gy, gw, gh, "rect", None, BOOK, 1.25, dash="sysDash"))
        (ax, ay), (bx, by) = ARROW[book]
        out.append(line(f"{n} move arrow", px + ax, F + ay, px + bx, F + by, MUTED, 1.75))
    x, y, w, h = book_at(i, book)
    out.append(shape(f"{n} book", x, y, w, h, "rect", BOOK, "A0521F", 0.75))
    if paused:
        bx_, by_, bw_, _ = book_at(i, "table")
        out.append(box(f"{n} paused", bx_ - 0.4, by_ - 0.34, bw_ + 0.8, 0.28, [[run("paused", 14, INK, True)]]))
    return out


def panel_labels(pref, faded_pref=False):
    """Furniture names once (panel 1) + the 'preferred' tag over the household-preferred resting place."""
    px = PANEL_X[0]
    out = [box("!!p1 label shelf", px + 0.0, F + 0.05, 1.25, 0.28, [[run("shelf", 14, MUTED)]]),
           box("!!p1 label table", px + 1.7, F + 0.05, 1.0, 0.28, [[run("table", 14, MUTED)]]),
           box("!!p1 label sideboard", px + 2.86, F + 0.05, 1.2, 0.28, [[run("sideboard", 14, MUTED)]])]
    if pref == "shelf":
        x, y = px + 0.0, F - 2.0 - 0.3
    else:
        x, y = px + 2.86, F - 0.82 - 0.55
    out.append(box("!!p1 preferred tag", x, y, 1.25 if pref == "shelf" else 1.2, 0.28,
                   [[run("preferred", 14, RULE if faded_pref else DARK, True)]]))
    return out


HEADERS = [("GAP-style", "Patel & Chernova, 2026"), ("Task-cost preparation", "Dhakal et al., 2023"),
           ("Homeostasis", "proposed")]


def headers():
    out = []
    for i, (h, s) in enumerate(HEADERS):
        px = PANEL_X[i]
        out += [box(f"!!p{i + 1} header", px, 2.15, PW, 0.38, [[run(h, 20, INK, True)]]),
                box(f"!!p{i + 1} descriptor", px, 2.53, PW, 0.28, [[run(s, 14, MUTED)]])]
    return out


def decisions(items):
    """items: per panel (decision, condition) or None (no decision shown)."""
    out = []
    for i, it in enumerate(items):
        if it is None:
            continue
        px = PANEL_X[i]
        dec, cond = it
        out += [box(f"!!p{i + 1} decision", px, F + 0.38, PW, 0.38, [[run(dec, 20, INK, True)]]),
                box(f"!!p{i + 1} condition", px, F + 0.76, PW, 0.28, [[run(cond, 14, MUTED)]])]
    return out


def context(label, parts):
    """Given/Control line: parts = list of (text, changed?)."""
    runs = [run(label + "  ", 16, MUTED, True)]
    for k, (t, changed) in enumerate(parts):
        if k:
            runs.append(run(" · ", 16, MUTED))
        runs.append(run(t, 16, DARK if changed else INK, changed))
    return box("!!s2 context", 0.5, 1.76, 12.333, 0.32, [runs])


def takeaway(t):
    return box("!!s2 takeaway", 0.5, 6.5, 12.333, 0.45, [[run(t, 22, INK, True)]])


def focus():
    px = PANEL_X[2]
    return d.highlight("!!s2 focus", px - 0.05, F + 0.3, PW + 0.1, 0.82, lw=4.5)


BASE = [("Reading done", False), ("no later book use", False), ("table set later", False), ("shelf preferred", False)]
DEC_BASE = [("Leave it", "until a relevant goal"), ("→ Sideboard", "if worthwhile"),
            ("→ Bookshelf", "if state benefit justifies cost")]


def s2(state):
    out = headers() + [x for i in range(3) for x in furniture(i)]
    if state == "a":
        books, pref, plates = ["table", "sideboard", "shelf"], "shelf", True
        out += [context("Given:", BASE)]
        dec = DEC_BASE
        tk = "A desirable state need not correspond to an upcoming task."
    elif state == "b":
        books, pref, plates = ["table", "table", "shelf"], "shelf", False
        out += [context("Control 1:", [BASE[0], BASE[1], ("no table setting", True), BASE[3]])]
        dec = [("Leave it", "no relevant goal"), ("Leave it", "no future task"), DEC_BASE[2]]
        tk = "No upcoming task: maintenance can still matter."
    elif state == "c":
        books, pref, plates = ["table", "sideboard", "sideboard"], "sideboard", True
        out += [context("Control 2:", [BASE[0], BASE[1], BASE[2], ("sideboard preferred", True)])]
        dec = [DEC_BASE[0], DEC_BASE[1], ("→ Sideboard", "if state benefit justifies cost")]
        tk = "Another household, same task and search costs: WHERE changes."
    else:  # d
        books, pref, plates = ["table", "table", "table"], "shelf", True
        out += [context("Control 3:", [("Reading paused", True), BASE[2], BASE[3]])]
        dec = [None, None, ("Wait", "reading not finished")]
        tk = "Unfinished reading: WHEN changes; WAIT may be appropriate."
    faded = state == "d"
    for i in range(3):
        out += panel_state(i, books[i], pref, plates, paused=faded, faded_pref=faded)
    out += panel_labels(pref, faded)
    out += decisions(dec)
    if state == "d":
        out.append(veil("!!s2 veil", PANEL_X[0] - 0.1, 2.12, PANEL_X[1] + PW - PANEL_X[0] + 0.2, F + 1.1 - 2.12))
    if state != "a":
        out.append(focus())
    out.append(takeaway(tk))
    return out


# ------------------------------------------------------------------ slide 3: What We Do
def s3():
    lx, ex = 1.0, 4.9
    out = [
        box("s3 goal label", lx, 2.0, 3.8, 0.4, [[run("Goal achievement", 20, INK, True)]], align="l"),
        box("s3 goal source", lx, 2.38, 3.8, 0.3, [[run("Patel & Chernova, 2026", 14, MUTED)]], align="l"),
        box("s3 goal objective", ex, 1.98, 3.6, 0.55,
            [eq([("E[ΔV", ""), ("goal", "sub"), (" − ΔC]", "")], 26)], align="l"),
        box("s3 state label", lx, 2.85, 3.8, 0.4, [[run("State maintenance", 20, DARK, True)]], align="l"),
        box("s3 state source", lx, 3.23, 3.8, 0.3, [[run("added", 14, MUTED)]], align="l"),
        box("s3 state objective", ex, 2.83, 3.6, 0.55,
            [eq([("E[ΔV", ""), ("state", "sub"), ("]", "")], 26, DARK)], align="l"),
        brace("s3 pair brace", 8.55, 2.0, 0.22, 1.45),
        box("s3 pair note", 9.0, 2.38, 3.9, 0.7, [[run("compared as a pair,", 16, MUTED)], [run("not summed", 16, MUTED)]],
            align="l"),
        line("s3 separator", 1.0, 3.8, 12.33, 3.8, RULE, 0.75, tail=None),
        box("s3 vstate", 0.5, 4.0, 12.333, 0.6,
            [eq([("V", ""), ("state", "sub"), ("(ξ; θ) = −(1/T) ∫", ""), ("0", "sub"), ("T", "sup"), (" D", ""),
                 ("θ", "sub"), ("(s", ""), ("t", "sub"), (", z", ""), ("t", "sub"), (") dt", "")], 26)]),
    ]
    y = 4.85
    out += [
        box("s3 D lhs", 0.4, y, 5.75, 0.6,
            [eq([("D", ""), ("θ", "sub"), ("(s", ""), ("t", "sub"), (", z", ""), ("t", "sub"), (") = (1/|O|) Σ", ""),
                 ("o", "sub")], 26)], align="r"),
        box("s3 D when term", 6.2, y, 1.1, 0.6, [eq([("q", ""), ("t", "sub"), ("(o)", "")], 26, DARK)]),
        box("s3 D dot", 7.45, y, 0.4, 0.6, [[run("·", 26)]]),
        box("s3 D where term", 7.9, y, 3.9, 0.6,
            [eq([("1[ℓ", ""), ("t", "sub"), ("(o) ∉ Θ", ""), ("θ", "sub"), ("(o)]", "")], 26, DARK)]),
        brace("s3 when brace", 6.2, y + 0.6, 1.1, 0.22, DARK, 1.5, down=True),
        brace("s3 where brace", 8.1, y + 0.6, 3.5, 0.22, DARK, 1.5, down=True),
        box("s3 when label", 4.35, y + 0.88, 4.8, 0.36, [[run("WHEN", 20, DARK, True)]]),
        box("s3 when question", 3.85, y + 1.22, 5.4, 0.62,
            [[run("When are these", 16)], [run("arrangements desirable?", 16)]]),
        box("s3 where label", 7.85, y + 0.88, 4.0, 0.36, [[run("WHERE", 20, DARK, True)]]),
        box("s3 where question", 7.85, y + 1.22, 4.0, 0.62,
            [[run("Which arrangements", 16)], [run("are desirable?", 16)]]),
    ]
    return out


# ------------------------------------------------------------------ slide 4: Type of Claim
def s4():
    lx, tx, tw = 0.85, 4.0, 8.6
    rows = [("Problem variation", ["Persistent, personalized, activity-conditioned", "household-state value"]),
            ("Limitation", ["Task-driven assistance can overlook valuable maintenance",
                            "actions, even with accurate task predictions."]),
            ("Proposed approach", ["Joint reasoning about task benefits and desirable", "household states."])]
    out = [box("s4 type", 0.5, 1.92, 12.333, 0.5,
               [[run("Type 2 · Problem variation + proposed improved approach", 24, PASTEL, True)]])]
    y = 2.65
    for k, (lab, lines) in enumerate(rows):
        out += [box(f"s4 row {k + 1} label", lx, y, 3.1, 0.4, [[run(lab, 20, INK, True)]], align="l"),
                box(f"s4 row {k + 1}", tx, y + 0.02, tw, 0.36 * len(lines), [[run(t_, 18)] for t_ in lines], align="l")]
        y += 0.36 * len(lines) + 0.25
    out += [line("s4 separator", 3.2, 5.52, 10.13, 5.52, RULE, 0.75, tail=None),
            box("s4 closing", 0.5, 5.78, 12.333, 0.95,
                [[run("Learn what the human wants to do,", 24, INK, True)],
                 [run("and what the human wants their home to be like.", 24, INK, True)]])]
    return out


# ------------------------------------------------------------------ registry
REG = "weeks/W13_2026-12-21_refining-research-claims/slides/2026-12-19_source-register-idea01.md"
CKPT = "weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_research_idea01-freeze.md"
SPEC = "weeks/W13_2026-12-21_refining-research-claims/sessions/2026-12-19_spec_idea01-slides-v1.md"
W07 = "weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md"
LIT = ["declared prior"]
# key: (title, module heading, tag, builder, manifest fields)
SL = {
    "1": ("Maintain the Home, Not Just the Next Task", "Existing Work", None, s1, dict(
        role="comparison", visual="comparison", beat="existing", focal_points=1, claim_status="verified",
        info_source=LIT, message="Patel values completed goals and Dhakal reduces expected future task costs, leaving open "
                                 "whether the environment itself is valued",
        evidence=[REG + " P-1, D-1, D-2"])),
    "2a": ("The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", lambda: s2("a"), dict(
        role="comparison", visual="spatial", beat="example", focal_points=1, claim_status="interpretation",
        info_source=LIT, message="One finished book: GAP-style leaves it, task-cost preparation uses the sideboard, "
                                 "state-aware maintenance uses the shelf",
        evidence=[CKPT + " (Example / formulation)"])),
    "2b": ("The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", lambda: s2("b"), dict(
        role="morph", build_of=2, visual="build", beat="example", focal_points=1, claim_status="interpretation",
        info_source=LIT, message="Without the future task, only state-aware maintenance still acts",
        evidence=[CKPT + " (Controls)"])),
    "2c": ("The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", lambda: s2("c"), dict(
        role="morph", build_of=2, visual="build", beat="example", focal_points=1, claim_status="interpretation",
        info_source=LIT, message="Another household with equal task and search costs changes WHERE the book goes",
        evidence=[CKPT + " (Controls)"])),
    "2d": ("The Book Nobody Plans to Put Away", "Motivating Example", "illustrative", lambda: s2("d"), dict(
        role="morph", build_of=2, visual="build", beat="example", focal_points=1, claim_status="interpretation",
        info_source=LIT, message="Unfinished reading changes WHEN: waiting may be appropriate",
        evidence=[CKPT + " (Controls)"])),
    "3": ("From Goal Achievement to State Maintenance", "What We Do", "proposed", s3, dict(
        role="mechanism", visual="statement", beat="what", focal_points=1, claim_status="hypothesis",
        info_source=LIT, message="Keep Patel's task objective and add a state-value objective whose deviation "
                                 "factors into WHEN and WHERE",
        evidence=[CKPT + " (Example / formulation)", REG + " P-1"])),
    "4": ("Maintain the Home, Not Just the Next Task", "Type of Claim", "hypothesis", s4, dict(
        role="science", visual="statement", beat="claim", focal_points=1, claim_status="hypothesis",
        message="Type 2: persistent, personalized, activity-conditioned household-state value calls for joint "
                "reasoning", evidence=[SPEC + " (Slide 4)", CKPT])),
}
ORDER = ["1", "2a", "2b", "2c", "2d", "3", "4"]
LENS = {
    "2": {"verdict": "PASS", "note": "Paper equations verified against arXiv PDF text (register P-1, D-1, D-2), "
                                     "renamed symbols stated in notes; example tagged '(illustrative)', formulation "
                                     "'(proposed)', claim '(hypothesis)'."},
    "3": {"verdict": "NA", "note": "No planning world, simulation or experimental result is shown."},
    "7": {"verdict": "PASS", "note": "Slide 4 states one Type 2 science claim against Patel & Chernova / "
                                     "Dhakal et al. with a discriminating test in the notes."},
    "8": {"verdict": "CONCERN", "note": "One-sentence mechanism present (same goals, different state occupancy), but "
                                        "the module has no visible limitations / potential-risk slide; the strongest "
                                        "alternatives live only in notes. The merged W13 deck must carry it."},
}


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "notes.md").read_text(), flags=re.M)
    return {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}[key]


def manifest(keys, scope):
    rows = []
    for n, k in enumerate(keys, 1):
        title, head, tag, _, f = SL[k]
        f = dict(f)
        if "build_of" in f:
            f["build_of"] = keys.index("2a") + 1
        rows.append({"number": n, "key": k, "title": title, "module": head, "session": "Idea 1",
                     "session_color": PASTEL, **f})
    return {"deck": f"{STEM}.pptx" if scope == "module" else f"{STEM} - samples.pptx",
            "scope": scope,
            "status": "Module draft for Ruby's review (not frozen). Content authority: spec v1.0 + research checkpoint "
                      "2026-12-19 (presentation framing APPROVED; scientific claim PROPOSED). Gates A-E run "
                      "autonomously on Ruby's 2026-12-19 request.",
            "notes": ["Standalone module of 4 logical slides to merge into the W13 deck; no cover by spec.",
                      "Deck-level completeness (limitations/next slide) belongs to the merged W13 deck.",
                      "Slides 3-5 are Morph control states of slide 2 (spec: extra physical slides only for reveals).",
                      "info_source 'declared prior' = the cited paper's formalism or an authored illustrative example."],
            "narrative": {"main_slide_budget": 7,
                          "beats": [{"id": "existing", "slide_budget": 1},
                                    {"id": "example", "slide_budget": 4, "key": True},
                                    {"id": "what", "slide_budget": 1},
                                    {"id": "claim", "slide_budget": 1, "key": True}]},
            "mentor_lens": LENS, "slides": rows}


def build(keys, out, man_out, scope):
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "w", PPTX, PY)
        mapping, after = {}, "slide3.xml"
        for i, k in enumerate(keys):
            mapping[k] = "slide3.xml" if i == 0 else deck.duplicate("slide3.xml", after)
            after = mapping[k]
        deck.order([mapping[k] for k in keys])
        for k in keys:
            title, head, tag, builder, _ = SL[k]
            part = mapping[k]
            set_title(deck, part, title)
            deck.add_shapes(part, [module(head, tag)] + builder())
            deck.add_notes(part, notes_for(k))
        deck.save(out)
    man_out.write_text(json.dumps(manifest(keys, scope), indent=1, ensure_ascii=False) + "\n")
    return out


def main():
    if "--samples" in sys.argv:
        sd = SLIDES / "samples_idea01"
        sd.mkdir(exist_ok=True)
        print(build(["1", "2a", "3"], sd / f"{STEM} - samples.pptx", sd / f"{STEM} - samples-manifest.json", "sample"))
    else:
        print(build(ORDER, SLIDES / f"{STEM}.pptx", SLIDES / f"{STEM}-manifest.json", "module"))


if __name__ == "__main__":
    main()
