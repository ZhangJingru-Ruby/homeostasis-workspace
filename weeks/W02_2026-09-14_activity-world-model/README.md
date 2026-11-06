# W02 · 2026-09-14 · activity world model
**Goal:** realistic, extendable object-centric disturbances via household activities (replace artificial synthetic disturbance).
**Done:**
- Data-first: Stanford BEHAVIOR (structure, sim assets, init/goal only) + HD-EPIC (real transitions, temporal order)
- Activity world: sequence -> template -> instance -> move events -> grounded in purple lab 3D (read-book demo)
- Added semantic "inside" (containment); activity pool of 12 (mostly HD-EPIC; 2 BEHAVIOR not groundable: need bed/couch)
- Realized WHEN (activity over?) matters as much as WHERE
**Meeting feedback (Tom/Yixuan):**
- WHEN may matter more than WHERE -> focus; universal vs personalized activity-end detection
- Preference tree (shared prior -> group -> individual); handle extremes (never rearrange vs always, e.g. hotel)
- Start formal math definition of activity / state / action space
**Outcome / decisions:** connect activity world <-> preference model via observation projection first; LLM/VLM later. Logistics: separate $20/mo Claude account (lab accounts busy w/ deadline).
**Key files:** meeting/2026-09-14_meeting.txt; experiments/activity_benchmark/benchmark_summary.md; experiments/activity_demo/summary.md
