# Bounded literature check — human models in household-assistance simulators (W11 Phase II, G2 design input)
2026-12-03 · Work · protocol: `.claude/skills/paper-search-protocol` (search-log shape) · budget: 4 systems named in Ruby's GO message, 1 query each + 1 targeted fetch · $0. Not a survey.

## Search log
| # | Query (WebSearch, standard) | Hit used | Decision |
|---|---|---|---|
| 1 | Habitat 3.0 co-habitat humans avatars robots … 2310.13724 | arXiv 2310.13724 (ICLR 2024); fetched arxiv.org/html/2310.13724v1 (first 100k chars) | included: humanoid + human-in-the-loop reference |
| 2 | PARTNR benchmark … 2411.00081 | arXiv 2411.00081 (ICLR 2025) abstract | included: LLM-planning HRC benchmark reference |
| 3 | Watch-And-Help … VirtualHome ICLR 2021 | arXiv 2010.09890 (ICLR 2021) abstract + repo | included: goal inference from observation |
| 4 | Housekeep … ECCV 2022 | arXiv 2205.10712 (ECCV 2022) abstract | included: placement-preference reference |
Excluded this round (time-boxed): proactive-assistance and tidying-from-preferences follow-ups; no claims are made about them.

## What each system models [verified from the abstract / fetched text; details beyond that = missing evidence]
| System | Human body | Human behaviour source | Hidden preferences / temporal structure | Human outcome measured |
|---|---|---|---|---|
| Habitat 3.0 | SMPL-X skinned humanoid on an articulated skeleton, skeleton collision-checked (fetched) | hierarchical: planner/learned policy over low-level skills; walking = AMASS clip along planner waypoints; picking = precomputed VPoser poses; in Social Rearrangement low-level humanoid skills are oracle; humanoid populations of planners/policies; real humans via VR/keyboard (fetched) | no hidden preferences or interruptions described in the fetched text; robot lacks the humanoid's actions/intents/full state (fetched) | task steps, collision rate, share rearranged by robot, relative efficiency vs humanoid alone (fetched) — steps, not human seconds |
| PARTNR | Habitat 3.0 humanoid (abstract context) | LLM planners and real humans on 100k natural-language household tasks, 60 houses (abstract) | task specifications incl. collaboration constraints; no persistent household preference model in the abstract [missing evidence beyond abstract] | success, steps (LLM+human needs 1.5× steps of two humans, abstract) |
| Watch-And-Help | VirtualHome-Social agents | "Alice" demonstrates a task once; helper must infer the goal then help (abstract) | goal is hidden and inferred from one demonstration; no interruption/resumption modelled in the abstract | speed-up of goal completion (abstract) |
| Housekeep | none (robot only) | — | crowdsourced placement preferences: 1,799 objects, 268 categories, 585 placements, 105 rooms; find and move misplaced objects without being told which (abstract) | rearrangement success vs preference annotations |

## Implications for hh2 (our design choices) [interpretation]
1. **Embodiment.** Habitat 3.0 shows the high-fidelity end (skinned SMPL-X, collision-checked skeleton, motion clips). Our proxy is visual-only, non-colliding and interpolated along declared routes; this is adequate for the information/decision question but cannot support any safety or proxemics claim. Keep the claim scoped; Tom's W07 suggestion (pybullet-helpers human meshes) remains the cheap upgrade path.
2. **Behaviour source.** All four use either scripted planners, learned policies, or real people as the "human". hh2 is a scripted-but-conditional resident whose actions follow from private intentions + what it actually finds. The novelty we need is not the avatar but the **activity structure** (suspend / resume / abandon, future object and space requirements), which none of the four describes in the inspected text.
3. **Preferences.** Housekeep provides population-level placement preferences (crowdsourced, static); hh2's Θ_h(o, c) is household-specific, set-valued and context-dependent, which matches our learning question (WHERE learned per household). A future step could seed Θ_h from Housekeep-style annotations [hypothesis].
4. **Inference from observation.** Watch-And-Help infers a goal from one demonstration; our WHEN question is inference of resumption intent from public history over repeated episodes — closer to a persistent-household version of their "Watch" stage [interpretation].
5. **Human outcome metrics.** The inspected systems report steps / success / efficiency, not human seconds of searching, clearing and recovery, nor time-averaged preference burden. The W07 pair (ΔE_H, M_h) is therefore a differentiating measurement, but its seconds are simulated and uncalibrated in our implementation [verified for our code; literature novelty = interpretation pending a fuller search].
No design decision of this sprint depends on details beyond the fetched/abstract text.

Sources: [Habitat 3.0 arXiv](https://arxiv.org/abs/2310.13724) · [Habitat 3.0 HTML](https://arxiv.org/html/2310.13724v1) · [PARTNR arXiv](https://arxiv.org/abs/2411.00081v1) · [Watch-And-Help arXiv](https://arxiv.org/abs/2010.09890) · [watch_and_help repo](https://www.github.com/xavierpuigf/watch_and_help) · [Housekeep arXiv](https://arxiv.org/abs/2205.10712v1) · [Housekeep repo](https://www.github.com/yashkant/housekeep)
