# 2026-12-04 — ruby-research-slides review → v0.2 (Work, tooling session)
**Goal:** review Ruby's new deck skill `.claude/skills/ruby-research-slides` (v0.1, commit ac45e026) and fix what the review found, ahead of Monday's deck freeze.
**Discussed (review, all [verified] by probe or code reading):** v0.1 inspector false-passed three rules (text inheriting the 等线 theme font; a GIF hero next to a hidden emptied table on the finding canvas; a title color differing from the declared session color). Rule 4 exceptions were impossible under `--strict`. The template still carried W09 metadata (thumbnail of the W09 cover, app.xml with 20 slide titles, core.xml modified date). There was no Mentor Lens hook. The generation path was ambiguous (pptxgenjs vs template editing). prpl-ws-0 has no LibreOffice/python-pptx/Consolas. Provenance itself held (source SHA, byte-identical rebuild, token counts).
**Decided (Ruby):** fix all; integrate Mentor Lens (item 6: yes); install the Anthropic pptx skill; Ruby renders and plays decks on her Mac (item 8).
**Delegated choices (reversible, Ruby review pending):** hidden table removed rather than kept as scaffold; finding title widened to 12.33 in (≈44 chars/line) rather than limiting title length; missing science / limitations slide = error; pptx skill (1.4 MB, Apache-2.0) committed, venv gitignored.
**Produced:**
- `.claude/skills/ruby-research-slides/` v0.2:
  - `scripts/build_template.py`: Consolas theme fonts, table removed, one session color, metadata cleaned, leak scan 68 probes / 0 leaks, byte-reproducible; template SHA `a66c3b38…`.
  - `scripts/inspect_pptx.py`: per-run fonts, full GIF-hero check with aspect, rendered title color vs `session_color`, `transition_exception`/`font_exception`, claim_status/info_source, science + limitations slides, lens 2/3/7/8 verdicts.
  - `scripts/self_test.py` (34 cases), `evals/e2e_smoke.sh`, `scripts/install_pptx_skill.sh`, updated SKILL/README/references/evals.
- `.claude/skills/pptx/` @ `anthropics/skills c82f95b` (+ venv: python-pptx 1.0.2, pillow 13.0.0, defusedxml 0.7.1, lxml 6.2.1); install record in `.claude/skills/README.md`.
**Evidence:** template rebuild == asset; self_test 34/34; inspector `--strict` and official `validate.py` pass on template and e2e deck; e2e 6-slide TEST deck passes all three static gates; install script passed in a throwaway workspace; harness lists both skills. Record: `ruby-research-slides/evals/validation-results.md`.
**Not run:** visual render, Morph/GIF playback, PowerPoint swatch check for the computed orange `F4B183` / green `A9D18E` (all on Ruby's Mac).
**Observation [verified, computed]:** session pastels have 1.41–1.71:1 contrast on `#EBE8DF` (WCAG large text ≥ 3:1). The palette is unchanged; the skill restricts these colors to large bold titles. Palette change is Ruby's call.
**Mentor Lens (tooling change):** 1 General case CONCERN: tested only on the W09-derived template and a synthetic deck, no real deck yet. 2 Provenance PASS: info_source is required per evidence slide. 4 Patch vs mechanism CONCERN: font/color resolution and title detection are documented heuristics. 7 / 8 NA.
**Failure-mode coverage:**
- Supported (regression-tested): inherited/explicit fonts, GIF extra objects/aspect/size, title-vs-session color, Morph encoding and exceptions, claim labels, lens declarations, malformed manifests.
- Detected-only (warnings): stale app.xml, GIF crop, no Morph continuity, multi-sentence message.
- Unsupported: layout-placeholder font overrides, color transforms other than lumMod/lumOff, render/overflow, playback, scientific truth.
**Open / next:**
1. Ruby renders the e2e TEST deck (or the first real deck) on the Mac and reports Morph slides 3→4, fonts, and the swatch check.
2. First real use is Monday's W11 deck: `weeks/W11_…/slides/20261207 - Homeostasis 11.0 - ZJR.pptx` + manifest.
3. Ruby reviews the delegated choices and the contrast question.
