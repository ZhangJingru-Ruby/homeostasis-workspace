"""W12 redesigned deck (20 slides): four Parts with fixed Part titles; Parts 2-4 follow
Overview -> Existing Work -> What We Do -> Our Claim -> Potential Risk (Part 3 has two Existing Work slides).

Design authority: Ruby's redesign handoff (Work chat, 2026-12-14). Template editing with ruby-research-slides v0.3.1
draw.py; text-only by Ruby's instruction (no images, cards, icons, charts). The original deck is not touched.

    .claude/skills/pptx/.venv/bin/python "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/build_redesign/build_redesigned.py" [--samples]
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
from draw import text, line  # noqa: E402

STEM = "20261214 - Homeostasis 12.0 - ZJR - redesigned"
INK, MUTED, RULE = d.INK, d.MUTED, "B9B3A6"
S, D = d.SESSION, d.DARK
CX = 13.333 / 2

PARTS = {  # key: (exact Part title lines, pastel, text-safe dark)
    1: (["Part 1: Basic formulation"], S["pink"], D["pink"]),
    2: (["Part 2: Idea 1 From Task Assistance", "to Household Homeo"], S["blue"], D["blue"]),
    3: (["Part 3: Idea 2 Encounter-aware Human", "Adaptation & Human-cost-driven Proactive"], S["orange"], D["orange"]),
    4: (["Part 4: Information Acquisition System", "for Proactive Assistance"], S["green"], D["green"]),
    0: (["Next Week: Research and Grounding"], S["pink"], D["pink"]),
}


def R(t, size=None, color=None, bold=False):
    return (t, size, color, bold)


def C(name, y, h, lines, size, color=INK, bold=False, italic=False):
    return text(name, 0.5, y, 12.333, h, lines, size, color, bold, "ctr", italic=italic)


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "notes.md").read_text(), flags=re.M)
    return {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}[key]


# ------------------------------------------------------------------ recurring elements
def part_title(deck, part, lines, color):
    """One identical title element per Part: same text, explicit line break, geometry and colour. The template title
    box is widened symmetrically (centre unchanged, 0.25 in margins, zero side insets)."""
    p = deck.slide(part)
    xml = p.read_text()
    m = re.search(r"<a:r>(<a:rPr[^>]*>.*?</a:rPr>)<a:t>Finding title</a:t></a:r>", xml, re.S)
    assert m, part
    rpr = re.sub(r'(<a:srgbClr val=")[0-9A-F]{6}(")', rf"\g<1>{color}\2", m.group(1))
    runs = "".join((f"<a:br>{rpr}</a:br>" if i else "") + f"<a:r>{rpr}<a:t>{d.esc(t)}</a:t></a:r>"
                   for i, t in enumerate(lines))
    xml = xml.replace(m.group(0), runs, 1)
    old = '<a:off x="457200" y="442649"/><a:ext cx="11277600" cy="646331"/>'
    assert xml.count(old) == 1, part
    xml = xml.replace(old, '<a:off x="228600" y="442649"/><a:ext cx="11734800" cy="646331"/>', 1)
    xml = xml.replace('<a:bodyPr wrap="square" rtlCol="0"><a:spAutoFit/>',
                      '<a:bodyPr wrap="square" lIns="0" rIns="0" rtlCol="0"><a:spAutoFit/>', 1)
    p.write_text(xml)


def module(heading, dark, tag=None):
    runs = [R(heading, 22, dark, True)] + ([R(f"   ({tag})", 16, MUTED)] if tag else [])
    return C("!!module heading", 1.95, 0.45, [runs], 22)


def overview(key, concept, color, lines, label, question, csize=32):
    out = [C(f"{key} concept", 2.7, 0.6, concept, csize, color, True)]
    for i, (t, sz) in enumerate(lines):
        out.append(C(f"{key} line {i + 1}", 3.55 + 0.55 * i, 0.42, t, sz))
    if question:
        out += [C(f"{key} question label", 5.3, 0.35, label, 16, MUTED, True),
                C(f"{key} question", 5.7, 0.5, question, 24, INK, True)]
    return out


def entries(key, items, x=2.3, y0=2.75, gap=0.42):
    """Aligned literature entries: (name, bold, size, [description lines])."""
    out, y = [], y0
    for i, (name, bold, size, desc) in enumerate(items):
        out.append(text(f"{key} ref {i + 1}", x, y, 9.5, 0.5, name, size, INK, bold))
        y += 0.58 if size >= 26 else 0.52
        for j, t in enumerate(desc):
            out.append(text(f"{key} ref {i + 1} line {j + 1}", x, y, 9.8, 0.4, t, 20, MUTED))
            y += gap
        y += 0.42
    return out


def claim(key, type_label, color, rows, hypothesis):
    out = [C(f"{key} type", 2.65, 0.55, type_label, 28, color, True)]
    y = 3.55
    for i, (lab, lines) in enumerate(rows):
        out += [text(f"{key} row {i + 1} label", 1.2, y, 2.9, 0.4, lab, 20, INK, True),
                text(f"{key} row {i + 1}", 4.2, y, 8.7, 0.4 * len(lines), lines, 20)]
        y += 0.4 * len(lines) + 0.25
    y = max(y + 0.35, 5.1)
    # shape order: the sentence (ending in '.') precedes the label 'Hypothesis' and nothing follows the label, because
    # the inspector concatenates shape text without separators when it checks for the visible hypothesis label
    out += [text(f"{key} hypothesis", 4.2, y, 8.7, 0.8, hypothesis, 20),
            text(f"{key} hypothesis label", 1.2, y, 2.9, 0.4, "Hypothesis", 20, INK, True)]
    return out


def risk(key, lead, color, lines, test):
    out = [C(f"{key} lead", 2.7, 0.55, lead, 28, color, True)]
    for i, t in enumerate(lines):
        out.append(C(f"{key} line {i + 1}", 3.6 + 0.5 * i, 0.42, t, 20))
    out += [C(f"{key} test label", 5.0, 0.35, "Critical test", 16, MUTED, True),
            C(f"{key} test", 5.4, 0.45 * len(test), test, 22, INK, True)]
    return out


# ------------------------------------------------------------------ slides
def s02():
    return overview("s02", "Patel & Chernova, 2026", S["pink"],
                    [("Robots That Take Initiative", 24), ("", 12), ("A common framework for proactive assistance", 22),
                     ("Human goals · Robot initiative · Human outcomes", 20)], None, None)


def s03():
    pad = "             "
    code = [
        [R("Human:       ", 22, INK, True), R("a_h = π_h(s, g)", 22)],
        [R("", 10)],
        [R("Robot:       ", 22, INK, True), R("a_r = π_r(s, history)", 22)],
        [R("", 10)],
        [R("Interaction: ", 22, INK, True), R("ξ = (s₀, a₀ʳ, a₀ʰ, s₁, ...)", 22)],
        [R("", 10)],
        [R("Objective:   ", 22, INK, True), R("max E[ΔV(ξ) − ΔC(ξ)]", 22)],
        [R(pad, 22), R("# Δ: with robot − without robot", 18, MUTED)],
    ]
    x = 2.9
    return [
        text("s03 pseudo-code", x, 2.65, 8.6, 2.5, code, 22),
        text("s03 simplified label", x, 5.05, 8.6, 0.32, "Simplified from Patel & Chernova (2026)", 14, MUTED,
             italic=True),
        line("s03 separator", x, 5.6, x + 7.6, 5.6, RULE, 0.75, tail=None),
        text("s03 types", x, 5.8, 8.8, 0.8, [[R("Type 1", 18, INK, True), R(" · Same setting, better approach", 18)],
                                             [R("Type 2", 18, INK, True),
                                              R(" · Meaningful setting variation + improved approach", 18)]], 18),
    ]


def s04():
    return overview("s04", "Persistent Household-State Maintenance", S["blue"],
                    [("Beyond immediate task completion", 22),
                     ("Household preferences · Unfinished activities · Long-term state", 20)],
                    "Main question", "What should a proactive household robot maintain over time?")


def s05():
    lx, rx = 0.8, 6.75
    return [
        text("s05 task heading", lx, 2.7, 5.8, 0.5, "Task-Centered Assistance", 24, INK, True),
        text("s05 task phrase", lx, 3.3, 5.8, 0.4, "Anticipate needs · Support activities", 18, MUTED),
        text("s05 task refs", lx, 4.05, 5.8, 1.3, ["Patel et al., 2023", "Patel & Chernova, 2026", "Zhang et al., 2026"],
             20, INK, True),
        text("s05 placement heading", rx, 2.72, 6.3, 0.5, "Placement-Centered Organization", 22, INK, True),
        text("s05 placement phrase", rx, 3.3, 6.3, 0.4, "Learn preferences · Restore arrangements", 18, MUTED),
        text("s05 placement refs", rx, 4.05, 6.0, 1.3, ["Housekeep, 2022", "TidyBot, 2023", "My House, My Rules, 2021"],
             20, INK),
    ]


def s06():
    rows = [("WHERE          ", "·  Household-specific acceptable placements"),
            ("WHEN           ", "·  Hidden activity continuation"),
            ("OVER TIME      ", "·  Persistent preference burden")]
    out = [text(f"s06 {k.strip().lower()}", 1.9, 2.8 + 0.8 * i, 10.6, 0.45, [[R(k, 22, INK, True), R(v, 20)]], 20)
           for i, (k, v) in enumerate(rows)]
    out += [line("s06 separator", 1.9, 5.25, 11.4, 5.25, RULE, 0.75, tail=None),
            text("s06 outcomes", 1.9, 5.5, 10.6, 0.45, [[R("Human Outcomes ", 22, D["blue"], True),
                                                         R("·  Effort saved · Arrangement burden", 20)]], 20)]
    return out


def s07():
    return claim("s07", "TYPE 2 · Problem-Setting Extension", S["blue"],
                 [("Patel:", ["Goal value and human action costs"]),
                  ("Our extension:", ["Persistent household-state value over time"])],
                 ["Goal-oriented assistance may miss", "beneficial maintenance decisions."])


def s08():
    return risk("s08", "Could homeostasis simply be another goal?", S["blue"],
                ["A state objective may be easy to add.", "Do household preferences create a meaningful trade-off?"],
                ["Can an adapted GAP-style policy close the gap?"])


def s09():
    return overview("s09", "What happens after the robot intervenes?", S["orange"],
                    [("Environment changes", 22), ("Human encounters the change later", 22),
                     ("Search · Retrieve · Correct · Adapt", 22)],
                    "Main idea", "Predict actual human consequences", csize=30)


def s10():
    return entries("s10", [("Patel & Chernova, 2026", True, 26, ["LLM response: accept / undo / redirect",
                                                                    "Scripted response at point of need"]),
                           ("Mangin et al., 2022", False, 24, ["Human preferences and task consequences in a POMDP"])])


def s11():
    return entries("s11", [("Shekhar et al., 2024", False, 24, ["Belief divergence after human absence"]),
                           ("Kolb et al., 2026", False, 24, ["Inferring human beliefs about object locations"]),
                           ("Nikolaidis et al., 2017", False, 24, ["Human–robot mutual adaptation"])], gap=0.4)


def s12():
    steps = ["Predict when the human encounters a change", "Model remembered vs. actual object locations",
             "Predict search and recovery behavior", "Estimate delayed human cost"]
    out = [C("s12 main", 2.7, 0.55, "Encounter-Conditioned Human Consequences", 30, S["orange"], True)]
    out += [text(f"s12 step {i + 1}", 2.9, 3.6 + 0.6 * i, 9.0, 0.42, [[R(f"{i + 1}  ", 22, MUTED), R(t, 22)]], 22)
            for i, t in enumerate(steps)]
    return out


def s13():
    return claim("s13", "TYPE 1 · Better Approach, Same Setting", S["orange"],
                 [("Baseline:", ["Patel's closed-loop human models / GAP"]),
                  ("Our approach:", ["Encounter-grounded human cost prediction"])],
                 ["Better predictions of delayed human consequences", "lead to better intervention decisions."])


def s14():
    return risk("s14", "Encounter-based reactions already exist", S["orange"],
                ["Patel's scripted user reacts at the point of need.", "Human belief modeling is established."],
                ["Does encounter-grounded cost prediction improve", "real-world validity and decisions?"])


def s15():
    modes = [("OBSERVE ", "· Passive monitoring"), ("LOOK    ", "· Active sensing"), ("ASK     ", "· Active querying")]
    out = [C("s15 statement", 2.7, 0.55, "A robot cannot always know enough from passive observation", 24, S["green"],
             True),
           C("s15 three", 3.33, 0.35, "Three possibilities", 16, MUTED)]
    out += [text(f"s15 mode {k.strip().lower()}", 4.45, 3.72 + 0.45 * i, 6.0, 0.42, [[R(k, 22, INK, True), R(v, 22)]], 22)
            for i, (k, v) in enumerate(modes)]
    out += [C("s15 question label", 5.3, 0.35, "Main question", 16, MUTED, True),
            C("s15 question", 5.7, 0.5, "Which information is worth acquiring?", 24, INK, True)]
    return out


def s16():
    return entries("s16", [("Patel et al., 2023 · SLaTe-PRO", True, 26, ["User queries selected by Expected Information Gain"]),
                           ("Greigarn et al., 2019", False, 24, ["Task-oriented active sensing"]),
                           ("Ernst et al., 2026", False, 24, ["What / how / when to observe"])], gap=0.4)


def s17():
    return [C("s17 main", 2.7, 0.55, "One Information Acquisition System", 30, S["green"], True),
            C("s17 mode 1", 3.6, 0.42, "Passive observation", 22),
            C("s17 mode 2", 4.1, 0.42, "Active sensing", 22),
            C("s17 mode 3", 4.6, 0.42, "Active querying", 22),
            line("s17 separator", CX - 2.0, 5.3, CX + 2.0, 5.3, RULE, 0.75, tail=None),
            C("s17 connect", 5.55, 0.42, "Different costs · Different information · Same assistance decision", 20, INK,
              True)]


def s18():
    return claim("s18", "TYPE 2 · Problem-Setting Extension", S["green"],
                 [("Patel:", ["Routine observations + optional user queries"]),
                  ("Our extension:", ["Costly, multimodal acquisition", "under partial observability"])],
                 ["Decision-aware acquisition improves assistance", "at comparable observation cost."])


def s19():
    return risk("s19", "Decision-aware sensing already exists", S["green"],
                ["Information may not change the intervention.", "Extra observations may explain all the gains."],
                ["Better human outcomes under matched acquisition costs?"])


def s20():
    items = [("Line 2 Literature", "Anticipatory Planning · Future Costs"),
             ("Datasets & Simulators", "Household Routines · Human Behavior"),
             ("Further Investigation", "Claims · Baselines · Real-World Validation")]
    out = []
    for i, (h, t) in enumerate(items):
        y = 1.85 + 1.6 * i
        out += [text(f"s20 item {i + 1}", 3.2, y, 8.5, 0.55, [[R(f"{i + 1}.", 28, S["pink"], True), R(" " + h, 26, INK, True)]], 26),
                text(f"s20 item {i + 1} line", 3.2, y + 0.65, 9.0, 0.42, t, 20)]
    return out


# number: (part, module heading, tag, builder, manifest fields)
REG = "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register.md"
REG2 = "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register-redesign.md"
W07 = "weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md"
F1 = "weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md"
SLACK = "weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Tom_Suggestion_in_Slack.md"
RES = "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT I/act1_build/act1_notes.md === 1-6"
LIT = ["declared prior"]
SL = {
    2: (1, "Overview", None, s02, dict(role="section", visual="statement", beat="p1-overview", focal_points=1,
        message="Patel and Chernova 2026 is the common framework for all three ideas", evidence=[REG + " L1-3"])),
    3: (1, "Existing Work: Patel's Formulation", None, s03, dict(
        role="mechanism", visual="code", beat="p1-formulation", focal_points=1, claim_status="verified", info_source=LIT,
        message="Patel's formalism scores the robot by E[dV - dC] against a no-robot trajectory and defines Type 1 and Type 2 claims",
        evidence=[REG + " L1-3 (§II-A Eqs. 1-6, §III-A3)", SLACK])),
    4: (2, "Overview", None, s04, dict(role="science", visual="statement", beat="i1-overview", focal_points=1,
        message="Idea 1 asks what a proactive household robot should maintain over time", evidence=[W07 + " §1-3"])),
    5: (2, "Existing Work", None, s05, dict(
        role="comparison", visual="comparison", beat="i1-existing", focal_points=1, claim_status="interpretation",
        info_source=LIT, message="Existing work emphasizes task-centered assistance or placement-centered organization",
        evidence=[REG + " L1-1..3, L3-1, R-1..R-3"])),
    6: (2, "What We Do", "W07 formulation", s06, dict(
        role="science", visual="statement", beat="i1-what", focal_points=1,
        message="Our formulation covers WHERE, WHEN and OVER TIME with two separate human outcomes",
        evidence=[W07 + " eq. 1-7", F1])),
    7: (2, "Our Claim: Type 2", None, s07, dict(
        role="science", visual="comparison", beat="i1-claim", focal_points=1, claim_status="hypothesis",
        message="Idea 1 extends Patel's goal-value setting with persistent household-state value as a Type 2 claim",
        evidence=[W07 + " eq. 4, 6", REG + " L1-3 (§II-A, §IV-A2)"])),
    8: (2, "Potential Risk", None, s08, dict(role="limitations", visual="statement", beat="i1-risk", focal_points=1,
        message="Homeostasis may reduce to another goal that an adapted GAP-style policy handles", evidence=[REG + " L1-3"])),
    9: (3, "Overview", None, s09, dict(role="science", visual="statement", beat="i2-overview", focal_points=1,
        message="Idea 2 predicts the human consequences that arise when the resident later encounters a change",
        evidence=[RES])),
    10: (3, "Existing Work: Closed-Loop Human Response", None, s10, dict(
        role="evidence", visual="statement", beat="i2-existing", focal_points=1, claim_status="verified", info_source=LIT,
        message="Patel's LLM and scripted users and Mangin's POMDP already model human responses and consequences",
        evidence=[REG + " L1-3 (§IV-A1, App. D-B2)", REG2 + " H-3"])),
    11: (3, "Existing Work: Human Beliefs & Encounters", None, s11, dict(
        role="evidence", visual="statement", beat="i2-existing", focal_points=1, claim_status="verified", info_source=LIT,
        message="Belief divergence, false-belief inference about object locations and mutual adaptation have strong precedents",
        evidence=[REG2 + " H-1, H-2, H-4"])),
    12: (3, "What We Do", "proposed", s12, dict(
        role="science", visual="statement", beat="i2-what", focal_points=1,
        message="The proposed model predicts encounters, expectation mismatch, search and recovery, and delayed cost",
        evidence=[RES])),
    13: (3, "Our Claim: Type 1", None, s13, dict(
        role="science", visual="comparison", beat="i2-claim", focal_points=1, claim_status="hypothesis",
        message="Idea 2 claims encounter-grounded cost prediction beats Patel's human models and GAP in the same setting",
        evidence=[REG + " L1-3", REG2 + " H-2, H-3"])),
    14: (3, "Potential Risk", None, s14, dict(role="limitations", visual="statement", beat="i2-risk", focal_points=1,
        message="Encounter reactions and belief models already exist and an authored resident risks circular evaluation",
        evidence=[REG + " L1-3", REG2 + " H-1, H-2"])),
    15: (4, "Overview", None, s15, dict(role="science", visual="statement", beat="i3-overview", focal_points=1,
        message="Idea 3 asks which information is worth acquiring by observing, looking or asking", evidence=[F1])),
    16: (4, "Existing Work", None, s16, dict(
        role="evidence", visual="statement", beat="i3-existing", focal_points=1, claim_status="verified", info_source=LIT,
        message="EIG queries, task-oriented sensing and decision-context observation are established prior art",
        evidence=[REG + " L1-2", REG2 + " I-1, I-2"])),
    17: (4, "What We Do", "proposed", s17, dict(
        role="science", visual="statement", beat="i3-what", focal_points=1,
        message="The proposed system chooses among passive observation, sensing and querying for one assistance decision",
        evidence=["CONTEXT/STATE.md canonical formulation (WAIT/MOVE only)", F1])),
    18: (4, "Our Claim: Type 2", None, s18, dict(
        role="science", visual="comparison", beat="i3-claim", focal_points=1, claim_status="hypothesis",
        message="Idea 3 extends Patel's routine observations and optional queries to costly multimodal acquisition",
        evidence=[REG + " L1-2, L1-3 (Fig. 1, App. B-C)"])),
    19: (4, "Potential Risk", None, s19, dict(role="limitations", visual="statement", beat="i3-risk", focal_points=1,
        message="Decision-aware sensing exists and gains may come from extra information rather than better choices",
        evidence=[REG2 + " I-1, I-2", REG + " R-6, R-7"])),
    20: (0, None, None, s20, dict(role="next", visual="statement", beat="next", focal_points=1,
        message="Next week reads Line 2, searches household datasets and simulators, and sharpens the claims",
        evidence=[SLACK + " 2026-12-11", REG + " L2-1..L2-4"])),
}
SESSION = {1: ("Framing", "Part 1: Basic formulation"), 0: ("Framing", "Closing"), 2: ("Part 2", None),
           3: ("Part 3", None), 4: ("Part 4", None)}
BEATS = ["cover", "p1-overview", "p1-formulation", "i1-overview", "i1-existing", "i1-what", "i1-claim", "i1-risk",
         "i2-overview", "i2-existing", "i2-what", "i2-claim", "i2-risk", "i3-overview", "i3-existing", "i3-what",
         "i3-claim", "i3-risk", "next"]
KEY = {"i1-claim", "i2-claim", "i3-claim"}
LENS = {
    "2": {"verdict": "PASS", "note": "Literature slides cite paper + year with section receipts in both registers; "
                                     "proposed elements are tagged (s6 W07 formulation, s12/s17 proposed); claim "
                                     "slides carry the visible 'Hypothesis' label."},
    "3": {"verdict": "NA", "note": "No planning-world or simulation result is shown."},
    "7": {"verdict": "PASS", "note": "Each idea names one Type 1/2 claim against a specific paper (Patel 2026 / GAP / "
                                     "SLaTe-PRO) with a discriminating test."},
    "8": {"verdict": "PASS", "note": "Each idea ends with a Potential Risk slide naming the strongest counterargument "
                                     "and a critical test; confounders and falsifiers are in the notes."},
}


def manifest(numbers, scope=None):
    rows = []
    if 1 in numbers:
        rows.append({"number": 1, "deck_slide": 1, "role": "cover", "visual": "statement", "beat": "cover",
                     "focal_points": 1, "message": "Three candidate research directions from a preliminary literature review",
                     "evidence": [SLACK]})
    for n in sorted(x for x in numbers if x != 1):
        part, head, tag, _, f = SL[n]
        sess, sub = SESSION[part]
        row = {"number": len(rows) + 1, "deck_slide": n, "title": " / ".join(PARTS[part][0]),
               "module": head, "session": sess, "session_color": PARTS[part][1], **f}
        if sub:
            row["subsection"] = sub
        rows.append(row)
    m = {"deck": f"{STEM}.pptx" if not scope else f"{STEM} - samples.pptx",
         "status": "Redesign draft for Ruby's review (not frozen); content contract = Ruby's redesign handoff "
                   "(Work chat, 2026-12-14); Gates A-E pre-authorised; original deck untouched.",
         "notes": ["Text-only by Ruby's instruction.",
                   "Session 'Framing' (pink) = Part 1 (slides 2-3) and the closing slide 20 (bookend).",
                   "info_source 'declared prior' on literature slides = the cited paper's own formalism or method."],
         "narrative": {"main_slide_budget": 20,
                       "beats": [dict(id=b, slide_budget=2 if b == "i2-existing" else 1,
                                      **({"key": True} if b in KEY else {})) for b in BEATS]},
         "mentor_lens": LENS, "slides": rows}
    if scope:
        m["scope"] = scope
    return m


def fill_cover(deck, part):
    p = deck.slide(part)
    xml = p.read_text()
    tnr = ('<a:latin typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>'
           '<a:cs typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>')
    xml = xml.replace("<a:t>Homeostasis-at-home</a:t>", "<a:t>Where Next for Homeostasis?</a:t>", 1)
    xml = xml.replace("<a:t>Weekly research topic</a:t></a:r>",
                      "<a:t>Revisiting Proactive Assistance</a:t></a:r>"
                      f'<a:br><a:rPr lang="en-US" sz="2800" dirty="0">{tnr}</a:rPr></a:br>'
                      f'<a:r><a:rPr lang="en-US" sz="2400" dirty="0">{tnr}</a:rPr>'
                      "<a:t>Three Candidate Research Directions</a:t></a:r>", 1)

    def para(t, sz=2000):
        if not t:
            return f'<a:p><a:endParaRPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:endParaRPr></a:p>'
        return f'<a:p><a:r><a:rPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:rPr><a:t>{d.esc(t)}</a:t></a:r></a:p>'

    sub = "".join([para("", 1400), para("W12 · Preliminary Literature Review"), para("", 1400),
                   para("Jingru Zhang · December 14, 2026")])
    xml, k = re.subn(r'(<p:ph type="subTitle" idx="1"/>.*?<a:lstStyle/>).*?(</p:txBody>)',
                     lambda m: m.group(1) + sub + m.group(2), xml, count=1, flags=re.S)
    assert k == 1
    p.write_text(xml)


def build(numbers, out, man_out, scope=None):
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "w", PPTX, PY)
        canv = [n for n in numbers if n != 1]
        mapping, after = {}, "slide1.xml"
        for i, n in enumerate(canv):
            mapping[n] = "slide3.xml" if i == 0 else deck.duplicate("slide3.xml", after)
            after = mapping[n]
        deck.order((["slide1.xml"] if 1 in numbers else []) + [mapping[n] for n in canv])
        if 1 in numbers:
            fill_cover(deck, "slide1.xml")
            deck.add_notes("slide1.xml", notes_for("1"))
        for n in canv:
            part_no, head, tag, builder, _ = SL[n]
            lines, pastel, dark = PARTS[part_no]
            part = mapping[n]
            part_title(deck, part, lines, pastel)
            deck.add_shapes(part, ([module(head, dark, tag)] if head else []) + builder())
            deck.add_notes(part, notes_for(str(n)))
        deck.save(out)
    man_out.write_text(json.dumps(manifest(numbers, scope), indent=1, ensure_ascii=False) + "\n")
    return out


def main():
    if "--samples" in sys.argv:
        sd = SLIDES / "samples_redesign"
        sd.mkdir(exist_ok=True)
        print(build([3, 11, 13, 14], sd / f"{STEM} - samples.pptx", sd / f"{STEM} - samples-manifest.json", "sample"))
    else:
        print(build(list(range(1, 21)), SLIDES / f"{STEM}.pptx", SLIDES / f"{STEM}-manifest.json"))


if __name__ == "__main__":
    main()
