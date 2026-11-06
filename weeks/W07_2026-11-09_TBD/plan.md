# W07 Plan | From Tidying to Helping
**Week:** W07, targeting Monday 2026-11-09 (meeting date assumed, not independently confirmed)
**Created:** 2026-11-06
**Status:** APPROVED TO DOCUMENT as the working weekly plan by Ruby on 2026-11-06; scientific direction, metrics, experimental implementation, and architecture remain PROPOSED unless separately approved.
**Working presentation subtitle:** *From Tidying to Helping: Grounding Homeostasis in Human Effort and Robot Action*
**Canonical workflow:** CONTEXT/WORKFLOW.md (v2.0). This plan is a working research artifact, not a replacement for the weekly README or a signed-off experimental spec.

## 0. Why this week exists

The immediate deadline is the next Monday advisor discussion. Work backward from an evidence-based presentation, rather than treating writing, a toy demo, and KinDER integration as unrelated tasks.

### What the sources actually establish
- **[verified, advisor direction]** In W07 Slack, Tom envisioned a real robot learning **WHEN and WHERE** to put objects away from limited observations of and interactions with the resident, while asking the team to focus more on engineering and robot-realistic simulation. Yixuan recommended (i) inspecting KinDER Bilevel TAMP, (ii) starting with Shelf3D in PrplLab3D, (iii) studying camera-only/partial-view perception and TiPToP, potentially rotating the mobile base by pi, and (iv) replacing the TAMP solver *only if it is the identified bottleneck*.
- **[verified, advisor criticism]** In the Nov 2 Greg discussion, predefined tidiness/placements were challenged as proxies for human benefit. A robot that moves a book away from where a person expects it can make life worse. Greg encouraged concrete scenarios, interpretable human costs, and compelling demonstrations; his numerical results about anticipatory TAMP were from **his** work, not ours.
- **[verified, prior experiment]** Exp W v2 showed a WAIT-vs-privileged-information gap, but did **not** establish that public-only learning can close it. The earlier x0=theta initialization can shortcut WHERE; Pure Agent results were single-decision diagnostics, not full-policy performance.
- **[verified, formulation nuance]** The Oct 31 simplified formulation allows a *set* of preferred placements, not necessarily one unique location. It currently reports a vector of SR_G, Mess, AccessFailures, and Moves; **no approved scalar objective**.
- **[missing evidence]** The Tom/Yixuan-only follow-up meeting after the Greg segment is not present in the available meeting transcript. The lab server may still be unavailable, and parts of the exact Exp W source and manifests are only on the server.

**Proposed research reframing:** examine whether a household intervention is *helpful for a resident*, not simply whether it increases a predefined arrangement score. Human effort is a candidate operational outcome, not an approved proxy for satisfaction or a replacement for personalization.

## 1. North-star presentation: what Monday should show

Target ~6 core slides / ~10–12 minutes, with precise citations, claim labels, and optional backup slides.

| Slide | Working title | Required claim or question | Evidence / artifact |
|---|---|---|---|
| 1 | What We Learned from Greg | Preferred placement and good human outcomes can diverge; existing metrics are proxies | Greg's actual objections, correctly attributed; brief W06 recap |
| 2 | A Concrete Human-Centered Scenario | One relatable daily activity with plausible consequences of WAIT / MOVE and different destinations | D1 scenario and state/event timeline |
| 3 | What Makes an Intervention Helpful? | Candidate human-effort metric, its reference behavior, what it excludes; tradeoff with preference, disruption, and robot cost | D1 operational definitions and counterexamples |
| 4 | First Evidence: Do Interventions Matter? | Test whether actions can produce different downstream human outcomes; separately ask if public history predicts the difference | D2 matched counterfactual figure/GIF, only if validated; otherwise show protocol, not invented data |
| 5 | Toward a Real Robot: KinDER + TAMP | What the code actually supports, what runs, and where partial-view sensing enters | D3 audit, logs, screenshot/GIF if truly generated |
| 6 | Bridging TAMP and Homeostasis | Physical task completion is not preference inference; KinDER lacks an explicit human-intent model in the proposed path | D1/D3 integration options, limitations, crisp advisor questions |

**Presentation claim discipline:** distinguish VERIFIED result / interpretation / hypothesis / not tested. No claim that a rendering proves latent human preference learning; no claim that oracle-state task success establishes deployment readiness.

## 2. Deliverable D1: Research Direction Writing (HIGHEST scientific priority)

**Working document:** "Toward Human-Centered Homeostasis: From Preferred Object Placements to Helpful Robot Interventions".
**Format:** ~3–5 page research direction note, preferably under this week's docs/; not yet a replacement for the approved Problem Formulation.

### Structure
1. Motivation: summary of Greg's concrete scientific criticisms and Tom's WHEN/WHERE real-robot vision, separated from our interpretations.
2. User scenarios: Kitchen (proposed primary) and Entryway (secondary), with resident routines, robot decisions, and consequences. Identify assumptions instead of treating synthetic behavior as real-user evidence.
3. Outcome semantics: candidate Additional Human Effort (AHE); preference acceptance, interruption/disruption, and robot cost as distinct dimensions. Explain why less effort does not necessarily imply greater satisfaction.
4. Learning problem: public history, hidden human commitments/future needs, sparse behavioral/explicit feedback, household specificity, potential non-identifiability. Keep private resident state out of deployable inputs.
5. Embodied bridge: what perception and TAMP can supply, what human activities / objective model must supply, where a scene representation becomes available.
6. Competing hypotheses, discriminating tests, falsifiers, real-user study vision, and unresolved questions.

### Candidate evaluation definition (NOT APPROVED)
AHE(policy) = sum over resident tasks of [human work time with policy - task-matched human work time in a stated reference condition].
- Define which actions contribute: retrieve, search, relocate, clear space, walk; use transparent, traceable event accounting rather than arbitrary penalties.
- Hold resident task intentions and exogenous schedules fixed for matched counterfactual comparisons, while allowing robot actions to affect the physical state and resulting human actions.
- Avoid conflating efficiency, satisfaction, preference acceptability, disruption, and robot effort. Report these separately until a justified primary objective is approved.
- Predeclare reference conditions and units; assess sensitivity to human-action time parameters, repeated tasks, and alternative acceptable placements.
- Do not rewrite canonical Problem Formulation before evidence review and explicit approval.

**D1 acceptance:** a reader can explain why the scenario requires WHEN and WHERE inference; identify what is observed vs latent; follow a full event sequence; articulate a plausible failure mode; and challenge the candidate metric with a concrete counterexample.

## 3. Deliverable D2: Minimum Discriminating Experiment (PROPOSED; execute only after bounded-spec approval)

**Proposed primary scenario: Interrupted Kitchen Routine.**
- A resident leaves an item (e.g. grater) on the countertop and exits temporarily.
- Future A: the activity is merely paused, and the resident soon needs the item again.
- Future B: the activity is finished, and clearing the workspace may save a later human action.
- At decision time, public observations can be similar or even identical; the unobservable intent/future use differs. If public histories are identical, a public-only policy cannot be required to distinguish both perfectly.

### Two logically separate tests
**D2a — Problem validity (first):**
Test whether a premature MOVE, delayed WAIT, or destination choice changes future *human task behavior* or accessibility, in matched trajectories with transparent cost accounting. Compare no robot / WAIT / immediate tidy actions. An oracle may be used only as a diagnostic upper-bound reference.

**D2b — Decision information (only if D2a passes):**
Test whether permitted public history (task context, elapsed time, previous uses, resident interaction signals) predicts which action reduces human burden better than a simple fixed wait. Compare a frozen fixed baseline with a predeclared legal history-aware decision rule; privileged intent/release may appear as a visibly labeled reference only. Use held-out households or schedules where applicable.

### Required controls and failure conditions
- Verify state transitions and counterfactual coupling, not merely metric arithmetic.
- Freeze exogenous resident plans for paired comparisons; document all robot-induced trajectory changes.
- Check x0/preferred-placement leakage, future information leakage, and whether human actions are artificially triggered to favor a policy.
- Include scenarios where tidying helps, tidying harms, and reasonable policies tie. Present negative results if they occur.
- Test metric sensitivity; report uncertainty and actual sample/seed counts. Do not reuse Exp W numbers as if they measured real human effort.
- If no credible human behavior model can be constructed in time, deliver an auditable event/timeline illustration plus an explicit *untested* protocol, not a quantitative win.

**D2 target artifact:** one side-by-side timeline/GIF and, conditional on valid measurements, one labeled comparison figure + compact evidence receipt with code path, commit, config, seeds, metrics, output filenames, tests and known limitations.

## 4. Deliverable D3: Engineering progress under the research question

**Framing:** separate (E0) the robot's physical capability to execute a specified task from (E1) the Homeostasis decision maker's ability to infer *whether/where* a person wants that task executed. E0 is necessary but not evidence of E1.

### E0-A: Read-only capability and dependency audit (FIRST)
- Inspect the actual local checkout and KinDER Bilevel TAMP code path: goal/task specification, object-level state sources, input interfaces, planning, execution, success criteria, and artifacts.
- Inspect previous PrplLab3D / Shelf3D integration and recorded failures without assuming older code audit still describes current checkout.
- Identify which state is simulator-privileged, which may be reconstructed from wrist/base camera, and which represents human intent that cameras cannot directly provide.
- Deliver a reproducible readiness report with repository branches/SHAs, commands attempted or not attempted, dependencies, observed blockers and the minimal runnable slice.

### E0-B: Physically grounded smoke test (after explicit bounded go)
- Attempt the smallest supported Shelf3D pick/place task using existing planner and known/privileged state, ideally in the proposed PrplLab3D setting if readily feasible.
- Capture actual rollout/logs and exact success/failure diagnostics. Never silently change environment success conditions to show success.
- If blocked by missing server access or broken dependencies, show exact diagnostic evidence; do not spend the whole weekend rebuilding unrelated infrastructure.

### E0-C: Partial-view feasibility spike (conditional stretch)
- Inspect actual wrist/base camera observations; characterize visibility and object/surface reconstruction errors.
- Evaluate feasibility of base rotation by pi and TiPToP perception integration; test model/input/output compatibility before promising a complete map.
- Treat "remove object-centric assumption" as **remove privileged object-centric input**, not a ban on internal object-centric planning representations.
- Do NOT replace the TAMP solver until evidence identifies it as the actual bottleneck.

### E1: Two candidate human-model interfaces (DESIGN ONLY this week)
**A. External Human Activity Layer (preferred near-term hypothesis):** a resident event/intent/access model outside KinDER, synchronized through object state/events with the KinDER robot world. Fast route to decision experiments; human motion and costs remain synthetic proxies.
**B. Embodied Human Agent:** a physical human avatar/scripted controller operating in the shared scene, eventually enabling reachability, movement and interruption measures. More realistic but substantially larger modeling/validation burden.
Neither proposal grants a legal Homeostasis policy access to the hidden resident intentions or private PARKED/RELEASED labels. Physical TAMP may receive an explicitly selected task goal without being credited with having inferred user preference.

**D3 acceptance:** a defensible evidence-backed answer to "what actually runs?", "what world information does the baseline cheat with?", "what is the next smallest perception/TAMP improvement?" and "how will human intent enter the system without leaking an oracle?". One actual rollout is valuable if feasible, not required for an honest diagnostic.

## 5. Critical path: Friday through Monday

| Date | Research (Ruby + Chat) | Work / Claude Code (subject to approved specs) | Evidence by the end |
|---|---|---|---|
| **Fri Nov 6** | Choose primary scenario provisionally; freeze writing outline, evaluation questions, and Monday narrative | E0-A **read-only** KinDER/TAMP capability audit; check checkout, server and PrplLab3D status | D1 outline + capability/readiness report |
| **Sat Nov 7** | D1 v0.1 writing; formalize D2 protocol, candidate AHE accounting and counterexamples | After explicit approval: minimal Shelf3D planner smoke test, log obstacles | Reviewable note + actual run evidence or honest blocker |
| **Sun Nov 8** | Run/review bounded D2 experiment if approved; test counterfactual validity and parameter sensitivity; prepare trace/GIF/figure | Preserve E0-B outputs, assess cameras / visibility as time permits; avoid solver replacement | Labeled visual + evidence receipt + engineering findings |
| **Mon Nov 9** | Scientific claims freeze; assemble ~6 core slides and backup; record open questions for Tom/Yixuan | No new major implementation; verify code and artifact provenance | Slides + Writing + reproducibility references |

### Dependencies
- D1 defines what is beneficial and the validity criteria for D2.
- D2 tests behavior/decision consequence independent of complete KinDER deployment.
- D3 proceeds in parallel but must be explicitly tied back to D1's human-centered scenario.
- D3's task execution is **not** a substitute for D2's human outcome validity or for future preference learning.

## 6. Stop/Go presentation tiers

| Tier | What can truthfully be shown Monday | Status |
|---|---|---|
| **Minimum** | Complete writing, a coherent human scenario, pre-specified evaluation design, actual KinDER/TAMP capability audit | Acceptable **research design + readiness**, not empirical validation |
| **Good (target)** | Minimum + a validated human-intervention counterfactual + a real Shelf3D planning/execution trace or well-documented failure | Target |
| **Strong** | Good + reproducible comparison figure/GIF + actual manipulation rollout with logs | Aspirational |
| **Stretch** | Camera-only / partial-view scene reconstruction and controlled comparison against privileged-state TAMP | Not a required Monday deliverable |

**Stop conditions:** unverifiable human cost semantics; leaked latent intent into deployable inputs; misleading simulator realism; unbounded integration debugging; missing code/output provenance; results without matched counterfactual control. Downgrade the claim or tier rather than improvising evidence.

## 7. Live scientific decisions NOT YET APPROVED

1. **Scenario choice:** Kitchen vs Entryway, or another more compelling activity that captures resident benefit without confounded task generation.
2. **Evaluation:** Can human effort serve as the primary outcome, and under what conditions? Is preference acceptance a constraint, co-objective, or separate human-rated outcome? Do not prematurely introduce a weighted scalar.
3. **Human model:** External symbolic human activity layer vs embodied actor; what evidence would discriminate whether embodiment changes conclusions?
4. **D2 validity:** What public signals could ever identify resident intention? If not identifiable, when should a safe WAIT or a human query be favored?
5. **D3 scope:** Which existing KinDER tasks, representation and cameras are directly reusable, and what minimum engineering experiment actually informs Homeostasis?

**Provisional recommendation:** Kitchen scenario, a transparent human-action accounting model, and external human activity layer for the first test, while E0 independently diagnoses feasible KinDER/TAMP execution. This is **a proposal, not an approved architecture, metric, experiment, or final research direction**.

## 8. Operational handoff and ownership

1. This plan is directly authorized as a **weekly plan artifact**, not as permission to edit code, run paid APIs, launch heavy experiments or finalize scientific choices.
2. Chat writes this file; Work remains the only maintainer of CONTEXT/STATE.md, CONTEXT/TIMELINE.md, CONTEXT/DECISIONS.md, and the weekly README, according to WORKFLOW.md §§2, 4-G and 5.
3. Before Work runs /start or /end: check git status, protect uncommitted work, then pull fast-forward if safe; read this plan and current canonical context. Do not lose local edits. Avoid broad git add -A staging unless reviewed.
4. The next /end should **only** add a short README pointer to this plan if useful, plus any actually verified progress. STATE only if current evidence or approved status materially changes. TIMELINE at week closure. DECISIONS only for Ruby's specific approved research/architecture decisions.
5. Proposed folder rename, if Ruby wishes: weeks/W07_2026-11-09_from-tidying-to-helping (Work handles rename and path cross-references when appropriate; current folder remains W07_2026-11-09_TBD until then).
6. The "DIRECTIONS" file mentioned conversationally has not yet been located among verified canonical paths. Do not create or overwrite a guessed path; identify its precise location and file purpose first.
7. Engineering tasks must receive bounded English /spec documents and Ruby's explicit go as required by SOP. Every execution needs an evidence receipt before scientific interpretation.
8. On handoff, do not simply mark all plan items DONE. Report completed, blocked, untested, and awaiting approval separately.

## 9. Primary repository pointers

- SOP: CONTEXT/WORKFLOW.md
- Current state: CONTEXT/STATE.md
- W07 Slack primary source: weeks/W07_2026-11-09_TBD/meeting/Discussions_this_week_in_Slack.md
- W06 Greg meeting primary transcript: weeks/W06_2026-11-02_collaboration-presentation/meeting/2026-11-02_meeting.txt
- Current simplified formulation: weeks/W06_2026-11-02_collaboration-presentation/docs/A4_Homeostasis_Simplified_Problem_Formulation_Oct31.md
- Exp W evidence: weeks/W06_2026-11-02_collaboration-presentation/experiments/Experiment W/WHEN_SUFFICIENCY_REPORT.md and RESULT_TABLES.md
- W06 frozen claims: weeks/W06_2026-11-02_collaboration-presentation/docs/Homeostasis_Nov2_Slide_Claims_FROZEN.md
- This week's README: weeks/W07_2026-11-09_TBD/README.md

**Bottom line:** D1 scientific direction -> D2 discriminating evidence -> D3 independently grounded physical capabilities -> one evidence-honest Monday discussion. Keep engineering in service of the science.
