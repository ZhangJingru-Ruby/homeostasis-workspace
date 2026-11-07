# W07 | D1 Human-Centered Evaluation Design | 2026-11-07

**Status:** PROPOSED concept draft; **approved to document** by Ruby in this conversation.  
**Scientific direction:** Ruby explicitly favored Option B (Human-Centered Intervention); the exact objective math, scene, context dependence, implementation and experiment remain **PROPOSED**, not globally approved.  
**Primary draft:** [W07 D1 MEDOC v0.1](../docs/2026-11-06_MEDOC.md), updated via Chat commit 30ea712aaabe987e7e4baad5353f41fab2f8cc8b.

## Scientific question
How can the value of *WHEN/WHERE* household interventions be judged by genuine future human consequences **and** independently grounded personal arrangement preferences, rather than by assumed canonical tidiness?

## Evidence and pointers
- **[verified, advisor]** W06 original Nov 2 Greg meeting (meeting/2026-11-02_meeting.txt): challenge placement desirability, cost interpretability, effect size, human remembered locations, multimodal arrangements and compelling video.
- **[verified, advisor]** W07 meeting/Discussions_this_week_in_Slack.md: Tom wants rapid WHEN/WHERE learning through human observations/interactions and a robot-realistic system; Yixuan proposes Shelf3D in PrplLab3D, camera-view scene modeling, TiPToP, solver replacement conditional on bottleneck.
- **[verified, current formulation]** W06 docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md already permits acceptable placement *sets*. Current official metrics remain (SR_G, Mess, AccessFailures, Moves) until separately revised.
- **[verified as static code audit, not execution]** W07 docs/2026-11-07_E0A_audit_results.md: SESAME fully observed, deterministic, privileged object-centric input; no camera-to-planning bridge or household human/preference model in audited repos; 3D configs exist but not runtime validated.
- **[research context]** Fashae et al., "Explaining Why Things Go Where They Go" (HRI 2026; https://arxiv.org/html/2512.24829) identifies interpretable arrangement-preference constructs. It does not validate a Homeostasis WHEN algorithm.

## Proposed conceptual result
1. **Two independent human outcomes:** human action time saved against a matched no-robot baseline, \(\Delta E_H\) (higher is better), and household-specific **time-averaged arrangement burden** \(M_h\) (lower is better). No unapproved scalar weighting.
2. **Preference nuance:** general disutility \(D_h(X,c)\) with zero on acceptable arrangements; minimal instance uses active/resting eligibility and an acceptable placement *set*. Time-dependent context preference is an extension hypothesis, not an established property of the existing benchmark. Private evaluator labels must not leak to policy.
3. **Joint WHEN/WHERE:** compare WAIT with MOVE(o, destination) as future **benefit vector** across effort and preference. Only actual human actions count as effort. No oracle counterfactual is assumed directly available to the robot.
4. **Demo hypothesis:** a spice container in a kitchen, counter/rack/cabinet, paused use vs later required workspace clearance, two household preference variants. Three possible failures: move too early, too late, or to a disliked place. This is a storyboard, not observed data.
5. **Engineering bridge:** require a **visible, interactive human actor** and private activity controller, public camera-derived observation, Homeostasis high-level decision, and KinDER/TAMP physical execution. H0 rendering alone does not establish real human consequences; H1 resident interaction is needed.

## Competing interpretations, confounders and counterexamples
- Human effort may be zero although the resident dislikes clutter; a preference violation need not create measurable action time. A two-dimensional report prevents conflation, but must be validated against actual resident evidence.
- A single arbitrary acceptable-placement set risks replacing one designer-defined score with another; consider independently elicited rankings/held-out corrections and multimodal destinations.
- An activity with no real clearance requirement gives no reason that moving a spice container saves effort. Run null cases and sensitivity checks; avoid scripted outcomes that favor a chosen policy.
- Two hidden futures with identical public histories are not identifiable. D2a (actions cause consequences) is distinct from D2b (history predicts what to do).
- Physical TAMP success under privileged state does not show camera-based intent/preference learning; audit is read-only and no human-agent embodiment is yet verified.

## Next discriminating test / discussion gate
- Review whether the proposed \(D_h\) reflects **settled-state arrangement preference** (minimal) or arbitrary context-dependent scene acceptability (broader); do not conflate with immediate human reach cost.
- Define the exact resident response rules and event timing for matched kitchen counterfactuals; include neutral, harmful, and beneficial intervention cases.
- Check with Tom/Yixuan which observable human interactions are a realistic minimal embodiment target in KinDER, and whether SESAME should remain a goal-conditioned executor.
- **No implementation authorization** is contained in this checkpoint. Any D2 code or engineering changes require a bounded spec and Ruby's explicit go.

## Handoff / canonical sync
- Draft lives in docs/2026-11-06_MEDOC.md; this checkpoint is the short research index.
- Work owns CONTEXT/STATE.md, CONTEXT/DECISIONS.md, CONTEXT/TIMELINE.md and W07 README, and may index these files at a meaningful /end. No scientific conclusion should be promoted merely because this draft was checked in.
