# Ruby Research Slides v0.3.1

A Claude Code project skill for Jingru Zhang's weekly Homeostasis-at-home research decks. It plans narrative-first:
- Gate A: narrative and selection
- Gate B: visual storyboard
- Gate C: sample slides
- Gate D: full deck
- Gate E: QA

It builds from a sanitised, source-derived editable template, and it checks decks with a structural inspector and a presentation-quality audit calibrated on Ruby's approved decks. The original research deck and media are not bundled.

Use: `Create this week's Homeostasis-at-home deck with ruby-research-slides from these notes …`. The skill stops for Ruby after Gates A, B and C unless she authorises autonomous mode.

Files:
- `SKILL.md`: workflow, precedence, rules, gates
- `references/narrative-planning.md`: Gate A, selection, omit-before-split, budget
- `references/scientific-visual-grammar.md`: visual mechanisms and anti-patterns
- `references/design-language.md`: Ruby's recovered style, with source-slide references and W09 layout geometry
- `references/speaker-notes.md`: the two-layer model
- `references/archetypes.md`: roles, visuals, storyboard row
- `references/design-tokens.md`: tokens and provenance
- `references/morph-media-qa.md`: Morph, media conversion, manifest v0.3, audit, visual review, handoff
- `references/reference-profile.json`
- `scripts/inspect_pptx.py`: structural gate
- `scripts/audit_deck.py`: diagnostics, calibration, narrative overlay
- `scripts/draw.py`: native drawing primitives and template-editing helpers
- `scripts/build_template.py`, `scripts/render_deck.sh`, `scripts/self_test.py`, install scripts
- `evals/`: test plan, validation record, real-deck evaluations

Dependencies: Python 3.9+ standard library for the inspector, audit and self-test. The deck workflow uses the pinned Anthropic `pptx` skill (`anthropics/skills@c82f95b`, `scripts/install_pptx_skill.sh`). Rendering uses LibreOffice on prpl-ws-0. Exact typography and Morph/GIF playback need Microsoft PowerPoint on Ruby's Mac.

## Changelog

**v0.3.1 (2026-12-05)**: Ruby's Gate C verdict on the v0.3 samples.
- **Approved:** the default stops after Gates A–C; the recurring kitchen strip; native schematics for mechanisms. Sample density is kept, not trimmed; recorded in `references/design-language.md`.
- **Dropped:** the footer qualifier line. Caveats go to the notes (LIMITS); a qualification that prevents a misreading goes in a label or the title.
- **12 pt floor** is now a stated rule. `inspect_pptx.py` rejects visible native text under 12 pt, using the audit's size inheritance; hidden and off-canvas staging text is exempt. It passes all 7 approved decks and v2, and flags 40 slides of v1.
- **MP4 allowed** when a GIF would drop frames or resolution:
  - `draw.Deck.add_video` embeds the original MP4 unchanged (python-pptx `add_movie` structure, click-to-play, refuses to overwrite existing slide timing).
  - The inspector treats video as animated evidence (role `gif`), checks the aspect ratio against the poster and warns on a missing timing node.
  - Playback on the Mac is not run.
- **First frame and trims:** the first frame must show the subject; trim to a contiguous run of source instants. The W11 V1 GIF was trimmed to moments 1–6.
- **Approved examples:** `assets/ruby-examples.pptx` (the template plus the 4 approved slides), built deterministically by `scripts/build_examples.py` and recorded in `assets/provenance.json`. Example slides carry an `EXAMPLE` marker that the inspector rejects; `draw.Deck.adopt_example` clears it. `ruby-template.pptx` is byte-identical to v0.2.
- **Annotation warning:** the threshold is raised from 25 to 40 words, the maximum on the approved samples. The warning now says to move detail to the notes, not to "the next slide".
- **Independent Evaluation C:** run by a fresh agent given only the skill, the brief and the agreed narrative (`evals/real-decks/README.md` §C).

**v0.3 (2026-12-05)** — after the rejected W11 draft v1 (46 main slides, 4,178 native words).
- Philosophy: from "more slides, fewer distractions" to "select the story, show the evidence, explain the mechanism, let motion guide attention". Removed "no total slide limit, add slides to reduce density" and "split any overloaded slide". Added omit-before-splitting and a budget derived from messages and reference decks, with justification for any excess.
- Workflow: mandatory narrative planning (audience, selection into essential / evidence / notes / backup / omitted). Review gates A–C stop for Ruby; autonomous mode only on her explicit authorisation and still runs every gate.
- New references:
  - design language (13 recurring principles from rendered W01–W09 decks, personal vs recurring choices, W09 layout geometry)
  - scientific visual grammar (11 mechanisms, each with when / effective / failure modes / source slides / PowerPoint implementation, plus anti-patterns)
  - narrative planning
  - speaker notes (two layers, pseudocode notes)
- GIF rule: an annotated or gridded GIF composition is allowed when declared (`media_annotation`, W09 7–8 pattern). Media must keep source resolution and cadence, with recorded conversions; W11's PNG ban is a task rule, not a permanent one.
- Tooling:
  - `audit_deck.py`: visible-text, panel, box, composition, media, duplicate, build-state, focal and narrative diagnostics against a reference profile; never a gate.
  - `draw.py`: native primitives whose defaults avoid panels, plus the red sketched outline and big numbers.
  - Inspector v0.3: roles `recap` and `mechanism`; fields `visual`, `beat`, `backup`, `build_of`, `media_annotation`, `narrative`, `scope: sample`.
  - 16 new regression cases.
- Unchanged: template (byte-identical), tokens, session colours, Morph encoding, provenance, claim labels, Mentor Lens gate, render host, playback reporting.

**v0.2 (2026-12-04).** Template fonts and leak scan; per-run fonts, GIF-hero, title colour and Mentor Lens checks in the inspector; template-editing path with the pinned pptx skill; render host. See `evals/validation-results.md`.
