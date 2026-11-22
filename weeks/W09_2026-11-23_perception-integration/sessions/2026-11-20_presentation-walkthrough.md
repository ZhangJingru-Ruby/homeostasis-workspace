# 2026-11-20 · W09 frozen → meeting presentation walkthrough (Work, Claude Code)
**Goal:** Ruby froze the W09 results for now and asked for the meeting narrative, written from Tom/Yixuan's point of view. They know only the route (W07 Slack + W08 recap). The talk shows results and the amount of work, not a technical report. Visualization is the priority.

**Discussed**
- Sources read: W07 Slack (Tom's vision; Yixuan's 3-step route), W08 README, ARCHITECTURE, the W09 session notes and REPORTs (P1–P3, E2, E3, F, D_compare), viz INDEX/README, and 16 figures/GIF frames viewed directly.
- Story arc: recap → headline + work strip → architecture → pipeline walk with visuals → where it breaks (MC-v1 → E2 → E3 + GDR) → two planners on one robot (V9-A/B/C) → done/not done → design decisions → next steps + 3 questions.
- Cut list: P0, P2a blind-ring, process incidents, E1 formula, S1 internals, final-sprint dead ends, internal jargon (glossary provided).

**Decided**
- Ruby: freeze the W09 results and start meeting prep (no new execution).
- The narrative and wording are a draft, not yet approved by Ruby.

**Produced**
- `slides/2026-11-20_presentation_walkthrough.md`: 中文 narration + EN slide titles and takeaways, 14 embedded visuals each with a "how to read" note, a code-block architecture, a capability table, and a risk list. Ruby committed it as `da19024`.

**Flags raised (open, Ruby)**
- `S1/viz/V1_pipeline.png` is stale: it shows cuTAMP as "Franka, plan-only?" and has no MC-v1 or GDR. Re-render it or use the §2 code block.
- Recommendation: drop "Level 4" from the slides and keep the hybrid / n_eff = 1 caption on every V9 slide.
- [missing evidence] PrplLab3D background (requested by Yixuan in Slack) appears not done, inferred from the W08 plan and the paused PR-F1. Ruby to confirm.
- "Solver is not the bottleneck" is [interpretation] at this scope only. The meeting date is still unconfirmed.

**Next:** Ruby reviews the walkthrough → deck Sat–Sun (optionally re-render V1) → meeting → W10 decision.
