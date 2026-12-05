# Ruby Research Slides v0.3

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
