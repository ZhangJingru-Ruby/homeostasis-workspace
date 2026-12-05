# 2026-12-04 — Monday deck (W11): draft v1 → rejected → draft v2

**Goal:** first complete deck for Tom/Yixuan (12-07) from Phases I–IV evidence, built with `ruby-research-slides` v0.2; native editable visuals; only genuine simulation GIFs; detailed speaker notes.

**Discussed**
- v1 (52 slides, 5,232 visible words) was rejected by Ruby: too many words and pages, not viewer-first, did not follow the narrative, unnecessary information. Reference = W09 deck (20 slides, 511 words).
- A 22-slide v2 storyboard (numbered sections 1.x built · 2.x discovered · 3.x next) was approved ("go ahead with v2").

**Decided** (Ruby): the Monday deck follows W09 density; mechanism detail, caveats, sources and Q&A go to notes/backup. Saved as memory feedback `deck-density-w09-style`.

**Produced** (`weeks/W11_2026-12-07_closing-the-human-loop/slides/`)
- `20261207 - Homeostasis 11.0 - ZJR - draft v2.pptx` + `-manifest.json` + `-storyboard.md`: 28 slides (24 main + 4 backup), 898 visible words; 3 GIFs from V6/V9/V1 (source sha256 = MEDIA_MANIFEST); notes = speaking draft + v1 detail sections per slide.
- `draft_v1_build/build_deck_v2.py`, `notes_v2.md`, `evidence_review_v2.md` (v1 build files, GIFs and `GIF_PROVENANCE.json` committed earlier in c123ab4c). v1 deck kept.

**Evidence discrepancies found** [verified against code/run files; reports not yet corrected]
1. WP2 future B +2.0 s = avoided *recover* 6.0 s − added *find* 4.0 s (not "clearing removed", as in P2 REPORT/V9 card/dossier).
2. COUNTER_RIGHT = storage spot in the P3 binding (V6/V9 overlays) but resting region in prpl_kitchen_p4.
3. Stale text: prpl_kitchen_p4.toml header (SIDE_COUNTER "no verified MOVE"; receipts: strict 5/7); WP5 receipt header "embodied NOT run" (body/JSON: 3/3).
4. MOVE is atomic in household time (WP1 §E); V1 frames rendered at app d8566d1 (manifest 0dca140).

**Gate (v2):** inspector `--strict` 0 errors (1 intended Lens-2 warning); `validate.py` PASSED; template-text grep 0; DejaVu preview 0 overflow, all slides inspected. Mac render + Morph/GIF playback: NOT RUN.
**Mentor Lens (deck):** 2 CONCERN (GIF overlays qualified verbally only) · 3 PASS · 7 PASS · 8 PASS · 1 CONCERN (one kitchen, two cubes, scripted resident).

**Open / next**
- Ruby: review v2 storyboard "Claims for Ruby's review" (3.6 proposals, 2.5 keep/backup, 2.8 wording, 2.2 recover framing).
- Render v2 on prpl-ws-0 (`render_deck.sh`) + Mac typography/Morph/GIF playback; then freeze.
- Correct the discrepancies in the relevant reports (separate session).
