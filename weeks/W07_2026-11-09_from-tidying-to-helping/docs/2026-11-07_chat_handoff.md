# Handoff: Work (Claude Code) -> Chat, 2026-11-07

Purpose: consolidate what the engineering audit established and the decisions that need Ruby + Chat. Nothing here is an approved decision. Full evidence: `2026-11-07_E0A_audit_results.md`. Task list: `2026-11-07_TODO_Chat_Claude.md`.

## A. What the audit established (all static reading; nothing was executed)

1. [verified] `kinder` env library (upstream 3f57bb6) has no planner. The TAMP baselines are in `kinder-baselines` @ 0c13d8b, and the search itself is in external `bilevel_planning` 0.1.4 (SESAME, A* + pyperplan hFF).
2. [verified] Bilevel planner models exist for `KinematicShelf3D-o1` and `PrplLab3D-o1`; one 3D test constructs a full agent. TAMP path is CPU-only, no server, no paid API.
3. [verified] SESAME's problem class is fully-observed, deterministic, goal-based. No belief, no epistemic actions, no human model, goal = conjunction of positive atoms.
4. [verified] No camera -> planning path anywhere (no TiPToP/SAM/CLIP/segmentation/pose estimation). Planner input is simulator-privileged `ObjectCentricState`. kinematic3d lacks `reset_with_images`/`step_with_images`.
5. [verified] Mobile base is settable at env level; skill layer caps base rotation at +/-45 degrees, so a pi rotation needs env-level actions.
6. [verified] Place skills sample only small x/y offsets on a fixture; placement target is not a semantic decision.
7. [verified] Two stale-doc traps: `docs/envs/Shelf3D.md` ids; `README_TIDYBOT_SKILLS.md` classes that do not exist at 0c13d8b.

## B. Decisions for Chat (need Ruby's call)

1. **Reading of Yixuan's step (b).** Is it (b1) perception feeding an unchanged fully-observed planner, or (b2) perception plus uncertainty carried into decisions? Audit shows (b1) drops hidden intent before planning. [hypothesis] Suggest asking Tom/Yixuan directly on Monday rather than assuming.
2. **Where WHEN/WHERE lives.** [hypothesis] Keep SESAME as the physical executor and place the Homeostasis decision layer above it (plan.md E1 option A), vs modifying the planner. Needs to be checked against W06 A4 formulation before any slide claim.
3. **"WHERE is not a decision variable in the existing planner"** — claim or labeled hypothesis on Monday? Recommend hypothesis until checked against A4.
4. **KinDER version policy.** Baseline for audit = kinder 3f57bb6 + kinder-baselines 0c13d8b. Our integration needs `homeostasis-env-support` (ba37c7f); `uv.lock` pins kindergarden 0.2.4. Decide the PR timing (Ruby expects it will not land this week).
5. **`../kindergarden` path mismatch** breaks `uv sync`. Options: symlink (reversible, recommended), edit `[tool.uv.sources]`, or rename (not recommended: many docs reference the current name). Touches repo layout, so needs approval.
6. **Local environment build.** Mac has system python 3.9.6, no sim stack; uv + cpython 3.11 available. Build a uv env (pybullet-arm64, mujoco) to attempt rendering base/wrist cameras locally, or stay static this week? Claude recommends static unless Chat wants a camera-image figure for Monday. Needs a bounded `/spec` + go.
7. **agenticgentamp (step c).** Trigger condition ("solver is the bottleneck") is not met by any evidence. Recommend listing it as "not yet triggered" in slide 6 questions and not reading/using it this week.
8. **plan.md gaps vs Yixuan's Slack text:** (1) coding-agent solver replacement omitted, (2) pi rotation is a first step before TiPToP, (3) evaluate planners in both KinDER and TipTop. Propose revision or carry verbally?
9. **Slide 5 framing.** Readiness report (what runs, what the baseline cheats with, where partial-view sensing would enter), not a capability demo.

## C. Hard blockers and caveats

- pro6000 unreachable (`10.249.9.193:22` timeout); server-only commits ebf0709f, 64263de8 missing locally.
- GitHub connectivity was intermittent today; clones succeeded on retry. `kinder-upstream` and `kinder-baselines` are shallow (`--depth 1`).
- `bilevel_planning` is an sdist extract, not a git checkout: cite as "PyPI 0.1.4", not a SHA.
- Whether kinematic3d envs construct without the `prpl_kinematics` extra is unverified.
- Subagent reports are model output; claims marked [verified] were read in code by the subagent, and the key ones (no partial-observability terms, README quote, entry-point wiring) were also checked by me directly.

## D. Provenance map

| Repo | Path | Version |
| --- | --- | --- |
| kinder upstream | `code/kinder-upstream` | 3f57bb6 (2026-10-21), shallow |
| kinder-baselines | `code/kinder-baselines` | 0c13d8b (2026-10-21), shallow |
| bilevel_planning | `code/bilevel-planning-src` | PyPI sdist 0.1.4 (2026-06-11) |
| our kinder fork | `code/kindergarden-homeostasis-backup` | main 23001d4; branch homeostasis-env-support ba37c7f |
| at-home | `code/homeostasis-at-home-backup` | main e68754b |
