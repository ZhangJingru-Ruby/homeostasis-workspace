# Session 2026-11-07 · code-backup-tidy

**Goal:** Tidy `code/` — fix layout (extra worktrees), consolidate homeostasis-at-home-backup branches into main without losing content.

**Discussed:** `code/` had 2 extra worktrees (C2 detached at 7cd22a4, W on experiment-w) beyond the intended two clones. The 5 unmerged branches form one linear chain (p0b → k1 → k2 → pure-agent-step2 → experiment-w), 25 commits ahead of main, no conflicts. C2_worktree held local-only untracked files (report, probe script) and ignored outputs. W_worktree held 34 output files not duplicated in weeks/. Remote URLs were already correct; `/code/` in workspace .gitignore is by design.

**Decided (Ruby approved recommendations):** D-A1 remove worktrees after preserving content; D-B1 fast-forward main + archive tags + keep remote branches; D-C1 commit C2 files to main; D-D leave kindergarden `homeostasis-env-support` untouched.

**Produced:**
- Spec: `weeks/W07_2026-11-09_from-tidying-to-helping/sessions/2026-11-06_spec_code-backup-tidy.md` (executed)
- Backups (workspace-external): `/Users/rubyzhang/AREA/_code_bundles/{at-home_2026-11-06.bundle, C2_local_only_2026-11-06.tgz, W_outputs_2026-11-06.tgz}` (verified byte-identical to originals)
- at-home main = e68754b (ff-only to d751a9c + 1 C2 commit); pushed; local == origin/main. 5 `archive/2026-11-06/*` tags pushed.
- `code/` now contains exactly the two clones. Local branch `experiment-w` deleted (tip tagged).

**Open / next:**
- 34 W output files survive only in tarball; could merge `outputs/experiment_w_v2/` into `weeks/W06_…/Experiment W/` (workspace record, not done here).
- C2 doc cites stale `week 5 …` path (now `weeks/W05_2026-10-26_formulation-examination/experiments/final_baselines`); left unchanged to preserve bytes.
- Server-only commits ebf0709f, 64263de8 and final baseline scripts still missing locally; need server recovery.
- No scientific direction change; this was maintenance only.
