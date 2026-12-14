"""W12 deck "Where Next for Homeostasis?" (13 slides, text-only by Ruby's instruction).

Design authority: weeks/W12_2026-12-14_changing-to-science-paper-research/slides/Slides Instruction.md (Ruby, 2026-12-14).
Template editing with ruby-research-slides v0.3.1 draw.py (no python-pptx / pptxgenjs). All content is native,
editable Consolas text plus a few thin muted connectors; no images, no media, no filled shapes.

    .claude/skills/pptx/.venv/bin/python "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/build/build_w12.py" [--samples]

Writes (slides/):
  20261214 - Homeostasis 12.0 - ZJR.pptx            + -manifest.json      (full deck, Gate D)
  samples/20261214 - Homeostasis 12.0 - ZJR - samples.pptx + -manifest.json  (Gate C: slides 2, 7, 11, 12)
"""
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent              # slides/build
SLIDES = HERE.parent
WS = SLIDES.parents[2]
RS = WS / ".claude/skills/ruby-research-slides"
PPTX = WS / ".claude/skills/pptx"
PY = PPTX / ".venv/bin/python"
sys.path.insert(0, str(RS / "scripts"))
import draw as d  # noqa: E402
from draw import text, line  # noqa: E402

STEM = "20261214 - Homeostasis 12.0 - ZJR"
INK, MUTED = d.INK, d.MUTED
PINK, BLUE, ORANGE, GREEN = (d.SESSION[k] for k in ("pink", "blue", "orange", "green"))
BLUE_D, ORANGE_D = d.DARK["blue"], d.DARK["orange"]
CX = 13.333 / 2


def R(t, size=None, color=None, bold=False):
    return (t, size, color, bold)


def notes_for(key):
    blocks = re.split(r"^=== (\S+)\s*$", (HERE / "w12_notes.md").read_text(), flags=re.M)
    table = {blocks[i]: blocks[i + 1].strip() for i in range(1, len(blocks) - 1, 2)}
    return table[key]


def centred(name, y, h, lines, size, color=INK, bold=False, italic=False):
    return text(name, 0.5, y, 12.333, h, lines, size, color, bold, "ctr", italic=italic)


def down_arrow(name, y0, y1, x=CX):
    return line(name, x, y0, x, y1, MUTED, 1.25)


# ================================================================== slide contents (one function per slide)
def s02():
    code = [
        [R("Human:     ", 22, INK, True), R("a_h = π_h(s, g)", 22)],
        [R("", 10)],
        [R("Robot:     ", 22, INK, True), R("a_r = π_r(g, π_h, s, ξ)", 22)],
        [R("           ", 22), R("# unprompted:  π_r(s, ξ)", 20, MUTED)],
        [R("", 10)],
        [R("Joint:     ", 22, INK, True), R("human + robot → next state", 22)],
        [R("", 10)],
        [R("Objective: ", 22, INK, True), R("maximize E[ΔV − ΔC]", 22)],
        [R("           ", 22), R("# Δ: with robot − without robot", 20, MUTED)],
    ]
    return [
        centred("s02 reference", 1.35, 0.45, [[R("Patel & Chernova, 2026", 20, INK, True),
                                               R(" · Robots That Take Initiative", 20)]], 20),
        text("s02 pseudo-code", 3.05, 2.1, 8.3, 3.0, code, 22),
        text("s02 simplified label", 3.05, 5.05, 8.3, 0.35, "Simplified from Patel & Chernova (2026)", 14, MUTED,
             italic=True),
        line("s02 separator", 2.4, 5.78, 10.93, 5.78, "B9B3A6", 0.75, tail=None),
        text("s02 type 1", 0.67, 6.0, 6.0, 0.85, [[R("Type 1", 22, INK, True)],
                                                  [R("Better approach, same setting", 20)]], 20, align="ctr"),
        text("s02 type 2", 6.67, 6.0, 6.0, 0.85, [[R("Type 2", 22, INK, True)],
                                                  [R("Meaningful variation of the setting", 20)]], 20, align="ctr"),
    ]


def s03():
    lx, rx = 0.95, 6.95
    return [
        text("s03 task heading", lx, 2.0, 5.7, 0.5, "Task-Centered Assistance", 26, INK, True),
        text("s03 task phrases", lx, 2.75, 5.7, 0.9, ["Anticipate human needs", "Support ongoing / future tasks"], 20),
        text("s03 task refs", lx, 4.05, 5.7, 1.6, ["Patel et al., 2023", "Patel & Chernova, 2026",
                                                  "Zhang et al., 2026", "Lee et al., 2026"], 18, INK, True),
        text("s03 placement heading", rx, 2.05, 5.9, 0.45, "Placement-Centered Organization", 22, INK, True),
        text("s03 placement phrases", rx, 2.75, 5.7, 0.9, ["Learn acceptable arrangements",
                                                          "Restore object placements"], 18),
        text("s03 placement refs", rx, 4.05, 5.7, 1.6, ["Housekeep, 2022", "My House, My Rules, 2021",
                                                       "TidyBot, 2023", "ConSOR, 2023"], 18, MUTED),
    ]


def fit_title(deck, part):
    """Widen the template title box symmetrically (centre unchanged): x 0.5 -> 0.25 in, w 12.33 -> 12.83 in, side
    insets 0. 41-42 character titles otherwise wrap in the LibreOffice review render (DejaVu Sans Mono is ~9.5 %
    wider than Consolas); in PowerPoint they fit either way."""
    p = deck.slide(part)
    xml = p.read_text()
    old = '<a:off x="457200" y="442649"/><a:ext cx="11277600" cy="646331"/>'
    assert xml.count(old) == 1, part
    xml = xml.replace(old, '<a:off x="228600" y="442649"/><a:ext cx="11734800" cy="646331"/>', 1)
    xml = xml.replace('<a:bodyPr wrap="square" rtlCol="0"><a:spAutoFit/>',
                      '<a:bodyPr wrap="square" lIns="0" rIns="0" rtlCol="0"><a:spAutoFit/>', 1)
    p.write_text(xml)


def central_phrase(y, h, lines, size):
    return centred("!!central phrase", y, h, lines, size, BLUE, True)


def s04():
    rows = [("WHERE    ", "·  Household-specific preferences"),
            ("WHEN     ", "·  Unfinished activities & future needs"),
            ("OVER TIME", "·  Desirable states without explicit tasks")]
    out = [central_phrase(1.75, 0.7, "Persistent Household-State Maintenance", 32)]
    for i, (k, v) in enumerate(rows):
        out.append(text(f"s04 {k.strip().lower()}", 2.3, 3.15 + 1.0 * i, 9.8, 0.5,
                        [[R(k, 24, INK, True), R(" " + v, 22)]], 22))
    return out


def s05():
    # Shape order (not z-relevant, nothing overlaps): the label 'Hypothesis' comes last and right after a sentence
    # ending in '.', because the inspector concatenates shape text without separators when it looks for the label.
    return [
        centred("s05 claim type", 1.38, 0.4, [[R("Type 2 · Problem Variation", 20, BLUE_D, True)]], 20),
        central_phrase(2.0, 1.5, ["Persistent State Value", "+ Latent Activity Needs"], 40),
        text("s05 test label", 1.4, 5.6, 2.2, 0.4, "Test", 20, INK, True),
        text("s05 test", 3.7, 5.6, 9.1, 0.4, "Task-oriented baselines vs. state-aware interventions", 20),
        text("s05 hypothesis", 3.7, 4.35, 9.1, 0.8, ["Task-oriented assistance may be insufficient",
                                                     "for long-term household maintenance."], 20),
        text("s05 hypothesis label", 1.4, 4.35, 2.2, 0.4, "Hypothesis", 20, INK, True),
    ]


def s06():
    x0 = 2.1
    refs = [("Zhang et al., 2026          ", "· Non-interruption"),
            ("Lee et al., 2026            ", "· Activity-phase memory"),
            ("Courteous Anticipation, 2026", "· Future costs of other agents")]
    out = [
        text("s06 patel", x0, 1.45, 9.5, 0.55, "Patel & Chernova, 2026", 28, INK, True),
        text("s06 closed loop", x0, 2.2, 9.5, 0.45, "Closed-loop human adaptation", 22),
        text("s06 responses", x0, 2.8, 9.5, 0.45, [[R("LLM response:  ", 22), R("accept · undo · redirect", 22,
                                                                                ORANGE_D, True)]], 22),
        line("s06 separator", x0, 3.85, x0 + 3.6, 3.85, "B9B3A6", 0.75, tail=None),
    ]
    for i, (k, v) in enumerate(refs):
        out.append(text(f"s06 ref {i + 1}", x0, 4.25 + 0.55 * i, 9.8, 0.4, [[R(k, 18, INK, True), R(" " + v, 18)]],
                        18))
    return out


def s07():
    steps = ["Robot changes the environment", "Resident continues their activities",
             "Resident encounters the changed state"]
    out = []
    for i, s in enumerate(steps):
        y = 1.95 + 1.0 * i
        out.append(centred(f"s07 step {i + 1}", y, 0.45, s, 24, INK, True))
        out.append(down_arrow(f"s07 arrow {i + 1}", y + 0.55, y + 0.9))
    out += [centred("s07 outcomes", 4.92, 0.6, "Accept · Search · Correct · Adapt", 30, ORANGE, True),
            centred("s07 properties", 6.15, 0.4, "Delayed · Context-dependent · Sometimes unobserved", 20)]
    return out


def s07_front():
    """Placed before the title in shape order so the inspector's concatenated text starts with 'Proposed'."""
    return [centred("s07 proposed label", 1.3, 0.35, "Proposed human-response model", 16, MUTED, italic=True)]


def s08():
    return [
        centred("s08 statement", 1.65, 0.6, "From Measuring Effort to Anticipating Effort", 32, ORANGE, True),
        centred("s08 effort terms", 2.85, 0.45, "Search · Retrieve · Clear · Recover", 22),
        centred("s08 unequal costs", 3.45, 0.45, "Unequal placement costs", 22),
        centred("s08 encounters", 4.05, 0.45, "Future human encounters", 22),
        down_arrow("s08 implication arrow", 4.75, 5.25),
        centred("s08 decision", 5.45, 0.45, "Choose interventions for better expected human outcomes", 22, INK, True),
    ]


def claim_block(key, y, kind, head, what, question):
    return [
        text(f"s09 {key} heading", 2.0, y, 9.6, 0.5, [[R(kind, 26, ORANGE_D, True), R(" · " + head, 26, INK, True)]],
             26),
        text(f"s09 {key} what", 2.0, y + 0.65, 9.6, 0.42, what, 22),
        text(f"s09 {key} question", 2.0, y + 1.2, 9.6, 0.42, question, 20, INK, italic=True),
    ]


def s09():
    return (claim_block("model", 1.5, "Type 2", "Closed-Loop Human Model", "Encounter-conditioned adaptation",
                        "Do different human models change policy evaluation?")
            + [line("s09 separator", 2.0, 3.75, 11.33, 3.75, "B9B3A6", 0.75, tail=None)]
            + claim_block("policy", 4.2, "Type 1", "Assistance Policy", "Human-cost-aware intervention planning",
                          "Can anticipated human costs improve decisions?"))


def s10():
    steps = ["Predict future object usage", "Estimate uncertainty", "Select an informative query",
             "Update predictions from the answer"]
    out = [centred("s10 paper", 1.45, 0.45, [[R("Patel et al., 2023", 24, INK, True),
                                             R(" · SLaTe-PRO", 24, INK, True)]], 24)]
    for i, s in enumerate(steps):
        out.append(text(f"s10 step {i + 1}", 3.75, 2.35 + 0.55 * i, 8.0, 0.42,
                        [[R(f"{i + 1}  ", 22, MUTED), R(s, 22)]], 22))
    out += [down_arrow("s10 arrow", 4.75, 5.15),
            centred("s10 information gain", 5.35, 0.6, "Expected Information Gain · Entropy Reduction", 30, GREEN, True)]
    return out


MODES = [("passive", "Passive Observation", "Observe routines · WAIT for evidence", "current"),
         ("sensing", "Active Sensing", "Choose when / where to LOOK", "proposed"),
         ("querying", "Active Querying", "Choose when / what to ASK", "proposed")]


def s11():
    out = []
    for i, (k, head, what, tag) in enumerate(MODES):
        y = 1.75 + 1.65 * i
        out += [text(f"!!mode {k}", 3.0, y, 6.4, 0.5, head, 26, INK, True),
                text(f"s11 {k} line", 3.0, y + 0.6, 9.0, 0.42, [[R(what, 20), R(f"   ({tag})", 16, MUTED)]], 20)]
    return out


def s12():
    cols = [1.2, 4.867, 8.533]
    out = []
    for (k, head, _, _), x in zip(MODES, cols):
        out.append(text(f"!!mode {k}", x, 1.4, 3.6, 0.4, head, 16, MUTED, True, "ctr"))
    out += [line("s12 converge passive", 3.0, 1.9, 6.2, 2.42, MUTED, 1.0),
            line("s12 converge sensing", CX, 1.9, CX, 2.42, MUTED, 1.0),
            line("s12 converge querying", 10.333, 1.9, 7.133, 2.42, MUTED, 1.0),
            centred("s12 decision value", 2.55, 0.65, "Information Gain → Decision Value", 36, GREEN, True),
            centred("s12 question 1", 4.05, 0.45, "Will this information change our action?", 22),
            centred("s12 question 2", 4.75, 0.45, "Will it improve human outcomes?", 22),
            centred("s12 question 3", 5.45, 0.45, "Is it worth the observation cost?", 22)]
    return out


def s13():
    items = [("Line 2 Literature", "Anticipatory planning · Future human costs"),
             ("Datasets & Simulators", "Household routines · Preferences · Human interaction"),
             ("Further Investigation", "Concrete claims · Baselines · Real-world grounding")]
    out = []
    for i, (head, what) in enumerate(items):
        y = 1.75 + 1.65 * i
        out += [text(f"s13 step {i + 1}", 3.0, y, 8.0, 0.55, [[R(f"{i + 1}", 28, PINK, True),
                                                             R(" · " + head, 26, INK, True)]], 26),
                text(f"s13 step {i + 1} line", 3.0, y + 0.65, 9.5, 0.42, what, 20)]
    return out


# ================================================================== slide table + manifest rows
FRAMING = ("Framing", PINK)
IDEA1, IDEA2, IDEA3 = ("Idea 1 · Homeostasis", BLUE), ("Idea 2 · Human consequences", ORANGE), \
    ("Idea 3 · Information acquisition", GREEN)
REG = "weeks/W12_2026-12-14_changing-to-science-paper-research/slides/2026-12-14_source-register.md"
W07 = "weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md"
F1 = "weeks/W11_2026-12-07_closing-the-human-loop/docs/2026-12-03_formulation-addendum-F1_when-censoring.md"
SLACK = "weeks/W12_2026-12-14_changing-to-science-paper-research/meetings/Tom_Suggestion_in_Slack.md"

SLIDES_ = [
    # number, title, builder, session, manifest fields
    (2, "1. Patel's Proactive Assistance Framework", s02, FRAMING,
     dict(role="mechanism", visual="code", beat="framework", focal_points=1, claim_status="verified",
          info_source=["declared prior"],
          message="Patel and Chernova's formalism of human, robot, joint interaction and net effect is the reference frame for typed claims",
          evidence=[REG + " row L1-3 (arXiv 2609.28910 §II-A Eqs. 1-6, §III-A3)", SLACK + " 2026-12-09 (Type 1/2)"])),
    (3, "2. What Existing Work Optimizes", s03, IDEA1,
     dict(role="comparison", visual="comparison", beat="idea1-landscape", focal_points=1,
          claim_status="interpretation", info_source=["declared prior"],
          message="Existing work mainly emphasizes task-centered assistance or placement-centered organization",
          evidence=[REG + " rows L1-1..3, L3-1, L3-3, R-1..R-4"])),
    (4, "2. A State Worth Maintaining", s04, IDEA1,
     dict(role="science", visual="statement", beat="idea1-setting", focal_points=1,
          message="Homeostasis is persistent household-state maintenance across WHERE, WHEN and OVER TIME",
          evidence=[W07 + " sections 1-3", F1])),
    (5, "2. Candidate Claim: Household Homeostasis", s05, IDEA1,
     dict(role="science", visual="statement", beat="idea1-claim", focal_points=1, claim_status="hypothesis",
          message="Idea 1 is a Type 2 variation in which task-oriented assistance may be insufficient for long-term maintenance",
          evidence=[W07 + " section 2", REG + " row L1-3"])),
    (6, "3. How Do Humans Adapt to Assistance?", s06, IDEA2,
     dict(role="evidence", visual="statement", beat="idea2-literature", focal_points=1, claim_status="verified",
          info_source=["declared prior"],
          message="Patel's closed-loop LLM user accepts, undoes or redirects robot moves while related work models other human factors",
          evidence=[REG + " rows L1-3 (§IV-A1, App. D-B2), L3-1, L3-3, L2-4"])),
    (7, "3. Encounter-Conditioned Human Adaptation", s07, IDEA2,
     dict(role="mechanism", visual="temporal", beat="idea2-mechanism", focal_points=1, claim_status="hypothesis",
          info_source=["declared prior"],
          message="In the proposed model human consequences arise later when the resident encounters the changed state",
          evidence=["weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT I/act1_build/act1_notes.md === 1-6",
                    F1, REG + " row L1-3 (scripted user overlap)"])),
    (8, "3. Human Cost in the Decision Process", s08, IDEA2,
     dict(role="science", visual="statement", beat="idea2-decision", focal_points=1,
          message="Placement-dependent delayed human costs could be anticipated to choose WAIT or MOVE",
          evidence=[W07 + " eq. 1-2, 4, 6", SLACK + " 2026-12-09 seeds a, b"])),
    (9, "3. Two Possible Scientific Claims", s09, IDEA2,
     dict(role="science", visual="comparison", beat="idea2-claims", focal_points=2,
          message="Idea 2 yields a Type 2 human-model claim and a Type 1 cost-aware policy claim",
          evidence=[REG + " row L1-3 (baselines: GAP, oracle)"])),
    (10, "4. Learning More Through Queries", s10, IDEA3,
     dict(role="evidence", visual="statement", beat="idea3-baseline", focal_points=1, claim_status="verified",
          info_source=["declared prior"],
          message="SLaTe-PRO asks the user the query with the highest expected information gain about its predictions",
          evidence=[REG + " row L1-2 (arXiv 2309.06252 §5.2, §7.3)"])),
    (11, "4. Three Sources of Information", s11, IDEA3,
     dict(role="comparison", visual="comparison", beat="idea3-sources", focal_points=1, claim_status="hypothesis",
          info_source=["declared prior"],
          message="Passive observation, active sensing and active querying are acquisition modes with different costs",
          evidence=[F1, REG + " row L1-3 (Fig. 1, App. B-C)"])),
    (12, "4. From Information Gain to Decision Value", s12, IDEA3,
     dict(role="science", visual="statement", beat="idea3-decision-value", focal_points=1,
          message="Information should be acquired for its decision value rather than for entropy reduction alone",
          evidence=[REG + " rows R-6..R-9"])),
    (13, "5. Next Week: Research and Grounding", s13, FRAMING,
     dict(role="next", visual="statement", beat="next", focal_points=1,
          message="Next week reads Line 2, searches datasets and simulators, and sharpens one concrete claim",
          evidence=[SLACK + " 2026-12-11", REG + " rows L2-1..L2-4"])),
]

BEATS = ["opening", "framework", "idea1-landscape", "idea1-setting", "idea1-claim", "idea2-literature",
         "idea2-mechanism", "idea2-decision", "idea2-claims", "idea3-baseline", "idea3-sources",
         "idea3-decision-value", "next"]
KEY_BEATS = {"framework", "idea1-claim", "idea2-claims", "idea3-decision-value"}

MENTOR_LENS = {
    "2": {"verdict": "PASS", "note": "No evidence figures. Literature slides cite paper + year; every literature claim "
                                     "has a section-level receipt in the source register. Proposed elements are "
                                     "labelled (s5 Hypothesis, s7 Proposed, s11 current/proposed)."},
    "3": {"verdict": "NA", "note": "No planning-world or simulation result is shown."},
    "7": {"verdict": "PASS", "note": "Slides 4, 5, 8, 9 and 12 state the Homeostasis questions; each idea names its "
                                     "Type 1/2 comparison to a specific paper."},
    "8": {"verdict": "CONCERN", "note": "Limitations and novelty risks live in the notes (LIMITS), per Ruby's "
                                        "instruction; s7 overlaps Patel's scripted point-of-need user, and the "
                                        "circularity of an authored resident model (s8) needs a misspecification "
                                        "test or real data before any claim is made."},
}


def manifest(numbers, scope=None):
    rows = [{"number": 1, "id": "1", "role": "cover", "visual": "statement", "beat": "opening", "focal_points": 1,
             "message": "Three candidate research directions from a preliminary literature review",
             "evidence": [SLACK]}] if 1 in numbers else []
    for n, title, _, (session, color), fields in SLIDES_:
        if n not in numbers:
            continue
        rows.append({"number": n, "id": str(n), "title": title, "session": session, "session_color": color,
                     **fields})
    for i, r in enumerate(rows, 1):
        r["deck_slide"], r["number"] = r["number"], i
    m = {"deck": f"{STEM}.pptx" if scope is None else f"{STEM} - samples.pptx",
         "status": "Draft for Ruby's review (not frozen). Content contract: slides/Slides Instruction.md (Ruby, 2026-12-14); "
                   "Gates A-E pre-authorised.",
         "notes": ["Text-only deck by Ruby's instruction: no visualisations, media or cards.",
                   "Session 'Framing' (pink) covers slides 1-2 and 13: Ruby asked the closing slide to return to the "
                   "introductory pink, which the skill's colour-uniqueness rule would otherwise forbid.",
                   "info_source 'declared prior' on literature slides = the cited paper's own declared formalism or "
                   "method (Mentor Lens 2 has no literature category)."],
         "narrative": {"main_slide_budget": 13,
                       "beats": [dict(id=b, slide_budget=1, **({"key": True} if b in KEY_BEATS else {}))
                                 for b in BEATS]},
         "mentor_lens": MENTOR_LENS, "slides": rows}
    if scope:
        m["scope"] = scope
    return m


# ================================================================== cover
def fill_cover(deck, part):
    p = deck.slide(part)
    xml = p.read_text()
    tnr = ('<a:latin typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>'
           '<a:cs typeface="Times New Roman" panose="02020603050405020304" pitchFamily="18" charset="0"/>')
    xml = xml.replace("<a:t>Homeostasis-at-home</a:t>", "<a:t>Where Next for Homeostasis?</a:t>", 1)
    xml = xml.replace("<a:t>Weekly research topic</a:t>", "<a:t>Revisiting Proactive Assistance</a:t>", 1)
    # third title line: Three Candidate Research Directions (24 pt)
    third = (f'<a:br><a:rPr lang="en-US" sz="2800" dirty="0">{tnr}</a:rPr></a:br>'
             f'<a:r><a:rPr lang="en-US" sz="2400" dirty="0">{tnr}</a:rPr><a:t>Three Candidate Research Directions</a:t></a:r>')
    xml = xml.replace("<a:t>Revisiting Proactive Assistance</a:t></a:r>",
                      "<a:t>Revisiting Proactive Assistance</a:t></a:r>" + third, 1)

    def para(t, sz=2000):
        if not t:
            return f'<a:p><a:endParaRPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:endParaRPr></a:p>'
        return f'<a:p><a:r><a:rPr lang="en-US" sz="{sz}" dirty="0">{tnr}</a:rPr><a:t>{d.esc(t)}</a:t></a:r></a:p>'

    sub = "".join([para("", 1400), para("Preliminary Literature Review · W12"), para("", 1400),
                   para("Jingru Zhang"), para("2026-12-14")])
    xml, n = re.subn(r'(<p:ph type="subTitle" idx="1"/>.*?<a:lstStyle/>).*?(</p:txBody>)',
                     lambda m: m.group(1) + sub + m.group(2), xml, count=1, flags=re.S)
    assert n == 1, "cover subtitle not found"
    p.write_text(xml)


# ================================================================== build
def build(numbers, out, man_out, scope=None):
    with tempfile.TemporaryDirectory() as tmp:
        deck = d.Deck(RS / "assets/ruby-template.pptx", Path(tmp) / "w", PPTX, PY)
        parts = ["slide1.xml"] if 1 in numbers else []
        canvases = [n for n in numbers if n != 1]
        after = "slide1.xml"
        mapping = {}
        for i, n in enumerate(canvases):
            if i == 0:
                mapping[n] = "slide3.xml"
            else:
                mapping[n] = deck.duplicate("slide3.xml", after)
            after = mapping[n]
        parts += [mapping[n] for n in canvases]
        deck.order(parts)
        if 1 in numbers:
            fill_cover(deck, "slide1.xml")
            deck.add_notes("slide1.xml", notes_for("1"))
        for n, title, builder, (_, color), _ in SLIDES_:
            if n not in numbers:
                continue
            part = mapping[n]
            deck.set_title(part, title, color)
            fit_title(deck, part)
            deck.add_shapes(part, builder())
            if builder is s07:
                xml = deck.slide(part).read_text()
                i = xml.index("<p:sp>")
                deck.slide(part).write_text(xml[:i] + "".join(s07_front()) + xml[i:])
            deck.add_notes(part, notes_for(str(n)))
        deck.save(out)
    man_out.write_text(json.dumps(manifest(numbers, scope), indent=1, ensure_ascii=False) + "\n")
    return out


def main():
    if "--samples" in sys.argv:
        sd = SLIDES / "samples"
        sd.mkdir(exist_ok=True)
        print(build([2, 7, 11, 12], sd / f"{STEM} - samples.pptx", sd / f"{STEM} - samples-manifest.json", "sample"))
    else:
        print(build(list(range(1, 14)), SLIDES / f"{STEM}.pptx", SLIDES / f"{STEM}-manifest.json"))


if __name__ == "__main__":
    main()
