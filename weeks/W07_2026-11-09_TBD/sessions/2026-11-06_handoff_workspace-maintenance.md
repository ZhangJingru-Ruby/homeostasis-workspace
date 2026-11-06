# W07 · Workspace Maintenance Handoff
Date: 2026-11-06 | Status: READY_FOR_SPEC (audit only)
Origin: ChatGPT Research Studio | Source: Ruby's 2026-11-06 workflow discussion
Type: WORKFLOW / ENGINEERING HANDOFF, not a scientific research decision

## Purpose
Preserve one self-contained request for Work. **No W07 rename or code changes have yet been authorized.** The W07 research theme/name should first be discussed in the new `[W07][HQ]` chat.

## Task A — Code backup audit (READ-ONLY)
Inspect `code/` and its nested independently versioned repositories/worktrees (including `homeostasis-at-home-backup`, `kindergarden-homeostasis-backup` and C2/W worktrees as present). For each, record local path, repository identity, current branch/HEAD, remotes, uncommitted/untracked/ignored data risks, local-only/unpushed commits, and worktree relationships. Identify whether documented server-only commits `ebf0709f` and `64263de8` and missing experimental assets can actually be verified locally. Do not assume the lab server is reachable. Recommend a safe regular backup policy distinguishing Git commits from ignored artifacts and server-only data.

Constraints: no repository or worktree modification; no pushes, fetches requiring credentials, resets, force pushes, deletion, paid APIs, or bulk data copying without further approval. No secrets in reports.

## Task B — SOP command audit (READ-ONLY)
Read `CONTEXT/WORKFLOW.md` and `.claude/commands/{start,spec,end}.md`.
- `start.md` currently runs `git pull --ff-only` **before** checking working-tree status; suggest a safe preflight and behavior when dirty/offline.
- `end.md` currently mandates a new note, STATE rewrite, `git add -A`, commit and push; propose conditional archival, explicit diff/staging of intended files, safe no-change exit, and push verification.
- `spec.md` uses `$ARGUMENTS` only as a **short name** and writes a spec from 'our discussion': it does **not** automatically find this handoff. Propose a minimal deterministic way to reference a handoff file (e.g. an explicit path argument or an unambiguous READY_FOR_SPEC lookup); do not silently choose among multiple handoffs.
Provide proposed precise command-file diffs for Ruby's approval. Do not edit these command files in this audit.

## Task C — W07 name (DEFERRED)
**Do not rename `weeks/W07_2026-11-09_TBD/` yet.** Ruby will determine the research week theme in a new `[W07][HQ]` chat. `real-system-grounding` is only an earlier proposal, not an approved title. Also, 2026-11-09 meeting date is marked assumed in the repository.
After Ruby approves a finalized name and date handling, make a separate narrowly scoped rename spec: `git mv`, enumerate and update path references, check Git diff and preserve prior session links/history. No science/metric/architecture decision is implied by a folder rename.

## Expected outputs
- A concise audit report in this week's `docs/` or `sessions/` with findings, source paths, commands **actually executed**, unresolved risks and next steps.
- Draft minimal diffs for start/spec/end commands, not applied.
- A clear decision request to Ruby for any future changes.

## How to invoke Work with current commands
The existing `/spec <name>` command **does not discover handoff files by itself**. In Work, first ask it to read this exact file, then use `/spec workspace-maintenance-audit` to generate a self-contained read-only audit spec from it. Review the spec and say `go` before execution. Do not rely on chat history or the latest file by guessing.

## Sync status
ChatGPT is creating this handoff directly on the remote Workspace. Work must safely sync its local checkout before reading it. ChatGPT will verify the remote file exists. Do not make an extra `/end` just to acknowledge reading a note; archive only material outcomes.
