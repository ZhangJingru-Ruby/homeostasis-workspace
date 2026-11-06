# W05 · 2026-10-26 · formulation examination
**Goal:** executable benchmark for formulation; baseline/oracle evaluation; test whether WHEN is a real challenge.
**Done:**
- Canonical pluggable engine (scenario -> events -> public obs -> method -> action; public history vs private GT); ~500 reproducible scenarios; purple lab 3D integration (premature-intervention demo)
- Baselines: NoOp, Random, Frequency (immediate/60min), Where-Oracle, When-Oracle, Full-Oracle, wait-time sweep
- Finding: little WHEN headroom (Where-Oracle ~ Full-Oracle gap small); Wait 2h lowers SR (window 1h) but cuts access failures -> WHEN weak in current setting
- Suspected causes: arbitrary 60-min window, weak freq model, mess def. makes waiting free, rigid pauses, few objects/activities
**Meeting feedback (Tom/Yixuan):**
- Ruby torn: perfect benchmark vs endless infra w/o solution
- Tom: bring outsider -> meet Greg Stein (GMU; anticipation/preparation; Georgia Tech papers) + student; present from scratch
- Ruby asked >=1 week to prepare; Tom to email
**Outcome / decisions:** prepare Greg presentation (Nov 2); diagnose WHEN-validity. Note: transcript says 6 obj/5 places/3 activities; later docs say 3 objects.
**Key files:** meeting/2026-10-26_meeting.txt; docs/Problem Formulation for Homeostasis at Home.md; experiments/presentation_v2/FULL_RESULTS.md
