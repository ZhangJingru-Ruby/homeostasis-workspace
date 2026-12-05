"""Manifests for the standalone ACT III draft and the full draft (cover + ACT I-II rows renumbered + ACT III).

    python3 "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT III/act3_build/make_manifest3.py"
"""
import copy
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ACT3 = HERE.parent
W = "weeks/W11_2026-12-07_closing-the-human-loop"
APP = "homeostasis@0dca140"
GREEN = "A9D18E"
M12 = ACT3.parent / "ACT II" / "20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft-manifest.json"
STEM3 = "20261207 - Homeostasis 11.0 - ZJR - ACT III draft"
STEMF = "20261207 - Homeostasis 11.0 - ZJR - full draft"


def row(n, key, role, visual, beat, message, focal, claim, info, evidence, **extra):
    r = {"number": n, "id": key, "role": role, "visual": visual, "beat": beat, "session": "ACT III",
         "session_color": GREEN, "message": message, "focal_points": focal, "info_source": info, "evidence": evidence}
    if claim:
        r["claim_status"] = claim
    r.update(extra)
    return r


def act3_rows(n0):
    n = lambda i: n0 + i  # noqa: E731
    return [
        row(n(0), "3-1", "mechanism", "spatial", "focused-setting",
            "Zooming from the household to the kitchen with nearby storage keeps the WHEN and WHERE problem while a "
            "proposed external camera and local look bound the sensing", 1, "hypothesis",
            ["declared prior", "real observation"],
            [f"{W}/experiments/P4/WP1/REPORT.md sections A, C, recommendation", f"{W}/experiments/P4/WP2/REPORT.md",
             "CONTEXT/DECISIONS.md 2026-12-04 D1 (kitchen workspace + nearby storage approved; sensing proposed)",
             f"{APP} experiments/w11/p2/configs/prpl_kitchen_p4.toml; experiments/w11/p4/obs_configs.py"]),
        row(n(1), "3-2", "mechanism", "comparison", "evidence-channels",
            "Natural behavior, reactions to a MOVE and the resident's own statements are complementary but incomplete "
            "evidence about household-specific WHEN and WHERE", 1, "interpretation",
            ["real observation", "estimated belief"],
            [f"{APP} experiments/w11/p2/hh2/history.py (relocated events, actor attribution)",
             f"{APP} experiments/w11/p2/hh2/belief.py#HouseholdBelief.update (where counts)",
             f"{APP} experiments/w11/p2/hh2/feedback.py; {W}/experiments/P4/WP4/REPORT.md"]),
        row(n(2), "3-3", "evidence", "temporal", "sparse-feedback",
            "In the K_AA seed 140 trace a failed resume access after a robot MOVE yields one structured still-using "
            "message, while silence updates nothing", 1, "verified", ["simulator truth", "estimated belief"],
            [f"{W}/experiments/P4/WP4/REPORT.md (example trace 360 s / 1043.7 s / 1080 s; 960 episodes, 0/960 outcome "
             "changes)",
             f"{W}/experiments/P4/media/V7_sparse_feedback_trace.png (inspected, redrawn natively)",
             f"{APP} experiments/w11/p2/hh2/feedback.py (on_access, _offer, FeedbackEvidence.ingest)"]),
        row(n(3), "3-4", "mechanism", "temporal", "across-days",
            "Seven WAIT-only observation days and seven WAIT/MOVE days run in one persistent household, so today's "
            "decisions shape tomorrow", 1, "verified", ["simulator truth", "declared prior"],
            [f"{W}/experiments/P4/WP5/REPORT.md (96 deployments, 1,344 sessions, 96/96 continuity, 0 executed "
             "observation-phase MOVEs)",
             f"{W}/experiments/P4/WP5/wp5_embodied.json (H_AA seed 104, 3 x 2 h sessions, privileged planning, 3/3)",
             f"{APP} experiments/w11/p2/hh2/deployment.py, belief.py, intervals.py"]),
        row(n(4), "3-5A", "mechanism", "temporal", "intervention-evidence",
            "When the robot waits, it can observe the natural time until the resident next interacts with a parked "
            "object", 1, "interpretation", ["declared prior"],
            [f"{W}/docs/2026-12-03_formulation-addendum-F1_when-censoring.md (approved F1, tau_i)"]),
        row(n(5), "3-5B", "morph", "temporal", "intervention-evidence",
            "A MOVE before that interaction leaves only the lower bound tau > m, and only under sufficient observation "
            "coverage", 1, "interpretation", ["declared prior", "estimated belief"],
            [f"{W}/docs/2026-12-03_formulation-addendum-F1_when-censoring.md",
             f"{W}/docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md (C1-C4 PROPOSED)",
             f"{W}/experiments/P3/WP4/REPORT.md (ledger audit L1); {APP} experiments/w11/p2/hh2/intervals.py"],
            build_of=n(4)),
        row(n(6), "3-6A", "science", "flow", "learning-problem",
            "Observations, interactions and feedback from a bounded kitchen should feed an as-yet-open household-specific "
            "learner that decides WHEN and WHERE", 1, "hypothesis", ["declared prior"],
            [f"{W}/docs/2026-12-03_learner-ready_decision_brief.md section 0 (Tom's W07 objective)",
             "CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md",
             f"{W}/docs/2026-12-04_phase4_evidence_dossier.md section 8"]),
        row(n(7), "3-6B", "next", "map", "learning-problem",
            "Three decisions for the advisors: the physical scope, the minimum useful human evidence, and how to use "
            "intervention-dependent evidence", 3, None, ["declared prior"],
            [f"{W}/docs/2026-12-04_phase4_evidence_dossier.md section 8 (questions for Tom and Yixuan)"],
            build_of=n(6)),
    ]


BEATS3 = [{"id": "focused-setting", "slide_budget": 1, "key": True}, {"id": "evidence-channels", "slide_budget": 1},
          {"id": "sparse-feedback", "slide_budget": 1}, {"id": "across-days", "slide_budget": 1},
          {"id": "intervention-evidence", "slide_budget": 2, "key": True},
          {"id": "learning-problem", "slide_budget": 2, "key": True}]

LENS3 = {
    "2": {"verdict": "PASS", "note": "Every ACT III slide declares info_source; proposals are labelled on the slide "
                                     "('proposed', 'candidate park pose', 'method: open question'); illustrative "
                                     "examples (3-2, 3-5) are marked as such in the notes; 3-3 names its symbolic trace."},
    "3": {"verdict": "NA", "note": "ACT III makes no planning-world claim; the embodied continuity check is labelled "
                                   "'Privileged planning' (3-4)."},
    "7": {"verdict": "PASS", "note": "3-6A states the Homeostasis question the system now lets us ask; 3-5 shows why "
                                     "WHEN learning is action-dependent and incompletely observed."},
    "8": {"verdict": "PASS", "note": "One-sentence mechanisms per slide (messages); evidence-based next steps and three "
                                     "advisor decisions on 3-6B; limitations in LIMITS and as labels (privileged "
                                     "planning, proposed, coverage condition, silence ≠ consent)."},
}


def main():
    m3 = {"deck": f"{STEM3}.pptx",
          "status": "ACT III draft for Ruby's review (not frozen). Storyboard = 'ACT III Slides Instruction.md' (Ruby, "
                    "2026-12-05).",
          "app_commit": "homeostasis w11-p4-observation-interaction @ 0dca140",
          "narrative": {"main_slide_budget": 8, "beats": BEATS3},
          "slides": act3_rows(1), "mentor_lens": LENS3}
    (ACT3 / f"{STEM3}-manifest.json").write_text(json.dumps(m3, indent=1, ensure_ascii=False))
    m12 = json.loads(M12.read_text())
    rows = [{"number": 1, "id": "cover", "role": "cover", "message": "Homeostasis at Home, W11: closing the human loop",
             "focal_points": 1}]
    for r in m12["slides"]:
        r = copy.deepcopy(r)
        r["number"] += 1
        if "build_of" in r:
            r["build_of"] += 1
        rows.append(r)
    rows += act3_rows(22)
    mf = {"deck": f"{STEMF}.pptx",
          "status": "PROVISIONAL full draft (ACT I approved; ACT II and ACT III not yet reviewed by Ruby; not frozen). "
                    "Slide 1 = template cover; slides 2-21 = the ACT I-II draft byte-identical; slides 22-29 = ACT III.",
          "app_commit": "homeostasis w11-p4-observation-interaction @ 0dca140",
          "narrative": {"main_slide_budget": 28, "beats": m12["narrative"]["beats"] + BEATS3},
          "slides": rows,
          "mentor_lens": {"2": {"verdict": "PASS", "note": "ACT I-II verdicts unchanged; " + LENS3["2"]["note"]},
                          "3": {"verdict": "PASS", "note": m12["mentor_lens"]["3"]["note"]},
                          "7": {"verdict": "PASS", "note": "ACT II carries the science thread and ACT III states it (3-6A)."},
                          "8": {"verdict": "PASS", "note": LENS3["8"]["note"]}}}
    (ACT3 / f"{STEMF}-manifest.json").write_text(json.dumps(mf, indent=1, ensure_ascii=False))
    print(len(m3["slides"]), len(mf["slides"]))


if __name__ == "__main__":
    main()
