# Session 2026-11-07: W07 TODO + E0-A engineering audit

**Goal:** condense plan.md into a Chat/Claude TODO; start the engineering side (E0-A read-only audit).

**Discussed:** which KinDER version to use; plan.md vs Yixuan's Slack text; what the bilevel planner can express.

**Decided (Ruby):**
- E0-A baseline = upstream kinder 3f57bb6 + kinder-baselines 0c13d8b; at-home integration reads against branch homeostasis-env-support (ba37c7f). PR timing = open decision.
- Clone kinder-baselines and bilevel_planning (both done). Remaining open questions go to Chat.

**Produced:**
- docs/2026-11-07_TODO_Chat_Claude.md (checkbox TODO, version decision, gaps vs Slack text, env findings)
- docs/2026-11-07_E0A_audit_results.md (16 sections, provenance per claim)
- docs/2026-11-07_chat_handoff.md (9 decisions for Chat, blockers, provenance map)
- code/ (not in workspace git): kinder-upstream, kinder-baselines (shallow), bilevel-planning-src (PyPI sdist)

**Findings (static reading only, nothing executed):**
- [verified] kinder has no planner; kinder-baselines has bilevel baselines for KinematicShelf3D-o1 and PrplLab3D-o1; search is external bilevel_planning 0.1.4 (A* + pyperplan hFF).
- [verified] SESAME is fully-observed, deterministic; no belief, human or preference model; no camera->state path anywhere.
- [verified] Base rotation works at env level, skills cap it at +-45 deg; place skills sample small offsets only.
- [hypothesis] WHERE is not a decision variable in the planner; Yixuan's step (b) may mean b1 (perception into unchanged planner) or b2 (uncertainty carried into decisions).

**Open / next:**
- Chat decides the 9 handoff items; D1 writing; D2 and any local env build need a spec + go.
- Blockers: pro6000 unreachable; no local sim stack; ../kindergarden path mismatch breaks uv sync.
- Caveats: bilevel_planning has no SHA; two stale-doc traps (Shelf3D.md ids, README_TIDYBOT_SKILLS.md).
