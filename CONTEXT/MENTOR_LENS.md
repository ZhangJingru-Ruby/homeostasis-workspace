# MENTOR LENS — review principles distilled from advisor meetings
Version 1.0 | 2026-12-01 | Approved by Ruby (W11 Plan v2.0, D7) | Owner: Ruby | Maintainer: Work
Canonical source; other files reference this one, they do not copy it. Sources: `weeks/W09_2026-11-23_perception-integration/meetings/20261126_meeting.txt` (file named 11-26; recording header 2026-11-23 23:26 CST), `weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md`, W06 Greg meeting.

## A. What the advisors said [verified, transcript 2026-11-23 unless noted]
- Yixuan: "if I have several identical objects and you rotate around, how do you make sure they are the same identity? Some objects are only observable from specific views."
- Yixuan: "the bilevel planner requires a physical simulator. If you only have a partial view, how do you get this full physical simulation for verification?" Ruby: we infer a representation first. Yixuan: "they reconstruct and simulate."
- Yixuan: "what about multi-modality failure? … too high, or already in collision because lower than the surface. An adaptive controller should adapt if you give enough information: where is the shelf layer, the object, the end-effector. One observation would suffice, you are in a local region."
- Yixuan: "improving the perception is more like engineering effort, you can get it done quickly. The priority should be to close the loop and get the human observation in the loop, think in what scenario the system would act based on different human preference / prior, and then revisit what's the core scientific question." "The point of setting up this system is to make sure what we build in simulation can transfer to the real world."
- Tom: "so it's basically start high, go down until you make contact, then release?" (restating GDR in one sentence). "Do you have a clear sense of how you're going to do the human observation stuff?" Ruby: scripted, scheduled, simple conditional reactions. Tom: "Great."
- Tom (W07 recording): prefers systems / real-robot work and modeling what a real robot can observe; likes interrupted cooking; human-effort and preference metrics are "good for this project".

## B. Our interpretation of the recurring concerns [interpretation]
Yixuan probes the general case the benchmark instance hides, the provenance of every world model, and whether a fix is a mechanism or a patch. He ranks closing the scientific loop above polishing working parts. Tom tests whether a mechanism can be stated as one physical sentence and whether the next step is concrete and simple. In W09 we spent most of the deck on within-instance robustness (E1/E2/E3, two planners); none of the four questions landed there.

## C. The eight lenses (approved review practice)
1. **General case.** Which structural assumptions does the implementation rely on (object count, layout, occlusion, identical semantics)? What breaks first when they change?
2. **Information provenance.** Where does each input come from: real observation, estimated belief, declared prior, or simulator truth? Mark it in code, logs and figures.
3. **Reconstruct and simulate.** Is the planning world built only from legitimate observations and declared priors? How does verification in that model differ from success in the execution world?
4. **Patch versus mechanism.** Which failure modes are handled, which are detected only, which are unsupported? Is the fix a scoped patch or a general mechanism? Say which.
5. **Minimal sufficient information.** Could a simpler mechanism or less additional information solve it (one local observation rather than a full rescan)?
6. **Causal validity.** Do different robot actions produce different environment or resident outcomes? Is the experiment circular or built to favor the proposed method?
7. **Science relevance.** Which Homeostasis question does this engineering let us ask? If none, bound the effort.
8. **Physical explanation and direction.** Can the mechanism be stated in one physical or behavioral sentence? Is the next step proposed with evidence and reasons, not left as an open question?

## D. When to apply (operational hooks; see CONTEXT/WORKFLOW.md §4)
- **Before design / spec:** assumption ledger (1), provenance table (2, 3), structural stress tests (1), science relevance and alternatives (5, 7). Written into the spec, ≤ 8 lines.
- **During coding:** audit new information paths (2); check that local fixes do not depend on hidden instance assumptions (1, 4); preserve component boundaries and replaceability; no scope growth without justification.
- **After implementation:** inspect actual diffs and execution evidence; run leakage, interface, regression and integration tests; record supported / detected-only / unsupported failure modes (4); implementation done ≠ scientifically validated.
- **Before experiment freeze:** benchmark validity, matched comparisons, negative controls, reproducibility, confounders (6).
- **Before presentation freeze:** claim scope and source provenance per figure (2, 3); one-sentence explanations (8); ≥ 1 science-thread slide (7); limitations and evidence-based next steps (8).
Verdicts for meaningful changes: **PASS / CONCERN / BLOCKER / NOT APPLICABLE** per relevant lens. A BLOCKER keeps the capability from being promoted to a verified claim until resolved or explicitly scoped out. Proportionate intensity: a small bug fix needs a line, not a document.
W11-specific soft constraint (not a permanent rule): nonessential robustness work on already-working parts ≤ ~20% of the week; critical-path fixes may exceed it with a documented reason.
