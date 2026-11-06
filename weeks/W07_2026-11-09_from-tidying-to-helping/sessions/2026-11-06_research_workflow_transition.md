# W07 · Research Workflow Transition (2026-11-06)
Status: APPROVED (workflow mechanics only) | Research direction: EXPLORING
Origin: ChatGPT → GitHub | Scope: cross-interface SOP smoke test, **not** a scientific claim

## Context and reason
Ruby wants to keep the existing VS Code Homeostasis Workspace as the comfortable daily research home, while retaining critical deep research discussion across Chat and Work. The current git workspace is compact and should remain so. GitHub read access from ChatGPT was successfully verified on 2026-11-06; write and Work roundtrip must be independently checked.

## Approved workflow mechanics
- Single research workspace and shared Git history; no migration or directory refactor.
- New full SOP: `CONTEXT/WORKFLOW.md`; `CLAUDE.md` points to it.
- ChatGPT may checkpoint distilled research into this week’s `sessions/` after approval; Work exclusively maintains `CONTEXT/STATE.md`, `CONTEXT/DECISIONS.md`, `CONTEXT/TIMELINE.md`, and week README.
- Research can stay exploratory. Only an explicitly approved, bounded engineering task goes through `/spec → execute`. Previous ChatGPT → Claude prompts become versioned, approval-gated spec files when used for execution.
- No decision about human-effort metrics, scenario selection, scientific pivot, or new experiments is approved by this infrastructure change.

## Active W07 scientific context (source pointers, not new conclusions)
- `CONTEXT/STATE.md` (2026-11-06)
- `weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md`
- `weeks/W06_2026-11-02_collaboration-presentation/README.md`
- Research tensions to investigate: real-user value vs a scalar cost proxy; WHEN/WHERE learning vs perception–TAMP engineering; realistic scenario grounded in evidence.

## Chat → GitHub evidence
This session was created from ChatGPT via GitHub connector. ChatGPT must re-fetch the file and report creation/read-back status before claiming success.

## Work-side smoke test — pending
In VS Code at the Workspace root:
1. Check `git status --short` and branch; protect any local edits. Then `git pull --ff-only` when safe.
2. Read `CLAUDE.md`, `CONTEXT/WORKFLOW.md`, and this session. Do not change scientific research conclusions.
3. Append `Work ACK: <date/time> | source commit <SHA> | /start read PASS/FAIL | /end push <SHA>` once you have real evidence (the push SHA can be added to a follow-up report if necessary). Add a short pointer to this file in W07 README, respecting <=15 lines.
4. `/end`: stage only intended files; commit and push without force. If blocked, record error and do not claim success.

## Work-side smoke test — result
Work ACK: 2026-11-06 17:42 CST | branch `main` | working tree clean before pull (no uncommitted work at risk, no stashes) | `git pull --ff-only` fast-forward `70fd2cd..70d99d7` | /start read PASS | /end push SHA: see Chat-side verification below (recorded by Chat after observing the remote commit).

Observed at source commit `70d99d747d0125d7e26845ad0222a30eb16bfd62`:
- Files read: `CLAUDE.md`, `CONTEXT/WORKFLOW.md`, this session, `weeks/W07_2026-11-09_from-tidying-to-helping/README.md`, `CONTEXT/STATE.md`, `CONTEXT/TIMELINE.md`, `.claude/commands/{start,end,spec}.md`.
- SOP/structure consistency: PASS. `CONTEXT/WORKFLOW.md` is the only new directory-level artifact and sits inside the existing `CONTEXT/`. Its §2 file-ownership table matches the live layout: `CLAUDE.md`, `CONTEXT/{WORKFLOW,STATE,TIMELINE,DECISIONS}.md`, `weeks/Wnn_*/{README.md,meeting,slides,docs,experiments,sessions}` all exist for W01–W07. No new workflow directories were created.
- Size limits: STATE.md **38/40** lines, W07 README **7/15**, WORKFLOW.md 110 (SOP has no stated limit). §1/session-checkpoint limit is a soft target.
- `/start` equivalent: PASS. Context restored from `CLAUDE.md` + `STATE.md` alone; no additional explanation by Ruby was required.
- Scope held: `STATE.md` and `DECISIONS.md` untouched — this smoke test produced no new approved research information. No scientific conclusions altered. No code modified. No destructive git operations.

## Chat-side final verification — VERIFIED (2026-11-06)
- GitHub connector re-fetched this session, the W07 README, and Work's separate `2026-11-06_workflow_smoke_test.md` on the default branch.
- Confirmed Work ACK plus pushed commit `421c10a930b1af4b2406170596dae3290de01296`; subsequent Work closeout commit `b3951a8014e11533768244a58fbc941e565f6369` is visible on remote.
- W07 README links both sessions; STATE and TIMELINE blob SHAs remained unchanged in the remote recheck. Chat → GitHub → Work → GitHub → Chat **sync roundtrip PASS**.
- Limitation: this verifies repository sync and documented Work execution; it does not independently execute VS Code commands or establish correctness of future experiments.
- Follow-up (not blocking this acceptance): Work reported `.claude/commands/end.md` uses `git add -A` and `.claude/commands/start.md` lacks a pre-pull status check; reconcile these with `CONTEXT/WORKFLOW.md` before relying on the shortcuts for routine changes.
