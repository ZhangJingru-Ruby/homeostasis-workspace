# PR-F1 | Scope Reduction and Backward-Compatible PrplLab3D Contribution

Date: 2026-11-11
Status: APPROVED SCOPE / READY FOR BOUNDED LOCAL EXECUTION. Ruby explicitly approved limiting first upstream contribution to generic opt-in object/scene geometry, retaining Homeostasis-specific scene composition outside KinDER. No authorization for commits, pushes, PR creation, deleting backups, rebasing, paid API calls or dependency installation.
Repository: local `code/kindergarden-homeostasis-backup`
Working branch: `prpl3d-household-support`, created at upstream/main `3f57bb6e07f89f8701e6b86410c773860ea9db2d`; two unstaged modified files restored from `origin/homeostasis-env-support` `ba37c7f812fbb440c26acbb8ed15c858d9b68ca5`.
Remote safety: `origin` private backup, `upstream` laboratory repo with push URL DISABLED.
Primary review input: Claude's local PR-readiness static audit (2026-11-11, provided in W08 chat) and independently inspected GitHub diff.

## Objective
Deliver a small, general-purpose, opt-in and backward-compatible KinDER PrplLab3D extension that can be understood and reviewed without Homeostasis. Keep unneeded scene staging, human preferences and semantic activity logic in the downstream Homeostasis project. Preserve all old work and audit trails.

## Allowed code changes (only after confirming exact branch/status)
- `src/kinder/envs/kinematic3d/prpl3d.py`
- `tests/envs/kinematic3d/test_prpl3d.py`
- Optionally a narrowly relevant existing documentation file IF justified and itemized in the review; do not modify additional files silently.
- Create a local review report (not part of upstream PR) under a clearly marked untracked path OUTSIDE the upstream repository or in the week workspace; do not accidentally include private Homeostasis records in public PR.

## Strict protection and preflight
1. Read `git status --porcelain=v1`, `git branch -vv`, `git remote -v`, and compare `HEAD` to `upstream/main`. STOP if HEAD is not expected, the tree has unexpected changes, or upstream changed during preparation.
2. Save the current unstaged two-file diff to a unique safe path OUTSIDE the repository and verify it can be read. Do not use destructive `git reset --hard`, `git clean -fd`, force operations, branch deletion, or checkout of another branch.
3. Do not touch `main`, `origin/homeostasis-env-support`, archive tags, previous W07 results, or Git history.
4. Do not commit, stage, push, open PR, install dependencies, download models, change env lockfiles, or run paid calls. Static checks and existing locally runnable tests are permitted. If a missing dependency would require installation, report the dependency and stop that check.

## Required refactor
A. Guarantee default `PrplLab3D` configuration behaves like upstream baseline. No unconditional table/chair/book/can/bowl, collision or spawn rejection geometry. Compare default state, scene body inventory, collision sets, reset poses and goal predicate under matched seeds. Cosmetic visual differences count as a default change unless deliberately approved by upstream.
B. Retain only clearly general opt-in features with specific API docs and tests. Candidates: per-object color, per-object geometry (if robust), configurable static decorative/obstacle fixtures (if implemented without introducing semantic false claims). Prefer the smallest coherent public API. Remove/move project-specific static scene dressing and household semantic type names; preserve extracted code in the external diff backup, not as dead code in the PR.
C. DO NOT claim new TAMP goal locations, `Inside` / `OnFixture` semantics, activity models, learned preferences or camera-derived scene estimation. If a fixture is solely static simulation geometry, name/document/test it as static geometry; if it cannot be made cleanly generic and physically correct, defer it.
D. Reject malformed configuration values (length mismatch in object colors, unknown categories if types retained, nonpositive extents, invalid fixture dimensions, duplicate IDs). Avoid silent fallback for invalid explicit user input. Validate asset existence/loading; do not add heavyweight dependencies or new external assets.
E. Check object state encoding/decoding, body-name mapping, deterministic reset and effective geometry consistency. Treat hardcoded mug 2-mm margin and AABB equality at 1e-6 as platform-sensitive; either measure conservative bounds at runtime or document/version-control appropriately with defensible tolerances. Do not pretend collision cavity semantics are proven by a visible mug mesh.
F. Preserve existing PrplLab3D task success definition and the old TAMP goal. Do not broaden semantics as part of this PR. If adding a surface would unintentionally satisfy height-based goal, keep it opt-in and explicitly test or document this limitation.

## Verification gates
G1 Static: `git diff --check`, scoped diff summary, lint/type checks if tools already installed. No misleading PASS for unavailable tools.
G2 Default compatibility: compare pristine upstream baseline vs refactored default under identical configuration, seeds and physics version; inspect bodies, collisions, deterministic poses, observations and goal. Because default comparison may need running original implementation, arrange isolated non-destructive source/worktree or two isolated invocations; do not overwrite current changes. Explicitly report any non-equivalence.
G3 Feature tests: opt-in appearance/geometry, isolated geometry collision, fixture collision if retained, invalid config rejection, roundtrip, multi-seed reset.
G4 Existing integration: run the repo's existing PrplLab3D tests and at least one actual task or planner smoke check in the installed environment using real collision geometry, if locally supported. Separate planning input, planner result, actual execution and task goal status. The earlier Shelf3D E0-B run is NOT evidence for these changes.
G5 Public diff hygiene: only intended changes; no private data, secrets, user paths, unused imports/assets, brittle snapshot data, or unrelated code. All tests referenced with exact run command and environment details.

## Required response (evidence receipt)
- Branch/HEAD, origin/upstream status, modified files and saved backup path.
- Scope decisions: retained/removed/deferred features with scientific and engineering reasons.
- Summary of exact edits and public API contract.
- Tests actually executed with PASS/FAIL/SKIP, commands, versions and seeds; clearly separate static-only.
- Remaining blockers and known limitations, with file/line references.
- Final `git status --short`, `git diff --stat`, `git diff --check`.
- Explicit recommendation GO or NO-GO to stage/commit; no claim of upstream acceptance.

## Stop conditions
If exact baseline or valuable files cannot be preserved, default compatibility cannot be established, mesh/fixture geometry cannot be tested, project-specific behavior cannot be isolated cleanly, or the implementation unexpectedly expands beyond two source/test files, stop and report instead of making additional broad changes.

## Follow-up, NOT in this task
After Ruby and Chat jointly review the actual code diff and run evidence: fix residual bugs if any; then explicitly approve `git add` and one or more scoped commits; configure safe origin branch push; inspect GitHub comparison; create Draft PR; respond to reviewer feedback. Keep old backup branch until PR has been reviewed/merged and all retained functionality is accounted for.
