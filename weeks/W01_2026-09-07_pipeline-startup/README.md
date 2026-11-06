# W01 · 2026-09-07 · pipeline startup (minimal closed loop)
**Goal:** minimal end-to-end closed loop (observe -> learn preference -> regulate) + personalization; probe what breaks when assumptions are removed.
**Done:**
- Modular arch: core (preference/decision/regulation/eval) + pluggable worlds (toy backend, KinDER purple lab 3D)
- Toy: 6-day obs -> mug->counter (conf 0.67); context (morning/evening) x household A/B; 40 seeds: per-context 91%, both-context 85%
- Preference shift (day 10/11): frequency fails; sliding-window / exp-decay adapt -> stability vs adaptability tradeoff
- 2D Gaussian tolerance region (95%); ~60 days to reach 94% acc
**Meeting feedback (speaker IDs ambiguous; Tom/Yixuan):**
- Great start, but make problem HARDER/more realistic before sophisticating approach (current one "solved")
- How to model human messes? disturber agent, LLM/VLM proposes post-activity final states, real datasets (~10% chance), self-observation notes
- Semantic (book type) vs spatial organization; need realistic shelf/book assets
**Outcome / decisions:** next = realistic disturbance source (activity world) + temporal; temporal-adaptation & spatial-representation deprioritized.
**Key files:** meeting/2026-09-07_meeting.txt; slides/20260907 - Homeostasis 1.0 - ZJR.pptx (not read)
