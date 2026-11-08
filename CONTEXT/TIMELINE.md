# TIMELINE  (W|meeting date|topic|key result/decision)
W01 | 2026-09-07 | pipeline startup | Closed loop in toy+purple lab 3D; Tom: make problem harder/realistic before fancier approach
W02 | 2026-09-14 | activity world model | Activity pool (12; HD-EPIC/BEHAVIOR) grounded in sim; WHEN matters as much as WHERE
W03 | 2026-09-21 | VLM activity generation | VLM sequences work; Tom: separate formulation from approach, add dumb baselines
W04 | 2026-10-19 | problem formulation | Object-centric HELD/PARKED/RELEASED, 4 metrics; NoOp vs Random shows SR alone insufficient (no meeting 09-28/10-05/10-12 transcripts; IROS)
W05 | 2026-10-26 | formulation examination | Engine+baselines: little WHEN headroom (Wait60 ~ oracle); Tom proposes Greg Stein meeting
W06 | 2026-11-02 | collaboration presentation | Exp W: Wait60 94->84% under broader pauses vs ~99.8% privileged; Pure Agent 98/100 valid; Greg: need ONE cost metric + compelling scenario
W07 | 2026-11-09 (assumed) | from tidying to helping | Planning only: SOP v2.0 + proposed plan (human-effort scenario, D2 validity test, KinDER audit); no results yet. 2026-11-07 code/ tidy: at-home main -> e68754b, 5 branch tips archived as tags, worktrees removed. 2026-11-07 E0-A static audit: SESAME fully-observed, no camera->state, no human model; nothing executed; 2026-11-08 E0-B executed: Shelf3D-o1 runs end-to-end locally (outcome A, planning 41.6s/60s, 210 steps); no source modified; PR line closed
