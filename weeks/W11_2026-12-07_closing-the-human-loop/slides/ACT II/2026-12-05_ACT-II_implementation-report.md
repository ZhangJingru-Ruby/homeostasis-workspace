# ACT II implementation report — 2026-12-05

**Deliverable:** `slides/ACT II/20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft.pptx` (20 slides = approved ACT I 1–10 + ACT II 11–20). Not frozen; ready for Ruby's review.
Built by `act2_build/build_act2.py` (template editing with `ruby-research-slides` v0.3.1 `draw.py`; ACT I's `build_act1.py` imported read-only for the shared kitchen, object, resident, robot and camera vocabulary). App reference: `homeostasis w11-p4-observation-interaction @ 0dca140` (worktree verified at that commit).

## 1. Files
| what | path (under `slides/ACT II/`) |
|---|---|
| deck | `20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft.pptx` |
| manifest (20 rows, evidence + Lens) | `…-manifest.json` (built by `act2_build/make_manifest.py`) |
| storyboard | `…-storyboard.md` |
| inspector / audit | `…-inspect.json`, `…-audit.md` |
| renders (150 dpi), PDF, contact sheets, ACT I vs II sheet | `render/20261207 - Homeostasis 11.0 - ZJR - ACT I-II draft/` (`contact-sheet-act2.png`, `contact-sheet-act1-2.png`, `compare-act1-vs-act2.png`, `render-receipt.txt`) |
| media + provenance | `media/` (V9 poster PNG, V1 frame PNG, `PROVENANCE.json`); V9 MP4 embedded from `experiments/P4/media/` unchanged |
| notes source | `act2_build/act2_notes.md` (SAY / UNDERSTAND / LIMITS / ADVISOR QUESTIONS / SOURCES, ~10k words for ACT II) |

## 2. ACT I preservation
The approved ACT I file is untouched (sha256 `b5d98580…` unchanged). The build unpacks a copy, appends ten slides and asserts that all 43 ACT I package parts (slide XML, slide rels, notes + rels, media) are byte-identical in the new deck; it fails otherwise.

## 3. Deviations from the brief (all small; reasons)
1. **Scatter (2-4A) and bars (2-6A) are native shapes computed from receipt numbers, not PowerPoint chart objects.** Reason: four points / four bars with direct labels, and Morph must carry the Unaware point and the external panel into 2-4B / 2-6B (the skill allows native rectangles for small custom plots). Still fully editable.
2. **2-5 shows one genuine instant (three srcRect crops of one decoded V1 frame), not an animation.** V1 is a slideshow of 10 stills; the red pointer must sit on one specific occlusion (the resident's arm hiding the bowl at moment m02). The frame equals the decoded source frame (PSNR = inf).
3. **V9 is embedded as the original MP4 (full 68 s incl. outcome card), click-to-play,** because a 1080p / 30 fps GIF is impractical and dropping frames is not allowed without Ruby. Poster = source frame at 22.0 s.
4. **Optional builds not added** (2-1 number reveal, 2-2 equation reveal): density stayed acceptable without them, so the deck keeps the brief's ten slides.
5. **V2 not embedded** (brief: the native timeline is the mechanism); referenced in notes and manifest.
6. **Short qualifying labels added** where a slide would otherwise mislead: 2-4B "Search paths are conceptual"; 2-6A "elevated" (the corner camera overlaps the resident in plan view because it is 1.95 m high); 2-7B "simulated", "no capture", "captures while held", "use itself not recognized". No footer qualifier lines.
7. Travel shown rounded (114 m, 19 m); exact 113.7 / 18.8 m in notes.
8. Notes use the brief's headings (LIMITS instead of ACT I's ASSUMPTIONS).

## 4. Discrepancies found against primary evidence (no visible correction needed)
| # | brief / doc says | primary evidence | handling |
|---|---|---|---|
| D1 | 16 use events excluded from the 48 (brief 2-6A; WP1 REPORT) | `wp1_table.json`: **14** use events in the four traces; non-use types = retrieve 8, park 14, leave 10, resume 6, put-back 6, relocate 4 (no `clear` events) | notes state 14 and the type counts; WP1 REPORT not edited |
| D2 | Future B benefit could be read as "clearing removed" | `resident_actions.jsonl`: **+2.0 s = avoided `recover` 6.0 s (Resident.maybe_correct) − added `find` 4.0 s** at the later cleanup; Future A −7.0 = find 4.0 + retrieve 3.0 | notes explain; visible slide unchanged (as the brief anticipated) |
| D3 | dossier §5: wrong WHEN −10.6 s, shared-knowledge −5.8 s | `receipt_table.json` and recomputed rows: −8.93 s and −3.65 s (identical under memory_first and context_v1) | slides use the receipt; dossier figures appear stale (not edited) |
| D4 | ACT II brief 2-1: "relocation from the preparation region to the resting region" | V9 is a P3-binding run where COUNTER_RIGHT = **storage** ("side counter (storage)" in its overlay); "resting region" is the later P4 kitchen semantics | **corrected after the ACT III brief §8.2**: 2-1 mini strip now reads "prep → storage" and the 2-1 SAY/UNDERSTAND say so; ACT I-II draft rebuilt (ACT I parts still byte-identical). See `slides/ACT III/2026-12-05_cross-act-correction-log.md` C1 |
| D5 | — | ACT I manifest media paths (`slides/act1_build/media/…`) predate the move into `slides/ACT I/`; `build_act1.py` computes the workspace root as `parents[3]`, which is wrong after the move | combined manifest uses the current paths; ACT I files not edited (a rebuild of ACT I alone would need that one-line path fix) |

Verified exactly: every visible ACT II number (−7.0, +2.0; the four scatter cells; −3.65 / 0.0 / +0.0504 with the same 86 (household, seed) pairs, intentions, MOVE time and destination; 32/23/32/40 of 48; 0/114/19/0 m; 40 → 48; 133–136–156–159 s; 140/145/150/155 s held captures), every code excerpt the notes explain (`meter.py`, `Resident.g/needed/put_back/maybe_correct`, `probes.py`, `obs_configs.py`, `obs_study.py#levels/micro_use_and_return`, `ProbeMove`), the +10.4 s tidy in the non-acceptable informed cell, and that the V9 v1 run's resident records equal the final v2.2 run's.

## 5. QA
| check | result |
|---|---|
| `inspect_pptx.py --strict` | ACT II slides: 0 errors, 0 warnings. Deck: 2 errors **expected until ACT III** (no `science` slide; no `limitations`/`next` slide); ACT I slide 8 warnings inherited unchanged |
| `validate.py --original` | PASSED |
| leftover template text grep | clean |
| `audit_deck.py` (diagnostic) | ACT II: 0 prose paragraphs, 0 text panels, 0 labelled boxes, 0 small text; 8–49 visible words per slide (2-2 48 and 2-3 49 are above the reference max 46, same as approved 1-5B; every word is a brief-required label); deck 573 visible words over 20 slides; audit does not count MP4 video ("declared gif but no GIF found" on slide 11 is that tool limitation) |
| full-resolution render review | done for all ten slides, two rounds; fixed: clipped "Unaware" label, red outline over text, FOV wedges hiding objects, camera/resident overlap, hyphen vs minus, footer sliver in the external crop, bar value overlap, held jar overlapping the bowl, enlarged 2-1 video and 2-6B panel |
| ACT I vs ACT II comparison | `compare-act1-vs-act2.png`: same strip, jar, bowl, resident, robot, red pointer, title hierarchy; session colour pink → blue |
| Mentor Lens | 2 PASS, 3 PASS, 7 CONCERN, 8 CONCERN (science / next-step slides belong to ACT III) |
| **not verified** | Morph motion, MP4 playback (click-to-play) and Consolas typography in Microsoft PowerPoint: no PowerPoint on prpl-ws-0; renders use DejaVu Sans Mono (~9.5 % wider). The preview replaces the ACT I V6 GIF by its first frame (LibreOffice GIF limit), as for ACT I. **Morph and video playback were not verified in Microsoft PowerPoint.** |

## 6. Open scientific / visual limitations for Ruby
- All ACT II outcomes are conditional on the scripted resident, declared TimeModel seconds and authored households (construct circularity for effort attribution); 2-1 is n = 1 per quadrant.
- 2-4A points are different conditions with different eligible subsets; the brief's "do not connect" rule is respected, but advisors may still read the scatter as a frontier: say it aloud.
- 2-5 / 2-6: replay, not concurrent; the onboard 0/55 person detection is a calibration confound; external camera = privacy / installation assumption.
- 2-7B "captures while held" must be said as evidence availability, not recognition.
- Visual: 2-2 and 2-3 are at the upper end of Ruby's density; the 2-6 top-down panels are small (true geometry at 1.2 in/m).
