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
- `weeks/W07_2026-11-09_TBD/meeting/Discussions_this_week_in_Slack.md`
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

## Chat-side final verification — pending
Re-fetch this session and W07 README after Work's actual push; verify the ACK and new remote commit. This is the final acceptance gate for end-to-end sync.
