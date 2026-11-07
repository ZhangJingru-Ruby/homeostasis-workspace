# Spec: code-backup-tidy (2026-11-06)

Status: DRAFT, NOT approved. Wait for Ruby's `go` and answers to D-A..D-D.
Relation: read-only Task A of 2026-11-06_handoff_workspace-maintenance.md was partly done in this session (evidence below); this spec covers the modifying part Ruby requested.
Code checkout: code/homeostasis-at-home-backup (main). Lab server not touched. No paid API. Network use: git push to GitHub only.

## Evidence ([verified] by commands run 2026-11-06 unless tagged)
- /code/ is in the workspace .gitignore and `git ls-files code` is empty: a workspace push never backs up code/. This matches WORKFLOW.md (code/ separately versioned or excluded). Each repo's own GitHub remote is its backup.
- Both clones have origin = the two URLs Ruby listed (homeostasis-at-home-backup, kindergarden-homeostasis-backup); the worktrees share the at-home URL. [missing evidence] 'wrong remote' could not be reproduced; what Ruby saw is unknown.
- code/ has 4 dirs, 2 intended. Extras: C2_worktree (detached 7cd22a4) and W_worktree (branch experiment-w).
- at-home: main = origin/main = cf3301e. The 5 unmerged branches form ONE linear chain: feat/p0b-benchmark 88e67fa -> feat/p0c3-k1-scene-binding 244ac9b -> feat/p0c3-k2-replay-visualization 5655dd6 -> feat/pure-agent-step2 7cd22a4 -> experiment-w d751a9c. That is 25 commits ahead of main; main is 0 ahead of them; merge-tree dry runs printed no conflicts. So main can fast-forward to origin/experiment-w with no merge commit and nothing dropped. activity-world-model, vlm-activity-generation and feat/miniworld-gate1 are already ancestors of main.
- Local-only content: C2_worktree has untracked C2_DECISION_COMPETITION.md (46 lines) and scripts/c2_decision_competition_probe.py (199 lines), plus ignored outputs/c2_decision_competition/results.csv and results.json (550 B, 4 KB). None is on any remote. Secret-pattern grep on the two untracked files: no hits (results.json not scanned). W_worktree: tracked files clean, ignored outputs/ NOT yet inventoried. Main clone: nothing ignored, no stash. Local branch experiment-w has its upstream wrongly set to origin/feat/pure-agent-step2.
- kindergarden: main = origin/main = 23001d4. origin/homeostasis-env-support ba37c7f is 5 commits ahead of main, unmerged. Repo is about 1 GiB.
- Commits ebf0709f and 64263de8 are NOT in the local object store; cannot be recovered locally; out of scope here.
- The C2 doc cites ../../week 5 problem formulation examination/final_baselines/...; that data is now under weeks/W05_2026-10-26_formulation-examination/experiments/final_baselines (contents not checked). The doc path is stale.
- Both GitHub repos: private, not forks, main unprotected.
- [interpretation] Merging puts Exp W code on main but does not validate it; the final baseline scripts from the server are still missing, so exact reruns stay impossible.

## Decisions for Ruby (recommendation first)
- D-A layout: (1) RECOMMENDED: code/ = exactly the two clones; remove C2/W worktrees after their content is preserved. (2) keep the worktrees. (3) track code/ inside the workspace repo: not recommended (nested repos, 1 GiB pack).
- D-B remote branches: (1) RECOMMENDED: fast-forward main, archive-tag the 5 tips, push, KEEP remote branches for now. (2) also delete the merged remote branches (recoverable via tags, but outward-facing).
- D-C C2 files: (1) RECOMMENDED: commit to main as a separate commit at their current paths, force-adding the 2 small outputs. (2) keep outside git (tarball only).
- D-D kindergarden homeostasis-env-support: RECOMMENDED: leave untouched. This repo's main follows upstream KinDER commits, so merging would mix homeostasis edits into the sync line. Ruby decides.

## Steps (assuming D-A1, D-B1, D-C1)
0. Preflight: `git status` in the 3 at-home dirs; `git fetch origin`; require origin/main == cf3301e and origin/experiment-w == d751a9c, else STOP and re-plan.
1. Safety net outside the workspace: `git bundle create /Users/rubyzhang/AREA/_code_bundles/at-home_2026-11-06.bundle --all` then `git bundle verify`. `tar czf` the C2 untracked files + C2 outputs/, and W_worktree outputs/ after inventory (ls, du, sha256) and diff against weeks/W06_2026-11-02_collaboration-presentation/experiments/ (Experiment W). STOP and ask if W outputs exceed 100 MB or contain files that are neither found elsewhere nor understood.
2. Annotated tags archive/2026-11-06/<branch> on the 5 unmerged tips.
3. In the main clone: `git merge --ff-only origin/experiment-w`; check main == d751a9c and `git branch -r --no-merged main` is empty.
4. Copy the C2 files into the main clone, verify sha256 equals the originals, `python3 -I -m py_compile` the script (do NOT run it: its saved cohorts are partly missing), one commit with the 2 outputs force-added. Do not rewrite the doc body; add at most a one-line path note about the moved W05 folder.
5. `git push origin main` and the 5 tags (plain push, no force); verify `git ls-remote origin main` equals local main.
6. Remove worktrees: `git worktree remove` on W_worktree (no --force). On C2_worktree use --force only after the step 4 hash check passes (needed only because the two untracked files are now committed). Then `git worktree prune` and `git branch -d experiment-w` (safe delete, merged).
7. Out of scope here: STATE.md (its Code pointer names the C2/W worktrees), DECISIONS.md and TIMELINE.md are updated by /end.

## Allowed / prohibited
- Allowed: bundle and tarball outside the workspace, tags, ff-only merge on main, one C2 commit, plain push of main + tags, worktree removal as in step 6, local branch delete.
- Prohibited: force push, `git push --delete` (unless D-B2), rebase or history rewrite, bare `git stash`, any change to kindergarden-homeostasis-backup, touching the lab server, paid API calls, deleting data not verified as preserved, editing archived runs.

## Verification and acceptance
- Every pre-tidy tip SHA (9 remote branch heads) is an ancestor of main (`git merge-base --is-ancestor`).
- Local main == origin/main == d751a9c, or the C2 commit on top of it.
- `git worktree list` shows 1 entry; `git status` clean; `ls code/` shows exactly the two clones.
- Bundle verifies; tarball sha256 recorded; C2 files on origin/main match the originals.

## Stop and rollback
- STOP on: moved tip SHAs, push rejection (fetch, diff, reconcile, never force), `worktree remove` refusing, hash mismatch, unexpected W outputs.
- Rollback: local state is restorable from the bundle and tags. A pushed main is undone with a revert commit, never a force push.

## Cost
No API cost; roughly 10 minutes; disk use is a few MB for bundles.
