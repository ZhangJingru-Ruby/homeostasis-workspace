# ACT I deck — implementation report (2026-12-05)

**Status: ACT I draft implemented and inspected; ready for Ruby's review. Not frozen. ACT II/III not built (brief §10).**
Brief: `slides/ACT I Slides Instruction.md` (authoritative storyboard). Skill: `ruby-research-slides` v0.3.1 (template editing + `draw.py`). App: `homeostasis w11-p4-observation-interaction @ 0dca140` (read only; nothing modified).

## 1. Deliverables (all under `weeks/W11_2026-12-07_closing-the-human-loop/`)
| Item | Path |
|---|---|
| Editable deck (10 slides, native diagrams, 2 GIFs, full notes) | `slides/20261207 - Homeostasis 11.0 - ZJR - ACT I draft.pptx` (28.3 MB) |
| Slide-level evidence / provenance manifest | `slides/… ACT I draft-manifest.json` |
| Storyboard as implemented (Gate A/B record from the brief) | `slides/… ACT I draft-storyboard.md` |
| Presentation audit | `slides/… ACT I draft-audit.md` |
| Rendered preview (PNG per slide, PDF, contact sheet, W09 comparison, receipt) | `slides/render/20261207 - Homeostasis 11.0 - ZJR - ACT I draft/` |
| Build script, notes source, media, provenance | `slides/act1_build/` (`build_act1.py`, `act1_notes.md`, `make_media.sh`, `make_provenance.py`, `render_preview.sh`, `media/PROVENANCE.json`) |

Earlier drafts are untouched (`slides/Ignore/`).

## 2. Slides
1.1 roadmap + red highlight · 1.2 V6 GIF hero · 1.3 world-centred architecture (Private box, robot loop, evaluator) · 1.4 two top-down kitchens + real TOML · 1.5A timeline with Future A/B branch → 1.5B Morph: figure scaled left + simplified ActivityProgram (red outline on the branch) · 1.6 START vs RESUME search paths · 1.7 camera crop → illustrative instances → identities (red outline) → real event timeline · 1.8A execution vs reconstructed world → 1.8B Morph: **7/7** strict MOVEs, **0/7** MOVE attempts.
285 visible words (W09: about 293 over 20 slides), 0 text panels, 0 labelled boxes, 0 prose paragraphs, nothing under 12 pt.

## 3. Media (only genuine simulation GIFs; no PNG figures reused)
| Slide | Source | GIF | Frames / length | Resolution / cadence | Temporal notes |
|---|---|---|---|---|---|
| 1.2 | `experiments/P4/media/V6_sensor_prpl_full.mp4` (sha 8f3c97…) | 11.6–66.7 s, contiguous | 1,058 frames / 55.07 s | 1920×1080; motion at the source 30 fps (33/40 ms delays); repeated frames merged into longer delays; mean 19.2 distinct fps | dropped: 8 s pipeline card + 3.6 s empty kitchen, so frame 1 shows the resident. Source already compresses idle time (labelled cards), walk 1.2×, robot 3× |
| 1.7 | `experiments/P4/media/V1_observation_comparison.mp4` (sha 8ebdb1…) | all 10 moments | 10 / 30 s | 1920×1080, 3.0 s holds (source slideshow, verified by scene detection) | REPLAY; slide shows the external-corner panel via srcRect crop |
PSNR of GIF frames against the source at the same instant is 38–42 dB, which confirms both timing and quality (`PROVENANCE.json`). V6 was rendered from the identity-continuity v1 run. The v2.2 run has identical public events (I checked `public_events.json`) and identical outcomes (WP2: 15/15 rows).

## 4. Deviations from the brief (smallest changes, all reversible)
1. **1.3 → 1.4 "zoom"**: done by morphing the dashed **Private** boundary from 1.3 onto a dashed Private boundary around the TOML on 1.4. This adds the word "Private" and one dashed box to 1.4.
2. **1.4**: added region names (prep / resting / sink / side counter) and a "habitual" tag at each spice. Wrapped `[placement.A]` like `[placement.B]` (formatting only) to keep 18 pt in two aligned columns.
3. **1.5A**: the resident is away in "Suspend" (dashed ghost figure). In Future B the spice is faded (released, not needed); this is not "removed".
4. **1.6**: added a "remembered" label and region names. The resident starts at the right, where the AWAY zone is in the config (schematic). The optional code reveal and the optional 1.1 Morph were **not** added, keeping 10 slides.
5. **1.7**: the camera view is the V1 replay (H_AA s100 Future A, Never), not the 1.2 run. The event timeline uses the **actual** typed events of the 1.2 run, with a "20 min" axis label. The visible vocabulary follows the brief: "identified" is code `detected`, "not detected" is code `not_detected_covered`.
6. **1.8A/B**: added region labels, a three-segment planned path (pick, carry/place, retreat) and the gap labels "execute plan" and the planning inputs. Region labels fade out in 1.8B.
7. **Skill vs brief conflicts, resolved for the brief.**
   - The qualification lines on 1.2 and 1.8B are kept as labels attached to the caption/numbers, although v0.3.1 says "no footer qualifier line".
   - The GIF is kept, although v0.3.1 says to use MP4 when a GIF would lose quality. No frames or resolution were dropped, so both rules hold.
   - Gates A–C were not separate stops, because the brief authorises direct implementation.

## 5. Factual discrepancies found (reported, not silently fixed)
- **COUNTER_RIGHT naming** [verified]. In the P3 binding (`prpl_lab3d_p3_counter.toml`, used by V6/WP2), COUNTER_RIGHT is the "side counter (storage spot)", and the V6 GIF overlay says "close-up: side counter (storage)". In `prpl_kitchen_p4.toml` the same rectangle is the "resting region", and "side counter" is SIDE_COUNTER, right of the sink. Slides 1.4/1.6 therefore use "side counter" for a different place than the 1.2 overlay. The GIF cannot be edited; this is explained in the 1.2 and 1.4 notes. Have the answer ready if asked.
- **Future B in the V6/WP2 runs is experimenter-pinned** (`run_trace.run(..., forced={"variant": ...})`), not sampled; the durations are sampled. This is added to the 1.2 and 1.5A notes.
- **Planning vector**: the brief says "approximately 50". Measured exactly 50 (robot 19 + 2 cubes × 12 + kitchen pose 7).
- **Run script docstring** says dev seeds 100–101, but the receipts include s102 (7 cases). The slides use the receipts.
- No discrepancy in any visible number: 7/7 strict, matched C_H/M_h 7/7, and 0/7 attempts were re-checked from the WP2 JSONs.

## 6. QA results
| Check | Result |
|---|---|
| `inspect_pptx.py --strict` | **2 errors, both expected for an ACT-only draft**: no `science` slide and no `limitations`/`next` slide (they belong to ACT II/III, which the brief forbids building now). No slide-level errors. Fonts are Consolas only, titles F49BA1, Morph byObject 2 s on all 10 slides, 12 pt floor met. Warnings: slide 1.7 has 50 annotation words, an 8 % GIF area and a crop. This is by design: the transformation diagram is the dominant visual and the crop removes only the other camera panels. |
| `validate.py --original` | PASSED |
| Leftover template text | none |
| `audit_deck.py` | 0 panels, boxes, prose or small text. Flags: words per message 35.6 > W09 max 20.9, and text-block counts. These are expected for native schematic slides, whose labels are separate boxes (Ruby's 12-05 verdict). |
| Morph continuity | shared `!!` names: 1.3→1.4 (Private box), 1.5A→1.5B (all figure parts), 1.8A→1.8B (both worlds) |
| Render + visual review | all 10 PNGs inspected at full size, defects fixed over 3 iterations, side-by-side with W09 (`compare-w09-vs-act1.png`) |
| Claims vs receipts / code | pseudocode and notes checked against `activity.py`, `profile.py`, `resident.py`, `episode.py`, `history.py`, `policy.py`, `perception_core.py`, `prpl_sensor.py`, `prpl_env.py`, `counter_skill.py` and the WP2/WP3 receipts |
| Mentor Lens | 2 PASS · 3 PASS · 7 CONCERN (science thread lives in ACT II/III) · 8 CONCERN (next steps live in ACT III) |

**Not verified:**
- Morph and GIF playback were not verified in Microsoft PowerPoint.
- Typography is approximate: Consolas was rendered as DejaVu Sans Mono.
- LibreOffice cannot draw the 1,058-frame 1080p GIF (measured: 300 frames render, 600 do not). The preview therefore substitutes that GIF's own first frame on slide 2 only (receipt). The .pptx keeps the full GIF.
- In-image text in the V6 overlay (right-panel labels) is small at slide size, about 7–9 pt equivalent. The event caption line is readable.

## 7. For Ruby (Mac check + choices)
1. Open on the Mac and check:
   - 1.2: does the 27 MB GIF play smoothly through a full 55 s loop?
   - Morph 1.3→1.4, 1.5A→B and 1.8A→B.
   - Consolas line breaks on 1.5B (code) and 1.7.
   If the GIF stutters, the options are the original MP4 (skill rule) or a lighter 1280-px GIF. Tell me which.
2. Keep or drop the Private-box zoom on 1.4 (deviation 1)?
3. Add the optional Morph states (1.1 highlight move; 1.6 code reveal)? Each adds one slide.
4. Naming: should "side counter (storage)" in the V6 overlay be addressed aloud, or should a future re-render of V6 use the P4 names?
