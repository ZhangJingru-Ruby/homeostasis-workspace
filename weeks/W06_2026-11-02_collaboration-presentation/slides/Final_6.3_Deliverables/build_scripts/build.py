"""Build Homeostasis 6.3 from 6.2 by targeted edits (python-pptx + lxml)."""
import copy, sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, DST = sys.argv[1], sys.argv[2]
BODY, MATH = "Consolas", "Times New Roman"
INK, MUTED, RULE, CARD = "2B2B2B", "6E6A61", "C9C4B5", "F5F3ED"
GREEN, ORANGE, BLUE, PURPLE, MAGENTA = "3F7D4E", "B8731A", "3D6B96", "75679A", "A8346A"

prs = Presentation(SRC)
S = list(prs.slides)


# ---------------------------------------------------------------- helpers
def set_font(rPr, face):
    for tag in ("a:latin", "a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", face)


def style_run(run, sz=None, b=None, i=None, col=None, font=BODY, base=None, spc=None):
    f = run.font
    if sz is not None: f.size = Pt(sz)
    if b is not None: f.bold = b
    if i is not None: f.italic = i
    if col is not None: f.color.rgb = RGBColor.from_string(col)
    rPr = run._r.get_or_add_rPr()
    if base is not None: rPr.set("baseline", str(base))
    if spc is not None: rPr.set("spc", str(spc))
    # keep child order valid: solidFill must precede latin/ea/cs
    set_font(rPr, font)
    return run


def write_paras(tf, paras, align=PP_ALIGN.LEFT, space_before=0):
    """paras: list of (runs, opts) where runs = [(text, style dict)]."""
    tf.clear()
    first = True
    for item in paras:
        runs, popts = (item if isinstance(item, tuple) else (item, {}))
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = popts.get("align", align)
        sb = popts.get("sb", space_before)
        if sb: p.space_before = Pt(sb)
        if popts.get("hang"):
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(popts["hang"])))); pPr.set("indent", str(-int(Inches(popts["hang"]))))
        for text, st in runs:
            r = p.add_run(); r.text = text
            style_run(r, **st)
    return tf


def textbox(slide, x, y, w, h, paras, name=None, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT,
            ins=0.03, sb=0):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(ins))
    tf.vertical_anchor = anchor
    write_paras(tf, paras, align, sb)
    return tb


def box(slide, x, y, w, h, fill=None, line=None, lw=1.0, dash=False, geom=MSO_SHAPE.ROUNDED_RECTANGLE,
        adj=None, name=None, paras=None, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER, ins=0.03):
    sh = slide.shapes.add_shape(geom, Inches(x), Inches(y), Inches(w), Inches(h))
    if name: sh.name = name
    if adj is not None: sh.adjustments[0] = adj
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: sh.fill.background()
    if line:
        sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(lw)
        if dash:
            ln = sh.line._get_or_add_ln()
            pd = etree.SubElement(ln, qn("a:prstDash")); pd.set("val", "dash")
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    tf = sh.text_frame
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(ins))
    tf.vertical_anchor = anchor
    tf.word_wrap = True
    if paras: write_paras(tf, paras, align)
    return sh


def hline(slide, x1, y1, x2, y2, col=RULE, w=1.0, name=None):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = RGBColor.from_string(col); c.line.width = Pt(w)
    if name: c.name = name
    return c


def M(sym_tokens, sz, col, font=MATH):
    """Math tokens: (text, kind) kind in {'i' italic, 'r' roman, 's' italic subscript, 'sr' roman subscript}."""
    out = []
    for t, k in sym_tokens:
        st = dict(sz=sz, col=col, font=font, b=False, i=k in ("i", "s"))
        if k in ("s", "sr"): st["base"] = -25000
        out.append((t, st))
    return out


def shape_by_name(slide, name):
    for sh in slide.shapes:
        if sh.name == name:
            return sh
    raise KeyError(name)


def shape_by_id(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == sid:
            return sh
    raise KeyError(sid)


def move(sh, dy=0.0, y=None, h=None, x=None, w=None):
    if y is not None: sh.top = Inches(y)
    elif dy: sh.top = sh.top + Inches(dy)
    if h is not None: sh.height = Inches(h)
    if x is not None: sh.left = Inches(x)
    if w is not None: sh.width = Inches(w)


def remove(sh):
    sh._element.getparent().remove(sh._element)


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def run_restyle(shape, text, **st):
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            if r.text == text:
                style_run(r, **st); return
    raise KeyError(text)


# ------------------------------------------------- clone old P9 -> new P12 (before P9 is rewritten)
old9 = S[8]
p12 = prs.slides.add_slide(old9.slide_layout)
for ph in list(p12.placeholders):
    remove(ph)
for el in old9.shapes._spTree:
    if el.tag in (qn("p:nvGrpSpPr"), qn("p:grpSpPr")):
        continue
    p12.shapes._spTree.append(copy.deepcopy(el))
# move new slide to position 12 (index 11), i.e. before the closing slide
lst = prs.slides._sldIdLst
ids = list(lst)
lst.remove(ids[-1]); lst.insert(11, ids[-1])
S = list(prs.slides)
assert len(S) == 13


# ------------------------------------------------- GLOBAL: clean titles
for idx, s in enumerate(S, 1):
    if idx == 1:
        continue
    t = s.shapes.title
    spPr = t._element.spPr
    for tag in ("a:solidFill", "a:gradFill", "a:effectLst", "a:noFill"):
        for el in spPr.findall(qn(tag)):
            spPr.remove(el)
    nf = etree.Element(qn("a:noFill"))
    xfrm = spPr.find(qn("a:xfrm"))
    xfrm.addnext(nf)
    eff = etree.SubElement(spPr, qn("a:effectLst"))  # explicit empty: no inherited glow/soft edge
    # align title text with the content margin (text inset 0.1in -> text starts at 0.60in)
    t.left = Inches(0.50)
    for p in t.text_frame.paragraphs:
        for r in p.runs:
            if r.text.startswith("\t"):
                r.text = r.text.lstrip("\t")
            set_font(r._r.get_or_add_rPr(), MATH)
    hline(s, 0.60, 0.90, 12.73, 0.90, col=RULE, w=0.75, name="Title rule")


# ------------------------------------------------- P1: subtitle
s1 = S[0]
t1 = s1.shapes.title
p0 = t1.text_frame.paragraphs[0]
for el in list(p0._p):
    if el.tag == qn("a:br"):
        p0._p.remove(el)
for r in list(p0.runs):
    if "ONE CHALLENGE" in r.text:
        p0._p.remove(r._r)
np_ = t1.text_frame.add_paragraph()
np_.space_before = Pt(10)
r = np_.add_run(); r.text = "when and where should a household robot intervene?"
style_run(r, sz=22, b=False, i=True, col="5A564E", font=MATH, spc=20)


# ------------------------------------------------- P3: notation
s3 = S[2]
# WHERE: tighten text column, add caption under theta
move(shape_by_id(s3, 5), w=3.70)
run_restyle(shape_by_id(s3, 5), "→ learned from public history", sz=11.5)
th = shape_by_id(s3, 6)
move(th, x=4.95, w=1.50, y=1.47, h=0.78)
textbox(s3, 4.95, 2.22, 1.50, 0.45, [
    ([("preferred", dict(sz=9.5, col=MUTED))], {}),
    ([("resting placement", dict(sz=9.5, col=MUTED))], {}),
], name="theta caption", align=PP_ALIGN.CENTER, ins=0.0)
# WHEN: tighten text column, add sigma_t(o) + caption
when_txt = shape_by_id(s3, 8)
move(when_txt, w=3.70)
run_restyle(when_txt, "→ decided under uncertainty, not labeled", sz=11.5)
textbox(s3, 10.78, 1.47, 1.50, 0.78,
        [(M([("σ", "i"), ("t", "s"), ("(", "r"), ("o", "i"), (")", "r")], 30, ORANGE), {})],
        name="sigma_t(o)", anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
textbox(s3, 10.72, 2.22, 1.56, 0.45, [
    ([("PARKED vs RELEASED?", dict(sz=9.5, col=ORANGE, b=True))], {}),
    ([("HELD often visible", dict(sz=9.5, col=MUTED))], {}),
], name="sigma caption", align=PP_ALIGN.CENTER, ins=0.0)

# Public observation history panel: header with H_t and y_t definitions
panel = shape_by_id(s3, 12)
move(panel, h=1.37)  # 3.25 -> 4.62
hdr = shape_by_id(s3, 13)
move(hdr, w=10.90)
sub = dict
write_paras(hdr.text_frame, [(
    [("PUBLIC OBSERVATION HISTORY   ", dict(sz=13, b=True, col=BLUE))]
    + M([("H", "i"), ("t", "s"), (" = (", "r"), ("y", "i"), ("0:t", "sr"), (", ", "r"),
         ("a", "i"), ("0:t−1", "sr"), (")", "r")], 18, BLUE)
    + [("     ", dict(sz=13, col=BLUE))]
    + M([("y", "i"), ("t", "s"), (" = (", "r"), ("x", "i"), ("t", "s"), (", ", "r"),
         ("p", "i"), ("t", "s"), (", ", "r"), ("c", "i"), ("t", "s"), (", ", "r"),
         ("E", "i"), ("t", "s"), (", ", "r"), ("F", "i"), ("t", "s"), (")", "r")], 16, MUTED),
    {})])

cats = [
    (15, M([("x", "i"), ("t", "s")], 18, BLUE), [[("Object locations", dict(sz=13, col=INK))]]),
    (16, M([("p", "i"), ("t", "s")], 18, BLUE), [[("Resident location", dict(sz=13, col=INK))]]),
    (18, M([("c", "i"), ("t", "s"), (",  ", "r"), ("E", "i"), ("t", "s"), (",  ", "r"), ("F", "i"), ("t", "s")], 18, BLUE),
     [[("Time & interaction events", dict(sz=12.5, col=INK))],
      [("+ optional feedback", dict(sz=11, col=MUTED))]]),
    (20, M([("a", "i"), ("0:t−1", "sr")], 18, BLUE), [[("Previous robot actions", dict(sz=12.5, col=INK))]]),
]
for sid, sym, labels in cats:
    sh = shape_by_id(s3, sid)
    move(sh, y=3.70, h=0.86)
    sh.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    write_paras(sh.text_frame, [(sym, {})] + [(l, {}) for l in labels], align=PP_ALIGN.CENTER)
for sid in (17, 19, 21):
    move(shape_by_id(s3, sid), y=3.78, h=0.70)
# arrow panel -> decision, and decision row shifted slightly down
arr = shape_by_id(s3, 22); move(arr, y=4.62, h=0.28)
for sid in (23, 24, 25, 26, 27, 28):
    move(shape_by_id(s3, sid), dy=0.05)


# ------------------------------------------------- P7: swap emphasis only (positions/values unchanged)
s7 = S[6]
STRONG = lambda col: dict(sz=36, b=True, col=col)
WEAK = dict(sz=30, b=False, col=MUTED)
for before, after, col in (("WHERE before", "WHERE after", GREEN), ("WHEN before", "WHEN after", ORANGE)):
    for r in shape_by_name(s7, before).text_frame.paragraphs[0].runs: style_run(r, **STRONG(col))
    for r in shape_by_name(s7, after).text_frame.paragraphs[0].runs: style_run(r, **WEAK)
# value check — the numbers must not move between methods
assert shape_by_name(s7, "WHERE before").text_frame.text == "68.8%"
assert shape_by_name(s7, "WHERE after").text_frame.text == "94.4%"
assert shape_by_name(s7, "WHEN before").text_frame.text == "94.4%"
assert shape_by_name(s7, "WHEN after").text_frame.text == "99.9%"
# secondary metric runs: baseline value strong, privileged value muted
m_where = shape_by_name(s7, "WHERE secondary metric")
run_restyle(m_where, "105.7", sz=15, b=True, col=GREEN)
run_restyle(m_where, "8.6", sz=14, b=False, col=MUTED)
m_when = shape_by_name(s7, "WHEN secondary metric")
run_restyle(m_when, "3.31", sz=15, b=True, col=ORANGE)
run_restyle(m_when, "0.00", sz=14, b=False, col=MUTED)
# role-explicit labels (same boxes, same positions; grown upward to fit a role tag)
labels = [
    (8, "BASELINE", GREEN, ["Frequency placement", "+ Wait60"]),
    (10, "PRIVILEGED REF.", MUTED, ["True preferred", "placement, same timer"]),
    (21, "BASELINE", ORANGE, ["Fixed 60-min wait", "+ true WHERE"]),
    (23, "PRIVILEGED REF.", MUTED, ["Release-aware*", "+ true WHERE"]),
]
for sid, tag, col, lines in labels:
    sh = shape_by_id(s7, sid)
    move(sh, y=2.62, h=0.78, x=Emu(sh.left).inches - 0.10, w=2.25)
    write_paras(sh.text_frame,
                [([(tag, dict(sz=10, b=True, col=col, spc=50))], {})]
                + [([(l, dict(sz=11.5, col=MUTED if col == MUTED else INK))], {}) for l in lines],
                align=PP_ALIGN.CENTER)


# ------------------------------------------------- P8: title typography + observed behaviors
s8 = S[7]
t8 = s8.shapes.title
tf8 = t8.text_frame
tf8.margin_top = Inches(0.02); tf8.margin_bottom = Inches(0.02)
p = tf8.paragraphs[0]
for r in list(p.runs):
    p._p.remove(r._r)
r = p.add_run(); r.text = "A Plausible Action Is Not Necessarily a Good Decision"
style_run(r, sz=24, b=True, i=False, col="000000", font=MATH)
r2 = p.add_run(); r2.text = "a general-purpose agent as a diagnostic probe"
style_run(r2, sz=16, b=False, i=True, col=MUTED, font=MATH)
r._r.addnext(etree.Element(qn("a:br")))

cases = shape_by_id(s8, 4)
move(cases, h=0.48)
write_paras(cases.text_frame, [
    ([("100 independent, stratified", dict(sz=12, col=INK))], {}),
    ([("single-decision cases · 98 valid", dict(sz=12, col=INK))], {}),
])
B = dict(sz=11, b=True, col=INK); N = dict(sz=11, col=INK)
textbox(s8, 0.60, 2.15, 3.72, 2.05, [
    ([("OBSERVED BEHAVIORS", dict(sz=10, b=True, col=MUTED, spc=50))], {}),
    ([("•\t", N), ("Quiet scenes: ", B), ("WAIT in 14/20", N)], {"sb": 7, "hang": 0.2}),
    ([("•\t", N), ("Multiple candidates: ", B), ("deadline cases → 6 focus / 7 other MOVEs, 7 WAITs", N)], {"sb": 7, "hang": 0.2}),
    ([("•\t", N), ("Resident memory: ", B), ("some moves restored remembered places, not long-term preferred ones", N)], {"sb": 7, "hang": 0.2}),
], name="Observed behaviors")
move(shape_by_id(s8, 6), y=4.42)
move(shape_by_id(s8, 7), y=5.70)
move(shape_by_id(s8, 8), y=1.50, h=4.75)


# ------------------------------------------------- P9: The Potential of Homeostasis (rebuilt)
s9 = S[8]
_bg = s9._element.cSld.find(qn("p:bg"))
if _bg is not None:
    s9._element.cSld.remove(_bg)
for sh in list(s9.shapes):
    if sh != s9.shapes.title and sh.name != "Title rule":
        remove(sh)
s9.shapes.title.text_frame.paragraphs[0].runs[0].text = "The Potential of Homeostasis"

X = [0.60, 4.765, 8.93]; W = 3.80
for xd in (4.58, 8.745):
    hline(s9, xd, 1.45, xd, 5.30, col=RULE, w=0.75)
secs = [
    (GREEN, "A Joint WHERE & WHEN", "Decision Problem", [
        "Household-specific resting preferences decide WHERE objects belong.",
        "Unfinished activities and uncertain future needs decide WHEN to intervene.",
    ]),
    (BLUE, "A Testbed for", "Intervention Consequences", [
        "Robot actions change what happens next, not only where objects end up.",
        "Built: household engine, configurable scenarios, KinDER 3D symbolic replay.",
    ]),
    (MAGENTA, "Multiple Perspectives,", "Open Solutions", [
        "Early baselines and Pure Agent probes show some local capability.",
        "Reliable long-term intervention under hidden needs remains open.",
    ]),
]
for k, (col, h1, h2, body) in enumerate(secs):
    x = X[k] if k == 0 else X[k] + 0.10
    w = W - (0.10 if k else 0.0)
    textbox(s9, x, 1.40, w, 0.40, [([(f"0{k+1}", dict(sz=26, i=True, col=col, font=MATH)),
                                     ("   POTENTIAL", dict(sz=9.5, b=True, col=MUTED, spc=60))], {})],
            anchor=MSO_ANCHOR.BOTTOM)
    textbox(s9, x, 1.88, w, 0.62, [([(h1, dict(sz=15, b=True, col=col))], {}),
                                   ([(h2, dict(sz=15, b=True, col=col))], {})], name=f"Potential {k+1}")
    textbox(s9, x, 2.62, w, 1.30, [([(b_, dict(sz=11, col=INK))], {"sb": 0 if j == 0 else 6})
                                   for j, b_ in enumerate(body)])
# visual band 1: the joint decision
x0 = X[0]
textbox(s9, x0, 4.05, W, 0.55, [(
    M([("θ", "i"), ("h", "s"), ("(", "r"), ("o", "i"), (")", "r")], 22, GREEN)
    + M([("  +  ", "r")], 22, MUTED)
    + M([("σ", "i"), ("t", "s"), ("(", "r"), ("o", "i"), (")", "r")], 22, ORANGE)
    + M([("  →", "r")], 22, MUTED), {})], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s9, x0 + 0.55, 4.68, 1.20, 0.40, fill="FFFFFF", line=MAGENTA, lw=1.0, adj=0.25,
    paras=[([("WAIT", dict(sz=13, b=True, col=MAGENTA))], {})])
textbox(s9, x0 + 1.75, 4.68, 0.25, 0.40, [([("|", dict(sz=15, col=MUTED))], {})], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s9, x0 + 2.00, 4.68, 1.25, 0.40, fill="FFFFFF", line=MAGENTA, lw=1.0, adj=0.25,
    paras=[([("MOVE", dict(sz=13, b=True, col=MAGENTA))], {})])
# visual band 2: outcomes the testbed measures
x1 = X[1] + 0.10
outs = ["tidying", "resident access", "accumulated mess", "intervention cost"]
for j, o in enumerate(outs):
    cx = x1 + (j % 2) * 1.86; cy = 4.10 + (j // 2) * 0.50
    box(s9, cx, cy, 1.76, 0.40, fill="FFFFFF", line=BLUE, lw=0.75, adj=0.25,
        paras=[([(o, dict(sz=10.5, col=BLUE))], {})])
# visual band 3: research perspectives (dashed = possible, not validated)
x2 = X[2] + 0.10
pers = ["public-history inference", "preference learning", "temporal reasoning", "consequence prediction & planning"]
for j, o in enumerate(pers):
    box(s9, x2, 3.88 + j * 0.37, 3.62, 0.31, fill=None, line=INK, lw=0.75, dash=True, adj=0.3,
        paras=[([(o, dict(sz=10.5, col=INK))], {})])
textbox(s9, 0.60, 5.62, 12.13, 0.50, [([("ONE CHALLENGE · ONE BENCHMARK · MULTIPLE PERSPECTIVES",
                                         dict(sz=20, b=True, col=INK))], {})],
        name="Synthesis", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
textbox(s9, 0.60, 6.12, 12.13, 0.32, [([("a research direction we aim for - method directions are not yet implemented or validated",
                                         dict(sz=10.5, col=MUTED))], {})],
        align=PP_ALIGN.CENTER)


for sh in s9.shapes:
    if sh != s9.shapes.title and sh.name != "Title rule":
        sh.top = sh.top + Inches(0.20)

# ------------------------------------------------- P12: What Makes This Problem Nontrivial?
s12 = S[11]
s12.shapes.title.text_frame.paragraphs[0].runs[0].text = "What Makes This Problem Nontrivial?"
for name in ("Synthesis", "Direction Preference Learning", "Direction Temporal Beliefs / Intention Inference",
             "Direction Consequence-Aware Planning"):
    remove(shape_by_name(s12, name))
remove(shape_by_id(s12, 26))  # footer line
pill = [
    ("Pillar 1 text", "Pillar 1 requirement", PURPLE,
     "The robot should not already know the answer.",
     "The robot does not directly know:",
     ["· the household's preferred placements", "· whether the resident still needs an object"],
     "Genuine uncertainty - not removed by shortcuts."),
    ("Pillar 2 text", "Pillar 2 requirement", BLUE,
     "Public history should contain useful but imperfect clues.",
     None,
     ["· something decision-relevant can be learned from observable history",
      "· never the hidden answer directly",
      "· not made artificially hard by removing every useful signal"],
     "Informative evidence - not an answer key."),
    ("Pillar 3 text", "Pillar 3 requirement", MAGENTA,
     "WAIT and MOVE should lead to meaningfully different futures.",
     "Acting, delaying, or choosing another object should change:",
     ["tidying, resident access", "future object use, effort"],
     "Real downstream consequences - not just plausible action labels."),
]
for tname, rname, col, claim, lead, bullets, want in pill:
    tsh = shape_by_name(s12, tname)
    paras = [([(claim, dict(sz=12.5, b=True, col=INK))], {})]
    if lead:
        paras.append(([(lead, dict(sz=11, col=MUTED))], {"sb": 10}))
    for j, b_ in enumerate(bullets):
        paras.append(([("•\t" + b_.lstrip("· "), dict(sz=11, col=INK))], {"sb": 10 if (j == 0 and not lead) else 3, "hang": 0.2}))
    write_paras(tsh.text_frame, paras)
    rsh = shape_by_name(s12, rname)
    write_paras(rsh.text_frame, [([("WHAT WE WANT", dict(sz=9.5, b=True, col=col, spc=50))], {}),
                                 ([(want, dict(sz=11, col=INK))], {})])
for sh in s12.shapes:
    if sh != s12.shapes.title and sh.name != "Title rule":
        sh.top = sh.top - Inches(0.40)
textbox(s12, 0.60, 5.70, 12.13, 0.35, [([("conceptual difficulty of the problem itself - what any credible version of the problem must preserve",
                                          dict(sz=10.5, col=MUTED))], {})], align=PP_ALIGN.CENTER)


# ------------------------------------------------- P13: Some Open Questions
s13 = S[12]
s13.shapes.title.text_frame.paragraphs[0].runs[0].text = "Some Open Questions"
for sh in list(s13.shapes):
    if sh != s13.shapes.title and sh.name != "Title rule":
        remove(sh)
qs = [
    ("Q1", "PROBLEM NOVELTY", PURPLE, "What is the distinctive research challenge in Homeostasis?",
     "relative to proactive assistance, personalized rearrangement, anticipatory planning"),
    ("Q2", "OBSERVABILITY", BLUE, "What can a robot actually infer from household history?",
     "information that improves actions - not perfect activity labels"),
    ("Q3", "BENCHMARK VALIDITY", MAGENTA, "What would make this a convincing research benchmark?",
     "realistic, learnable, consequential - without shortcuts"),
]
QX = [0.80, 4.95, 9.10]; QW = 3.45
for xd in (4.55, 8.70):
    hline(s13, xd, 1.75, xd, 5.25, col=RULE, w=1.0)
for k, (q, tag, col, question, sub_) in enumerate(qs):
    x = QX[k]
    textbox(s13, x, 1.65, QW, 0.80, [([(q, dict(sz=40, b=True, col=col))], {})], name=q, anchor=MSO_ANCHOR.BOTTOM)
    textbox(s13, x, 2.50, QW, 0.32, [([(tag, dict(sz=11, b=True, col=col, spc=80))], {})])
    textbox(s13, x, 2.95, QW, 1.30, [([(question, dict(sz=16, b=True, col=INK))], {})], name=f"{q} question")
    textbox(s13, x, 4.30, QW, 0.80, [([(sub_, dict(sz=11, col=MUTED))], {})])
for sh in s13.shapes:
    if sh != s13.shapes.title and sh.name != "Title rule":
        sh.top = sh.top + Inches(0.25)


# ------------------------------------------------- speaker notes
exec(open(sys.argv[3]).read())

prs.save(DST)
print("saved", DST, len(prs.slides))
