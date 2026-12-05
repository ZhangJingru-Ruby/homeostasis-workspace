# Monday 2026-12-07 deck — storyboard + speaker notes (W11 Phase II, engineering-first)
Deck: `slides/phase2_deck/2026-12-07_phase2_deck.pdf` (+ `slide_NN.png`), rendered by `experiments/w11/p2/make_deck.py` (app repo) from verified assets only. Built with `.claude/skills/slide-talk-builder` (storyboard: one job, one assertion headline, one primary visual per slide). Target ~18 min + Q&A. Status: draft for Ruby; E0–E4 results remain unreviewed delegated evidence.
Audience takeaway: *we now have a system in which a resident's real activities create the WHEN/WHERE evidence a learner needs, and we can measure what an intervention costs or saves the human.*

| # | Message (headline) | Evidence | Asset / source | Claim scope | Known limitations | min |
|---|---|---|---|---|---|---|
| 1 | Learner-ready testbed, not the learner | objective of record (Tom W07) | actual embodied frame (G6 episode) | engineering | simulated, $0 | 1 |
| 2 | Phase I testbed could not host learning | gap map; capability table | fig7, decision brief §2 | verified capabilities only | — | 1.5 |
| 3 | One engine, three worlds, explicit provenance | code + leakage tests | fig1 (CONCEPTUAL) | implemented data flow | privileged identity in vf tiers | 1.5 |
| 4 | Resident = program over primitives; reactions from what it finds | resident/activity code; GIF 01 | fig2 + frame | mechanism | scripted resident; proxy non-colliding | 1.5 |
| 5 | Reading variants from one program | 4 embodied episodes | GIF 02 frames | T2 embodied | WORKTOP = floor proxy | 1 |
| 6 | Interrupted Cooking: futures A/B, footprint clear region | program code | fig3 (CONCEPTUAL) | mechanism | futures drawn by habit (designed) | 1.5 |
| 7 | Same MOVE: +15.8 s search/retrieval (A) vs clearing removed (B) | H_AA seed 100 embodied | fig4, GIF 04 | one matched scenario, T2 | seconds simulated, uncalibrated | 2 |
| 8 | Burden = exposure over executed arrangement when no activity needs the object | H_AA traces | fig5 | T2 traces | g_t from private state (evaluator) | 1.5 |
| 9 | Whether a correct MOVE saves effort depends on how the resident reacts to a missing object; the reaction decides whether robot WHERE errors cost effort or burden | 80 matched scenarios × 5 policies × 2 reactions (G4_oracle_capable) | figR (figM → backup) | T1 calibrated, declared reaction variants | no human data on reactions; seconds simulated; no ranking claim | 2 |
| 10 | Identical-looking households leave different evidence; WHERE is viewpoint-limited; acting censors WHEN evidence | G3_v2 series (calibrated = default) | fig6 (v2) | T1 calibrated = embodied 12/12 | reference counts only; τ = 50 borderline for L3:a | 2 |
| 11 | PrplLab3D: same engine, 29/29 strict MOVEs | audit + 36-run slice | frame + numbers, GIF 05 | T2-prpl, floor staging proxy | counter-sourced picks unsupported; privileged observation | 1.5 |
| 12 | Sensor-grounded reference loop exists | reproduced V1-SG run | GIF 06 frame | 9 dev cases (Phase I) | not yet in hh2 | 1 |
| 13 | Verified vs not; decided 12-03 vs open | REPORT §3–6, decision note | fig8 | — | — | 1.5 |
| B1–B4 | tests/reproducibility; meter detail (figM); sensitivity + coverage; Phase I recap | receipts | text, figM | — | — | backup |

## Speaker notes (key sentence per slide)
1. "Tom's target is a robot that learns when and where; this week we built what such a learner needs to be trained and evaluated on."
3. "Left is everything private to the household; the robot only ever sees the blue column, and we test that by imports and tokens."
4. "The resident decides each step from its own memory and what it actually looks at; if the robot moved something, it finds out by not finding it."
7. "Same robot action, same time, same household: in future A the resident walks to the shelf and back — 15.8 seconds; in future B the robot saved the clearing, but the resident's own tidy-up became a short search."
9. "Tidy-up is not effort, so a robot can save at most what a passive robot costs — 3.3 s here. Whether a correct MOVE gets there depends on the resident: one who searches when the object is missing pays a verification search; one who assumes it was put away pays nothing. The same reaction decides where robot mistakes land: the searcher repairs them and pays effort, the truster leaves them and the arrangement stays wrong. A capability-aware oracle cuts burden by the same amount under both."
10. "Households that look identical at reset leave different put-back evidence — but only where the robot's fixed views can see it: the book's L3:a put-back is invisible, the spice's is not. And once the robot acts, it censors the evidence about whether the resident would have come back — the learner must explore."
11. "We audited first: the planner can take things off the floor and put them on either end of the counter, but cannot move things along the counter without disturbing other objects; the slice uses only what is verified."
13. "Decided: tidy is not effort, calibrated coverage is the symbolic default, the privileged reference is capability-aware, and WHEN censoring is part of the problem — the learner must explore with WAIT. The resident's reaction model is a learner-study design choice."

## Mentor Lens before deck freeze (proposal; Ruby freezes)
2 provenance PASS (tier on every slide footer) · 3 CONCERN (new loop plans privileged; slide 12 is the sensor reference) · 6 PASS (matched sha per pair) · 7 PASS (slides 9–10 = science thread) · 8 PASS (one-sentence notes above). Residual risks: dense figure on slide 7 at projector resolution (zoom panels carry the message); E0–E4 claims unreviewed; slide 9 rests on two declared reaction variants (no human data) — say so.
