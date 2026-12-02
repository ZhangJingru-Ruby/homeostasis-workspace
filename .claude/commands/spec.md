---
description: Turn the current discussion into an execution spec
argument-hint: <short-name | exact/path/to/spec.md>
---
Write an execution spec from our discussion. The target path is determined by $ARGUMENTS:

- **Exact path** (contains `/` or ends in `.md`): write to precisely that path, relative to the workspace root or absolute, with no date prefix, no renaming and no `_spec_` insertion. Create missing parent directories. If the file already exists, do not overwrite it: show me the path and ask first.
- **Short name** (anything else): write to `weeks/<current week>/sessions/YYYY-MM-DD_spec_<name>.md` (kebab-case; today's date).

Format (English, ≤60 lines, self-contained — an agent with no chat context must be able to run it):
- **Goal** (1–2 lines) and **scientific question it serves**
- **Mode**: READ-ONLY audit | IMPLEMENTATION (state which repo/branch/worktree; never main or others' branches without approval)
- **Inputs**: exact paths, refs/commits, configs, seeds
- **Tasks**: numbered steps
- **Constraints**: no paid API calls unless stated with a cost cap; no data deletion; keep experiments comparable (frozen config/seeds)
- **Mentor Lens block** (≤8 lines, see `CONTEXT/MENTOR_LENS.md`): structural assumptions relied on; provenance of each input (observation / belief / prior / truth); structural stress tests; scientific question served; simpler alternative considered
- **Acceptance criteria**: checkable
- **Outputs**: exact paths (inside the current week's experiments/ or the code repo), plus a ≤40-line `REPORT.md` with: what was run (commands), results, deviations, what is [verified] vs not
- **Stop conditions**: when to halt and report instead of improvising

Then show me the resolved spec path and a 3-line summary, and wait for "go". Do not execute.
