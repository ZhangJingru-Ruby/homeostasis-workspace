# MENTOR LENS — review principles distilled from advisor meetings
Version 1.0.1 | 2026-12-01 (local EST) | Approved by Ruby (W11 Plan v2.0, D7); 1.0.1 = editorial: §A quotes marked as paraphrases (G0 review addendum v1.1) | Owner: Ruby | Maintainer: Work
Canonical source; other files reference this one, they do not copy it. Sources: `weeks/W09_2026-11-23_perception-integration/meetings/20261126_meeting.txt` (file named 11-26; recording header 2026-11-23 23:26 CST), `weeks/W07_2026-11-09_from-tidying-to-helping/meeting/Discussions_this_week_in_Slack.md`, W06 Greg meeting.

## A. What the advisors said [verified content, **paraphrased**]
The source is an automatic (ASR) transcript with diarized `Speaker N` labels, so speaker attribution is inferred. Items below are cleaned and sometimes combined paraphrases, not verbatim quotations; `Lnn` = line in the transcript file. Quote the transcript itself when exact wording matters.
- Yixuan (paraphrase, L65): if there are several identical objects and you move around, how do you keep their identity? Some objects are only observable from specific views.
- Yixuan (paraphrase, L80–89): the bilevel planner requires a physical simulator; with only a partial view, how do you get the full physical simulation for verification? Ruby: we infer a representation first. Yixuan: "they reconstruct and simulat[e]" (L89).
- Yixuan (combined paraphrase, L116–146): what about multi-modal failure (too high vs already in collision below the surface)? An adaptive controller should adapt given enough information (shelf layer, object, end-effector); one observation would suffice because you are in a local region.
- Yixuan (combined paraphrase, L161–164): improving perception is more like engineering effort and can be done quickly; the priority is to close the loop and get human observation in it, think about in which scenarios the system would act given different human preferences / priors, then revisit the core scientific question. The point of the system is that what is built in simulation can transfer to the real world.
- Tom (near-verbatim, L110): "is it basically like you kind of start high and then you like go down until you make contact and then you release it" (GDR in one sentence). Tom (paraphrase, L186–194; turns interleaved in the ASR): do you have a clear sense of how you will do the human observation stuff? Ruby: scripted, simple conditional reactions. Reply transcribed as "Okay, cool. Yeah, awesome." (the "Great." previously attributed to Tom sits in a Speaker-1 turn, L192).
- Tom (W07 recording, paraphrase): prefers systems / real-robot work and modeling what a real robot can observe; likes interrupted cooking; human-effort and preference metrics are "good for this project".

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
