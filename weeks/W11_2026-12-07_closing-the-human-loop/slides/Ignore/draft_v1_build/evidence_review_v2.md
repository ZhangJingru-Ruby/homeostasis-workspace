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
