# W09 final sprint — execution decision & progress log (append-only)
Spec: `../../sessions/2026-11-19_spec_final-sprint.md`. Authority: Ruby's sprint message 2026-11-19 (bounded go). Entries are Work's implementation decisions unless marked otherwise; none of them is a Ruby-approved research decision.
Format: time (EST) · evidence · options · choice + why · type (impl / proposed research-arch change) · affected · result · SHA/artifacts · rollback.

## 2026-11-19 01:05 · State reconciliation
- Evidence: workspace `bafa581` clean = origin; `w09-perception@31edf5a`, `w09-s2-cutamp@d30fa12` (both = origin); pinned repos clean (kindergarden `3f57bb6`, kinder-baselines `0c13d8b`, tiptop `d8f5afd`).
- Read: STATE, DECISIONS (recent), ARCHITECTURE, W09 README, plan2.0, E1/E1c/E2/E3/S2 REPORTs, S2 memo, W07 Slack; source of KinDER `base_env.step` (revert, release rule), `shelf3d.goal_reached`, `GroundPlaceController`, cuTAMP samplers / particle init / motion solver / rollout / StablePlacement cost.
- Source facts used for design: (1) KinDER release = held object within 5 mm of ANY shelf link; episode terminates at release; refused open is a no-op. (2) cuTAMP places 4-DoF only (object orientation kept up to yaw), always starts HandEmpty, accepts external grasps (`grasps[obj]["grasps_obj"]`, M2T2 path), per-surface support tolerance `<surface>_support` (default 1 cm, cost = |sphere bottom − surface top|). (3) Robot `finger_state`/`grasp_active` are already public in P3's perceived obs.

## 01:20 · Integration branch
- Options: (a) worktree; (b) new branch in the main checkout. Choice (b) `w09-final` from `w09-perception`, `--no-ff` merge of `w09-s2-cutamp`: the venv's editable install and pytest resolve `code/homeostasis/src`, so a worktree would silently test the wrong tree. Type: impl. Result: clean merge `5c01ed0` (S2 files only); pytest 160/160. Rollback: `git switch w09-perception`.

## 01:40 · Budget reconciliation
- Evidence: W09 ledgers sum $5.672 (P2b gemini 0.5198 + openai 1.9922, P2c 0.1362, P3 held-out 1.2586, E2 1.7650; all rows priced). P0/P1/P2a: no paid calls (P2a OWLv2 local; openai SDK installed, no call).
- Decision: STATE's "$1.765" understates W09 spend against a W09-wide cap; use $5.672 + $0.50 allowance for unlogged calls ⇒ remaining ≤ $3.83. Sprint plan = $0. Type: impl (budget accounting). Flag for Ruby at handoff.
