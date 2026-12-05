# ACT III + full-draft implementation report — 2026-12-05

**Deliverables** (under `slides/ACT III/`; all drafts, none approved or frozen):
- `20261207 - Homeostasis 11.0 - ZJR - ACT III draft.pptx`: standalone ACT III (8 slides).
- `20261207 - Homeostasis 11.0 - ZJR - full draft.pptx`: **PROVISIONAL full draft**, 29 slides: the template cover ("Closing the Human Loop", 2026-12-07) + ACT I (approved, slides 2–11) + ACT II (not yet reviewed, 12–21) + ACT III (22–29). ACT II and ACT III have not passed Ruby's subjective review.
- Beside each: `-manifest.json`, `-inspect.json`, `-audit.md`; `…ACT III draft-storyboard.md`; `2026-12-05_cross-act-correction-log.md`; renders in `render/<stem>/` (150 dpi PNG + PDF, `contact-sheet-act3.png`, `contact-sheet-full.png`, `render-receipt.txt`).
- Build: `act3_build/build_act3.py` (imports ACT II's and ACT I's build modules read-only), notes `act3_build/act3_notes.md`, manifests `act3_build/make_manifest3.py`, preview `act3_build/render_preview.sh`.
- Prior versions preserved: the approved ACT I file is unchanged (sha256 `b5d98580…`). The ACT I-II draft in `slides/ACT II/` was regenerated once with the C1 label correction (see the log); every ACT I part stays byte-identical. The full draft carries the 86 ACT I-II package parts byte-identical (asserted by the build).

## Deviations from the brief
1. **Cover slide added** to the full draft (template cover: subtitle and date only), per §9 "preserve any appropriate opening slide inherited from the approved template". The approved ACT I deck had none. Delete slide 1 if Ruby prefers.
2. **3-1:** a single slide (no optional Morph zoom). The household plan is generic; the kitchen is drawn at true PRPL geometry. The **candidate park pose** and the dashed approach to the local look are illustrative (labelled "candidate"; not declared poses). The camera icon sits just left of its declared eye point so it does not cover the resident in plan view; the field-of-view apex is at the true point.
3. **3-2:** channel names ("passive observation", "implicit interaction", "explicit feedback") added under the brief's labels; the col-1 camera has a pale field of view to show it observes.
4. **3-3:** the trace label adds "symbolic trace" (it is a T1 example). The timeline is proportional (683.7 s vs 36.3 s gaps).
5. **3-6B:** the reduced framework drops the two output captions and the "storage" label (density: 56 visible words remain, above the reference max 46). The research question and three questions are kept.
6. Two label runs end with an invisible trailing space ("Fixed external RGB-D ", "method: open question "). The inspector concatenates text boxes without separators, so its word-boundary check missed the visible "proposed" / "open question" labels. Visible wording unchanged.

## Verification against primary evidence
Verified in code at `homeostasis@0dca140`: `feedback.py` (KINDS, mode probabilities, `_own_last_placement`, `_offer` RNG/eligibility/budget, `on_access`, delivery, `FeedbackEvidence.ingest` `when_hold`), `history.py` (`relocated`/`put_down_inferred`, `actor` with the single-resident assumption), `belief.py` (`where[o][to] += 1`, `begin_episode` resets), `deployment.py` (7 + 7, `4 * 3600`, `DEFAULT_DAY`, guard lambda, `advance_to(inf)`, put-down guard, carried state), `intervals.py` (six KINDS, `start_obs`, `confirmed`, `begin_episode`).
Verified in receipts: WP4 (K_AA s140: 360 / 1043.7 / 1080 s, `when_hold[bowl]`, 960 = 4 × 20 × 2 × 2 × 3, 0/960 outcome changes; V7 trace: MOVE COUNTER_LEFT → COUNTER_RIGHT, u 0.1115 < 0.5, Immediate re-moves the bowl at 1080 s); WP5 (96 deployments, 1,344 sessions, 96/96, 0 executed observation-phase MOVEs, K_AA Never s161 day 10 clear 9.6 s); `wp5_embodied.json` (H_AA, seed 104, 0 + 3 days, 7200 s, T2 privileged planning, 3/3); P3 WP4 L1 (60 / 600 / 660 s: 120 s → 600 s); F1 approved, C1–C4 PROPOSED; WP1 island probe and region table (SIDE_COUNTER placed 7/7, strict 5/7); DECISIONS 2026-12-04 D1 (kitchen + nearby storage approved), D5 (resident-initiated feedback, ASK/INFORM deferred). Discrepancies and their handling: see the correction log (C3 use events 14 vs 16, C8 stale dossier figures, C9 location of Tom's objective, C10 outdated WP5 line, C11 FeedbackEvidence location).

## QA
| check | ACT III draft | full draft |
|---|---|---|
| `inspect_pptx.py --strict` | 0 errors, 0 warnings | 0 errors; 3 warnings, all on ACT I 1-7 (slide 9), inherited unchanged |
| `validate.py --original` | PASSED | PASSED |
| leftover template text | clean | clean (cover subtitle/date replaced) |
| `audit_deck.py` | 8 slides, 6 messages, 266 visible words, 0 prose / panels / small text; 2 labelled boxes = the two required speech bubbles; 3-4 48 and 3-6B 56 words above the reference max 46 | 29 slides, 21 messages, 7 build states, 835 visible words, 27k notes words; 0 prose / panels / small text |
| integration | — | 5 media parts intact (V6 GIF, V1 GIF identical to ACT I provenance; V9 MP4 byte-identical to the source; V9 poster; V1 frame); 29/29 slides byObject Morph 2 s; one video timing node (2-1); 28 notes (cover none) |
| render review | every slide at full resolution, three rounds (fixed: clutter and label collisions on 3-1, wrapped bubbles on 3-2/3-3, coverage-label collision on 3-5B, node wrap and camera/resident overlap on 3-6, right-edge caption on 3-4) | contact sheet reviewed: continuous ACT I → II → III story, session colours pink / blue / green |
| Mentor Lens | 2 PASS, 3 NA, 7 PASS, 8 PASS | 2 PASS, 3 PASS, 7 PASS, 8 PASS |

**Not verified:** Morph motion, MP4 playback and Consolas typography in Microsoft PowerPoint (no PowerPoint on prpl-ws-0). Renders use DejaVu Sans Mono (~9.5 % wider). In them the 42-character titles of 3.3 and 3.5 wrap to two lines; in Consolas they measure about 11.6 in against the 12.1 in title box and should fit on one line. Check on the Mac. **Morph and video playback were not verified in Microsoft PowerPoint.**

## Open issues for Ruby
- ACT II and ACT III need your subjective review; the full draft is provisional.
- C3: use events 14 (receipt) vs 16 (WP1 REPORT / ACT III brief §8.3).
- Density: 3-6B (56 words) and 3-4 (48) are above your approved maximum; trim further if you prefer.
- Timing: ACT I ~8–9 min + ACT II ~8–9 min (incl. 68 s V9) + ACT III ~6 min ≈ 22–24 min, not rehearsed.
- The candidate park pose on 3-1 is illustrative, not a declared configuration.
