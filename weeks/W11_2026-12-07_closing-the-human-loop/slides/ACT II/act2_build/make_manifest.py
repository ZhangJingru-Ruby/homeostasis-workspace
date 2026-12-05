"""Write the manifest of the ACT I-II draft: ACT I rows copied from the approved ACT I manifest (only its media paths are
updated to the files' current location under "slides/ACT I/media"), ACT II rows 11-20 declared here.

    python3 "weeks/W11_2026-12-07_closing-the-human-loop/slides/ACT II/act2_build/make_manifest.py"
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ACT2 = HERE.parent
WS = HERE.parents[4]
W = "weeks/W11_2026-12-07_closing-the-human-loop"
ACT1_MAN = ACT2.parent / "ACT I" / "20261207 - Homeostasis 11.0 - ZJR - ACT I draft-manifest.json"
STEM = "20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft"
BLUE = "A8C4DA"
APP = "homeostasis@0dca140"


def sha(rel):
    return hashlib.sha256((WS / rel).read_bytes()).hexdigest()


def row(n, key, role, visual, beat, message, focal, claim, info, evidence, **extra):
    r = {"number": n, "id": key, "role": role, "visual": visual, "beat": beat, "session": "ACT II",
         "session_color": BLUE, "message": message, "focal_points": focal, "claim_status": claim,
         "info_source": info, "evidence": evidence}
    r.update(extra)
    return r


def main():
    m1 = json.loads(ACT1_MAN.read_text())
    act1_rows = json.loads(json.dumps(m1["slides"]).replace(f"{W}/slides/act1_build/media/", f"{W}/slides/ACT I/media/"))
    v9 = f"{W}/experiments/P4/media/V9_matched_pairs_grid.mp4"
    v1 = f"{W}/experiments/P4/media/V1_observation_comparison.mp4"
    poster = f"{W}/slides/ACT II/media/V9_matched_pairs_grid_poster_t22.0s.png"
    still = f"{W}/slides/ACT II/media/V1_observation_comparison_m02_f225.png"
    rc = f"{W}/experiments/P4/WP6/receipt_table.json"
    wp1 = f"{W}/experiments/P4/WP1/wp1_table.json"
    act2 = [
        row(11, "2-1", "gif", "comparison", "same-move",
            "The same strict MOVE of the spice costs the resident 7.0 s when it is needed again but saves 2.0 s when "
            "the preparation space is needed", 2, "verified", ["real observation", "simulator truth"],
            [f"{v9} sha256:{sha(v9)} (embedded unchanged, click-to-play)",
             f"{poster} sha256:{sha(poster)} (poster = source frame t 22.0 s)",
             f"{W}/experiments/P4/WP2/REPORT.md section D; WP2/loop_priv.json + loop_sens_distinct.json rows "
             "prpl_counter_H_AA_cooking-future_{A,B}_{Never,ProbeMove}_s100 (C_H 0.0/7.0 and 6.0/4.0)",
             f"{APP} experiments/w11/p4/runs/wp2/*/prpl_counter_H_AA_cooking-future_*_s100/resident_actions.jsonl "
             "(A: find 4.0 + retrieve 3.0; B: avoided recover 6.0, added find 4.0)",
             f"{APP} experiments/w11/p2/hh2/policy.py#ProbeMove"],
            media_annotation="Never/MOVE column labels, the two future requirements, one tiny native strip of the same "
                             "MOVE, two paired big numbers + metric label, and 'Independently time-compressed' for the "
                             "four non-synchronised quadrants (brief 2-1)"),
        row(12, "2-2", "mechanism", "comparison", "helpful-metrics",
            "Human Effort counts the work a resident must do after an intervention, while Preference Burden integrates "
            "how long an unwanted arrangement lasts", 1, "verified", ["simulator truth", "declared prior"],
            ["CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md eq. 1-5 (W07 design of record)",
             f"{APP} experiments/w11/p2/hh2/meter.py (EFFORT_CATS, C_H, piecewise D_h integral); "
             "hh2/resident.py#Resident.g"]),
        row(13, "2-3", "mechanism", "temporal", "probe-design",
            "Matched Never-vs-one-MOVE probes place a declared WHEN (premature, timely, delayed) and WHERE class to test "
            "whether the metrics separate consequences", 1, "verified", ["simulator truth", "declared prior"],
            [f"{APP} experiments/w11/p4/probes.py (Probe.act triggers, DELAY_S 1200, where_classes)",
             f"{W}/experiments/P4/WP6/REPORT.md (design, delayed v1->v2 change); WP6/design_and_cells.json (15,360 rows)",
             f"{APP} experiments/w11/p2/configs/households_kitchen_p4.toml (K_AA..K_BB, placement A/B)"]),
        row(14, "2-4A", "finding", "quantitative", "when-where-awareness",
            "Too early costs effort, a non-acceptable place costs burden, timely-habitual improves both, and an unaware "
            "resident turns a correct MOVE into extra work", 1, "verified", ["simulator truth", "declared prior"],
            [f"{rc} cells_context_v1 (reaction search): premature|habitual A unaware n86 -8.93/+0.0001; timely|habitual "
             "B informed n74 +7.65/+0.0577; timely|non_acceptable B informed n34 +9.60/-0.0723; timely|habitual A "
             "unaware n86 -3.65/+0.0504",
             f"{APP} experiments/w11/p4/runs/wp6/rows.jsonl (recomputed, Never-paired; tidy +10.4 s in the "
             "non-acceptable informed cell)"]),
        row(15, "2-4B", "morph", "comparison", "when-where-awareness",
            "The same timely, habitual MOVE costs an unaware resident 3.65 s of search but an informed one nothing, "
            "with identical burden reduction", 1, "verified", ["simulator truth", "declared prior"],
            [f"{rc} timely|habitual future_A unaware/informed, reaction search: n86, dE -3.65 / 0.0, dM +0.0504 both",
             f"{APP} experiments/w11/p4/runs/wp6/rows.jsonl (same 86 (household, seed) pairs, intentions, MOVE time "
             "and destination across awareness)",
             f"{APP} experiments/w11/p2/hh2/resident.py#put_back, #on_robot_move"], build_of=14),
        row(16, "2-5", "evidence", "comparison", "observation-problem",
            "At one real instant the onboard view misses the person and the hidden bowl while the external view detects "
            "the person, yet neither shows the interaction", 1, "verified",
            ["real observation", "simulator truth"],
            [f"{v1} sha256:{sha(v1)} frame 225 (moment m02)",
             f"{still} sha256:{sha(still)} (decoded frame, PSNR inf vs source; three srcRect crops)",
             f"{W}/experiments/P4/WP1/REPORT.md sections A, C; {wp1} distinct.O0 person_detected 0/55"]),
        row(17, "2-6A", "comparison", "quantitative", "observation-cost",
            "Moving the robot to look recovered no more matched events than a fixed view at up to 114 m of estimated "
            "travel, while a fixed external camera recovered the most", 1, "verified",
            ["real observation", "declared prior"],
            [f"{wp1} distinct.{{O0,O1,O2,O3}}.events_nonuse.recognised 32/23/32/40 of 48; cost_mean_per_80min.base_m "
             "0/113.69/18.8/0",
             f"{W}/experiments/P4/WP1/REPORT.md sections B, D/E (replay, declared kinematics)",
             f"{APP} experiments/w11/p4/obs_configs.py (POSES, EXTERNAL, KIN), obs_study.py#levels"]),
        row(18, "2-6B", "morph", "number", "observation-cost",
            "With the same external camera, sampling every 5 s instead of every 60 s raises matched non-use events from "
            "40 to 48 of 48", 2, "verified", ["real observation", "declared prior"],
            [f"{wp1} distinct.O3 recognised 40/48; distinct.O3-5s recognised 48/48 (views 81 vs 961)"], build_of=17),
        row(19, "2-7A", "mechanism", "temporal", "between-observations",
            "Two 60 s captures can show identical object placements while leaving open whether the spice was used in "
            "between", 1, "verified", ["declared prior", "simulator truth"],
            [f"{APP} experiments/w11/p4/obs_study.py#micro_use_and_return (declared micro-trace)"]),
        row(20, "2-7B", "morph", "temporal", "between-observations",
            "The declared take-use-put-down between 133 s and 159 s is invisible to 60 s sampling, while 5 s captures "
            "fall inside the held interval", 1, "verified", ["declared prior", "simulator truth", "real observation"],
            [f"{APP} experiments/w11/p4/obs_study.py#micro_use_and_return (records 133-136, 136-156, 156-159)",
             f"{wp1} distinct.O3-5s.micro_use_and_return (pick-up and put-back recognised, use unsupported) vs distinct.O3",
             f"{W}/experiments/P4/media/V2_observation_motion_missed_events.mp4 (reference, not embedded)"], build_of=19),
    ]
    beats = m1["narrative"]["beats"] + [
        {"id": "same-move", "slide_budget": 1, "key": True},
        {"id": "helpful-metrics", "slide_budget": 1},
        {"id": "probe-design", "slide_budget": 1},
        {"id": "when-where-awareness", "slide_budget": 2, "key": True},
        {"id": "observation-problem", "slide_budget": 1, "key": True},
        {"id": "observation-cost", "slide_budget": 2, "key": True},
        {"id": "between-observations", "slide_budget": 2},
    ]
    man = {
        "deck": f"{STEM}.pptx",
        "status": "ACT I-II draft for Ruby's review (not frozen). ACT I slides 1-10 are byte-identical to the approved ACT "
                  "I draft (verified by build_act2.py). ACT II storyboard = 'ACT II Slides Instruction.md' (Ruby, "
                  "2026-12-05). ACT III not built in this file.",
        "app_commit": "homeostasis w11-p4-observation-interaction @ 0dca140",
        "narrative": {"main_slide_budget": 20, "beats": beats},
        "slides": act1_rows + act2,
        "mentor_lens": {
            "2": {"verdict": "PASS", "note": "ACT I unchanged. ACT II: every slide declares info_source; the evaluator "
                                             "view (2-5) carries its own 'not a robot sensor' label; probes are labelled "
                                             "symbolic diagnostic probes that read private state (2-3, notes); the 145 s "
                                             "state on 2-7B is labelled simulated, and the 5 s row says use is not "
                                             "recognised."},
            "3": {"verdict": "PASS", "note": "ACT I 1-8 unchanged. ACT II makes no new planning-world claim; the "
                                             "observation study is labelled RGB-D replay and its travel is estimated "
                                             "from declared kinematics (2-6A label + notes)."},
            "7": {"verdict": "CONCERN", "note": "ACT II carries the science thread (consequences depend on WHEN, WHERE "
                                                "and shared knowledge; human evidence is the bottleneck) and ends on the "
                                                "setting question, but the explicit science / next-step slides are "
                                                "reserved for ACT III (brief section 8)."},
            "8": {"verdict": "CONCERN", "note": "Each ACT II slide has a one-sentence mechanism (messages) and its limits "
                                                "in LIMITS; evidence-based next steps are ACT III. Re-check at full-deck "
                                                "freeze."},
        },
    }
    out = ACT2 / f"{STEM}-manifest.json"
    out.write_text(json.dumps(man, indent=1, ensure_ascii=False))
    print(out)


if __name__ == "__main__":
    main()
