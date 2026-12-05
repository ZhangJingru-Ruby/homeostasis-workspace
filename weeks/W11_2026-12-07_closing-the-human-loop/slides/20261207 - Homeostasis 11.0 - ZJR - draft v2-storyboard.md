# 20261207 - Homeostasis 11.0 - ZJR - draft v2 — storyboard and evidence map
Written for: Ruby (author) and anyone checking the deck's claims. Status: DRAFT v2 for collaborative review (viewer-first rewrite of v1; v1 kept). Not frozen; W11 not REVIEWED. App ref: ZhangJingru-Ruby/homeostasis w11-p4-observation-interaction @ 0dca140. Paths are relative to weeks/W11_2026-12-07_closing-the-human-loop/ unless they start with code/ or CONTEXT/. Speaker notes (speaking draft + v1 detail sections per slide) are embedded in the PPTX; source: slides/draft_v1_build/notes_v2.md + notes_v1.md.

Visible words: 898 on 28 slides (main deck: 670 words). W09 reference: 511 words on 20 slides.

| # | section | role | message | claim | words | evidence |
|---|---|---|---|---|---|---|
| 1 | — | cover | Homeostasis-at-home W11: closing the human loop | — | 0 | — |
| 2 | 1 built | science | Goal: learn this person's WHEN and WHERE — W09 asked us to close the human loop first | — | 27 | — |
| 3 | 1 built | gif | One simulated episode: the resident cooks, the robot moves the spice, the resident reacts | verified | 5 | experiments/P4/media/V6_sensor_prpl_full.mp4; slides/draft_v1_build/media/G1_sensor_loop_futureB.gif; experiments/P4/WP2/REPORT.md |
| 4 | 1 built | finding | A private scripted resident and a public robot interact only through a shared simulated kitchen | verified | 30 | code/homeostasis_p4_worktree/experiments/w11/p2/hh2/ (episode.py, resident.py, history.py, prpl_sensor.py); docs/2026-12-04_pipeline_explainer.md |
| 5 | 1 built | morph | The robot never reads the resident's preferences, plan or memory | — | 35 | — |
| 6 | 1 built | finding | Households differ in which places are acceptable for the same object, and which one is habitual | verified | 34 | code/homeostasis_p4_worktree/experiments/w11/p2/configs/households_kitchen_p4.toml |
| 7 | 1 built | finding | The resident's plan is scripted with two hidden futures, but the cost of a MOVE comes from the world | verified | 37 | code/homeostasis_p4_worktree/experiments/w11/p2/hh2/activity.py#cooking; code/homeostasis_p4_worktree/experiments/w11/p2/hh2/resident.py |
| 8 | 1 built | finding | From camera data the robot executed 7/7 strict MOVEs with the same human outcomes as with true state | verified | 41 | experiments/P4/WP2/REPORT.md; experiments/P4/WP2/loop_sens_distinct.json; experiments/P4/WP2/loop_sens_lookalike.json |
| 9 | 1 built | finding | The planner's world is rebuilt from observations and declared priors, never copied from the simulator | verified | 39 | code/homeostasis_p4_worktree/experiments/w11/p2/hh2/prpl_sensor.py#build_prpl_planning_obs; experiments/P4/WP2/wp2_controls.json |
| 10 | 2 discovered | gif | PrplLab3D: Never vs the same sensor-derived MOVE under future A and future B | verified | 5 | experiments/P4/media/V9_matched_pairs_grid.mp4; slides/draft_v1_build/media/G2_same_move_two_futures.gif |
| 11 | 2 discovered | finding | The same countertop relocation costs 7 s in future A and saves 2 s in future B | verified | 36 | experiments/P4/WP2/REPORT.md; experiments/P4/WP2/loop_priv.json |
| 12 | 2 discovered | finding | Human effort and preference burden are two separate outcomes, never merged into a score | verified | 32 | CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md; code/homeostasis_p4_worktree/experiments/w11/p2/hh2/meter.py |
| 13 | 2 discovered | finding | Effort registers WHEN errors and burden registers WHERE errors | verified | 39 | experiments/P4/WP6/receipt_table.json; experiments/P4/WP6/REPORT.md |
| 14 | 2 discovered | comparison | The same acceptable MOVE costs nothing or 7.5 s depending on the assumed search behaviour | verified | 36 | experiments/P4/WP3/two_session_matrix.json; experiments/P4/WP3/REPORT.md §C |
| 15 | 2 discovered | gif | The same instant from onboard and external cameras: detections differ by viewpoint | verified | 5 | experiments/P4/media/V1_observation_comparison.mp4; slides/draft_v1_build/media/G3_four_cameras_one_instant.gif |
| 16 | 2 discovered | finding | Detecting the person, identifying the object and recognising the interaction are three different problems | verified | 28 | experiments/P4/WP1/REPORT.md; experiments/P4/WP1/wp1_table.json |
| 17 | 2 discovered | finding | In these configurations moving the robot to look did not add evidence, while faster sampling did | verified | 41 | experiments/P4/WP1/REPORT.md; experiments/P4/WP1/wp1_table.json |
| 18 | 2 discovered | finding | A 20 s use-and-return between two 60 s snapshots leaves identical snapshots | verified | 32 | experiments/P4/WP1/REPORT.md; code/homeostasis_p4_worktree/experiments/w11/p4/obs_study.py |
| 19 | 3 next | next | Proposed first setting: a wall-run kitchen workspace observed by one elevated camera | hypothesis | 25 | experiments/P4/WP1/REPORT.md (recommendation); experiments/P4/WP1/side_counter_audit.json |
| 20 | 3 next | finding | Three legitimate channels: passive observation, what happens after a MOVE, and sparse feedback | interpretation | 32 | experiments/P4/WP4/REPORT.md; code/homeostasis_p4_worktree/experiments/w11/p2/hh2/feedback.py |
| 21 | 3 next | finding | The data unit is now a persistent 7+7-day household deployment instead of reset episodes | verified | 38 | experiments/P4/WP5/REPORT.md; experiments/P4/WP5/wp5_aggregate.json |
| 22 | 3 next | science | Once the robot puts something away it cannot learn whether the person would have come back | — | 24 | — |
| 23 | 3 next | science | Next question: learn household WHEN/WHERE from partial, intervention-dependent evidence and sparse feedback | — | 20 | — |
| 24 | 3 next | next | Three decisions for Tom and Yixuan, each with a proposed answer | hypothesis | 29 | — |
| 25 | backup | finding | The strict MOVE contract and the remaining privileged inputs of the sensor tier | verified | 45 | experiments/P4/WP2/REPORT.md; docs/2026-12-04_pipeline_explainer.md |
| 26 | backup | finding | Full observation-study numbers for questions | verified | 70 | experiments/P4/WP1/wp1_table.json |
| 27 | backup | finding | Probe cells behind the effort/burden plot, with sample counts | verified | 80 | experiments/P4/WP6/receipt_table.json |
| 28 | backup | limitations | What the current evidence does not show | — | 33 | — |

## What changed from v1
Ruby's review of v1: too many words and slides, not viewer-first, did not follow the narrative. v2 follows the W09 deck: numbered section titles (1.x built · 2.x discovered · 3.x next), one idea per slide, real GIFs and one number or figure per slide, no footers, no dividers. Tea, memory/search detail, perception math, CounterPick, probe design, equations, metric blind spots, verified/scoped/open and the feedback flow moved to the speaker notes (each v2 slide's notes include the relevant v1 detail sections) or to backup. v1 is kept unchanged.

## Media (unchanged from v1)
G1 ← V6_sensor_prpl_full.mp4 (8 s → end), G2 ← V9_matched_pairs_grid.mp4 (0–62 s), G3 ← V1_observation_comparison.mp4; source sha256 verified against MEDIA_MANIFEST; details in `slides/draft_v1_build/media/GIF_PROVENANCE.json`. No previously generated PNG figure is embedded.

## Evidence discrepancies (carried from v1; still open)
1. Future B +2.0 s = avoided *recover* 6.0 s − added *find* 4.0 s (not "clearing removed"); slide 11 says "one cleanup saved, one search added".
2. COUNTER_RIGHT = storage spot in the P3 binding (V6/V9 overlays) but resting region in prpl_kitchen_p4.
3. prpl_kitchen_p4.toml header stale on SIDE_COUNTER (receipts: placed 7/7, strict 5/7).
4. WP5 receipt header "embodied continuity NOT run" vs body/JSON (3 sessions, 3/3 strict).
5. Dossier single examples (−10.6 s, −0.071) vs WP6 pooled cells (−8.9 s, −0.072) used in backup slide 27.
6. MOVE is atomic in household time (WP1 §E).
7. V1 frames rendered at app d8566d1 vs manifest 0dca140.

## On-slide simplifications to check (each is exact in the notes)
- Slide 8 "same human outcome as true state" = C_H and M_h identical to the privileged reference in 7/7 cases.
- Slide 11 "searches 7 s" = find 4.0 s + retrieve 3.0 s.
- Slide 13 labels: too early = premature → habitual (future A, unaware, n = 86); on time · right place = timely → habitual (future B, informed/trust, n = 74); on time · wrong place = timely → non-acceptable (future B, informed, n = 34); too late = delayed → habitual (n = 22/4).
- Slide 14: memory-first informed 0.0 s (80/80) vs context-conditioned −7.5 ± 4.1 s (80 pairs); WP3 two-session matrix.
- Slide 16 "distinct cubes 82–100 %" = objects identified across configurations; 100 % only for the 5 s wall stream.
- Slide 17 "events seen" = public observation events matched to evaluator non-use events (48); 'use' excluded.
- Slide 21 "96 symbolic deployments" = 1,344 sessions, continuity 96/96; embodied check = 3 consecutive PrplLab3D sessions.

## Claims for Ruby's review
1. Slide 24: the three proposed decisions (especially assuming a wall RGB-D: privacy/installation).
2. Slide 19: wall-run kitchen as the first setting (side counter only partly verified).
3. Slide 17 title "Moving to look didn't help": scoped to these configurations, replay, this detector; the slide says "replay, distinct cubes".
4. Slide 14: keep or move to backup (human-model sensitivity).
5. Slide 20 three-channel framing (interpretation).

## Release-gate checks (2026-12-04, prpl-ws-0)
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` with manifest | passed: 0 errors, 1 warning (deck-level Mentor Lens 2 CONCERN, intended) |
| `validate.py --original ruby-template.pptx` | passed |
| leftover template text grep | passed (0) |
| visible words | 28 slides; main deck ≈ 28 words/slide (W09 ≈ 26) |
| only genuine GIFs embedded (3), provenance verified | passed |
| speaker notes on every slide (speaking draft + v1 detail) | passed (28/28) |
| conservative preview (DejaVu Sans Mono) | passed: 0 overflow; all 28 slides inspected |
| render in Microsoft PowerPoint (Mac) | **not run** |
| Morph and GIF playback in Slide Show | **not run** |
Morph and GIF playback were not verified in Microsoft PowerPoint.

## Mentor Lens (deck freeze gate)
2 CONCERN (essential qualifiers on-slide, full provenance in notes; GIF overlays qualified verbally) · 3 PASS (slide 9) · 7 PASS (slides 2, 22, 23) · 8 PASS (slides 7, 18, 22, 24).

