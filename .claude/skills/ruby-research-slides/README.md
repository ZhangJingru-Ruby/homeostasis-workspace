# Ruby Research Slides v0.2

A Claude Code project skill for Jingru Zhang's weekly Homeostasis-at-home research decks. It contains the English instructions, design references, a sanitized source-derived PowerPoint template, a static inspector with regression tests, an end-to-end smoke test, and a test plan. It does not bundle the original research deck or media.

Location: `.claude/skills/ruby-research-slides/` (project scope). Keep the directory contents together.

Use: `Create this week's Homeostasis-at-home research deck with ruby-research-slides using these notes and original figures...`

Dependencies:

- The inspector, self-test, and template builder use only the Python 3.9+ standard library.
- The deck workflow uses the official Anthropic `pptx` skill, pinned at `anthropics/skills@c82f95b` (Apache-2.0 at that commit), installed at `.claude/skills/pptx/` with its own venv. On a new machine, run `bash scripts/install_pptx_skill.sh`.
- Static rendering runs on prpl-ws-0 via `scripts/render_deck.sh`, using apt `libreoffice-impress` 24.2.7. A host without sudo can use `scripts/install_render_host.sh` instead (signature-verified official TDF build in user space, tested once with 26.8.3). Exact typography and Morph/GIF playback require Microsoft PowerPoint on Ruby's Mac.

See `evals/minimal-test-plan.md` and `evals/validation-results.md`.

v0.2 (2026-12-04) changes:

- Template: theme fonts are Consolas; the hidden empty table is gone; one session color across divider and finding slides; wider finding title; source thumbnail and metadata removed; build-time leak scan.
- Inspector: per-run effective fonts, a complete GIF-hero object check with aspect ratio, rendered title color against the declared session color, declared transition/font exceptions, Mentor Lens gate (claim status, Lens 2 information source, science and limitations slides, verdicts), Morph continuity candidates, and no crashes on malformed manifests.
- Workflow: an explicit template-editing path with the pinned pptx skill; Mac render and playback handoff; output naming.
