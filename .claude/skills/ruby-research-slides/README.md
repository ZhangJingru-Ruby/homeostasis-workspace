# Ruby Research Slides v0.1

An installable Claude Code skill for Jingru Zhang's weekly research slides. It contains the English instructions, design references, a sanitized source-derived PowerPoint template, static QA scripts, and a test plan. It does not bundle the original research deck or media.

For project-wide discovery in Claude Code, place this `ruby-research-slides` directory under the project's `.claude/skills/`. For personal discovery, place it under `~/.claude/skills/`. Keep the directory contents together.

Use: `Create this week's Homeostasis-at-home research deck with ruby-research-slides using these notes and original figures...` The official [Anthropic PPTX skill](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) supplies generic PowerPoint mechanics and can be installed independently. This package does not contain or relicense Anthropic's scripts.

Requirements for the bundled QA utilities: Python 3.9+ standard library. Rendering and playback require a presentation application; actual Morph/GIF playback verification requires Microsoft PowerPoint. See `evals/minimal-test-plan.md`.
