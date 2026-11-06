# DECISIONS (append-only)  date | decision | source
2026-09-07 | Architecture: core (preference/decision/regulation/eval) separate from pluggable worlds (toy, KinDER purple lab 3D) | weeks/W01_2026-09-07_pipeline-startup/meeting/2026-09-07_meeting.txt
2026-09-07 | Prioritize harder/more realistic problem over temporal-adaptation / spatial-representation work (Tom's advice) | weeks/W01_2026-09-07_pipeline-startup/meeting/2026-09-07_meeting.txt
2026-09-14 | Data-first activity sourcing: BEHAVIOR (structure) + HD-EPIC (real transitions); LLM/VLM deferred | weeks/W02_2026-09-14_activity-world-model/meeting/2026-09-14_meeting.txt
2026-09-14 | Added semantic "inside" (containment) to sim to ground more activities | weeks/W02_2026-09-14_activity-world-model/meeting/2026-09-14_meeting.txt
2026-09-14 | Focus on WHEN (activity-over) in addition to WHERE; connect activity world and preference model first | weeks/W02_2026-09-14_activity-world-model/meeting/2026-09-14_meeting.txt
2026-09-21 | Integrate VLM activity-sequence generator (90-min resident prompt) | weeks/W03_2026-09-21_vlm-activity-generation/meeting/2026-09-21_meeting.txt
2026-09-21 | Keep problem formulation separate from approach; baselines (never-rearrange, random) must be expressible | weeks/W03_2026-09-21_vlm-activity-generation/meeting/2026-09-21_meeting.txt
2026-09-21 | No meeting week of 09-28 (IROS); write short formulation meanwhile | weeks/W03_2026-09-21_vlm-activity-generation/meeting/2026-09-21_meeting.txt
2026-10-19 | Drop activity-state modelling; object-centric HELD/PARKED/RELEASED status (PARKED/RELEASED hidden) | weeks/W04_2026-10-19_problem-formulation/meeting/2026-10-19_meeting.txt
2026-10-19 | Metrics = timely SR, accumulated mess, access failures, robot moves; 15-min steps, obs phase then intervention phase | weeks/W04_2026-10-19_problem-formulation/meeting/2026-10-19_meeting.txt
2026-10-19 | Baselines: NoOp, Random, Frequency(+timeout), Oracle; next: Pure Object, Privileged Oracle, Pure Agent (step 2.5) | weeks/W04_2026-10-19_problem-formulation/meeting/2026-10-19_meeting.txt
2026-10-19 | Try simplifying formulation (remove derivable parts/impl details) per Tom | weeks/W04_2026-10-19_problem-formulation/meeting/2026-10-19_meeting.txt
2026-10-26 | Build canonical pluggable engine; 500 reproducible scenarios; evaluate 8+ baselines incl. Where/When/Full Oracle | weeks/W05_2026-10-26_formulation-examination/meeting/2026-10-26_meeting.txt
2026-10-26 | Treat WHEN as under-challenging in current setting; investigate causes (window, freq model, mess def, pauses) | weeks/W05_2026-10-26_formulation-examination/meeting/2026-10-26_meeting.txt
2026-10-26 | Arrange Greg Stein (GMU) + student meeting; Ruby prepares >=1 week | weeks/W05_2026-10-26_formulation-examination/meeting/2026-10-26_meeting.txt
2026-10-26 | VSRC start date moved to Feb (Intl Center would not allow Dec); Ruby may still visit earlier; Tom OK | weeks/W05_2026-10-26_formulation-examination/meeting/2026-10-26_meeting.txt
2026-10-31 | Freeze evidence; no new large C-side experiments before Nov 2 (prioritize slides/practice) | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Research_Freeze_README.md
2026-10-31 | Exp W v2 (corrected) only; v1 invalidated (observation-week timer carryover) | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Research_Freeze_README.md
2026-10-31 | Exp W holds WHERE true for all policies to isolate WHEN; x0=theta kept deliberately there | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Slide_Claims_FROZEN.md
2026-10-31 | C2 (capacity conflict) NOT a main Greg slide; no claim of binding 1-MOVE/step bottleneck | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Research_Freeze_README.md
2026-10-31 | Report outcomes as 4-metric vector, no weighted scalar (A4); note Greg later asked for ONE metric | weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
2026-10-31 | Formulation split: problem class / example benchmark / validity checks / candidate methods | weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
2026-10-31 | Pure Agent restricted files (hidden labels) never fed to Agent or put in public slides | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Research_Freeze_README.md
2026-10-31 | Next defensible experiment = public-information-value test on legal histories, held-out households; full paid Pure Agent deployment postponed | weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Slide_Claims_FROZEN.md
2026-10-31 | First recovery request: server git objects ebf0709f, 64263de8, final baseline scripts, frozen Pure Agent dataset | weeks/W06_2026-11-02_collaboration-presentation/docs/C0R_LATEST_STATE.md
2026-11-06 | Unified research SOP v2.0 approved for workflow mechanics only (single workspace; Work alone maintains STATE/TIMELINE/DECISIONS/README); no scientific decision implied | weeks/W07_2026-11-09_from-tidying-to-helping/sessions/2026-11-06_research_workflow_transition.md
2026-11-06 | W07 docs/plan.md approved as WORKING weekly plan only; research direction, human-effort metric, D2 experiment and architecture remain PROPOSED | weeks/W07_2026-11-09_from-tidying-to-helping/docs/plan.md
2026-11-06 | W07 folder renamed to from-tidying-to-helping (commit 4c32877); maintenance audit stays read-only until spec approved | weeks/W07_2026-11-09_from-tidying-to-helping/sessions/2026-11-06_handoff_workspace-maintenance.md
2026-11-06 | Tom/Yixuan Nov 2 feedback of record = W07 meeting/Discussions_this_week_in_Slack.md (confirmed by Ruby); no separate transcript expected, stop flagging it as missing | weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md
