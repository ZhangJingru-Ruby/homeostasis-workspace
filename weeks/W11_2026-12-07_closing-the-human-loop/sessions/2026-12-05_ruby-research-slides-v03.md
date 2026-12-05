# 2026-12-05 — ruby-research-slides v0.2 → v0.3 (Work, tooling session)
**Goal:** Ruby's request: diagnose why W11 draft v1 failed, recover her real presentation language, and turn the deck skill into a narrative-first, visual-grammar skill with real-deck evaluations. Do not rebuild W11.
**Discussed / found [verified unless tagged]:**
- v1 measured with the new audit: 46 main slides, 4,178 native words (W09: 293), 70 text panels and 103 labelled boxes (approved decks: 0 and 0), evidence on 14 % of content slides (≥ 88 %), GIFs cut from 30 fps 1080p to 10 fps.
- Root cause [interpretation]: the v0.2 specification ("add slides to reduce density", "split", a separate GIF-explanation slide, a storyboard that is a claims table, declared-value QA, no selection stage, no review gate). The brief's ~20 imperative subsections, the agent's `box()` library and a home-made preview renderer amplified it.
- Ruby's style recovered from LibreOffice renders of W01–W09, with 13 principles cited to source slides. Older decks paste text as images, so word calibration rests on W09.
**Produced:**
- `.claude/skills/ruby-research-slides` v0.3:
  - SKILL.md (gates A–E) and new references: design-language, narrative-planning, scientific-visual-grammar, speaker-notes
  - rewritten archetypes and morph-media-qa; design-tokens corrected
  - `scripts/audit_deck.py` + `references/reference-profile.json`, `scripts/draw.py`, inspector v0.3, self_test 50 cases
  - `evals/real-decks/` (A, B, overlays), README changelog
  - v0.2 tagged `ruby-research-slides-v0.2` (= a8e06076); template unchanged
- Gate C samples `weeks/W11_…/slides/v03_samples/`: 4 native slides, a full-resolution V1 GIF with PROVENANCE, notes, manifest, render, audit, W09 comparison sheet. Eval C: `…/2026-12-05_evalC_w11-gateA-gateB.md`.
- Report `weeks/W11_…/docs/2026-12-05_ruby-research-slides-v03_report.md`.
**Evidence:**
- self_test 50/50; template `--strict` 0/0; e2e smoke passed; template rebuild byte-identical
- samples: inspector 0 errors, validate.py passed, grep 0, all PNGs inspected after 3 fix rounds
- Eval B flags 6/8 v1 failures, 1 partly, 1 needs a human
**Not run:** Ruby's design review; Mac typography, Morph and GIF playback; independent Eval C run; OCR calibration.
**Mentor Lens (tooling):**
- 1 General case CONCERN: calibrated on 7 of Ruby's decks, word references mostly W09.
- 2 Provenance PASS: media conversion recorded, info_source required.
- 4 Patch vs mechanism PASS: selection and gates address the mechanism, not v1's counts.
- 7 / 8: NA.
**Open / next (Ruby):** report §6 decisions 1–8 (gates; sample visual language and density 38.5 words per slide; 12 pt floor; MP4 vs GIF; template examples; OCR; independent Eval C; then the W11 rebuild from Gate A).

## Follow-up (same day): Ruby's Gate C verdict → v0.3.1
**Ruby decided:**
- Gates A/B/C stops: approved.
- Kitchen strip + native schematics: approved.
- Sample density: do not trim.
- Footer qualifier line: drop.
- V1 GIF: trim to the instants with the resident.
- 12 pt floor: stated rule.
- MP4: allowed when a GIF would drop frames.
- Approved samples: add to the template as examples.
- OCR: no.
- Independent Eval C: run.
- W11 rebuild: not yet.

**Produced [verified]:**
- V1 GIF moments 1–6 (6 × 3 s, 1920×1080, provenance with `trim` and `superseded`); qualifier lines removed; samples rebuilt and re-rendered (resident visible in the first frame); W09 comparison sheet regenerated; audit median 32.5 words per slide.
- Inspector 0.3.1:
  - 12 pt floor (0 slides in all 7 approved decks and v2, 40 in v1)
  - embedded video as animated evidence
  - `EXAMPLE` marker check
  - annotation warning at 40 words, pointing to the notes
- `draw.py`: `add_video` and `adopt_example`.
- `assets/ruby-examples.pptx` + `scripts/build_examples.py` (deterministic; base template unchanged).
- Video test deck `slides/v03_samples/2026-12-05_v03-video-embed-test.pptx` (MP4 byte-identical to the source).
- SKILL.md, references, README v0.3.1, test plan and the report's §7.

**Evidence:**
- self_test 60/60 checks
- template `--strict` 0/0
- e2e smoke passed
- template rebuild byte-identical (`a66c3b38…`)
- examples rebuild byte-identical
- samples: inspector 0 errors, `validate.py` passed, all 4 PNGs inspected

**Independent Eval C** [verified file; reading = interpretation]:
- Result: 18 messages, 23 main slides + 4 builds + 8 backup, omitted list, beats in order, no panel vocabulary.
- Problems: it still expands past W09 (~455 words), its gate document is 47 KB, and it is partly contaminated by `archetypes.md`.
- Skill fixes: 7 doc ambiguities fixed.
- Open for Ruby: binding brief sentences vs content; storyboard columns for role, colour and outline; continuity under PNG bans.

**Not run:** Mac playback (Morph, GIF, video), Consolas, sketched outline.
