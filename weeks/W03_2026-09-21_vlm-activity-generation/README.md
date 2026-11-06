# W03 · 2026-09-21 · VLM activity generation
**Goal:** VLM-generated activity sequences (lifelike, with activity states) + first problem-formulation draft.
**Done:**
- VLM prompt ("resident spends 90 min afternoon" + entities/legal destinations) -> authentic sequences; paired case: suspend reading for coffee vs after
- Draft pipeline: activity generator -> activity world -> obs history -> activity-awareness (release r_t) -> preference (L) -> intervene/wait losses (C_intervene, C_delay)
- Observation-history design; human presence = key signal (oracle flag in sim)
- Idea: ~50 diverse VLM plans -> hundreds of rollouts as small dataset
**Meeting feedback (Tom/Yixuan):**
- Separate problem formulation from approach (loss/awareness-model = approach; would block baselines)
- Baselines must make sense in formulation: never-rearrange, random-rearrange
- Read Tom's 2 blog posts on formulation; write short LaTeX formulation
**Outcome / decisions:** focus on real formulation, metrics, baselines. No meeting 09-28 (IROS trip; Ruby presents poster).
**Key files:** meeting/2026-09-21_meeting.txt; slides/20260921 - Homeostasis 3.0 - ZJR.pptx (not read)
