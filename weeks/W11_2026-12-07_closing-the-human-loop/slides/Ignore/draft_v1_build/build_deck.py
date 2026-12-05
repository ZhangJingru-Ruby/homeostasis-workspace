"""Build '20261207 - Homeostasis 11.0 - ZJR - draft v1.pptx' (W11 first full draft for Tom & Yixuan).

    .claude/skills/pptx/.venv/bin/python weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/build_deck.py

Every number on a slide is copied from a receipt under experiments/P4 (or a run file it cites); the per-slide source
list is in the storyboard / evidence map and in each slide's speaker notes (notes_v1.md). All diagrams and plots are
native shapes computed from those numbers; the only embedded media are three GIFs converted from verified Phase IV
MP4s (media/GIF_PROVENANCE.json).
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from deck_lib import *  # noqa: E402,F401,F403

WS = HERE.parents[3]                       # workspace root
WEEK = HERE.parents[1]
SLIDES_DIR = HERE.parent
STEM = "20261207 - Homeostasis 11.0 - ZJR - draft v1"
MEDIA = HERE / "media"
TMP = Path(os.environ.get("DECK_BUILD_TMP", Path(tempfile.gettempdir()) / "w11_deck_draft_v1"))  # build intermediates
G1, G2, G3 = (str(MEDIA / n) for n in ("G1_sensor_loop_futureB.gif", "G2_same_move_two_futures.gif",
                                       "G3_four_cameras_one_instant.gif"))
S1C, S2C, S3C, SBC = PINK, BLUE, GREEN, ORANGE
LIGHT_HELP, LIGHT_HARM, LIGHT_BLUE, LIGHT_ORANGE = "D9E8CF", "F0D2CE", "D6E3EE", "F7DCC8"

slides: list = []
manifest: list = []


def add(slide, role, message, focal, session=None, claim=None, info=None, evidence=None, subsection=None, **kw):
    slides.append(slide)
    message = message.replace("; ", " — ")
    row = {"number": len(slides), "role": role, "message": message, "focal_points": focal}
    if session:
        row["session"] = session
        row["session_color"] = slide.color
    if subsection:
        row["subsection"] = subsection
    if claim:
        row["claim_status"] = claim
    if info:
        row["info_source"] = info
    if evidence:
        row["evidence"] = evidence
    row.update(kw)
    manifest.append(row)


def gif_slide(key, title, path, color):
    w = 10.84
    h = w * 900 / 1600
    s = Slide(key, "content", title, color)
    s.add(Pic("GIF", path, (SLIDE_W - w) / 2, 1.2, w, h))
    return s


# ====================================================================================== ACT I
s = Slide("S01", "cover", cover={"topic": "W11 · Closing the Human Loop",
                                 "date": "2026-12-07 · draft v1 for discussion"})
add(s, "cover", "Homeostasis-at-home W11: closing the human loop", 1)

s = Slide("S02", "section", "I · What we built", S1C)
s.add(text("Subtitle", 1.81, 4.2, 9.71, 0.5, ["Closing the human loop"], sz=20, color=MUTED, align="c"))
add(s, "section", "Act I: what we built", 1, "act1")

# ---------------------------------------------------------------- S03 where we left off
s = Slide("S03", "content", "Where we left off", S1C)
s.add(seg("GoalBar", 0.62, 1.5, 0.62, 2.95, color=PINK_D, lw=4.5),
      text("Goal", 0.85, 1.45, 11.9, 1.6,
           ["{A8434D*:Goal}  A real robot that puts objects away **when** and **where** a person wants — "
            "the WHEN and WHERE are initially unknown and are learned rapidly from observing and interacting "
            "with that person."], sz=19),
      text("W09Head", 0.6, 3.35, 12.0, 0.42, ["After W09 (perception → manipulation), you asked us to:"],
           sz=16, color=MUTED, b=True),
      text("Feedback", 0.6, 3.85, 12.2, 2.7,
           ["1  close the human loop before perfecting perception",
            "2  put observable human behaviour and different preferences into the loop",
            "3  keep a legitimate perception → planning interface",
            "4  handle object correspondence and reconstruction under partial views",
            "5  then return to the scientific Homeostasis question"], sz=17, spc=7),
      tag("Paraphrased from the W09 meeting (ASR transcript, speaker attribution inferred); CONTEXT/MENTOR_LENS.md §A."))
add(s, "science", "Goal: learn this person's WHEN and WHERE for putting things away; W09 asked us to close the "
    "human loop first", 2, "act1")

# ---------------------------------------------------------------- S04 GIF current loop
s = gif_slide("S04", "Today's loop (scripted resident, probe)", G1, S1C)
add(s, "gif", "One simulated episode: the resident cooks, the robot observes and moves the spice, the resident "
    "reacts", 1, "act1", claim="verified", info=["real observation", "simulator truth"],
    evidence=["experiments/P4/media/V6_sensor_prpl_full.mp4 sha256:8f3c97038235e574827f16158093138f49fa48fbe15729d2a7c8c54d70b808f6",
              "weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/media/G1_sensor_loop_futureB.gif",
              "experiments/P4/WP2/REPORT.md"])

# ---------------------------------------------------------------- S05 swimlane of the clip
s = Slide("S05", "content", "What happened in that clip", S1C)
X0, X1, TMAX = 2.75, 12.6, 24.0


def tx(m):
    return X0 + (X1 - X0) * m / TMAX


lanes = [("Resident\n(scripted)", 1.45, 0.8), ("Robot observes\n(RGB-D, 60 s)", 2.45, 0.5),
         ("Robot decides", 3.15, 0.6), ("Robot executes", 3.95, 0.6), ("Human effort\n(evaluator)", 4.75, 0.85)]
for i, (lab, y, h) in enumerate(lanes):
    s.add(text(f"Lane{i}", 0.45, y, 2.2, h, lab.split("\n"), sz=13, b=True, anchor="ctr"),
          seg(f"LaneLine{i}", X0, y + h + 0.05, X1, y + h + 0.05, color="C9C4B8", lw=0.75))
res = [(2.22, 8.61, "fetch spice + bowl,\ncook step 1", LIGHT_ORANGE), (8.61, 12.63, "away\n(spice done)", "E4E1D9"),
       (12.63, 18.16, "back: take bowl,\nprep clear, knead", LIGHT_ORANGE), (22.98, 23.43, "", LIGHT_ORANGE)]
for i, (a, b, lab, f) in enumerate(res):
    s.add(box(f"Res{i}", tx(a), 1.5, tx(b) - tx(a), 0.7, lab.split("\n") if lab else [], sz=11.5, fill=f,
              line=None))
s.add(text("ResCleanup", tx(22.98) - 1.45, 1.5, 1.4, 0.7, ["cleanup", "23.0 min"], sz=11.5, align="r", anchor="ctr"))
for m in range(0, 25):
    s.add(seg(f"Tick{m}", tx(m), 2.58, tx(m), 2.82, color=BLUE_D, lw=1.0))
s.add(text("WaitLbl", tx(0.2), 3.2, 3.6, 0.5, ["WAIT every epoch …"], sz=12, color=MUTED, anchor="ctr"),
      box("MoveDec", tx(10.0) - 1.7, 3.2, 3.4, 0.5, ["10 min: MOVE(spice → storage)"], sz=11.5, fill=LIGHT_BLUE,
          line=BLUE_D),
      text("ProbeLbl", tx(16.2), 3.2, 3.4, 0.5, ["probe: 'resident absent 2 epochs'"], sz=11.5, color=MUTED,
           anchor="ctr"),
      box("Exec", tx(10.0) - 1.55, 4.0, 3.1, 0.5, ["plan + CounterPick · strict ✓"], sz=11.5, fill=LIGHT_HELP,
          line=HELP),
      text("ExecNote", tx(16.2), 4.0, 3.4, 0.5, ["atomic in household time"], sz=11.5, color=MUTED, anchor="ctr"),
      box("EffMove", tx(23.2) - 2.3, 4.82, 2.45, 0.7, ["looks where left,", "then storage: 4.0 s"], sz=11.5,
          fill=LIGHT_HARM, line=HARM),
      box("EffNever", tx(12.8) - 1.25, 4.82, 2.7, 0.7, ["without the MOVE: 6.0 s", "moving the spice aside"],
          sz=11.5, fill="FFFFFF", line=NEUTRAL, dash="dash"),
      seg("Axis", X0, 5.78, X1, 5.78, color=LINEC, lw=1.0))
for m in (0, 5, 10, 15, 20):
    s.add(text(f"AxisLbl{m}", tx(m) - 0.4, 5.82, 0.8, 0.3, [f"{m}"], sz=11, color=MUTED, align="c"))
s.add(text("AxisUnit", X1 - 1.6, 5.82, 1.6, 0.3, ["household min"], sz=11, color=MUTED, align="r"),
      text("Takeaway", 0.6, 6.2, 12.2, 0.45, ["Same MOVE, net effect here +2.0 s: one task removed, one search added."],
           sz=15, b=True, align="c"),
      tag("PrplLab3D sensor-derived tier · household H_AA · Interrupted Cooking future B · seed 100 · simulated "
          "seconds · decision = hand-set probe, not learned"))
add(s, "finding", "The clip, step by step: the robot's MOVE removed one resident task and added one search", 2,
    "act1", claim="verified", info=["real observation", "simulator truth"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p4/runs/wp2/sens_distinct/sensor/"
              "prpl_counter_H_AA_cooking-future_B_ProbeMove_s100/summary.json",
              "experiments/P4/WP2/loop_sens_distinct.json"])


# ---------------------------------------------------------------- S06 / S07 architecture (morph pair)
def architecture(locked: bool):
    s = Slide("S07" if locked else "S06", "content",
              "The robot cannot read the resident" if locked else "One closed loop, two sides", S1C)
    pf = "C4BFB3" if locked else "E7E3DA"
    s.add(Shape("PrivRegion", 0.45, 1.3, 3.55, 4.45, [P("PRIVATE · resident side", sz=12, b=True, color=MUTED)],
                fill="DEDACF", line=MUTED, dash="dash", anchor="t"),
          Shape("RobotRegion", 8.55, 1.3, 4.35, 4.45, [P("PUBLIC · robot side", sz=12, b=True, color=BLUE_D)],
                fill=None, line=BLUE_D, anchor="t"))
    p1 = ["**HouseholdProfile**", "Θ_h, habits: hidden" if locked else "timing habits · acceptable places Θ_h"]
    p2 = ["**Sampled intentions**", "future A/B: hidden" if locked else "activities · durations · future A/B"]
    p3 = ["**ResidentController**", "memory, commitments:", "hidden"] if locked else \
        ["**ActivityProgram +**", "**ResidentController**", "memory · search · cleanup"]
    s.add(box("P1", 0.6, 1.72, 3.25, 0.85, p1, sz=12.5, fill=pf),
          box("P2", 0.6, 2.87, 3.25, 0.85, p2, sz=12.5, fill=pf),
          box("P3", 0.6, 4.02, 3.25, 1.45, p3, sz=12.5, fill=pf),
          arrow("A12", 2.22, 2.57, 2.22, 2.87), arrow("A23", 2.22, 3.72, 2.22, 4.02),
          box("World", 4.75, 2.85, 3.1, 2.2, ["**Shared execution world**", "simulated kitchen:",
                                               "objects · resident body", "· robot"], sz=13, fill="FFFFFF",
              line=LINEC, lw=1.75),
          arrow("Act", 3.85, 4.3, 4.75, 4.3), text("ActLbl", 3.9, 3.95, 0.9, 0.32, ["acts"], sz=11, color=MUTED),
          arrow("Find", 4.75, 4.8, 3.85, 4.8), text("FindLbl", 3.9, 4.85, 0.9, 0.32, ["finds?"], sz=11, color=MUTED))
    rb = [("R1", ["**Perception (RGB-D)**", "declared mounts + own FK" if locked else "objects · identity · person"]),
          ("R2", ["**Public history**", "own observations + feedback" if locked else "+ robot experience"]),
          ("R3", ["**Decision: WAIT or MOVE**", "reads public history only" if locked else "MOVE(object, place)"]),
          ("R4", ["**Local look → planning world**", "built from NaN, per-field ledger" if locked else
                  "reconstructed, not copied"]),
          ("R5", ["**BilevelPlanningAgent**", "plans in the reconstruction" if locked else "+ CounterPick (KinDER)"])]
    for i, (nm, tx_) in enumerate(rb):
        y = 1.72 + i * 0.78
        s.add(box(nm, 8.7, y, 4.05, 0.62, tx_, sz=11.5, fill=LIGHT_BLUE if locked else "EEF3F7", line=BLUE_D))
        if i:
            s.add(arrow(f"RA{i}", 10.72, y - 0.16, 10.72, y))
    s.add(arrow("Obs", 7.85, 3.15, 8.7, 2.05), text("ObsLbl", 7.75, 2.45, 0.9, 0.32, ["RGB-D"], sz=11, color=MUTED),
          arrow("Exe", 8.7, 4.97, 7.85, 4.65), text("ExeLbl", 7.7, 4.95, 1.1, 0.32, ["executes"], sz=11, color=MUTED),
          box("Eval", 2.9, 5.95, 7.55, 0.72,
              ["**Private evaluator** · outcomes + correctness labels: evaluator only" if locked else
               "**Private evaluator** (simulator truth): C_H · M_h · strict MOVE check — never fed to the robot"],
              sz=12, fill="DEDACF", line=MUTED, dash="dash"),
          arrow("EvW", 6.3, 5.05, 6.3, 5.95, dash="dash", color=MUTED),
          arrow("EvP", 2.2, 5.47, 2.9, 6.15, dash="dash", color=MUTED))
    if locked:
        s.add(seg("Boundary", 4.3, 1.3, 4.3, 5.8, color=HARM, lw=3.0, dash="dash"),
              text("BoundaryLbl", 4.4, 1.3, 3.4, 0.62, ["information boundary"], sz=13, b=True, color=HARM))
        s.add(tag("Hidden from the robot: preferences Θ_h · future intentions · object commitments · counterfactual "
                  "outcomes · evaluator labels."))
    else:
        s.add(tag("Same architecture in the symbolic kitchen (T1) and in PrplLab3D (simulated physics); only the world "
                  "and the robot's perception/execution modules change."))
    return s


add(architecture(False), "finding", "Architecture: private resident model, shared world, public robot pipeline, "
    "private evaluator", 2, "act1", claim="verified", info=["declared prior", "real observation", "simulator truth"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/ (episode.py, resident.py, history.py, "
              "prpl_sensor.py, prpl_env.py, meter.py)", "docs/2026-12-04_pipeline_explainer.md"])
add(architecture(True), "morph", "The robot never reads hidden preferences, intentions, commitments or evaluator "
    "labels", 2, "act1")

# ---------------------------------------------------------------- S08 household modeling
s = Slide("S08", "content", "A household = sets of acceptable places", S1C)
s.add(code("Toml", 0.5, 1.45, 6.35, 3.05,
           '[placement.A]   # stores things away\nclear_to = "theta"\n…\ntheta.spice = { default = ["SIDE_COUNTER"] }\n'
           '\n[placement.B]   # keeps things handy\nclear_to = "aside"\n…\n'
           'theta.spice = { default = [\n    "COUNTER_RIGHT", "SIDE_COUNTER"] }',
           sz=13, label="households_kitchen_p4.toml — excerpt (spice only; comments shortened, keys elided …)"))
cols = [("prep", "COUNTER_LEFT"), ("resting", "COUNTER_RIGHT"), ("side counter", "SIDE_COUNTER")]
for j, (a, b) in enumerate(cols):
    s.add(box(f"Hdr{j}", 8.25 + j * 1.55, 1.5, 1.45, 0.7, [f"**{a}**", b], sz=10.5, fill="E3DFD5", line=None))
for i, (hh, cells) in enumerate([("A", ["", "", "θ[0]\nhabitual"]), ("B", ["", "θ[0]\nhabitual", "in Θ\naccepted"])]):
    y = 2.35 + i * 1.0
    s.add(text(f"Row{i}", 7.05, y, 1.15, 0.85, ["**Household**", f"**{hh}**"], sz=12, anchor="ctr", align="c"))
    for j, c in enumerate(cells):
        fill = GREEN if c.startswith("θ") else (LIGHT_HELP if c else None)
        s.add(box(f"C{i}{j}", 8.25 + j * 1.55, y, 1.45, 0.85, c.split("\n") if c else ["—"], sz=12,
                  fill=fill, line="B5B0A5", color=INK if c else MUTED))
s.add(text("Takeaway", 0.6, 4.85, 12.2, 1.0,
           ["Acceptable placement is a **set** Θ_h(o), not one correct destination. Its first entry θ[0] is the "
            "habitual place: where this resident puts things back."], sz=17),
      text("Clear", 0.6, 5.85, 12.2, 0.6, ["Clearing differs too: A puts obstructions back at θ[0]; B pushes them "
                                            "aside on the same counter."], sz=14, color=MUTED),
      tag("Authored simulation configuration (households_kitchen_p4 v1.1, symbolic kitchen T1) — not learned from "
          "people. Every episode starts with all objects on the side counter (S0)."))
add(s, "finding", "Preferences are set-valued per household; the first entry is the habitual place", 2, "act1",
    claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/configs/households_kitchen_p4.toml"])

# ---------------------------------------------------------------- S09 four households
s = Slide("S09", "content", "Four authored households (2 × 2)", S1C)
s.add(box("ColA", 5.25, 1.45, 3.65, 0.95, ["**Placement A · stores away**", "spice: side counter only"], sz=12.5,
          fill="E3DFD5", line=None),
      box("ColB", 9.1, 1.45, 3.65, 0.95, ["**Placement B · keeps handy**", "spice: resting (habitual) or side"],
          sz=12.5, fill="E3DFD5", line=None),
      box("RowA", 0.5, 2.55, 4.6, 1.45, ["**Timing A · short breaks**", "away 3–8 min",
                                         "P(needs spice again) = 0.7", "cleans up afterwards: 0.9"],
          sz=12.5, fill="E3DFD5", line=None, align="l"),
      box("RowB", 0.5, 4.15, 4.6, 1.45, ["**Timing B · long breaks**", "away 12–25 min",
                                         "P(needs spice again) = 0.3", "cleans up afterwards: 0.5"],
          sz=12.5, fill="E3DFD5", line=None, align="l"))
for i, r in enumerate("AB"):
    for j, c in enumerate("AB"):
        s.add(box(f"K{r}{c}", 5.25 + j * 3.85, 2.55 + i * 1.6, 3.65, 1.45, [f"K_{r}{c}"], sz=24, b=True,
                  fill=PANEL, line="B5B0A5"))
s.add(text("Caveat", 0.5, 5.8, 12.3, 1.05,
           ["{A63A3A*:Not a clean factorial.} Each preset moves several parameters together (timing: pause, "
            "resumption, future, cleanup; placement: Θ and clearing). Parameters can be set separately; these "
            "four presets do not."], sz=14),
      tag("Authored TOML presets for the simulation — not a database learned from real people."))
add(s, "finding", "Two timing x two placement presets give four authored households; presets change several "
    "parameters jointly", 2, "act1", claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/configs/households_kitchen_p4.toml",
              "experiments/P4/WP3/REPORT.md §E"])

# ---------------------------------------------------------------- S10 five layers
s = Slide("S10", "content", "From household profile to behaviour", S1C)
layers = [("1  HouseholdProfile", "persistent per household; authored TOML: habits, Θ_h", PANEL),
          ("2  Sampled intentions", "per activity instance: variant, durations, future A/B — drawn once per seed",
           PANEL),
          ("3  ActivityProgram", "authored step structure: cooking(), tea(), reading()", PANEL),
          ("4  Resident primitives", "go · look · take · put · use · wait · acquire · clear_region · put_back",
           PANEL),
          ("5  Actual behaviour", "search, retrieval, clearing, recovery — produced by the executed world",
           LIGHT_HELP)]
for i, (a, b, f) in enumerate(layers):
    y = 1.45 + i * 1.02
    s.add(box(f"L{i}", 0.6, y, 7.6, 0.82, [f"**{a}**", b], sz=13.5, fill=f, line="B5B0A5", align="l"))
    if i:
        s.add(arrow(f"LA{i}", 4.4, y - 0.2, 4.4, y))
s.add(seg("Br1", 8.45, 1.5, 8.45, 4.22, color=LINEC, lw=2), seg("Br1a", 8.3, 1.5, 8.45, 1.5, lw=2),
      seg("Br1b", 8.3, 4.22, 8.45, 4.22, lw=2),
      text("Exo", 8.6, 1.75, 4.25, 2.2, ["**authored / exogenous**", "identical in every robot arm of a matched "
                                         "comparison (same intentions hash)"], sz=13.5),
      text("Mech", 8.6, 4.5, 4.25, 0.8, ["**reusable mechanisms**"], sz=13.5, anchor="ctr"),
      seg("Br2", 8.45, 5.55, 8.45, 6.3, color=HELP, lw=2), seg("Br2a", 8.3, 5.55, 8.45, 5.55, color=HELP, lw=2),
      seg("Br2b", 8.3, 6.3, 8.45, 6.3, color=HELP, lw=2),
      text("Endo", 8.6, 5.45, 4.25, 0.95, ["{3E7A34*:endogenous}", "changes when the robot changes the world"],
           sz=13.5),
      tag("hh2/profile.py (draw_intentions), hh2/activity.py (PROGRAMS), hh2/resident.py (primitives)."))
add(s, "finding", "Profiles and intentions are authored and fixed per matched scenario; actual behaviour is "
    "generated by the executed world", 2, "act1", claim="verified", info=["declared prior", "simulator truth"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/profile.py",
              "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/activity.py"])

# ---------------------------------------------------------------- S11 cooking pseudocode
s = Slide("S11", "content", "Interrupted Cooking: scripted structure", S1C)
s.add(code("Pseudo", 0.5, 1.4, 7.45, 4.85,
           'def cooking(resident, intention):\n'
           '    acquire("spice"); acquire("bowl")          # START accesses\n'
           '    put both on the prep counter\n'
           '    use(cook1_s, ["spice", "bowl"])            # cook step 1\n'
           '    # suspension: the recipe decides what is still needed\n'
           '    bowl.commit  = "parked_needed"\n'
           '    spice.commit = "parked_needed" if future == "A" else "released"\n'
           '    go(AWAY); wait(away_s); go(COUNTER)\n'
           '    if future == "A":                          # needs spice again\n'
           '        acquire("spice", ctx="RESUME")\n'
           '        acquire("bowl",  ctx="RESUME")\n'
           '        use(cook2_s, ["spice", "bowl"]); put both back\n'
           '    else:                                      # B: knead\n'
           '        acquire("bowl", ctx="RESUME")\n'
           '        clear_region("PREP", keep=["bowl"])\n'
           '        put bowl in PREP; use(cook2_s, ["bowl"])\n'
           '    go(AWAY)    # cleanup happens later, separately',
           sz=12.5, label="PSEUDOCODE — simplified from hh2/activity.py · cooking()"),
      box("Now", 8.3, 1.45, 4.5, 0.95, ["**robot decides here**", "resident away; spice + bowl on prep counter"],
          sz=12.5, fill=LIGHT_BLUE, line=BLUE_D),
      arrow("ToA", 9.6, 2.4, 9.2, 3.05), arrow("ToB", 11.5, 2.4, 11.9, 3.05),
      box("FutA", 8.3, 3.05, 2.15, 1.85, ["**Future A**", "needs spice", "+ bowl again", "", "P = 0.7 / 0.3"],
          sz=12, fill=LIGHT_HARM, line=HARM),
      box("FutB", 10.65, 3.05, 2.15, 1.85, ["**Future B**", "needs bowl +", "clear prep", "", "spice done"],
          sz=12, fill=LIGHT_HELP, line=HELP),
      text("Unknown", 8.3, 5.1, 4.5, 1.1, ["The robot does not know", "A or B when it decides."], sz=15, b=True,
           color=BLUE_D, align="c"),
      tag("Authored structure; whether search, retrieval, clearing or recovery happens depends on where objects "
          "actually are. P(A) = 0.7 for timing A, 0.3 for timing B."))
add(s, "finding", "Interrupted Cooking is a scripted program with two futures the robot cannot see when it decides",
    2, "act1", claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/activity.py#cooking"])

# ---------------------------------------------------------------- S12 consequences from the world
s = Slide("S12", "content", "Consequences are generated by the world", S1C)
s.add(text("Rule", 0.6, 1.35, 12.2, 0.9, ["Each primitive is decided at its start with the resident's own knowledge "
                                          "and takes effect at its end — checked against the actual world."], sz=16))
s.add(text("C1Lbl", 0.6, 2.35, 12.2, 0.4, ["**No MOVE** · Future A, resuming"], sz=14, color=MUTED))
c1 = [("go to the prep counter", PANEL), ("look: spice is there", PANEL), ("take it", PANEL)]
c2 = [("go to the prep counter", PANEL), ("look: absent", LIGHT_HARM), ("look in storage: find 4 s", LIGHT_HARM),
      ("take: retrieve 3 s", LIGHT_HARM)]
for i, (lab, f) in enumerate(c1):
    s.add(box(f"A{i}", 0.6 + i * 2.5, 2.8, 2.15, 0.75, [lab], sz=12.5, fill=f, line="B5B0A5"))
    if i:
        s.add(arrow(f"AA{i}", 0.6 + i * 2.5 - 0.35, 3.175, 0.6 + i * 2.5, 3.175))
s.add(text("A_res", 8.1, 2.8, 2.5, 0.75, ["= 0 s effort"], sz=15, b=True, anchor="ctr"))
s.add(text("C2Lbl", 0.6, 3.85, 12.2, 0.4, ["**Robot moved the spice to storage** while the resident was away "
                                           "(resident unaware)"], sz=14, color=MUTED))
for i, (lab, f) in enumerate(c2):
    s.add(box(f"B{i}", 0.6 + i * 2.5, 4.3, 2.15, 0.75, [lab], sz=12.5, fill=f, line="B5B0A5"))
    if i:
        s.add(arrow(f"BA{i}", 0.6 + i * 2.5 - 0.35, 4.675, 0.6 + i * 2.5, 4.675))
s.add(text("B_res", 10.6, 4.3, 2.3, 0.75, ["= 7.0 s effort"], sz=15, b=True, color=HARM, anchor="ctr"),
      text("Cats", 0.6, 5.35, 12.2, 0.95, ["The look at the expected place is nominal activity; every further look "
                                           "is **find**, carrying it back is **retrieve** — the categories of W07 "
                                           "eq. 1."], sz=15),
      tag("Matched PrplLab3D pair, H_AA seed 100, Future A: legacy memory-first search, unaware resident. Declared "
          "TimeModel: look 4 s, take/put 3 s, walk 1 m/s."))
add(s, "finding", "Effort arises when the executed world contradicts the resident's expectation: 0 s vs 7.0 s",
    2, "act1", claim="verified", info="simulator truth",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p4/runs/wp2/sens_distinct/sensor/"
              "prpl_counter_H_AA_cooking-future_A_ProbeMove_s100/resident_actions.jsonl",
              "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py#acquire"])


# ---------------------------------------------------------------- S13 / S14 search (morph pair)
def search(start: bool):
    s = Slide("S14" if start else "S13", "content", "Where does the resident look first?", S1C)
    s.add(seg("Wall", 0.6, 1.55, 9.0, 1.55, color=LINEC, lw=3.0),
          box("Prep", 0.8, 1.62, 2.0, 0.95, ["**prep**", "COUNTER_LEFT"], sz=11.5, fill=PANEL, line="B5B0A5"),
          box("Rest", 2.88, 1.62, 1.85, 0.95, ["**resting**", "COUNTER_RIGHT"], sz=11.5, fill=PANEL, line="B5B0A5"),
          box("Sink", 4.81, 1.62, 1.6, 0.95, ["sink"], sz=11.5, fill="D2CEC4", line=None, color=MUTED),
          box("Side", 6.49, 1.62, 2.3, 0.95, ["**side counter**", "SIDE_COUNTER"], sz=11.5, fill=PANEL,
              line="B5B0A5"),
          Shape("Spice", 8.38, 2.22, 0.26, 0.26, fill="E8833A", line=None),
          box("Resident", 1.55, 3.55, 0.6, 0.6, ["R"], sz=14, b=True, geom="ellipse", fill=PINK, line=None),
          text("TagPrep", 0.8, 2.62, 2.0, 0.35, ["where I left it" if not start else "(old place)"], sz=11,
               color=MUTED, align="c"),
          text("TagRest", 2.88, 2.62, 1.85, 0.35, ["habitual θ[0]"], sz=11, color=MUTED, align="c"),
          text("TagSide", 6.49, 2.62, 2.3, 0.35, ["robot put it here"], sz=11, color=HARM, align="c"))
    pts = {"prep": (1.8, 3.3), "rest": (3.8, 3.3), "side": (7.64, 3.3)}
    seq = [("rest", "✗"), ("side", "✓")] if start else [("prep", "✗"), ("rest", "✗"), ("side", "✓")]
    prev = (2.05, 3.62)
    for k, (where, mark) in enumerate(seq, 1):
        x, y = pts[where]
        ok = mark == "✓"
        s.add(arrow(f"Path{k}", prev[0], prev[1], x - 0.25 if x > prev[0] else x, y + 0.05,
                    color=HELP if ok else HARM, lw=2.0),
              box(f"Step{k}", x - 0.25, y - 0.25, 0.5, 0.5, [str(k)], sz=13, b=True, geom="ellipse",
                  fill=LIGHT_HELP if ok else LIGHT_HARM, line=HELP if ok else HARM))
        prev = (x + 0.25, y)
    ctx = ("**Next day, START a new activity.** The resident was told the spice is on the side counter."
           if start else "**RESUME after a break.** While the resident was away, the robot moved the spice to the "
                         "side counter.")
    s.add(text("Context", 0.6, 4.5, 8.4, 1.1, [ctx], sz=14),
          text("Hh", 0.6, 5.55, 8.4, 0.8, ["Household B: Θ(spice) = [resting, side counter] — the side counter is "
                                           "acceptable, but not habitual."], sz=12.5, color=MUTED))
    if start:
        rp = ["**START**", "context-conditioned:", "habitual θ[0] first,", "then remembered", "",
              "legacy memory-first:", "remembered first → 0 s", "", "{A63A3A*:Same knowledge,}",
              "{A63A3A*:different cost.}"]
    else:
        rp = ["**RESUME**", "1 where I left it", "2 habitual θ[0]", "3 rest of Θ, then any", "  other place",
              "", "Legacy memory-first and", "context-conditioned", "agree here."]
    s.add(text("Panel", 9.35, 1.45, 3.5, 4.9, rp, sz=13.5),
          tag("Search orders are configurable behavioural hypotheses (hh2/resident.py: expected_order, "
              "_acquire_context, search_order) — not established human behaviour."))
    return s


add(search(False), "finding", "When resuming, the resident first looks where they left the object", 2, "act1",
    claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py#expected_order",
              "experiments/P4/WP3/REPORT.md §B"])
add(search(True), "morph", "When starting a new activity, the context-conditioned resident looks at the habitual "
    "place first, even when informed", 2, "act1")

# ---------------------------------------------------------------- S15 memory
s = Slide("S15", "content", "What the resident knows: memory", S1C)
src = [("Own actions", "take → held · put → that place"),
       ("Inspections", "sees what is where it looks; notes absence"),
       ("Informed (diagnostic)", "told where the robot put it"),
       ("Witnessed MOVE", "{A63A3A:legacy rule = timing artefact}")]
for i, (a, b) in enumerate(src):
    y = 1.5 + i * 1.18
    s.add(box(f"Src{i}", 0.6, y, 3.9, 0.95, [f"**{a}**", b], sz=12.5, fill=PANEL, line="B5B0A5",
              dash="dash" if i == 3 else None),
          arrow(f"SrcA{i}", 4.5, y + 0.47, 5.2, 3.75))
s.add(box("Memory", 5.2, 3.2, 3.2, 1.1, ["**Memory**", "one believed place", "per object"], sz=13.5,
          fill=LIGHT_HELP, line=HELP),
      box("Cleanup", 8.95, 1.5, 3.9, 3.0,
          ["**Cleanup is its own context**", "", "after an activity: wait, then put released objects back at θ[0] "
           "(tidy — not in eq. 1)", "", "absent where left → search (find), or 'trust': assume it was put away"],
          sz=12.5, fill=PANEL, line="B5B0A5", align="l", anchor="t"),
      text("Witness", 0.6, 6.25, 12.2, 0.6, ["'Witnessed' fired only while the resident was already walking away "
                                             "(80/80): not used as evidence until defined physically."], sz=12.5,
           color=HARM),
      tag("Placement-level memory, provenance logged per update (own_action · inspection · informed · witnessed · "
          "assumption(trust)). hh2/resident.py."))
add(s, "finding", "Memory changes only through the resident's own actions, inspections and declared awareness; "
    "cleanup is a separate context", 2, "act1", claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py", "experiments/P4/WP3/REPORT.md §A"])

# ---------------------------------------------------------------- S16 tea
s = Slide("S16", "content", "Adding an activity: tea", S1C)
s.add(code("TeaCode", 0.5, 1.4, 6.75, 4.95,
           'def tea(r, act, v):\n'
           '    yield from make_room(r, act, 2)\n'
           '    for o in ("mug", "tin"):\n'
           '        r._set_commit(act, o, "held")\n'
           '        hows[o] = yield from r.acquire(act, o)\n'
           '    …   # bring both to the worktop, scoop\n'
           '    r._set_commit(act, "tin", "released")\n'
           '    r._set_commit(act, "mug", "parked_needed")\n'
           '    yield from r.go(AW, "activity", act)\n'
           '    yield from r.wait(v["steep_s"], "steep", act)\n'
           '    if v["variant"] == "forget":\n'
           '        r._event(act, "abandon", "forgot the tea")\n'
           '        return\n'
           '    …\n'
           '    how = yield from r.acquire(act, "mug", ctx="RESUME")\n'
           '    …   # drink, put the mug down, leave',
           sz=12, label="CODE EXCERPT — hh2/activity.py · tea() (lines elided …)"),
      text("Reused", 7.6, 1.4, 5.25, 1.6, ["{3E7A34*:Reused unchanged}", "acquire (START / RESUME search) · go · "
                                           "put · use · wait · commitments · memory · Effort/Burden meter"],
           sz=13),
      text("Authored", 7.6, 3.05, 5.25, 1.6, ["{2F5F86*:Authored for tea}", "one program function (~40 lines) · one "
                                              "registry + requirements entry · one timing block per habit"],
           sz=13),
      text("NotAuto", 7.6, 4.7, 5.25, 1.7, ["{A63A3A*:Still not automatic}", "no synthesis from language goals · new "
                                            "objects need scene binding, perception, manipulation · one activity at "
                                            "a time"], sz=13),
      tag("Tea runs in the symbolic kitchen and the 7+7 deployments; not executed in PrplLab3D (tin lives in a "
          "drawer the robot cannot open)."))
add(s, "finding", "A new activity reuses the resident primitives; the program, its requirements and its timing "
    "block are still authored", 2, "act1", claim="verified", info="declared prior",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/activity.py#tea", "experiments/P4/WP3/REPORT.md §E"])

# ---------------------------------------------------------------- S17 decision → motion
s = Slide("S17", "content", "From a household decision to motion", S1C)
s.add(box("Decision", 0.6, 1.5, 4.6, 0.85, ["MOVE(spice, COUNTER_RIGHT)"], sz=19, b=True, fill=CODE_BG, line=None),
      text("DecCap", 0.6, 2.4, 4.6, 0.4, ["one household-level decision"], sz=12.5, color=MUTED, align="c"),
      arrow("DecArrow", 5.35, 1.92, 6.25, 1.92, lw=2.5),
      box("Motion", 6.35, 1.5, 6.45, 0.85, ["**266 low-level steps:** navigate · approach ·",
                                            "grasp · lift · retreat · retract · transfer · place"], sz=12.5, fill=PANEL,
          line="B5B0A5"),
      text("MotCap", 6.35, 2.4, 6.45, 0.4, ["demo MOVE: planned in 6.9 s, executed open-loop"], sz=12.5, color=MUTED,
           align="c"))
steps = [("RGB-D capture", "sensor", LIGHT_BLUE), ("objects +\nidentity", "sensor + declared", LIGHT_BLUE),
         ("public\nhistory", "public", LIGHT_HELP), ("WAIT /\nMOVE", "probe today", LIGHT_HELP),
         ("local look", "own wrist cam", LIGHT_BLUE), ("planning\nworld", "sensed + declared", LIGHT_ORANGE),
         ("planner +\nCounterPick", "KinDER, reused", PANEL), ("strict\ncheck", "evaluator only", "D3CFC4")]
for i, (a, b, f) in enumerate(steps):
    x = 0.57 + i * 1.535
    s.add(box(f"St{i}", x, 3.3, 1.4, 1.05, a.split("\n"), sz=12.5, b=True, fill=f, line="9A958A",
              dash="dash" if i == 7 else None),
          text(f"StL{i}", x - 0.05, 4.4, 1.5, 0.55, [b], sz=10.5, color=MUTED, align="c"))
    if i:
        s.add(arrow(f"StA{i}", x - 0.135, 3.825, x, 3.825))
leg = [(LIGHT_BLUE, "robot sensing"), (LIGHT_HELP, "public decision layer"), (LIGHT_ORANGE, "reconstructed"),
       ("D3CFC4", "private evaluator")]
for i, (f, lab) in enumerate(leg):
    s.add(Shape(f"LegSw{i}", 0.6 + i * 3.1, 5.35, 0.3, 0.3, fill=f, line="9A958A"),
          text(f"LegT{i}", 0.95 + i * 3.1, 5.28, 2.7, 0.45, [lab], sz=12.5, anchor="ctr"))
s.add(text("Why", 0.6, 5.95, 12.2, 0.6, ["Region-level state is enough to decide; grasping needs millimetre-level "
                                         "pose — hence a local look right before the MOVE."], sz=14),
      tag("PrplLab3D sensor-derived tier (T3-prpl-sg). The decision rule is a hand-set probe; the learning method "
          "is future work."))
add(s, "finding", "A household decision becomes physical motion through an eight-stage pipeline with explicit "
    "information sources", 2, "act1", claim="verified", info=["real observation", "declared prior", "simulator truth"],
    evidence=["docs/2026-12-04_pipeline_explainer.md", "experiments/P4/WP2/REPORT.md"])

# ---------------------------------------------------------------- S18 perception & identity
s = Slide("S18", "content", "Detecting two boxes ≠ knowing the spice", S1C)
s.add(text("LHead", 0.5, 1.35, 5.9, 0.4, ["**Pixels → 3D points → instances**"], sz=15),
      box("Cam", 0.7, 2.25, 0.6, 0.45, ["cam"], sz=10, fill="CFC9BA", line=None),
      seg("Ray1", 1.3, 2.35, 4.2, 1.95, color=MUTED, lw=1.0), seg("Ray2", 1.3, 2.6, 4.2, 3.05, color=MUTED, lw=1.0),
      Shape("ImgPlane", 2.1, 2.0, 0.08, 0.95, fill=BLUE, line=BLUE_D),
      text("ImgLbl", 1.4, 2.95, 1.6, 0.35, ["pixel (u, v)"], sz=10.5, color=MUTED, align="c"),
      Shape("Pt", 4.15, 2.3, 0.28, 0.28, fill="E8833A", line=None),
      text("PtLbl", 4.5, 2.2, 1.9, 0.5, ["3D point", "(depth Z)"], sz=10.5, color=MUTED),
      text("Eq", 0.5, 3.45, 5.9, 0.85, ["X = (u − c_x)·Z / f_x", "Y = (v − c_y)·Z / f_y"], sz=14),
      text("EqNote", 0.5, 4.3, 5.9, 0.65, ["intrinsics f, c · extrinsics: declared mount or the robot's own FK"],
           sz=12, color=MUTED),
      text("Clusters", 0.5, 5.0, 5.9, 1.3, ["closer than the declared empty-kitchen depth → clusters of box size → "
                                            "instances with a 3D position and colour"], sz=13.5))
s.add(text("RHead", 6.8, 1.35, 6.0, 0.4, ["**Instances → identities over time**"], sz=15))
for j, t_ in enumerate(["t", "t + 60 s", "t + 120 s"]):
    s.add(text(f"T{j}", 8.3 + j * 1.5, 1.8, 1.4, 0.35, [t_], sz=11.5, color=MUTED, align="c"))
for i, (lab, cA, cB, end, endc) in enumerate([("distinct", "E8833A", "3A6FB0", "re-identified by colour", HELP),
                                               ("identical", "E8833A", "E8833A", "ambiguous → no MOVE", HARM)]):
    y = 2.25 + i * 1.45
    s.add(text(f"RowL{i}", 6.8, y, 1.45, 0.9, [f"**{lab}**", "cubes"], sz=12, anchor="ctr"))
    s.add(Shape(f"a{i}0", 8.55, y + 0.15, 0.32, 0.32, fill=cA, line=None),
          Shape(f"b{i}0", 9.05, y + 0.15, 0.32, 0.32, fill=cB, line=None),
          text(f"lab{i}0", 8.3, y + 0.5, 1.4, 0.32, ["spice  bowl"], sz=10, color=MUTED, align="c"),
          box(f"held{i}", 9.85, y + 0.05, 1.3, 0.8, ["both in", "a hand"], sz=10.5, fill="E3DFD5", line=None),
          Shape(f"a{i}2", 11.35, y + 0.15, 0.32, 0.32, fill=cB, line=None),
          Shape(f"b{i}2", 11.85, y + 0.15, 0.32, 0.32, fill=cA, line=None),
          text(f"lab{i}2", 11.1, y + 0.5, 1.4, 0.32, ["bowl  spice" if i == 0 else "?      ?"], sz=10,
               color=MUTED, align="c"),
          text(f"end{i}", 8.3, y + 0.85, 4.5, 0.35, [end], sz=11.5, b=True, color=endc, align="r"))
s.add(text("Rules", 6.8, 5.2, 6.05, 1.5,
           ["same place within 90 s keeps the name", "> 90 s out of view: re-identify by colour",
            "objects in a hand never take a household identity", "ambiguous ⇒ the robot does not act"],
           sz=12.5, bullet=True),
      tag("Start identities (S0) and the empty-kitchen depth are declared calibration inputs (privileged). "
          "hh2/perception_core.py, identity continuity v2.2."))
add(s, "finding", "Detection gives instances; identity needs continuity or appearance, and lookalikes become "
    "ambiguous", 2, "act1", claim="verified", info=["real observation", "declared prior"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/perception_core.py",
              "experiments/P4/WP2/REPORT.md §A, identity history"])

# ---------------------------------------------------------------- S19 execution vs planning world
s = Slide("S19", "content", "Execution world vs planning world", S1C)
s.add(box("ExecW", 0.5, 1.45, 4.1, 4.4, ["**Execution world**", "the simulator where resident and robot act",
                                         "", "true object poses", "resident body (non-colliding proxy)",
                                         "physics, contacts", "", "{A63A3A*:robot never reads object poses}",
                                         "{A63A3A*:from here}"],
          sz=12.5, fill=PANEL, line=LINEC, lw=1.5, anchor="t"),
      arrow("ObsA", 4.6, 2.25, 5.75, 2.25, lw=2.25), text("ObsAL", 4.6, 1.85, 1.2, 0.35, ["RGB-D"], sz=11,
                                                          color=MUTED, align="c"),
      arrow("ExeA", 5.75, 5.3, 4.6, 5.3, lw=2.25), text("ExeAL", 4.55, 5.35, 1.3, 0.55, ["execute", "open-loop"],
                                                        sz=11, color=MUTED, align="c"),
      text("PlanHead", 5.85, 1.4, 7.0, 0.75, ["**Planning world** — robot-built state vector (50 numbers), starts "
                                              "as unknown (NaN), filled field by field:"], sz=12.5),
      Table("Ledger", 5.95, 2.2, [2.55, 4.3],
            [["field", "source"],
             ["robot joints, gripper", "own proprioception"],
             ["kitchen fixture pose", "declared prior (config)"],
             ["box size and type", "declared object model"],
             ["target (spice) pose", "local look: wrist-camera fit"],
             ["other box pose", "seen now · else last-known obstacle or left out"],
             ["unseen box at the destination", {"text": "refuse (conservative mode)", "color": HARM}]],
            row_h=0.44, sz=11.5, body_fill="F7F5F0"),
      text("Perturb", 5.85, 5.4, 7.0, 0.7, ["Control: perturb every true non-robot field → planning vector "
                                            "bit-identical."], sz=13, b=True),
      tag("Demo MOVE ledger: target = local-look fit (1,368 points), bowl = seen now (1,892 points); planning-pose "
          "error ≤ 1.9 mm / 0.2° (evaluator-side). prpl_sensor.build_prpl_planning_obs."))
add(s, "finding", "The planner works in a world rebuilt from permitted sources, not in a copy of the simulator "
    "state", 2, "act1", claim="verified", info=["real observation", "declared prior"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/prpl_sensor.py#build_prpl_planning_obs",
              "experiments/P4/WP2/REPORT.md §C", "experiments/P4/WP2/wp2_controls.json"])

# ---------------------------------------------------------------- S20 planner + CounterPick
s = Slide("S20", "content", "Plan in the model, act in the world", S1C)
s.add(text("HL", 0.5, 1.4, 2.4, 0.6, ["**symbolic**", "skill sequence"], sz=12, color=MUTED),
      box("Op1", 2.95, 1.45, 3.2, 0.55, ["PickCounterLeft(spice)"], sz=13, fill=CODE_BG, line=None),
      arrow("OpA", 6.15, 1.725, 6.65, 1.725), box("Op2", 6.65, 1.45, 3.0, 0.55, ["PlaceRight(spice)"], sz=13,
                                                  fill=CODE_BG, line=None),
      text("LL", 0.5, 2.25, 2.4, 0.6, ["**continuous**", "parameters"], sz=12, color=MUTED),
      text("LLText", 2.95, 2.2, 6.9, 0.75, ["sample base pose and approach → collision-check every motion in the "
                                            "planning world → keep the first feasible plan"], sz=12.5),
      box("OpenLoop", 10.0, 1.45, 2.85, 1.5, ["plans once,", "executes open-loop;", "no feedback into", "the plan"],
          sz=12, fill=LIGHT_ORANGE, line=ORANGE_D),
      seg("Floor", 0.6, 6.35, 8.5, 6.35, color=LINEC, lw=2),
      box("Counter", 5.7, 4.75, 2.8, 1.6, ["countertop", "0.83 m"], sz=11, fill="E2D6C3", line="9A958A"),
      Shape("Cube", 6.55, 4.47, 0.28, 0.28, fill="E8833A", line=None),
      box("Base", 1.0, 5.6, 1.5, 0.75, ["robot base"], sz=10.5, fill=LIGHT_HELP, line=HELP))
path = [((1.75, 5.3), "1 navigate in front"), ((5.95, 4.05), "2 pre-grasp: front, above"),
        ((6.69, 4.3), "3 slide in, close"), ((6.69, 3.7), "4 lift 6 cm"), ((5.7, 3.7), "5 retreat 15 cm"),
        ((3.35, 3.35), "6 retract home")]
for k, ((x, y), lab) in enumerate(path):
    s.add(box(f"P{k}", x - 0.16, y - 0.16, 0.32, 0.32, [str(k + 1)], sz=11, b=True, geom="ellipse", fill="FFFFFF",
              line=BLUE_D, lw=1.5))
    if k:
        (px_, py_), _ = path[k - 1]
        dx, dy = x - px_, y - py_
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L * 0.17, dy / L * 0.17
        s.add(arrow(f"PA{k}", px_ + ux, py_ + uy, x - ux, y - uy, color=BLUE_D, lw=1.25))
s.add(text("PathLbl", 0.6, 3.05, 2.4, 2.2, [lab for _, lab in path], sz=10.5, color=MUTED),
      text("Why", 8.95, 3.2, 3.9, 3.1, ["**Why a new pick skill?**", "The upstream KinDER Pick is a floor skill: "
                                        "its base pose lands inside the counter and its descent is not "
                                        "collision-checked.", "", "**Place** = upstream Place (front approach)."],
           sz=12.5),
      tag("We reuse KinDER's BilevelPlanningAgent (pinned kinder-baselines 0c13d8b) — no new TAMP algorithm. "
          "CounterPick: experiments/w11/p3/counter_skill.py, mode 'top'. Schematic side view."))
add(s, "finding", "The reused bilevel planner plans in the reconstructed world; a new CounterPick skill makes "
    "countertop picks feasible", 2, "act1", claim="verified", info=["declared prior", "real observation"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p3/counter_skill.py", "experiments/P3/WP1/REPORT.md"])

# ---------------------------------------------------------------- S21 validation
s = Slide("S21", "content", "Sensor-derived MOVEs: what we verified", S1C)
nums = [("7 / 7", HELP, "strict MOVEs from sensor-derived state", "distinguishable cubes · 7 matched cases"),
        ("7 / 7", HELP, "human outcomes identical to the privileged reference", "same MOVE epoch, same C_H and M_h"),
        ("0 / 7", BLUE_D, "MOVEs with identical-looking cubes", "identity ambiguous after hand-carry → no action: "
                                                               "safe failure, not re-identification")]
for i, (n, c, a, b) in enumerate(nums):
    x = 0.6 + i * 4.15
    s.add(text(f"N{i}", x, 1.45, 3.85, 0.95, [n], sz=48, b=True, color=c, align="c"),
          text(f"NA{i}", x, 2.45, 3.85, 0.75, [a], sz=14, b=True, align="c"),
          text(f"NB{i}", x, 3.2, 3.85, 0.95, [b], sz=12, color=MUTED, align="c"))
s.add(box("Scope", 0.6, 4.4, 12.2, 2.3,
          ["**Scope of the claim**", "two cube proxies · one transition (prep → storage spot) · 60 s epochs, MOVE "
           "atomic in household time", "declared: kitchen geometry, object model, camera mounts, start identities, "
           "empty-scene depth", "open-loop planning and execution · non-colliding resident proxy",
           "unknown obstacles: a conservative refusal mode exists; the 7/7 run used the legacy mode"],
          sz=12.5, fill=PANEL, line="B5B0A5", align="l", anchor="t", spc=3),
      tag("experiments/P4/WP2/REPORT.md — H_AA/H_AB × futures A/B × seeds 100–102; identity continuity v2.2 "
          "(outcomes identical under v1/v2/v2.2, 15/15 rows)."))
add(s, "finding", "With distinguishable objects the sensor-derived loop matches the privileged loop 7/7; with "
    "lookalikes it does not act", 3, "act1", claim="verified", info=["real observation", "declared prior"],
    evidence=["experiments/P4/WP2/REPORT.md", "experiments/P4/WP2/loop_sens_distinct.json",
              "experiments/P4/WP2/loop_sens_lookalike.json", "experiments/P4/WP2/loop_priv.json"])

# ====================================================================================== ACT II
s = Slide("S22", "section", "II · What we discovered", S2C)
s.add(text("Subtitle", 1.81, 4.2, 9.71, 0.5, ["Helping requires more than manipulation"], sz=20, color=MUTED,
           align="c"))
add(s, "section", "Act II: what we discovered", 1, "act2")

s = Slide("S23", "content", "Correct placement ≠ help", S2C)
s.add(box("Same", 0.6, 2.55, 3.7, 1.7, ["**the same physical MOVE**", "spice: prep counter →", "storage spot,",
                                        "resident away"], sz=13.5, fill=LIGHT_BLUE, line=BLUE_D))
outs = [("A63A3A", "Harmful", "the resident comes back for it (future A) and must search"),
        ("3E7A34", "Helpful", "the next step needs a clear prep counter (future B)"),
        ("7A7A7A", "Neutral", "the resident was told, or nothing needed it"),
        ("9A5418", "Trade-off", "effort saved, but it now sits where this household does not want it")]
for i, (c, a, b) in enumerate(outs):
    y = 1.45 + i * 1.12
    s.add(arrow(f"OA{i}", 4.3, 3.4, 5.0, y + 0.45, color=c, lw=1.75),
          box(f"O{i}", 5.0, y, 7.8, 0.9, [f"{{{c}*:{a}}} — {b}"], sz=13.5, fill=PANEL, line=c, align="l"))
s.add(text("Msg", 0.6, 6.0, 12.2, 0.8, ["WHEN and WHERE are judged by consequences for this person, not by "
                                        "placement accuracy."], sz=17, b=True, align="c"))
add(s, "science", "The same MOVE can be helpful, harmful, neutral or a trade-off depending on the person and the "
    "future", 2, "act2")

s = gif_slide("S24", "Same MOVE, two futures (panels unsynced)", G2, S2C)
add(s, "gif", "PrplLab3D: Never vs the same sensor-derived MOVE, under future A and future B", 1, "act2",
    claim="verified", info=["real observation", "simulator truth"],
    evidence=["experiments/P4/media/V9_matched_pairs_grid.mp4 sha256:ccaaf341351babe38ec9df28c587bac6816765d6ce0eb81846d7b185b2a6bad2",
              "weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/media/G2_same_move_two_futures.gif"])

# ---------------------------------------------------------------- S25 matched outcome bars
s = Slide("S25", "content", "One relocation: −7 s in A, +2 s in B", S2C)
Y0, SC = 3.25, 0.27
s.add(text("YAx", 0.6, 1.4, 6.6, 0.4, ["effort saved ΔE_H = C_H(Never) − C_H(MOVE), seconds"], sz=12, color=MUTED),
      seg("Zero", 0.9, Y0, 6.9, Y0, color=LINEC, lw=1.5),
      Shape("BarA", 1.7, Y0, 1.7, 7.0 * SC, fill=HARM, line=None),
      Shape("BarB", 4.4, Y0 - 2.0 * SC, 1.7, 2.0 * SC, fill=HELP, line=None),
      text("ValA", 1.45, Y0 + 7.0 * SC + 0.05, 2.2, 0.45, ["−7.0 s"], sz=18, b=True, color=HARM, align="c"),
      text("ValB", 4.15, Y0 - 2.0 * SC - 0.5, 2.2, 0.45, ["+2.0 s"], sz=18, b=True, color=HELP, align="c"),
      text("CatA", 1.45, Y0 - 0.45, 2.2, 0.4, ["Future A"], sz=14, b=True, align="c"),
      text("CatB", 4.15, Y0 + 0.08, 2.2, 0.4, ["Future B"], sz=14, b=True, align="c"),
      text("Zl", 0.45, Y0 - 0.32, 0.45, 0.3, ["0"], sz=11, color=MUTED, align="r"),
      text("BrA", 7.4, 1.45, 5.45, 2.05,
           ["**Future A** · needs the spice again", "Never: 0.0 s", "MOVE: 7.0 s — looks in storage 4 s (find), "
            "takes it 3 s (retrieve)", "burden: no change"], sz=12.5),
      text("BrB", 7.4, 3.6, 5.45, 2.4,
           ["**Future B** · needs a clear prep counter", "Never: 6.0 s — moves the leftover spice off the prep "
            "counter (booked as recover)", "MOVE: 4.0 s — at cleanup, looks where they left it, then finds it in "
            "storage (find)", "burden: reduced by 0.018"], sz=12.5),
      tag("PrplLab3D, 7 matched cases (3 A, 4 B), sensor-derived = privileged in 7/7 · memory-first search, unaware "
          "resident · simulated action times (declared TimeModel), not measured human time."))
add(s, "finding", "The same countertop relocation costs 7 s in future A and saves 2 s in future B", 2, "act2",
    claim="verified", info="simulator truth",
    evidence=["experiments/P4/WP2/REPORT.md §D", "experiments/P4/WP2/loop_priv.json",
              "code/homeostasis_p4_worktree/experiments/w11/p4/runs/wp2/priv/privileged/*/summary.json"])

# ---------------------------------------------------------------- S26 equations
s = Slide("S26", "content", "Two outcomes, never one score", S2C)
for x, head, q, eqs, notes_, c in [
    (0.6, "Human Effort", "Did the intervention change what the person had to find, retrieve, clear or recover?",
     ["C_H(π;ω) = Σ_k ( t_find + t_retrieve", "             + t_clear + t_recover )   (1)", "",
      "ΔE_H(π) = E_ω[ C_H(π_0;ω) − C_H(π;ω) ]   (2)"],
     ["π_0 = Never, same exogenous scenario ω", "habitual tidy-up is not counted"], BLUE_D),
    (6.85, "Preference Burden", "How long did the arrangement stay unacceptable to this household?",
     ["M_h(π) = E_ω[ 1/T ∫_0^T D_h(X_t, c_t) dt ]  (4)", "",
      "D_h = 1/|O| Σ_o g_t(o)·1[l_t(o) ∉ Θ_h(o,c_t)] (5)"],
     ["g_t(o) = 1 only for resting objects", "(not held, not needed by an activity)"], ORANGE_D)]:
    k = "L" if x < 3 else "R"
    s.add(text(f"H{k}", x, 1.4, 5.9, 0.5, [head], sz=20, b=True, color=c),
          text(f"Q{k}", x, 1.95, 5.9, 0.95, [q], sz=13.5),
          box(f"E{k}", x, 2.95, 5.9, 1.75, eqs, sz=13.5, fill=PANEL, line=None, align="l"),
          text(f"N{k}", x, 4.8, 5.9, 0.85, notes_, sz=12.5, color=MUTED))
s.add(text("Pair", 0.6, 5.85, 12.2, 0.85, ["Reported as a pair (ΔE_H ↑, M_h ↓), W07 eq. 6 — no scalar. In plots: "
                                           "ΔM_h = M_h(Never) − M_h(π), so positive = burden reduced."], sz=14),
      tag("W07 'From Tidying to Helping' (CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md) = "
          "hh2/meter.py, unchanged."))
add(s, "finding", "Human effort (event time) and preference burden (exposure over time) are kept as two separate "
    "outcomes", 2, "act2", claim="verified", info="simulator truth",
    evidence=["CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md",
              "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/meter.py"])

# ---------------------------------------------------------------- S27 burden semantics
s = Slide("S27", "content", "Burden counts only resting objects", S2C)
BX0, BX1 = 2.3, 12.6


def bx(m):
    return BX0 + (BX1 - BX0) * m / 24.0


s.add(text("Obj", 0.5, 1.4, 12.3, 0.4, ["Spice, future B (household H_AA, Θ = storage spot):"], sz=14, b=True),
      text("RowState", 0.5, 1.95, 1.75, 0.45, ["state"], sz=12, color=MUTED, anchor="ctr"),
      box("SInStore", bx(0), 1.95, bx(2.22) - bx(0), 0.45, ["stored"], sz=10.5, fill=PANEL, line=None),
      box("SHeld", bx(2.22), 1.95, bx(8.61) - bx(2.22), 0.45, ["held / in use: g = 0"], sz=11, fill="E3DFD5",
          line=None),
      box("SRel", bx(8.61), 1.95, bx(24) - bx(8.61), 0.45, ["released (no longer needed): g = 1"], sz=11,
          fill=LIGHT_ORANGE, line=None),
      text("RowNever", 0.5, 2.6, 1.75, 0.45, ["Never"], sz=12, b=True, anchor="ctr"),
      Shape("ExpNever", bx(8.61), 2.65, bx(12.83) - bx(8.61), 0.35, fill=HARM, line=None),
      text("ExpNeverL", bx(12.92), 2.6, 4.9, 0.45, ["off Θ on the prep counter until the resident moves it"],
           sz=11, color=MUTED, anchor="ctr"),
      text("RowMove", 0.5, 3.15, 1.75, 0.45, ["MOVE"], sz=12, b=True, anchor="ctr"),
      Shape("ExpMove", bx(8.61), 3.2, bx(10.0) - bx(8.61), 0.35, fill=HARM, line=None),
      text("ExpMoveL", bx(10.1), 3.15, 5.0, 0.45, ["robot puts it away at 10 min"], sz=11, color=MUTED,
           anchor="ctr"),
      seg("BAxis", BX0, 3.75, BX1, 3.75, color=LINEC, lw=1.0))
for m in (0, 5, 10, 15, 20):
    s.add(text(f"BAx{m}", bx(m) - 0.4, 3.78, 0.8, 0.3, [f"{m}"], sz=11, color=MUTED, align="c"))
s.add(text("BAxU", BX1 - 1.6, 3.78, 1.6, 0.3, ["min"], sz=11, color=MUTED, align="r"),
      text("Calc", 0.5, 4.15, 12.3, 0.5, ["ΔM_h ≈ (4.2 − 1.4 min) × ½ (one of two objects) ÷ 80 min ≈ +0.018"],
           sz=13.5),
      box("Equal", 0.5, 4.85, 12.3, 1.5,
          ["**Two acceptable places: equal burden, unequal access** (household K_AB, embodied, n = 1 per cell)",
           "habitual resting region: C_H 4.0 s · M_h 0.0053      acceptable side counter: C_H 9.8 s · M_h 0.0053"],
          sz=13, fill=PANEL, line=None, align="l", spc=4),
      tag("Spice only; the bowl's later exposure is identical in both arms. g_t(o) = 0 while an object is held or "
          "needed, so a premature MOVE costs no burden."))
add(s, "finding", "Burden only accrues for released objects; two acceptable places can have equal burden but "
    "different access cost", 2, "act2", claim="verified", info="simulator truth",
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p4/runs/wp2/sens_distinct/sensor/"
              "prpl_counter_H_AA_cooking-future_B_*_s100/resident_actions.jsonl",
              "experiments/P4/WP6/REPORT.md §Embodied (2)", "experiments/P4/WP6/embodied_where_probes.json"])

# ---------------------------------------------------------------- S28 probe study design
s = Slide("S28", "content", "Controlled probe study: design", S2C)
s.add(box("Omega", 0.6, 1.55, 2.9, 2.3, ["**matched scenario ω**", "household × seed", "→ same intentions in",
                                         "every arm", "", "4 households × 40 seeds"], sz=12.5, fill=PANEL,
          line="B5B0A5"),
      arrow("OmA", 3.5, 2.7, 3.95, 2.7),
      text("ArmsHead", 4.0, 1.45, 4.3, 0.4, ["**Never** (reference) vs one probe MOVE:"], sz=12.5),
      Table("Grid", 3.95, 1.9, [1.3, 1.0, 1.2, 1.0],
            [["WHEN \\ WHERE", "habitual", "acceptable", "not acc."],
             ["premature", "●", "●", "●"], ["timely", "●", "●", "●"], ["delayed", "●", "—", "—"]],
            row_h=0.45, sz=11.5, body_fill="F7F5F0"),
      arrow("ArA", 8.5, 2.7, 8.95, 2.7),
      box("Res", 8.95, 1.55, 3.9, 2.3, ["**resident assumptions**", "awareness: unaware · informed",
                                        "search: memory-first · context", "cleanup reaction: search · trust"],
          sz=12.5, fill=PANEL, line="B5B0A5", align="l"),
      box("Out", 3.4, 4.1, 6.5, 0.6, ["→ paired outcome per episode: (ΔE_H, ΔM_h) vs Never"], sz=13.5, b=True,
          fill=LIGHT_BLUE, line=BLUE_D),
      text("Defs", 0.6, 4.9, 12.2, 0.95,
           ["premature = target still needed, resident away · timely = released, before the household's own "
            "cleanup · delayed = ≥ 20 min after the activity ends"], sz=12.5, color=MUTED),
      text("Probe", 0.6, 5.85, 12.2, 0.75, ["Probes read the resident's private state: evaluator diagnostics that "
                                            "test the metrics — not policies, not methods."], sz=14, b=True,
           color=HARM),
      tag("Symbolic kitchen (T1), Interrupted Cooking, target spice, dev seeds 140–179 · 15,360 episodes + 12 "
          "embodied · 'witnessed' awareness also run but omitted (timing artefact)."))
add(s, "finding", "Matched evaluator probes vary WHEN, WHERE and resident assumptions to test whether the two "
    "metrics separate mechanisms", 2, "act2", claim="verified", info="simulator truth",
    evidence=["experiments/P4/WP6/REPORT.md", "experiments/P4/WP6/design_and_cells.json",
              "code/homeostasis_p4_worktree/experiments/w11/p4/probes.py"])

# ---------------------------------------------------------------- S29 scatter
s = Slide("S29", "content", "Effort sees WHEN; burden sees WHERE", S2C)
PX0, PY0, XS, YS = 4.65, 3.95, 0.3, 22.0


def ppt(dE, dM):
    return PX0 + dE * XS, PY0 - dM * YS


s.add(seg("XAxis", 0.9, PY0, 8.4, PY0, color=LINEC, lw=1.25), seg("YAxis", PX0, 1.6, PX0, 6.25, color=LINEC,
                                                                       lw=1.25))
for v in (-10, -5, 5, 10):
    x, _ = ppt(v, 0)
    s.add(seg(f"XT{v}", x, PY0 - 0.06, x, PY0 + 0.06, lw=1.0),
          text(f"XTL{v}", x - 0.4, PY0 + 0.08, 0.8, 0.28, [f"{v:+d}"], sz=10.5, color=MUTED, align="c"))
for v in (-0.1, -0.05, 0.05, 0.1):
    _, y = ppt(0, v)
    s.add(seg(f"YT{v}", PX0 - 0.06, y, PX0 + 0.06, y, lw=1.0),
          text(f"YTL{v}", PX0 - 0.85, y - 0.14, 0.78, 0.28, [f"{v:+.2f}"], sz=10.5, color=MUTED, align="r"))
s.add(text("XLab", 0.9, 6.25, 3.0, 0.35, ["effort saved ΔE_H (s) →"], sz=11.5, color=MUTED),
      text("YLab", PX0 + 0.1, 1.45, 2.6, 0.35, ["↑ burden reduced ΔM_h"], sz=11.5, color=MUTED))
pts = [(-8.93, 0.0001, HARM, "premature → habitual", "A, unaware: −8.9 s, ≈0 (n=86)", (0.9, 3.1)),
       (7.65, 0.0577, HELP, "timely → habitual", "B, informed: +7.7 s, +0.058 (n=74)", (5.05, 2.9)),
       (9.6, -0.0723, ORANGE_D, "timely → not acceptable", "B, informed: +9.6 s, −0.072 (n=34)", (4.95, 5.72))]
for i, (dE, dM, c, a, b, (lx, ly)) in enumerate(pts):
    x, y = ppt(dE, dM)
    s.add(Shape(f"Pt{i}", x - 0.13, y - 0.13, 0.26, 0.26, geom="ellipse", fill=c, line=None),
          text(f"PtL{i}", lx, ly, 3.4, 0.62, [f"**{a}**", b], sz=11, color=c))
x0_, ya = ppt(0, 0.0742)
_, yb = ppt(0, 0.0879)
s.add(seg("Dly", x0_, ya, x0_, yb, color=BLUE_D, lw=5),
      text("DlyL", x0_ - 3.55, yb - 0.1, 3.4, 0.62, ["**delayed → habitual**", "0 s, +0.074…+0.088 (n=4/22)"],
           sz=11, color=BLUE_D, align="r"),
      text("Read", 8.85, 1.5, 4.0, 4.6,
           ["{A63A3A*:WHEN error}", "premature: costs effort; burden is blind while the object is still needed", "",
            "{9A5418*:WHERE error}", "not acceptable: saves effort here, costs burden", "",
            "{2F5F86*:Missed opportunity}", "delayed: only burden changes"], sz=12.5),
      tag("Not one frontier: four separate probe cells (context-conditioned search, pooled over households where "
          "the probe fired). T1 symbolic, scripted resident, simulated seconds.", y=6.6, sz=11.5))
add(s, "finding", "Effort registers WHEN errors, burden registers WHERE errors, and delayed MOVEs change only "
    "burden", 2, "act2", claim="verified", info="simulator truth",
    evidence=["experiments/P4/WP6/receipt_table.json (cells_context_v1)", "experiments/P4/WP6/REPORT.md"])

# ---------------------------------------------------------------- S30 resident assumptions flip the sign
s = Slide("S30", "content", "Resident assumptions flip the sign", S2C)


def hbar(prefix, x_lab, x0, y, label, val, sd=None, txt=None, w_lab=3.3, sc=0.3):
    els = [text(f"{prefix}L", x_lab, y, w_lab, 0.5, [label], sz=12.5, anchor="ctr")]
    if val < 0:
        els.append(Shape(f"{prefix}B", x0 + val * sc, y + 0.08, -val * sc, 0.34, fill=HARM, line=None))
    else:
        els.append(seg(f"{prefix}B", x0, y + 0.08, x0, y + 0.42, color=NEUTRAL, lw=3))
    els.append(text(f"{prefix}V", x0 + min(val, 0) * sc - 1.6, y + 0.48, 1.55 + (0 if val < 0 else 0.1), 0.35,
                    [txt or f"{val:+.1f} s"], sz=11.5, b=True, color=HARM if val < 0 else NEUTRAL, align="r"))
    return els


s.add(text("HA", 0.6, 1.4, 5.9, 0.9, ["**Correct WHEN + WHERE, future A**", "timely MOVE to the habitual place"],
           sz=13.5),
      seg("ZA", 5.85, 2.4, 5.85, 4.95, color=LINEC, lw=1.0))
for i, (lab, v, t_) in enumerate([("unaware, searches at cleanup", -3.65, "−3.7 ± 2.3 s"),
                                  ("informed", 0.0, "0.0 s"), ("unaware, trusts it was put away", 0.0, "0.0 s")]):
    s.add(*hbar(f"a{i}", 0.6, 5.85, 2.45 + i * 0.85, lab, v, txt=t_))
s.add(text("HB", 6.85, 1.4, 6.0, 0.9, ["**Acceptable, non-habitual WHERE, next day**", "MOVE to the side counter; "
                                       "resident informed"], sz=13.5),
      seg("ZB", 12.6, 2.4, 12.6, 4.1, color=LINEC, lw=1.0))
for i, (lab, v, t_) in enumerate([("memory-first search", 0.0, "0.0 s"),
                                  ("context-conditioned search", -7.5, "−7.5 ± 4.1 s")]):
    s.add(*hbar(f"b{i}", 6.85, 12.6, 2.45 + i * 0.85, lab, v, txt=t_, w_lab=3.4))
s.add(text("Msg", 0.6, 5.25, 12.2, 0.9, ["Search, awareness and trust are hypotheses we wrote down: this shows the "
                                         "metric is sensitive to them — not which one is true for real people."],
           sz=15),
      tag("T1 symbolic. Left: WP6 cells, context-conditioned search, n = 86. Right: WP3 two-session matrix, K_AB + "
          "K_BB × 40 seeds, 80 matched pairs per cell (73 harm / 7 help)."))
add(s, "comparison", "The same correct MOVE costs effort or nothing depending on assumed resident awareness and "
    "search", 2, "act2", claim="verified", info="simulator truth",
    evidence=["experiments/P4/WP6/receipt_table.json", "experiments/P4/WP3/two_session_matrix.json",
              "experiments/P4/WP3/REPORT.md §C"])

# ---------------------------------------------------------------- S31 metric blind spots
s = Slide("S31", "content", "What the metrics cannot see (yet)", S2C)
s.add(text("List", 0.6, 1.45, 12.2, 4.6,
           ["**Uncharged walking** — after an informed MOVE, the longer walk to the new place counts in no "
            "category (−1.0 to −1.8 s diagnostic)",
            "**Corrections hidden in tidy-up** — fixing a bad placement during habitual cleanup is 'tidy', outside "
            "eq. 1 (e.g. +10.4 s)",
            "**No burden while needed** — g_t(o) = 0 for objects still in use: a premature MOVE costs no burden",
            "**Uncalibrated time** — declared time model (walk 1 m/s, look 4 s, take/put 3 s), not human data",
            "**Awareness artefact** — 'witnessed' fired only mid-walk (80/80): excluded until physically defined",
            "**Circularity** — resident and meter come from the same scripted model: no claim about real effort"],
           sz=14.5, bullet=True, spc=8),
      text("Foot", 0.6, 6.15, 12.2, 0.6, ["No human-subject validation yet. These limits are documented beside "
                                          "eq. 1–5, not patched into them."], sz=14, b=True),
      tag("WP6 REPORT (blind spots, benchmark audit) · WP3 REPORT §A, §D."))
add(s, "limitations", "The metrics have documented blind spots and are not validated against people", 1, "act2")

# ---------------------------------------------------------------- S32 observation problem
s = Slide("S32", "content", "Seeing a person ≠ seeing what they did", S2C)
s.add(text("Intro", 0.6, 1.4, 12.2, 0.75, ["Each level needs more than the one below: identity needs the object in "
                                           "view; interaction needs identity and timing."], sz=14.5))
lv = [("1 · Person", "Is someone at the counter?", ["wall camera: 55/55 detected", "robot parked behind: 0/55"],
       0.6, 4.25, 1.95),
      ("2 · Object identity", "Which object is where?", ["distinct objects: 82–100 %", "identical objects: 1–5 %",
                                                         "after handling"], 4.7, 3.3, 2.9),
      ("3 · Interaction", "Did they use, move, or finish with it?", ["non-use events: 23–48 of 48",
                                                                     "'use' itself: no recogniser"], 8.8, 2.35, 3.85)]
for i, (a, b, ev, x, y, h) in enumerate(lv):
    s.add(box(f"Lv{i}", x, y, 4.0, h, [f"**{a}**", b, ""] + ev, sz=13, fill=[LIGHT_BLUE, "C8DAE8", BLUE][i],
              line=BLUE_D, align="l", anchor="t"))
s.add(tag("Replay on actual PrplLab3D RGB-D renders, 4 cooking traces × 80 min · identity = share of resting-object "
          "captures · event matching ≠ action recognition."))
add(s, "science", "Observing a person, an object's identity and a human-object interaction are three different "
    "problems", 1, "act2")

s = gif_slide("S33", "Four cameras, one instant (replay)", G3, S2C)
add(s, "gif", "The same instant from onboard and external cameras: person and object detections differ by "
    "viewpoint", 1, "act2", claim="verified", info=["real observation", "simulator truth"],
    evidence=["experiments/P4/media/V1_observation_comparison.mp4 sha256:8ebdb15b83a703ced25ef71acd8dae8cd838f7107a680f67ea862d68e65c31b2",
              "weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/media/G3_four_cameras_one_instant.gif"])

# ---------------------------------------------------------------- S34 side elevation
s = Slide("S34", "content", "Why onboard views fail at the counter", S2C)


def hx(yw):
    return 0.9 + yw * 3.2


def vz(z):
    return 6.35 - z * 2.15


s.add(seg("Floor", 0.7, vz(0), 7.75, vz(0), color=LINEC, lw=2), seg("Wall", hx(2.02), 1.45, hx(2.02), vz(0),
                                                                     color=LINEC, lw=2),
      box("Counter", hx(1.39), vz(0.83), hx(2.02) - hx(1.39), vz(0) - vz(0.83), ["counter", "0.83 m"], sz=10.5,
          fill="E2D6C3", line="9A958A"),
      Shape("Upper", hx(1.68), vz(2.0), hx(2.02) - hx(1.68), vz(1.25) - vz(2.0), fill="E2D6C3", line="9A958A"),
      Shape("Obj", hx(1.60) - 0.09, vz(0.83) - 0.18, 0.18, 0.18, fill="E8833A", line=None),
      box("Resident", hx(1.02) - 0.22, vz(1.7), 0.44, vz(0) - vz(1.7), ["R"], sz=12, b=True, fill=PINK, line=None),
      box("RobotBase", hx(0.2) - 0.4, vz(0.335), 0.8, vz(0) - vz(0.335), [], fill=LIGHT_HELP, line=HELP),
      seg("BaseUp", hx(0.2) + 0.4, vz(0.335), hx(1.17), vz(0), color=BLUE_D, lw=1.25, dash="dash"),
      seg("BaseLo", hx(0.2) + 0.4, vz(0.335), hx(0.32) + 0.4, vz(0), color=BLUE_D, lw=1.25, dash="dash"),
      Shape("Wrist", hx(0.45) - 0.08, vz(1.26) - 0.08, 0.16, 0.16, geom="ellipse", fill=BLUE_D, line=None),
      seg("WristLOS", hx(0.45), vz(1.26), hx(1.60), vz(0.83) - 0.09, color=HARM, lw=1.5, dash="dash"),
      seg("Arm", hx(0.2), vz(0.335), hx(0.45), vz(1.26), color="9A958A", lw=3),
      Shape("ExtCam", hx(1.05) - 0.12, vz(1.95) - 0.1, 0.24, 0.2, fill=BLUE_D, line=None),
      seg("ExtLOS", hx(1.05), vz(1.95), hx(1.60), vz(0.83) - 0.09, color=HELP, lw=1.5),
      text("LExt", hx(1.05) - 2.4, vz(1.95) - 0.45, 2.6, 0.4, ["wall RGB-D 1.95 m"], sz=10.5, color=HELP,
           align="r"),
      text("LWrist", 0.6, vz(1.26) - 0.55, 2.3, 0.45, ["wrist cam 1.26 m", "(declared observe pose)"], sz=10,
           color=BLUE_D),
      text("LBase", 0.6, vz(0.335) - 0.62, 2.2, 0.5, ["base cam 0.34 m,", "45° down"], sz=10, color=BLUE_D),
      text("LRes", hx(1.02) - 1.55, vz(0.55), 1.3, 0.35, ["resident"], sz=10.5, color=PINK_D, align="r"),
      text("Pts", 8.1, 1.45, 4.75, 4.9,
           ["the base camera (0.34 m) never sees the 0.83 m worktop",
            "the wrist camera needs a declared 'observe' arm pose to see it at all",
            "a resident at the counter hides the prep slot from the robot parked behind them",
            "the person detector, tuned at 2–3 m, misses a person at ~1 m: 0/55",
            "other viewpoints cost motion: 13 s between views, 114 m per 80 min"],
           sz=12.5, bullet=True, spc=6),
      tag("Geometry from the PrplLab3D AABB audit (WP1.A); schematic side view, not to exact scale."))
add(s, "finding", "Counter height, camera mounting, human occlusion and detector range limit onboard observation",
    2, "act2", claim="verified", info=["declared prior", "real observation"],
    evidence=["experiments/P4/WP1/REPORT.md §A, §C", "experiments/P4/WP1/static.json"])

# ---------------------------------------------------------------- S35 observation configurations
s = Slide("S35", "content", "Observation configurations (replay)", S2C)
BAR0, BSC = 5.55, 0.098
rows = [("G", "Same 60 s sampling, different viewpoint"),
        ("robot parked behind resident (fixed)", 32, "0 m"),
        ("robot visits two viewpoints every minute", 23, "114 m"),
        ("robot looks again only when unsure", 32, "19 m"),
        ("one elevated wall camera", 40, "0 m"),
        ("G", "Same wall camera, different sampling"),
        ("every 60 s", 40, "0 m"),
        ("every 5 s", 48, "0 m")]
y = 1.4
s.add(text("ColEv", BAR0, y - 0.02, 4.8, 0.35, ["non-use events matched (of 48)"], sz=11, color=MUTED),
      text("ColTr", 10.45, y - 0.02, 2.4, 0.35, ["robot travel / 80 min"], sz=11, color=MUTED, align="r"))
y += 0.4
for i, r in enumerate(rows):
    if r[0] == "G":
        s.add(text(f"G{i}", 0.6, y, 9.0, 0.42, [f"**{r[1]}**"], sz=13, color=BLUE_D))
        y += 0.47
        continue
    lab, v, tr = r
    s.add(text(f"RL{i}", 0.6, y, 4.85, 0.45, [lab], sz=12.5, anchor="ctr"),
          Shape(f"RB{i}", BAR0, y + 0.07, v * BSC, 0.31, fill=HELP if v == 48 else BLUE_D, line=None),
          text(f"RV{i}", BAR0 + v * BSC + 0.05, y, 0.8, 0.45, [f"{v}"], sz=12.5, b=True, anchor="ctr"),
          text(f"RT{i}", 10.95, y, 1.9, 0.45, [tr], sz=12.5, align="r", anchor="ctr"))
    y += 0.5
s.add(seg("Max48", BAR0 + 48 * BSC, 1.8, BAR0 + 48 * BSC, y - 0.05, color=MUTED, lw=0.75, dash="dash"),
      text("Caveat", 0.6, y + 0.12, 12.25, 0.95,
           ["Replay of 4 recorded cooking traces on actual PrplLab3D renders: the resident does not react to the "
            "robot · travel from declared kinematics · distinguishable objects · 16 'use' events excluded (no "
            "recogniser) · onboard person detector miscalibrated at near range"], sz=11.5, color=MUTED))
add(s, "finding", "Under these configurations, moving the robot to look did not buy more evidence than a fixed wall "
    "camera; sampling rate mattered most", 2, "act2", claim="verified", info="real observation",
    evidence=["experiments/P4/WP1/REPORT.md §D/E", "experiments/P4/WP1/wp1_table.json"])

# ---------------------------------------------------------------- S36 temporal observability
s = Slide("S36", "content", "A 20 s interaction between two snapshots", S2C)
TX0, TX1 = 1.1, 12.2


def ts(t):
    return TX0 + (TX1 - TX0) * (t - 100) / 100.0


for j, t_ in enumerate((120, 180)):
    s.add(seg(f"Cap{j}", ts(t_), 2.35, ts(t_), 4.95, color=ORANGE_D, lw=2.5),
          box(f"Snap{j}", ts(t_) - 0.9, 1.4, 1.8, 0.85, ["snapshot", f"t = {t_} s"], sz=11, fill=PANEL,
              line=ORANGE_D),
          Shape(f"SnapObj{j}", ts(t_) + 0.45, 1.55, 0.22, 0.22, fill="E8833A", line=None))
s.add(text("Ident", ts(150) - 1.8, 1.4, 3.6, 0.45, ["identical"], sz=15, b=True, color=ORANGE_D, align="c"),
      arrow("IdA", ts(120) + 0.95, 1.95, ts(180) - 0.95, 1.95, color=ORANGE_D, lw=1.25, both=True))
for t_ in range(100, 201, 5):
    s.add(seg(f"S5_{t_}", ts(t_), 2.95, ts(t_), 3.2, color=HELP, lw=1.0))
s.add(text("S5L", 0.3, 2.85, 0.8, 0.45, ["5 s"], sz=11, color=HELP),
      box("Present", ts(130), 3.45, ts(175) - ts(130), 0.38, ["resident at the counter"], sz=11, fill=LIGHT_HARM,
          line=None),
      box("Take", ts(133), 3.95, ts(136) - ts(133), 0.38, [], fill=ORANGE_D, line=None),
      box("Use", ts(136), 3.95, ts(156) - ts(136), 0.38, ["use 20 s"], sz=11, fill=LIGHT_ORANGE, line=None),
      box("Put", ts(156), 3.95, ts(159) - ts(156), 0.38, [], fill=ORANGE_D, line=None),
      text("TakeL", ts(133) - 1.4, 3.95, 1.35, 0.38, ["take"], sz=11, align="r", anchor="ctr"),
      text("PutL", ts(159) + 0.05, 3.95, 3.0, 0.38, ["put back, same slot"], sz=11, anchor="ctr"),
      seg("TAx", TX0, 4.6, TX1, 4.6, color=LINEC, lw=1.0))
for t_ in range(100, 201, 20):
    s.add(text(f"TAL{t_}", ts(t_) - 0.4, 4.63, 0.8, 0.3, [f"{t_}"], sz=11, color=MUTED, align="c"))
s.add(text("TAU", TX1 - 0.4, 4.9, 1.1, 0.3, ["s"], sz=11, color=MUTED),
      text("Msg1", 0.6, 5.3, 12.2, 0.75, ["Both 60 s snapshots show the spice in place: no evidence anything "
                                          "happened. The 5 s stream sees it leave and return; 'use' itself is "
                                          "still not recognised."], sz=14),
      text("Msg2", 0.6, 6.1, 12.2, 0.5, ["WHEN learning needs interaction history, not just the current arrangement."],
           sz=15, b=True, color=BLUE_D),
      tag("Declared use-and-return micro-trace (replay): obs_study.micro_use_and_return; captures rendered at their "
          "own timestamps."))
add(s, "finding", "A 20 s use-and-return between two 60 s snapshots leaves identical snapshots; a 5 s stream sees "
    "it", 2, "act2", claim="verified", info="real observation",
    evidence=["experiments/P4/WP1/REPORT.md (use-and-return micro-trace)",
              "code/homeostasis_p4_worktree/experiments/w11/p4/obs_study.py#micro_use_and_return"])

# ====================================================================================== ACT III
s = Slide("S37", "section", "III · Where we should go", S3C)
s.add(text("Subtitle", 1.81, 4.2, 9.71, 0.5, ["Learning from limited human evidence"], sz=20, color=MUTED,
           align="c"))
add(s, "section", "Act III: where we should go", 1, "act3")

# ---------------------------------------------------------------- S38 proposed setting
s = Slide("S38", "content", "Proposed: a bounded kitchen workspace", S3C)
s.add(seg("KWall", 0.6, 1.55, 8.4, 1.55, color=LINEC, lw=3),
      box("Pantry", 0.65, 1.6, 0.85, 1.3, ["pantry"], sz=10, fill="D2CEC4", line=None, color=MUTED),
      box("KPrep", 1.55, 1.6, 1.6, 0.9, ["**prep**", "region"], sz=11.5, fill=LIGHT_HELP, line=HELP),
      box("KRest", 3.2, 1.6, 1.35, 0.9, ["**resting**", "region"], sz=11.5, fill=LIGHT_HELP, line=HELP),
      box("KSink", 4.6, 1.6, 1.35, 0.9, ["sink"], sz=10.5, fill="D2CEC4", line=None, color=MUTED),
      box("KSide", 6.0, 1.6, 2.15, 0.9, ["**side counter**", "storage"], sz=11.5, fill=LIGHT_ORANGE, line=ORANGE_D),
      box("KDrawer", 1.55, 2.55, 3.0, 0.35, ["drawers: resident only"], sz=10, fill=None, line=MUTED, dash="dash",
          color=MUTED),
      box("KRes", 2.1, 3.3, 0.6, 0.6, ["R"], sz=13, b=True, geom="ellipse", fill=PINK, line=None),
      arrow("KAway", 2.75, 3.75, 5.2, 5.6, color=MUTED, dash="dash"),
      text("KAwayL", 5.2, 5.45, 2.0, 0.4, ["away"], sz=11, color=MUTED),
      Shape("KCam", 0.75, 3.25, 0.32, 0.26, fill=BLUE_D, line=None),
      seg("KCam1", 1.07, 3.3, 3.2, 2.5, color=BLUE_D, lw=1.0, dash="dash"),
      seg("KCam2", 1.07, 3.45, 8.0, 2.55, color=BLUE_D, lw=1.0, dash="dash"),
      text("KCamL", 0.6, 3.55, 2.0, 0.6, ["elevated", "RGB-D"], sz=10.5, color=BLUE_D),
      box("KRobot", 4.3, 4.3, 0.85, 0.6, ["robot"], sz=10.5, fill=LIGHT_HELP, line=HELP),
      text("KRobotL", 5.25, 4.3, 2.9, 0.6, ["parks away from the", "standing position"], sz=10.5, color=MUTED),
      text("Status", 8.75, 1.45, 4.1, 4.9,
           ["**prep → resting**", "strict 30/30 (privileged), 7/7 (sensor-derived)", "",
            "**side counter**", "planner-supported; placed 7/7, strict 5/7", "",
            "**drawers / cabinets**", "no open/close skill", "",
            "**sensing (proposed)**", "wall RGB-D ≥ 0.2 Hz + wrist local look; distinguishable objects"],
           sz=12.5),
      tag("A proposed research choice, not a decision. The Homeostasis formulation (WAIT / MOVE, ΔE_H and M_h, public "
          "history) is unchanged."))
add(s, "next", "Proposed first setting: a wall-run kitchen with prep, resting and side-counter regions and an "
    "elevated camera", 2, "act3", claim="hypothesis", info="declared prior",
    evidence=["experiments/P4/WP1/REPORT.md §A + Recommendation", "experiments/P4/WP1/side_counter_audit.json"])

# ---------------------------------------------------------------- S39 keeps / defers
s = Slide("S39", "content", "Proposed scope: what it keeps, defers", S3C)
s.add(text("Keeps", 0.6, 1.4, 5.9, 3.6, ["{3E7A34*:Keeps}", "several meaningful objects", "several activities "
                                         "(cooking, tea)", "household-specific acceptable places",
                                         "uncertain future needs", "partial observation",
                                         "real intervention consequences", "sparse feedback"], sz=14, spc=4),
      text("Defers", 6.85, 1.4, 6.0, 3.6, ["{9A5418*:Defers}", "whole-home navigation", "cross-room human tracking",
                                           "arbitrary manipulation (drawers, cabinets)", "full activity recognition",
                                           "re-identifying identical objects"], sz=14, spc=4),
      box("Alt", 0.6, 5.05, 12.25, 1.55,
          ["**Alternatives to weigh** · island layout (robot can face the resident; visibility concept only) · better "
           "onboard perception instead of a wall camera · camera installation and privacy · identity as part of the "
           "problem"], sz=13, fill=PANEL, line=None, align="l"),
      tag("Proposed scope for the first learning study — narrows the physical setting, not the scientific "
          "difficulty."))
add(s, "next", "The proposed scope keeps the scientific difficulty and defers whole-home and recognition problems",
    2, "act3", claim="hypothesis")

# ---------------------------------------------------------------- S40 three channels
s = Slide("S40", "content", "Three channels the robot can learn from", S3C)
ch = [("1 · Passive observation", LIGHT_BLUE, ["What the resident does with objects while the robot waits.", "",
                                                "→ placement habits, timing of returns", "",
                                                "WAIT keeps WHEN evidence uncensored"]),
      ("2 · Implicit interaction", LIGHT_ORANGE, ["What happens after the robot acts: retrieved again, or moved.",
                                                  "", "{A63A3A:cause is ambiguous: wrong place? wrong time? "
                                                       "just searching?}"]),
      ("3 · Explicit sparse feedback", LIGHT_HELP, ["Occasional resident-initiated messages:", "",
                                                    "\"I was still using that.\"", "\"Please leave it here.\"",
                                                    "\"Put it here instead.\""])]
for i, (h, f, body) in enumerate(ch):
    x = 0.6 + i * 4.15
    s.add(box(f"ChH{i}", x, 1.45, 3.9, 0.6, [f"**{h}**"], sz=13.5, fill=f, line=None),
          text(f"ChB{i}", x, 2.15, 3.9, 3.3, body, sz=13))
s.add(text("Status", 0.6, 5.35, 12.2, 0.6, ["Implemented: observation events (all three) · candidate feedback "
                                            "protocol fb-v1. No learner uses any of them yet."], sz=13.5, b=True),
      text("Rules", 0.6, 5.95, 12.2, 0.7, ["Silence is not consent · a relocation is not automatically a preference "
                                           "correction · ASK / INFORM are not robot actions at this stage."], sz=13,
           color=MUTED))
add(s, "finding", "Three legitimate information channels: passive observation, implicit interaction evidence, "
    "sparse explicit feedback", 2, "act3", claim="interpretation", info=["real observation", "estimated belief"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/history.py",
              "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/feedback.py", "experiments/P4/WP4/REPORT.md"])

# ---------------------------------------------------------------- S41 feedback flow
s = Slide("S41", "content", "Feedback comes from resident experience", S3C)
fl = [("FB1", "**resident experience**", ["(private)", "resume access fails;", "bowl not where left"], "DEDACF", MUTED,
       "dash"),
      ("FB2", "**message**", ["still_using(bowl)", "p = 0.5, ≤ 1 per", "object and kind"], "DEDACF", MUTED, "dash"),
      ("FB3", "**public event**", ["resident_feedback", "next robot epoch", "basis: explicit"], LIGHT_HELP, HELP, None),
      ("FB4", "**robot evidence**", ["WHEN-hold for the", "bowl, linked to its", "own MOVE at 360 s"], LIGHT_BLUE,
       BLUE_D, None)]
for i, (nm, h, b, f, lc, d) in enumerate(fl):
    x = 0.6 + i * 3.1
    s.add(box(nm, x, 1.5, 2.7, 1.7, [h] + b, sz=12, fill=f, line=lc, dash=d))
    if i:
        s.add(arrow(f"{nm}A", x - 0.4, 2.35, x, 2.35, lw=2))
s.add(text("Times", 0.6, 3.25, 12.2, 0.4, ["example: failure at 1043.7 s → delivered at 1080 s (K_AA, seed 140)"],
           sz=11.5, color=MUTED),
      box("Implicit", 6.8, 3.75, 6.0, 0.6, ["observation event 'relocated' (basis: observed): kept separate"],
          sz=11.5, fill=PANEL, line="B5B0A5"),
      text("Kinds", 0.6, 4.55, 5.9, 1.9, ["**Message kinds**", "WHEN: still_using · leave_here",
                                          "WHERE: not_there · put_instead · thanks"], sz=13),
      text("Guar", 6.8, 4.55, 6.05, 1.95, ["**Guarantees (tested)**", "triggered only by what the resident "
                                           "remembers, prefers, needs, finds or witnesses — never by evaluator labels",
                                           "0/960 episodes changed C_H or M_h"], sz=12.5),
      tag("Candidate protocol fb-v1 (hh2/feedback.py), T1 symbolic · probabilities declared, not calibrated · the "
          "historical GOOD_JOB trigger used an evaluator label and was replaced."))
add(s, "finding", "fb-v1 turns resident experiences into typed public feedback events without evaluator labels",
    2, "act3", claim="verified", info=["real observation", "simulator truth"],
    evidence=["experiments/P4/WP4/REPORT.md", "experiments/P4/WP4/wp4_aggregate.json",
              "code/homeostasis_p4_worktree/experiments/w11/p2/hh2/feedback.py"])

# ---------------------------------------------------------------- S42 deployment
s = Slide("S42", "content", "Days, not reset episodes", S3C)
for d in range(14):
    x = 0.6 + d * 0.875
    obs = d < 7
    s.add(box(f"D{d}", x, 1.45, 0.8, 0.7, [f"{d + 1}"], sz=13, b=True, fill=LIGHT_BLUE if obs else LIGHT_HELP,
              line=BLUE_D if obs else HELP))
s.add(text("ObsL", 0.6, 2.2, 6.1, 0.5, ["observation days: robot observes, every MOVE is blocked"], sz=12,
           color=BLUE_D, align="c"),
      text("ExeL", 6.725, 2.2, 6.1, 0.5, ["execution days: WAIT or MOVE"], sz=12, color=HELP, align="c"),
      arrow("Carry", 0.6, 2.95, 12.8, 2.95, lw=2.5),
      text("CarryL", 0.6, 3.02, 12.2, 0.62, ["carried across days: object arrangement · resident memory · robot "
                                             "experience (belief, interval ledger, feedback records)"], sz=12.5),
      box("Dep", 0.6, 3.7, 7.4, 1.5, ["**deployment**: 14 days, one household, start arrangement set once"],
          sz=12, fill=None, line=LINEC, align="l", anchor="t"),
      box("Day", 0.9, 4.15, 6.8, 0.95, ["**session / day**: 4 h measured + unmeasured end-of-day tail"], sz=12,
          fill=PANEL, line="B5B0A5", align="l", anchor="t"),
      box("Inst", 1.2, 4.55, 6.2, 0.45, ["**activity instance**: tea, cooking"], sz=11.5, fill="FFFFFF",
          line="B5B0A5", align="l"),
      box("Reset", 8.4, 3.7, 4.45, 1.5, ["**independent reset episode**", "start arrangement every time — kept for "
                                         "matched experiments"], sz=12, fill="E3DFD5", line=None),
      text("Done", 0.6, 5.4, 6.0, 1.3, ["{3E7A34*:Exercised}", "96 symbolic deployments (1,344 sessions), continuity "
                                        "96/96, 0 MOVEs on observation days", "3 consecutive PrplLab3D sessions, "
                                        "3/3 strict"], sz=12),
      text("NotYet", 6.85, 5.4, 6.0, 1.3, ["{A63A3A*:Not yet}", "14 continuous embodied days · learning across days · "
                                           "unfinished activities across the day boundary · audited time and "
                                           "interval semantics"], sz=12))
add(s, "finding", "dep-v1 gives a persistent 7+7 day household deployment instead of independent reset episodes",
    2, "act3", claim="verified", info="simulator truth",
    evidence=["experiments/P4/WP5/REPORT.md", "experiments/P4/WP5/wp5_aggregate.json",
              "experiments/P4/WP5/wp5_embodied.json"])

# ---------------------------------------------------------------- S43 censoring
s = Slide("S43", "content", "Robot actions censor WHEN evidence", S3C)
CX0, CXR, CXM = 2.2, 10.2, 5.6
for i, (lab, y) in enumerate([("WAIT", 1.95), ("MOVE", 3.35)]):
    s.add(text(f"CL{i}", 0.6, y - 0.25, 1.4, 0.5, [f"**{lab}**"], sz=16, anchor="ctr"),
          box(f"Cs{i}", CX0 - 0.15, y - 0.15, 0.3, 0.3, [], geom="ellipse", fill=ORANGE_D, line=None))
s.add(seg("W1", CX0 + 0.15, 1.95, CXR - 0.15, 1.95, color=LINEC, lw=2.5),
      box("WRet", CXR - 0.15, 1.8, 0.3, 0.3, [], geom="ellipse", fill=HELP, line=None),
      text("WRetL", CXR + 0.25, 1.7, 2.6, 0.5, ["resident returns"], sz=12, color=HELP, anchor="ctr"),
      text("WTau", CX0, 1.35, CXR - CX0, 0.4, ["τ_i observed"], sz=13, b=True, color=HELP, align="c"),
      seg("M1", CX0 + 0.15, 3.35, CXM, 3.35, color=LINEC, lw=2.5),
      seg("M2", CXM, 3.35, CXR - 0.15, 3.35, color=MUTED, lw=2.0, dash="dash"),
      Shape("MCut", CXM - 0.06, 3.0, 0.12, 0.7, fill=HARM, line=None),
      text("MCutL", CXM - 1.0, 3.7, 2.0, 0.4, ["MOVE at m_i"], sz=12, color=HARM, align="c"),
      text("MQ", CXR - 0.3, 3.1, 2.9, 0.5, ["? unobservable"], sz=12, color=MUTED, anchor="ctr"),
      text("MTau", CX0, 2.75, CXM - CX0, 0.4, ["only: τ_i > m_i − s_i"], sz=13, b=True, color=HARM, align="c"),
      text("S0L", CX0 - 1.0, 2.25, 2.0, 0.35, ["parked at s_i"], sz=11, color=ORANGE_D, align="c"),
      text("After", 0.6, 4.3, 12.2, 0.75, ["After a MOVE, what the robot sees (a retrieval from the new place, a "
                                           "search) is a different event, not a sample of τ_i."], sz=14),
      box("F1", 0.6, 5.2, 5.95, 1.5, ["**Approved (F1, 2026-12-03)**", "the robot's own MOVEs right-censor WHEN "
                                      "data → explore vs exploit inside WAIT / MOVE; no new action"], sz=12.5,
          fill=PANEL, line=HELP, lw=1.5, align="l", anchor="t"),
      box("C14", 6.85, 5.2, 6.0, 1.5, ["**Proposed (C1–C4, not approved)**", "under partial observation, censored "
                                       "only if the object was confirmed at every observation; otherwise "
                                       "interval-censored or missing"], sz=12.5, fill=PANEL, line=ORANGE_D, lw=1.5,
          dash="dash", align="l", anchor="t"))
add(s, "science", "Once the robot puts something away it cannot learn whether the resident would have come back "
    "for it", 2, "act3")

# ---------------------------------------------------------------- S44 research question
s = Slide("S44", "content", "The next research question", S3C)
s.add(seg("QBar", 0.75, 1.6, 0.75, 3.65, color=GREEN_D, lw=4.5),
      text("Q", 1.0, 1.5, 11.6, 2.3, ["How can a robot efficiently learn household-specific **WHEN** and **WHERE** "
                                      "decisions from limited, partially observable, intervention-dependent evidence "
                                      "and sparse feedback?"], sz=24),
      text("Hard", 0.6, 4.2, 12.2, 0.4, ["Why this is hard, from what we built:"], sz=14, b=True, color=MUTED))
hard = ["partial observation: short interactions and 'use' go unseen", "its own MOVEs censor the WHEN evidence",
        "human-model uncertainty: search, awareness, trust", "feedback is sparse; silence means nothing"]
for i, h in enumerate(hard):
    s.add(text(f"H{i}", 0.6 + (i % 2) * 6.2, 4.7 + (i // 2) * 0.75, 6.0, 0.7, [h], sz=13.5, bullet=True))
s.add(tag("Open question — no learning method selected yet."))
add(s, "science", "Next question: learn household WHEN/WHERE from limited, partially observable, "
    "intervention-dependent evidence and sparse feedback", 1, "act3")

# ---------------------------------------------------------------- S45 verified / scoped / open
s = Slide("S45", "content", "Verified · scoped · open", S3C)
colsv = [("Verified (at the stated tier)", HELP,
          ["sensor-derived PrplLab3D MOVEs, distinguishable cubes: 7/7 strict, outcomes = privileged",
           "effort and burden separate WHEN vs WHERE consequences (T1, scripted resident)",
           "7+7 deployment protocol runs with continuity 96/96 (T1)",
           "feedback generated only from resident experience (tests)"]),
         ("Scoped / candidate", ORANGE_D,
          ["context-conditioned search, fb-v1, dep-v1: candidates, not defaults",
           "side counter: strict 5/7", "observation study: replay, not concurrent",
           "identical objects: fail closed, not re-identified"]),
         ("Open", HARM,
          ["a learning method", "calibrated human time; human-subject validity", "'use' and held-object recognition",
           "F1 clarification C1–C4; time semantics across sessions", "which human model the learner assumes"])]
for i, (h, c, items) in enumerate(colsv):
    x = 0.6 + i * 4.15
    s.add(text(f"VH{i}", x, 1.4, 3.95, 0.5, [h], sz=15, b=True, color=c),
          seg(f"VL{i}", x, 1.95, x + 3.85, 1.95, color=c, lw=2),
          text(f"VB{i}", x, 2.05, 3.95, 4.75, items, sz=14, bullet=True, spc=8))
add(s, "limitations", "What is verified, what is scoped or candidate, and what remains open", 3, "act3")

# ---------------------------------------------------------------- S46 decisions
s = Slide("S46", "content", "Three decisions for today", S3C)
dec = [("Physical scope", "Start with a bounded kitchen workspace?",
        "Yes: wall-run kitchen (prep, resting, side counter) for the first learning study; general formulation "
        "unchanged; island as a later variant."),
       ("Information", "Which sensing, and what minimum human–object evidence?",
        "Assume one declared elevated RGB-D (≥ 0.2 Hz) + wrist local look + distinguishable objects; treat 'use' "
        "as unobserved; report the information budget with every result."),
       ("Direction", "How to learn WHEN/WHERE from passive, implicit and sparse explicit evidence?",
        "Design the learner study on dep-v1 (symbolic): censoring-aware WHEN estimation, WHERE from placements + "
        "feedback, search/reaction as household parameters; sensor tier as embodied check.")]
for i, (a, q, r) in enumerate(dec):
    y = 1.45 + i * 1.75
    s.add(box(f"DQ{i}", 0.6, y, 4.3, 1.55, [f"**{i + 1} · {a}**", q], sz=14, fill=LIGHT_HELP, line=None, align="l",
              anchor="t"),
          text(f"DR{i}", 5.1, y, 7.75, 1.55, [f"{{3E7A34*:Proposed:}} {r}"], sz=14, anchor="t"))
add(s, "next", "Three decisions for Tom and Yixuan, each with a proposed recommendation", 3, "act3",
    claim="hypothesis")

# ====================================================================================== BACKUP
s = Slide("S47", "section", "Backup", SBC)
add(s, "section", "Backup", 1, "backup")

s = Slide("S48", "content", "Backup: what 'strict' means", SBC)
s.add(text("StrictH", 0.6, 1.4, 6.0, 0.45, ["**A MOVE counts as strict only if**"], sz=15),
      text("Strict", 0.6, 1.95, 6.0, 4.0, ["the intended object, and only it, was grasped",
                                          "it ended in the intended region",
                                          "no other object moved ≥ 5 mm at any time",
                                          "the hand is empty at the end", "no motion step was reverted by a collision",
                                          "the arm fully retreated"], sz=14, bullet=True, spc=6),
      text("PrivH", 6.9, 1.4, 6.0, 0.45, ["**Still privileged in the sensor tier**"], sz=15),
      text("Priv", 6.9, 1.95, 5.95, 4.0, ["empty-kitchen depth (one-time calibration)",
                                          "start identities (S0 seed)",
                                          "kitchen geometry, object model, camera mounts (declared)",
                                          "the strict check itself (evaluator, simulator truth — never fed back)"],
           sz=14, bullet=True, spc=6),
      tag("hh2/prpl_env.PrplCounterWorld.robot_move · experiments/P4/WP2/REPORT.md §B, §D."))
add(s, "finding", "The strict MOVE contract and the remaining privileged inputs of the sensor tier", 2, "backup",
    claim="verified", info=["declared prior", "simulator truth"],
    evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/prpl_env.py", "experiments/P4/WP2/REPORT.md"])

s = Slide("S49", "content", "Backup: identity continuity v1 → v2.2", SBC)
s.add(Table("IdTbl", 0.6, 1.45, [1.0, 5.3, 5.9],
            [["version", "rule", "evidence that triggered the next step"],
             ["v1", "continuity ≤ 90 s + restriction (seen last capture but > 90 s ago → not continuous)",
              "fixed the wrong-object MOVE; replay still had wrong identities"],
             ["v2", "tick rule ≤ 90 s; appearance + competitor consistency check",
              "distinct objects: 0 wrong; lookalike 5 s stream still 230 wrong"],
             ["v2.1", "+ re-identify a match that moved > 5 cm", "no effect (hypothesis wrong)"],
             ["v2.2", "+ instances in a hand / in the air never take a household identity",
              "lookalike 230 wrong → 0 (ambiguous); distinct 5 s stream 1,915/1,915"]],
            row_h=[0.45, 0.75, 0.75, 0.6, 0.75], sz=12, body_fill="F7F5F0"),
      text("Fail", 0.6, 5.0, 12.2, 1.3, ["**The failure that started it**: lookalike cubes swapped while unobserved "
                                         "for 300 s → the robot moved the BOWL instead of the spice (non-target "
                                         "displaced 1,502 mm). The strict contract flagged it; it is now refused as "
                                         "ambiguous."], sz=13.5),
      tag("experiments/P4/WP2/REPORT.md (identity-continuity history, control N1). The live 7/7 loop is identical "
          "under v1, v2 and v2.2."))
add(s, "finding", "Identity continuity went through four versions; one pre-fix failure moved the wrong object",
    2, "backup", claim="verified", info="real observation", evidence=["experiments/P4/WP2/REPORT.md"])

s = Slide("S50", "content", "Backup: all observation configurations", SBC)
s.add(Table("ObsTbl", 0.6, 1.45, [3.4, 1.55, 1.75, 1.5, 2.05, 2.0],
            [["configuration", "person detected", "objects identified", "events (of 48)", "robot travel / 80 min",
              "< 1 m from resident"],
             ["O0 fixed onboard (park behind)", "0/55", "82 %", "32", "0 m", "13.5 min"],
             ["O1 two viewpoints / min", "54/108", "59 %", "23", "113.7 m", "13.5 min"],
             ["O2 bounded adaptive", "0/61", "76 %", "32", "18.8 m", "13.5 min"],
             ["O3 wall camera, 60 s", "55/55", "82 %", "40", "0", "0"],
             ["O3 wall camera, 5 s", "644/644", "100 %", "48", "0", "0"],
             ["O4 onboard + wall, 60 s", "55/55", "82 %", "40", "0 m", "13.5 min"]],
            row_h=[0.6] + [0.48] * 6, sz=12, body_fill="F7F5F0"),
      text("Look", 0.6, 5.1, 12.2, 1.2, ["Identical-looking objects: 0 wrong reports in every configuration, but "
                                         "identity is lost after the resident handles both (1–5 % identified); O2 "
                                         "spends its whole budget because ambiguity keeps triggering it."], sz=13),
      tag("experiments/P4/WP1/REPORT.md §D/E, wp1_table.json · distinguishable objects unless stated · replay, "
          "declared kinematics."))
add(s, "finding", "Full observation-study table for questions", 1, "backup", claim="verified",
    info="real observation", evidence=["experiments/P4/WP1/wp1_table.json"])

s = Slide("S51", "content", "Backup: probe cells used in the deck", SBC)
s.add(Table("ProbeTbl", 0.6, 1.45, [3.3, 0.9, 2.6, 0.75, 1.7, 1.45, 1.5],
            [["probe", "future", "resident", "n", "ΔE_H (s)", "ΔM_h", "help/harm"],
             ["premature → habitual", "A", "unaware", "86", "−8.9 ± 1.8", "≈ 0", "0 / 86"],
             ["premature → habitual", "A", "informed", "86", "0.0", "≈ 0", "neutral"],
             ["timely → habitual", "B", "informed / trust", "74", "+7.7 ± 1.8", "+0.058", "74 / 0"],
             ["timely → habitual", "B", "unaware, search", "74", "+4.6 ± 2.3", "+0.058", "74 / 0"],
             ["timely → habitual", "A", "unaware, search", "86", "−3.7 ± 2.3", "+0.050", "0 / 64"],
             ["timely → not acceptable", "B", "informed", "34", "+9.6", "−0.072", "34 / 0"],
             ["timely → not acceptable", "B", "unaware, trust", "34", "+9.6", "−0.174", "34 / 0"],
             ["delayed → habitual", "A / B", "any", "22 / 4", "0.0", "+0.088 / +0.074", "neutral"]],
            row_h=0.46, sz=11.5, body_fill="F7F5F0"),
      tag("experiments/P4/WP6/receipt_table.json, cells_context_v1 (context-conditioned search; pooled over "
          "households where the probe fired). T1 symbolic, simulated seconds.", y=6.0))
add(s, "finding", "Probe cells behind the deck's metric plots, with sample counts", 1, "backup", claim="verified",
    info="simulator truth", evidence=["experiments/P4/WP6/receipt_table.json"])

s = Slide("S52", "content", "Backup: search orders in detail", SBC)
s.add(Table("SearchTbl", 0.6, 1.45, [1.9, 4.9, 5.4],
            [["context", "legacy memory-first (default)", "context_v1 (candidate)"],
             ["START", "remembered → θ list → all other places (current zone first)",
              "θ list (habitual first) → remembered; a recent own memory first if recent_s is set"],
             ["RESUME", "same as START", "remembered → θ list"],
             ["fallback", "zone order, deterministic", "declared places: zone order or seeded random"],
             ["CLEANUP", "go to remembered place (tidy); absent → search (find) or trust",
              "same (legacy put_back + declared reaction)"]],
            row_h=[0.45, 0.85, 0.5, 0.5, 0.85], sz=12, body_fill="F7F5F0"),
      text("Rules", 0.6, 4.85, 12.2, 1.6, ["never re-inspects a place within one access · never reads the true "
                                           "state · first look = nominal; further looks = find; taking a found "
                                           "object = retrieve · memory provenance logged per update"], sz=13),
      tag("hh2/resident.py: search_order, expected_order, fallback_order, _acquire_memory_first, _acquire_context, "
          "put_back."))
add(s, "finding", "Search-order details for both resident search models", 1, "backup", claim="verified",
    info="declared prior", evidence=["code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py"])


# ====================================================================================== build
MENTOR = {
    "2": {"verdict": "CONCERN", "note": "Every evidence slide carries a tier/provenance tag (sensor-derived vs "
          "privileged vs evaluator; replay vs concurrent). Residual: the V6/V9-derived GIFs show evaluator overview "
          "renders whose overlays say 'ROBOT (its own decision)' for a hand-set probe and use P3 region names "
          "(COUNTER_RIGHT = storage spot); qualified in titles, S05 and notes, not in the pixels."},
    "3": {"verdict": "PASS", "note": "S19: planning vector built from NaN with a per-field ledger and a truth "
          "perturbation control; open-loop execution stated (S20); privileged calibration inputs listed (S48)."},
    "7": {"verdict": "PASS", "note": "Science-thread slides S03, S23, S32, S43, S44 tie the engineering to the "
          "WHEN/WHERE learning question."},
    "8": {"verdict": "PASS", "note": "One-sentence mechanisms on S12, S19, S27, S36, S43; S46 gives three "
          "evidence-based recommendations, all marked Proposed."},
}

if __name__ == "__main__":
    notes = load_notes(HERE / "notes_v1.md") if (HERE / "notes_v1.md").exists() else {}
    out = SLIDES_DIR / f"{STEM}.pptx"
    info = build(slides, WS / ".claude/skills/ruby-research-slides/assets/ruby-template.pptx", out,
                 TMP / "unpacked", WS / ".claude/skills/pptx/scripts", sys.executable, notes)
    (SLIDES_DIR / f"{STEM}-manifest.json").write_text(json.dumps({"deck": out.name, "slides": manifest,
                                                                  "mentor_lens": MENTOR}, indent=1,
                                                                 ensure_ascii=False))
    acts = {"act1": "I built", "act2": "II discovered", "act3": "III next", "backup": "backup"}
    lines = [f"# {STEM} — storyboard and evidence map",
             "Written for: Ruby (author) and anyone checking the deck's claims. Status: FIRST DRAFT for collaborative "
             "review — not frozen; W11 not REVIEWED. App ref verified: ZhangJingru-Ruby/homeostasis "
             "w11-p4-observation-interaction @ 0dca140 (remote checked 2026-12-04). Workspace paths are relative to "
             "weeks/W11_2026-12-07_closing-the-human-loop/ unless they start with code/, CONTEXT/ or weeks/. "
             "Speaker notes (full mechanism, numbers, limits, Q&A per slide): slides/draft_v1_build/notes_v1.md "
             "(embedded in the PPTX). Rebuild (intermediates go to $DECK_BUILD_TMP or the system temp dir): .claude/skills/pptx/.venv/bin/python "
             "weeks/W11_2026-12-07_closing-the-human-loop/slides/draft_v1_build/build_deck.py", "",
             "## Per-slide claims and sources",
             "| # | act | role | one-sentence message | claim | info source | evidence |", "|---|---|---|---|---|---|---|"]
    for r in manifest:
        ev = "; ".join(e.split(" sha256:")[0] for e in r.get("evidence", [])) or "—"
        info = r.get("info_source", "—")
        info = ", ".join(info) if isinstance(info, list) else info
        lines.append(f"| {r['number']} | {acts.get(r.get('session'), '—')} | {r['role']} | {r['message']} | "
                     f"{r.get('claim_status', '—')} | {info} | {ev} |")
    lines += ["", (HERE / "evidence_review_v1.md").read_text()]
    (SLIDES_DIR / f"{STEM}-storyboard.md").write_text("\n".join(lines) + "\n")
    files, warns = render_previews(slides, TMP / "preview")
    missing = [s.key for s in slides if s.kind != "section" and s.key not in notes]
    print(json.dumps({"pptx": str(out), "slides": len(slides), "notes": len(notes), "missing_notes": missing,
                      "preview_warnings": warns}, indent=1, ensure_ascii=False))
