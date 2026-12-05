## Media embedded (3 GIFs, all converted from verified Phase IV MP4s)
| GIF | slide | source (sha256 checked against MEDIA_MANIFEST) | segment | timing notes |
|---|---|---|---|---|
| G1_sensor_loop_futureB.gif (7.0 MB, 1600×900, 10 fps, 58.7 s) | S04 | experiments/P4/media/V6_sensor_prpl_full.mp4 (8f3c9703…) | 8.0 s → end (explanatory card cut) | source compresses idle time (labelled), robot execution 3×, walking 1.2×; continuity-v1 render, outcome = v2.2 |
| G2_same_move_two_futures.gif (10.3 MB, 1600×900, 10 fps, 62 s) | S24 | experiments/P4/media/V9_matched_pairs_grid.mp4 (ccaaf341…) | 0 → 62 s (6 s outcome card cut; redrawn natively on S25) | quadrants independently idle-compressed, not synchronised (said in the title) |
| G3_four_cameras_one_instant.gif (1.2 MB, 1600×900, 10 frames × 3 s) | S33 | experiments/P4/media/V1_observation_comparison.mp4 (8ebdb15b…) | whole video | slideshow of real renders, replay; footers say app d8566d1 |
Full commands and hashes: `slides/draft_v1_build/media/GIF_PROVENANCE.json`. Frames were inspected (contact sheets) before insertion. No previously generated PNG figure (figP4_*, V3–V7 cards, slides/figures/*) is embedded; they were inspected as references only. V2 (observation motion) was not embedded: it is a replay with the robot teleported along a declared path and could be mistaken for executed motion; S34–S36 explain it natively.

## Discrepancies found while checking reports against code and receipts
1. **Future B's +2.0 s is not "clearing removed".** In all 4 WP2 future-B cases the Never arm's 6.0 s is booked as *recover* (the resident relocates the released spice it sees during the bowl access, correct_prob 0.8), and the PREP check then finds the region already clear; the MOVE arm's 4.0 s is *find* during cleanup. Source: `runs:wp2/priv/privileged/*future_B*/summary.json`, `resident_actions.jsonl`. P2 REPORT, the V9 outcome card and the dossier describe B as "clearing removed". The deck uses the code-level breakdown (S05, S25).
2. **COUNTER_RIGHT means different things in two bindings.** WP2/V6/V9 use `prpl_lab3d_p3_counter`, where COUNTER_RIGHT is H_AA's storage spot (overlay: "side counter (storage)"). The Phase IV kitchen `prpl_kitchen_p4` has COUNTER_RIGHT = resting region and SIDE_COUNTER = second countertop right of the sink. The deck says "storage spot" for the demo and uses the kitchen names elsewhere.
3. **Stale config header.** `app:experiments/w11/p2/configs/prpl_kitchen_p4.toml` still says SIDE_COUNTER is "geometric only in the embodied tier (no verified MOVE)"; WP1 §A / WP6 report placed 7/7, strict 5/7. The same header gives the second countertop x ∈ [1.64, 2.25] vs WP1 §A [1.64, 2.91]. The deck follows the receipts.
4. **WP5 receipt header vs body.** Header line: "embodied continuity NOT run"; body + `wp5_embodied.json`: 3-session embodied check, 3/3 strict. The deck follows the body/JSON.
5. **Single examples vs pooled cells.** The dossier quotes wrong-WHEN −10.6 s and WHERE −0.071 (WP3 single examples, K_AA/K_BA s141). The deck uses the WP6 pooled cells (−8.9 ± 1.8 s, n = 86, future A, unaware; −0.072, n = 34). The candidate table in the brief was verified; conditions were made explicit (premature row = future A, unaware; informed = 0.0).
6. **Overlay wording in V6/V9.** "ROBOT (its own decision)" labels a hand-set ProbeMove (public trigger "resident absent 2 epochs"); qualified in the S04 title, S05 and notes.
7. **MOVE is atomic in household time** (WP1 §E scheduler audit): the 26.6 s of robot execution does not advance the resident's clock. Not mentioned in the dossier's WP2 summary; added as a limitation (S05, S21).
8. **V1 render commit.** Frame footers read `app d8566d1`; MEDIA_MANIFEST lists `0dca140`. V1 uses per-frame detectors without tracking, so later continuity commits should not change it; flagged, not re-rendered.
9. **Pseudocode in the brief vs code.** In future A, `cooking()` re-acquires both spice and bowl (RESUME), not only the spice; cleanup is outside `cooking()` (Resident._main). The deck's pseudocode follows the code.
10. **Goal sentence provenance.** The goal sentence on S03 comes from Ruby's brief; it is not found verbatim in workspace docs. The canonical formal question (STATE/W07) is narrower (WAIT/MOVE one object, public history, ΔE_H and M_h).

## Consequential authoring decisions (for Ruby to accept or change)
- Structure: 3 acts + backup, 52 slides (cover, 4 dividers, 42 main content, 5 backup). Session colours: Act I pink, Act II blue, Act III green, Backup orange (unique per major session, per skill rule 8).
- All diagrams and plots are native shapes computed from receipt numbers (editable, not data-bound chart objects); tables are native `a:tbl`. Equations are Consolas text, not OMML; ℓ is written `l` on S26 to avoid a missing glyph.
- G1 shows future B (full loop including the cleanup search); future A appears in G2 and S12.
- Titles kept ≤ 40 characters (36 pt Consolas capacity ≈ 44).
- S38–S39, S46: the "bounded kitchen" proposal and the three recommendations are drafted from the Phase IV receipts and final report §3/§8; they are labelled Proposed and are not decisions.
- Speaker notes are written in English, as speaking drafts plus mechanism/limits/questions; `notes_v1.md` doubles as a readable explainer.

## Claims that need Ruby's review before presenting
1. S46 recommendations (all three), especially "assume an external RGB-D" (privacy/installation) and "search/reaction as household parameters".
2. S38: "start with the wall-run kitchen" framing; whether to show the side counter at all given strict 5/7.
3. S29: choice of the four cells (they are not one frontier; caption says so); whether to show attr_v2 numbers.
4. S30: whether the human-model sensitivity slide adds insight or overloads Act II.
5. S35: the phrase "moving the robot to look did not buy more evidence" — scoped to these configurations, replay, this detector; confirm wording.
6. S40: the three-channel framing (claim_status = interpretation).
7. S43: wording of the proposed C1–C4 (not approved).
8. The +2.0 s "recover, not clearing" correction (discrepancy 1) — confirm you are comfortable presenting it that way.

## Release-gate checks (2026-12-04, prpl-ws-0)
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` with manifest | passed: 0 errors, 1 warning (deck-level Mentor Lens 2 CONCERN, intended) |
| `validate.py --original ruby-template.pptx` | passed ("All validations PASSED") |
| leftover template text grep | passed (0 matches) |
| no previously generated PNG embedded | passed (only 3 GIFs in ppt/media) |
| GIF provenance (source sha256 = MEDIA_MANIFEST) | passed |
| numbers vs receipts | passed for every number on slides (re-derived from receipt JSON / run files; S27 arithmetic re-checked) |
| pseudocode vs code | passed (S11 vs activity.py#cooking; S16 excerpt verbatim with elisions) |
| speaker notes on every content slide | passed (dividers have one-line notes) |
| conservative preview render (DejaVu Sans Mono, wider than Consolas) | passed: 0 overflow warnings after fixes; every slide inspected on 2×2 contact sheets |
| render in Microsoft PowerPoint (Mac), Consolas/Times New Roman | **not run** |
| Morph and GIF playback in Slide Show | **not run** |
| human visual QA of the source media | **not run** (MEDIA_MANIFEST: machine QA only) |
Morph and GIF playback were not verified in Microsoft PowerPoint.

## Mentor Lens (deck freeze gate, lenses 2/3/7/8)
- 2 Information provenance — CONCERN: every evidence slide has a tier/provenance tag; residual: GIF overlays (evaluator overview, "its own decision", P3 region names) are qualified only verbally/in titles.
- 3 Reconstruct and simulate — PASS: S19 (NaN-built vector, ledger, perturbation control), S20 (open-loop), S48 (privileged inputs).
- 7 Science relevance — PASS: S03, S23, S32, S43, S44.
- 8 Physical explanation and direction — PASS: one-sentence mechanisms on S12, S19, S27, S36, S43; S46 gives evidence-based proposals.
- (Not gated, noted) 1 General case — CONCERN: one kitchen, two cube proxies, authored households, scripted resident.

## Not done / missing
- No PowerPoint render on this workstation (no LibreOffice, no Consolas): Ruby to open on the Mac, export PNGs to `slides/render/20261207 - Homeostasis 11.0 - ZJR - draft v1/`, run the Slide Show checklist (`.claude/skills/ruby-research-slides/references/morph-media-qa.md`).
- The deck is a first draft for collaborative review: not frozen, W11 not marked REVIEWED.
