---
description: End a session — archive, update state, commit & push
---
1. Write `weeks/<current>/sessions/YYYY-MM-DD_<topic>.md` (≤30 lines): Goal · Discussed · Decided · Produced (paths) · Open / next. Facts only, tag uncertain claims. For meaningful implementation or evidence changes add Mentor Lens verdicts (PASS / CONCERN / BLOCKER / NA per relevant lens, `CONTEXT/MENTOR_LENS.md`) and the failure-mode coverage status.
2. **Rewrite** `CONTEXT/STATE.md` to reflect the new state (hard limit 40 lines; drop stale items — they live in the archive now).
3. Append any new decisions to `CONTEXT/DECISIONS.md` (one line: `YYYY-MM-DD | decision | source path`).
4. If the week's goal/outcome changed, update that week's `README.md` (≤15 lines) and its line in `CONTEXT/TIMELINE.md`.
5. `git status` → stage **only intended files** by explicit path (`git add <paths>`; never `git add -A` / `git add .`; per `CONTEXT/WORKFLOW.md` §/end) → `git commit -m "session YYYY-MM-DD: <topic>"` → `git push` (never force; on rejection fetch/diff/reconcile). Confirm the commit SHA and remote result; report unintended/untracked files left unstaged, skipped files (>100MB) or push errors.
6. Reply in ≤4 lines: what was saved, and remind me to start a fresh conversation for the next topic. $ARGUMENTS
