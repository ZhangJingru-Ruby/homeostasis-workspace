Homeostasis at Home: research audit (read-only)

Nothing was executed, imported, installed or modified. Everything below comes from reading files, git metadata and existing outputs/. Anything that needs a run is marked requires runtime verification.

Evidence tags: [VERIFIED] means read in source or artifacts. [INFERRED] is my interpretation. [UNKNOWN] can't be settled statically. Paths are relative to homeostasis-at-home/.

---

SECTION 1: EXECUTIVE SUMMARY

Repository state [VERIFIED].
- Branch vlm-activity-generation, HEAD a24f6b5 (G6B), 25 commits.
- Working tree: 2 modified test files (tests/activities/test_open_generation_runner.py, test_open_generation_vlm.py), adding --routine-conformity CLI tests.
- Tracked stray files: *.orig in src/, tests/ and scripts/.
- 544 test functions (static count; none run). outputs/ is gitignored, 98 MB.

The repo contains two disjoint research systems with no bridge.
- Branch P, the preference branch (core, memory, preferences, regulation, pipeline, simulation, evaluation, integrations/toy, kinder/prpl3d.py).
  - It learns where a household keeps objects, from i.i.d. passive observations. It then makes one corrective intervention.
  - The hidden truth is a per-(object, context) preferred region or Gaussian.
- Branch W, the activity/world branch (world, activities, kinder/{grounding,surfaces,affordances}).
  - It builds symbolic placement worlds. Activity timelines are LLM/VLM-generated or templated, compiled to MoveEvents and rendered in PrplLab3D.
  - It has activity lifecycle labels and a paired "interrupted vs completed reading" construction.
  - It has no robot, no observation, no preference, no intervention and no metric about any of those.
- Architecture tests deliberately forbid any import between the two truth sides (tests/architecture/test_dependency_rules.py:254-275). No script imports both families (grep returned empty). docs/activity_world_v0.md:84-86,221 lists the world→Observation projector as "not designed here".

The problem as implemented:
- Branch P defines "learn a household-specific resting location from noisy passive samples, then restore one displaced object". There is no time, no human and no activity.
- Branch W defines "generate plausible activity timelines over a symbolic placement world". Nothing in it acts, observes or scores.
- The Homeostasis problem (when and whether to intervene, given ongoing activities) is not implemented anywhere. It exists only as the motivating narrative.

Strongest foundations:
- Clean ground-truth/learner import boundaries, enforced by tests.
- Reproducibility discipline: seeds as recorded fields, a held-out stream with separate seeds, generation manifests with prompt/image hashes and git commit.
- A strict, deterministic validator for LLM-generated plans, with the physical language constrained to ON/INSIDE.
- A working paired-scenario builder for the reading case (paired_generation.py).
- Interface Protocols that are backend-agnostic.

Most important unresolved issues (detail in §6):
1. There is no environment: no clock, no human state, no observation generator from the world, and no robot-action transition on the world.
2. The Branch P method interface is a single-shot PreferenceModel→RegulationPolicy pipeline. It is not a method-agnostic interface.
3. The only evaluator scores final-state placement against a hidden preference. It cannot see unnecessary or disruptive intervention.
4. Branch P bakes in frequently observed == preferred. Branch W produces exactly the residue that breaks it.
5. The VLM-generated activities are n=1 per condition and mostly end in explicit cleanup. They have not been validated.

Verified findings are the file/line claims below. Everything in "interpretation" language is [INFERRED].

---

SECTION 2: CODEBASE ARCHITECTURE

Component: World representation (symbolic)
Files / main symbols: world/state.py: WorldState, Entity, ObjectPlacement, PlacementRelation{ON,INSIDE}
Status: IMPLEMENTED
Evidence: state.py:92-178. Movables have exactly one placement and anchors must be fixtures. No movable-container
anchors, no open/closed state, no human, no robot entity.
────────────────────────────────────────
Component: World representation (preference side)
Files / main symbols: core/types.py: ObjectState(region, position), HouseholdState, Context(time_of_day)
Status: IMPLEMENTED
Evidence: types.py:40-100. Context has only time_of_day, which is a label, not a clock (:61-75).
────────────────────────────────────────
Component: Placement / spatial relations
Files / main symbols: Branch W: ON/INSIDE. Branch P: region string + optional (x,y)
Status: IMPLEMENTED (two incompatible vocabularies)
Evidence: docs/activity_world_v0.md:112-114 bans Region from world.
────────────────────────────────────────
Component: Human activity generation
Files / main symbols: activities/library.py (3 hand templates), dataset_pool.py (deterministic BEHAVIOR/HD-EPIC
records), generation_vlm.py (G2/G3), open_generation_vlm.py (G6B)
Status: IMPLEMENTED, VLM path live-run
Evidence: Details in §4.2.
────────────────────────────────────────
Component: Activity state/timeline
Files / main symbols: open_generation.py:36,264-299 (PHASES, lifecycle FSM); generation.py episode steps
Status: PARTIALLY IMPLEMENTED
Evidence: Lifecycle is validated as a label sequence only. It never gates physical effects, and the world holds no
activity state.
────────────────────────────────────────
Component: Physical state transitions
Files / main symbols: world/events.py:219-248 apply_event; activities/templates.py:526-587 bind
Status: IMPLEMENTED
Evidence: MoveEvent is the only event. Activities and the open-plan compiler are the only producers.
────────────────────────────────────────
Component: Observation generation
Files / main symbols: Branch P: simulation/dynamics.py:139-169, contextual_spatial.py:156-185, ToyHousehold.observe
(toy/household.py:277), KinderSceneProvider.observe (prpl3d.py:~185)
Status: IMPLEMENTED for P; NOT FOUND for W
Evidence: No world→Observation projector exists (grep + docs).
────────────────────────────────────────
Component: Observation history
Files / main symbols: memory/history.py ObservationHistory
Status: IMPLEMENTED
Evidence: Append-only, no timestamps beyond step/day.
────────────────────────────────────────
Component: Preference learning
Files / main symbols: preferences/{frequency,contextual_frequency,contextual_windowed_frequency,contextual_decayed_frequency,contextual_gaussian_spatial}.py
Status: IMPLEMENTED, standalone (via PreferenceModel protocol)
Evidence: All are counting/Gaussian baselines.
────────────────────────────────────────
Component: Activity awareness
Files / main symbols:
Status: NOT FOUND
Evidence: No release/claimed/in-use estimator, no activity classifier (grep for claim/release/in_use only hits
unrelated text). The only "phase" logic is the post-hoc labeller in paired_generation.py:163-191 and
routine_probe.py:374-443.
────────────────────────────────────────
Component: Intervention decision-making
Files / main symbols: regulation/mismatch.py, regulation/tolerance.py
Status: IMPLEMENTED (minimal)
Evidence: Mismatch policy and 95% Mahalanobis tolerance policy. Neither has a time, wait or cost notion.
────────────────────────────────────────
Component: Robot action execution
Files / main symbols: ToyHousehold.execute (toy/household.py:282-302, always succeeds); KinderTeleportExecutor
(prpl3d.py, teleport)
Status: IMPLEMENTED (teleport only)
Evidence: No manipulation, no failure model beyond unknown object/region.
────────────────────────────────────────
Component: Simulation / episode mgmt
Files / main symbols: pipeline/loop.py:40-78 run_closed_loop; activities/sequence.py ActivitySequence
Status: IMPLEMENTED / separate
Evidence: See §10.
────────────────────────────────────────
Component: Evaluation / metrics
Files / main symbols: evaluation/ground_truth.py, contextual_adaptation.py, contextual_tolerance.py; Branch W:
scripts/run_activity_benchmark.py, paired_generation.validate_pair
Status: IMPLEMENTED for P and for W generation checks
Evidence: See §6.
────────────────────────────────────────
Component: Docs
Files / main symbols: docs/architecture.md, activity_world_v0.md (normative), experiments.md (run log),
activity_pool_*.md
Status: present
Evidence: configs/mvp.yaml is read by nothing (README, last paragraph before "Layout"). configs/experiments/ holds
only a README.
────────────────────────────────────────
Component: Backends
Files / main symbols: Kinder PrplLab3D (optional, allow_state_access=True oracle state; prpl3d.py:~100)
Status:
Evidence: The Kinder-side can/bowl/book meshes are not state objects, so Branch P uses a single cube
(kinder/__init__.py:40-60).

CLI entry points are in scripts/ (run_mvp.py, run_contextual_*, run_multi_household_*, run_open_generation.py, run_paired_generation.py, run_activity_benchmark.py, and others). I counted none that call a policy against the activity world.

---

SECTION 3: RECONSTRUCTED PROBLEM SETTING

3.1 Environment and state

Branch P [VERIFIED].
- State is HouseholdState: objects with a region string and an optional (x,y), plus a Context. It is fully observable and noiseless: ToyHousehold.observe ("oracle perception", toy/household.py:277-280), and Kinder oracle state.
- Placements are discrete regions (counter/table), with optional continuous (x,y) within the region (Probe B1).
- Transitions are by fiat only: ToyHousehold.execute writes the new region, and the object keeps its old (x,y) if the intent has none (:293-301). There are no physical constraints, no capacity, and no manipulation failure.
- Time is a day or step index. Contexts are the labels "morning"/"evening", which nothing parses (types.py:68-72).

Branch W [VERIFIED].
- State is WorldState (entities + one ON/INSIDE fixture placement per movable).
- Legal transitions are MoveEvents validated by constructor invariants. The open-plan path also checks an injected affordance catalog and fixture capacity (open_generation.py:399-407,484-501).
- Placement is discrete and relational; geometry exists only below the grounder.
- The "table is cluttered, so the next activity's precondition fails" coupling is real (sequence.py:303-315).

3.2 Hidden information

┌────────────────────────────┬──────────────────────────────────────────────────────┬───────────────────────────┐
│            Item            │                    Where it lives                    │   Exposed to a method?    │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│ True preference (per       │ simulation/household_profile.py:22-83                │ No, by import rule.       │
│ object, context)           │ HouseholdProfile; evaluation/ground_truth.py         │ Reaches the learner only  │
│                            │ HiddenPreference                                     │ as sampled observations.  │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│ Preference drift schedule  │ simulation/contextual_nonstationary.py               │ No                        │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│                            │ Branch P: provider returns all of it (so it is also  │ Branch P: yes, by design  │
│ True physical state        │ the observation). Branch W: WorldState               │ (oracle). Branch W: no    │
│                            │                                                      │ interface exists          │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│ True activity phase        │ Branch W: only in the episode/plan JSON              │ No consumer exists, so    │
│                            │ (OpenTimelineStep.phase)                             │ exposure is undefined     │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│ Future activity plan       │ Whole plan exists up front                           │ No consumer, so undefined │
├────────────────────────────┼──────────────────────────────────────────────────────┼───────────────────────────┤
│ Object claimed/released,   │                                                      │                           │
│ intended targets,          │ NOT FOUND                                            │ n/a                       │
│ safe-to-intervene          │                                                      │                           │
└────────────────────────────┴──────────────────────────────────────────────────────┴───────────────────────────┘

3.3 Actions and method interface

PlacementIntent(object_id, target_region[, target_position]), or None for no action (core/types.py:104-118, regulation/mismatch.py:120-124). Doing nothing is legal. The executor returns a bool, and run_closed_loop records it in LoopResult.executed but never feeds it to the method. Detail in §5.

3.4 Learning/evaluation protocol

Branch P: train on a passive observation stream, then run one observe→predict→decide→execute→observe pass, then score alignment (pipeline/loop.py:55-78). Online protocol for drift: run_contextual_adaptation (update, predict, then reveal truth). Nothing is defined for Branch W beyond generation validity.

3.5 Existing metrics

Listed in §6.

Unresolved elements (not specified by the code): the episode horizon, the unit of time, what ends an episode, what a "decision step" is, any train/test household split, and the mapping from WorldState to Observation.

---

SECTION 4: PROBLEM VS. APPROACH

4.1–4.4 Detailed answers

4.2 Human behavior and time.
- Generation modes:
  - Hand-written templates with a stochastic residual outcome (library.py:31-44; for example READ_BOOK is LEAVE 0.7 / RETURN 0.3). The file says these probabilities are "experiment defaults, not research claims."
  - Dataset-backed single-move records: one DONE outcome of probability 1, which is "a modeling configuration, not a frequency" (dataset_pool.py:1-15).
  - VLM/LLM generation of an activity_episode.v1 over template ids (generation_vlm.py).
  - Open-ended generation of open_activity_plan.v1, with free labels and timings plus constrained ON/INSIDE effects (open_generation_vlm.py).
- Modalities sent: text (symbolic scene JSON plus legal destinations) and one rendered PNG (open_generation_vlm.py:326-330). The prompt also carries seed, time_of_day, horizon_min, and optional free-form household_profile/user_profile/routine_conformity. No script supplies the profile mappings (grep).
- Validation: strict-schema parse, lifecycle FSM, monotone time, affordance and capacity checks, and canonical replay through bind/apply_event. Up to 3 attempts, with the validator error fed back in (:325-380, _correction_prompt).
- Grounding into physics: MoveEvents only. Lifecycle is not a world state.
- Lifecycle: validated sequence over start|suspend|resume|complete. Every activity must be complete by the end (open_generation.py:293-299), so unfinished or abandoned activities are unrepresentable.
- Object↔activity association: implicit. PhysicalEffect.at_step_id ties a move to a timeline step. There is no "object is in use by activity X" relation.
- Human presence/location: NOT FOUND. library.py:6-9 says "no agent."
- Time: t_rel_min is "metadata, not a simulator clock" (generation_vlm.py prompt text; sequence.py:257 "There is no clock here"). Events are ordered by list position. Durations are model-chosen and fixed up front.
- Can human behavior respond to the robot? No. The plan is compiled before any decision and nothing consumes robot actions.
- Can an activity be ongoing without the object snapping back? Yes in principle (e.g., the g6e 0.9 run leaves book_01 on the table at the end). But "ongoing" is not a world state, only a timeline interval between start and complete.
- Verdict: Branch W is a fixed-trace replay (A). Branch P is a one-shot learn-then-act episode (not sequential). There is no hybrid; the two are not connected.

4.3 Preferences.
- Representation: HouseholdProfile.preferences: Mapping[(object, Context), Region] (household_profile.py:34), or SpatialPreference (mean+covariance) per (object, context) in contextual_spatial.py.
- Stationarity: both stationary profiles and piecewise-constant schedules exist (contextual_nonstationary.py).
- Granularity: per object id. category_of exists but nothing in the learners uses it. Conditioning is on time_of_day only (no resident or activity).
- Households differ for the same object: yes, deliberately (Phase 3B/3C opposite routines; docs/experiments.md:255,341).
- Conflict with common sense: possible by construction, since profiles are arbitrary.
- Acceptable placement: region equality with the hidden region (ground_truth.py:234-249), or the 95% chi-squared ellipse (Probe B1).
- The assumption, stated precisely [VERIFIED].
  - simulation/dynamics.py:118-136,183: each observation puts the object at the preferred region with probability p_preferred (default 0.8; 0.7 in the toy config), else uniformly elsewhere.
  - The learners return the modal observed region (preferences/frequency.py:365-391).
  - Spatial: observations are literal draws from the preference Gaussian (contextual_spatial.py:156-185; the file says "the variation is the preference").
  - So frequently observed == preferred holds by construction in the generator, and a count-based learner is near-Bayes-optimal in that world.
  - Implied setting: the household is observed at rest, i.i.d. across days, with deviations being symmetric noise. No temporary use, no residue, no displacement by activities.
  - Limit: it can't express "the book is on the table because someone is reading", which is the project's central scenario. Not a bug, but it is a different problem from the Branch W one.

4.4 Observation/hidden-state provenance. Branch P's observations carry only object states and Context. The preference never enters an Observation (dynamics.py:84-92). I found no claimed/released, intended-target, future-reuse or safe-to-intervene field anywhere. Two things look suspicious but aren't leaks:
- step/day on Observation are just counters.
- GenerationUserProfile.intervention_tolerance exists (generation.py:214) but is always None in every call site (paired_generation.py:65,79, routine_probe.py:54,60). It is generation-side conditioning that nothing reads.

Branch W has no observation channel, so leakage can't be assessed beyond generation: the VLM sees the world and a scalar, not preferences.

4.5 Classification table

┌─────────────────────────────────────────┬─────────────────────┬────────────────────────────────────────────────┐
│                 Element                 │        Class        │                      Why                       │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ WorldState, MoveEvent, placements       │ B concrete          │ Concrete vocabulary (ON/INSIDE, fixtures)      │
│                                         │ simulator           │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Household-specific hidden preference    │ A/B problem         │ Hidden variable of the environment; but its    │
│ per (object, context)                   │                     │ sampling model is B                            │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ p_preferred noise / Gaussian draw       │ B, and an unflagged │ See 4.3                                        │
│ ("observed ≈ preferred")                │  modelling choice   │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Activity lifecycle                      │ B (labels), E for   │ Only the timeline stores it; no world effect   │
│ start/suspend/resume/complete           │ any use as a state  │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Hidden "object needed by resident"      │ missing             │ Never modelled. If added it would be an A/B    │
│                                         │                     │ modelling choice, not a method commitment      │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Release probability /                   │ C                   │ Absent from code; must not become a mandatory  │
│ activity-awareness probability          │                     │ interface                                      │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ RegulationPolicy, tolerance threshold,  │                     │ Method parameters. SpatialTolerancePolicy      │
│ 95% chi-squared                         │ C                   │ hardcodes the first violation                  │
│                                         │                     │ (tolerance.py:175-186)                         │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ PreferenceModel protocol                │ E                   │ A learner-shaped slot is baked into the shared │
│                                         │                     │  loop (§5)                                     │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ run_closed_loop                         │ E                   │ Evaluation harness, but fixed to               │
│                                         │                     │ model→predictions→policy (loop.py:59-67)       │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ routine_conformity /                    │ E                   │ Generation-conditioning knobs named after a    │
│ intervention_tolerance                  │                     │ method concept; the second is unused           │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│                                         │ B with an           │                                                │
│ VLM-generated behavior                  │ unvalidated realism │ open_generation_vlm.py                         │
│                                         │  assumption         │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ preference_alignment, adaptation        │ D                   │                                                │
│ metrics, tolerance acceptance/detection │                     │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Paired snapshot validation              │ D (scenario         │ paired_generation.validate_pair                │
│                                         │ construction)       │                                                │
├─────────────────────────────────────────┼─────────────────────┼────────────────────────────────────────────────┤
│ Kinder oracle provider / teleport       │ B                   │ allow_state_access=True                        │
└─────────────────────────────────────────┴─────────────────────┴────────────────────────────────────────────────┘

Problematic coupling:
1. run_closed_loop hardwires the learner/policy decomposition (§5).
2. ToleranceVerdict/SpatialTolerancePolicy/score_tolerance bake a Gaussian-tolerance method into types in core and the evaluator. This is fine for a probe, not for a problem definition.
3. The Context docstring anticipates adding "activity" as a conditioning axis (types.py:64-66). If done naively, that would hand the activity label to the learner.

---

SECTION 5: METHOD INTERFACE

What a method receives [VERIFIED, pipeline/loop.py]. A batch of passive training Observations (model.update, :56-57), then one Observation of the test household. The model gets predict(object_id, context) (no history access beyond what it kept). The policy gets (observation, predictions) only.

┌───────────────────────┬────────────────────────────────────────────────────────────────────────────────────────┐
│        Aspect         │                                        Finding                                         │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Memory                │ Model-internal (ObservationHistory is the repo's convention)                           │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Training phase        │ Explicit and separate: update all, then act once                                       │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Online learning       │ Not in the loop. run_contextual_adaptation does update→predict→reveal, but only for    │
│ during eval           │ prediction scoring, not actions                                                        │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Reset/init            │ None defined; households are separate model instances (README: "which is the point")   │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Action space          │ PlacementIntent | None, one intent per pass                                            │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Do-nothing legal      │ Yes                                                                                    │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Validated by env      │ Only "object/region exists". Teleport succeeds otherwise                               │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Failure handling      │ Returns False; the method never sees it                                                │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Decision timing       │ Exactly one decision per run                                                           │
├───────────────────────┼────────────────────────────────────────────────────────────────────────────────────────┤
│ Sees outcomes         │ No (final is returned to the caller, not the method)                                   │
└───────────────────────┴────────────────────────────────────────────────────────────────────────────────────────┘

Substitutability.

┌────────────────┬──────────────────┬────────────────────────────────────────────────────────────────────────────┐
│     Method     │      Status      │                                    Why                                     │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│ No-op          │ SUPPORTED NOW    │ A policy returning None satisfies RegulationPolicy                         │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│ Random         │ SUPPORTED WITH   │ It would need to ignore predictions and pull object/region lists out of    │
│ rearrangement  │ ADAPTER          │ Observation; fine. But it sits behind a model that must exist, even a stub │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│ Simple         │ SUPPORTED WITH   │ Same; "tidy to a fixed convention" also needs a region list                │
│ heuristic      │ ADAPTER          │                                                                            │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│                │ SUPPORTED WITH   │ Observation is a plain dataclass tree and would serialize easily. But a    │
│ General LLM    │ ADAPTER, with    │ monolithic agent must be forced into a fake PreferenceModel plus           │
│ agent          │ caveats          │ RegulationPolicy or bypass run_closed_loop. It would also face one         │
│                │                  │ decision, no history API, and no token accounting in Branch P              │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│                │ REQUIRES         │ Truth lives in HiddenPreference/profile objects held by the script.        │
│ Oracle         │ ENVIRONMENT      │ Architecture tests forbid learner packages importing them, so an oracle    │
│                │ CHANGES          │ must be a script-side object. There is no hidden activity state exposed to │
│                │                  │  even a privileged baseline                                                │
├────────────────┼──────────────────┼────────────────────────────────────────────────────────────────────────────┤
│ Existing       │ SUPPORTED NOW    │                                                                            │
│ method         │ (preference part │ No activity-aware component exists to integrate                            │
│                │  only)           │                                                                            │
└────────────────┴──────────────────┴────────────────────────────────────────────────────────────────────────────┘

For the activity world, every row is REQUIRES ENVIRONMENT CHANGES: there is no observe/act interface at all.

---

SECTION 6: EVALUATION PROTOCOL, METRICS, SCIENTIFIC RISKS

6.1 Protocol facts [VERIFIED unless noted]

- Episode (P): one run_closed_loop call. Horizon: one action. Time unit: day/step index.
- Learning then evaluation: all training precedes the single evaluation; observations and actions are not interleaved.
- Aggregation: per script. Sweeps use 50 seeds (A1, B1).
- Splits:
  - Probe B1 has a held-out stream with separate seeds (contextual_spatial.py:187-203, HELD_OUT_SEED_OFFSET = 100_000 in run_contextual_tolerance_sweep.py:79).
  - No household train/test split exists. Households are hand-specified (A/B), not sampled.
  - Generated activity sequences are not reused across splits, because no splits exist.
- Same instance for all methods: seeded configs would allow it, but there is no multi-method runner.
- Config files: configs/mvp.yaml is unread; parameters live in dataclasses and CLI flags.

6.2 Metric inventory (only what exists)

Metric: preference_alignment rate/success
Location: evaluation/ground_truth.py:234-249
Meaning: Fraction of keyed objects in the true region in the final state
Level: Episode, final snapshot
Rewards: Ending aligned
Not penalized: Excess moves; interrupting; what happened before the snapshot; objects not keyed
────────────────────────────────────────
Metric: Adaptation records: correct/incorrect/abstain, pre-shift stability, delay, post-shift
(evaluation/contextual_adaptation.py)
Location:
Meaning: Preference-prediction quality over days
Level: Day-level
Rewards: Tracking a shift
Not penalized: Not an action metric
────────────────────────────────────────
Metric: Tolerance acceptance / detection (contextual_tolerance.py)
Location:
Meaning: % in-distribution states accepted / OOD states rejected
Level: Aggregate over draws
Rewards: Right-sized boundary
Not penalized: Not a closed-loop outcome
────────────────────────────────────────
Metric: Branch W benchmark checks (run_activity_benchmark.py)
Location:
Meaning: Whether a template compiles, replays, and grounds geometrically
Level: Per record
Rewards: Representability
Not penalized: It measures the simulator/pool, not behavior
────────────────────────────────────────
Metric: validate_pair checks
Location: paired_generation.py:194-301
Meaning: Matched book placement + differing lifecycle phase
Level: Per pair
Rewards: A well-formed pair
Not penalized: No policy involved
────────────────────────────────────────
Metric: analyze_episode classification
Location: routine_probe.py:374-443
Meaning: Post-hoc label interrupted_then_resumed/completed_then_coffee/other
Level: Per episode
Rewards: n/a
Not penalized: Explicitly "analysis_only", causal_claim: False

Absent metrics: unnecessary interventions (only the tolerance acceptance rate is a proxy), activity interruption, time in undesirable state, delay, rearrangement count, action cost, wall-clock, token cost for the method (tokens are logged only for generation, manifest.token_metadata).

Gameability.
- Never act: scores 0 in the toy scenarios, but only because the test household is constructed to start misplaced (ToyHouseholdConfig.initial_region != preferred_region, toy/household.py:320). A start-aligned scenario would reward no-op. [VERIFIED for default config; other scripts not each checked.]
- Excessive moves: not penalized (final-state only).
- Fixed convention: defeated only because Phase 3B/3C use two households with opposite routines. With a single household a hard-coded rule wins.
- Privileged info: nothing prevents it at evaluation time, because there is no method-facing observation contract for the activity world.
- Waiting for the snapshot or letting activities tidy up: undefined, since there is no timeline-coupled evaluation.
- The evaluator cannot currently distinguish helpful personalization from disruptive rearrangement.

6.3 Prioritised risks

P0: prevents a coherent or fair problem definition

- P0-1. No environment links the two halves.
  - Finding: no clock, no activity state in the world, no observation projector, and no way for a robot action to enter the activity trajectory.
  - Evidence: activity_world_v0.md:84-86,221, sequence.py:257, the empty bridge grep, paired_generation.py:1-5 ("adds no simulator transition ... or intervention decision").
  - Why it matters: the activity-awareness question can't be stated as an evaluation, only as a generated snapshot.
  - Uncertain: whether the projector should include noise, history windowing, or object-level occupancy.
  - Direction: decide the observation contract first (§9 Q1), then write only the projector.
- P0-2. Intervention consequence is not defined.
  - Finding: no notion of an incorrect or disruptive intervention anywhere; alignment is final-state.
  - Evidence: §6.2.
  - Why it matters: "helpful vs. disruptive" is the project's thesis and has no operationalization.
  - Uncertain: whether disruption is "object needed within Δt", "resident reaches for the object and it's gone", or something else.
  - Direction: a research decision (§9 Q3), then the smallest hidden "needed" variable.

P1: prevents meaningful experimental comparison

- P1-1. Method interface is one specific decomposition and single-shot. pipeline/loop.py:40-78. No history API, no outcome feedback, no sequential decisions. Direction: a thin Method seam (reset, observe, act) next to the existing Protocols, with run_closed_loop as one adapter. Don't touch the learners.
- P1-2. Personalization not shown to be necessary.
  - Finding: nothing tests whether a generic heuristic suffices.
  - Evidence: only two hand-written households with opposite routines (Phase 3B/3C); no sampled household distribution.
  - Why it matters: "personalization helps" can't be distinguished from "this toy has two arbitrary opposite conventions".
  - Uncertain: the right generating distribution of households.
  - Direction: a "common-convention" baseline on the existing two households is a cheap probe.
- P1-3. observed ≈ preferred builds in the answer. See 4.3. In this generator a modal count is nearly optimal, so Branch P's comparisons among counting models measure sample efficiency under that noise model, not the Homeostasis problem.
- P1-4. Nothing at the scoring level for oracle vs baselines. No multi-method runner or common instance set. The oracle's headroom is uncheckable until P0-2 is settled.

P2: important but not blocking
- P2-1. Generated-activity quality is unvalidated.
  - Evidence: five live runs, all gpt-5.6-luna, seed 42, 90 min, n=1 per condition. Three of five end with the scene fully tidied ("Put the book and mug back", "...away"). The two conformity runs: 0.9 left the book on the table at the end; 0.3 used only the book. The 0.9 run was produced at commit 3c26e98, the 0.3 run at a24f6b5.
  - Why it matters: the generated residue is the only source of "useful to intervene" states, and the default behavior is to clean up. Differences between conformity conditions are single samples (the code itself says "does not establish that routine_conformity caused it," routine_probe.py:452-455).
  - Uncertain: diversity at n>1, across models and seeds.
- P2-2. Pair construction selects the seed post hoc. select_case_b_seed (paired_generation.py:91-149) scans seeds until the sampled outcome is LEAVE. This is reasonable engineering, but it means "Case B" is conditioned on the outcome needed for the matched-placement property. Document it as such.
- P2-3. Hygiene that affects reproducibility: tracked *.orig files; configs/mvp.yaml unread (no config-driven runs, contrary to docs/experiments.md:8-9); uncommitted test edits. HEAD's version of test_open_generation_runner.py appears to have a misplaced assert (the diff moves it into fake_generate) [INFERRED from the diff; requires runtime verification].
- P2-4. Seed semantics for LLM generation. seed is placed in the prompt (open_generation_vlm.py:191), and bypass_cache=live (:331). A seed therefore does not make live generation reproducible; the artifact bundle (prompt.txt, response_raw.txt, hashes) does.

---

SECTION 7 (tied to the framework): TOM SILVER RECIPE READINESS

Step: Problem Setting (Article 1)
Existing support: Protocols for scene/model/policy/executor; episodes that run
Missing: Problem/Method/run→Metrics abstraction; problem class not specified; performance measure not about
interventions
Status: Not ready (P0)
────────────────────────────────────────
Step: 1. Minimal concrete problem
Existing support: Branch P has household-specific preferences, contexts, drift (A1). Branch W has paired reading cases
Missing: Together they lack: temporal consequences of human activity inside an evaluated episode; uncertainty relevant
to intervention; a real wait-vs-act choice (one action, one pass); cost of wrong intervention
Status: Missing essential features
────────────────────────────────────────
Step: 2. Stupid baselines
Existing support: No-op trivially possible; random/fixed-rule with an adapter
Missing: A metric that would show no-op or random is bad in a start-aligned or in-use scenario; the only visible
reason is the construction of a start-misplaced test
Status: Partial; metrics would not reveal why they fail
────────────────────────────────────────
Step: 2.5 Pure agent
Existing support: Observation is serializable; prpl_llm_utils already used for generation with caching, hashing, and
token metadata
Missing: An agent-facing observation/action contract; history/demo context; reset; per-call cost accounting in the
evaluation path
Status: Needs interface; a fair agent would get: symbolic observations + action list + the training history; must not
get hidden preferences, activity phases, or the future timeline (all currently held only in generation artifacts)
────────────────────────────────────────
Step: 3. Oracle
Existing support: HiddenPreference/profile (preferences); ActivitySequence + plan JSON (true phases, future moves);
full WorldState
Missing: Not accessible by design to learner packages; no oracle policy and no evaluator that rewards it differently
from a simple baseline. "Oracle = optimal" can't be assumed: with only final-state alignment, an oracle that moves
objects mid-activity may score the same as one that waits
Status: Not ready
────────────────────────────────────────
Step: 4. Sophisticated methods
Existing support: Standalone & reusable: all five preferences/* models, ObservationHistory, SpatialTolerancePolicy.
Tightly coupled: ToleranceVerdict in core. Not found: activity awareness, release prediction, and any nonzero use of
 Context.activity
Missing: Integration into any activity-driven run
Status: Preference part reusable; activity-aware method absent

Question A (is personalization necessary?). Partly addressable now: Phase 3B/3C do show that identical models yield opposite actions in two homes (docs/experiments.md:255,341). They do not show that a generic convention fails on a distribution of households, nor that a common-sense heuristic is beaten. [VERIFIED for what exists; the rest not tested.]

Question B (is activity awareness necessary?).
- Physical states matchable: yes. validate_pair enforces identical initial world, identical book/shelf/table ids, and an identical book placement (ON table) at the comparison snapshots (:201-262). It does not compare the other objects (e.g., the mug).
- Hidden activity states differ: yes (SUSPENDED vs COMPLETED), derived from the episode steps (_semantic_snapshots, :163-191).
- Legitimate observation histories could distinguish them? Unanswerable statically. No observation history exists for this world. Case A and Case B will differ in event order and timestamps (comparison_timestamps is recorded separately), so the histories are not constructed to be identical. If a future observation exposes only placements without time, the two cases could be indistinguishable. That would be an identifiability property of the design, not a method failure. Needs a decision (§9 Q1).
- Policy influences outcomes: no. Evaluator penalizes interruption: no.

Question C (are the activities suitable?).
- Explicit cleanup: common (3 of 5 runs, see P2-1); the template library also ends CLEAR_TABLE as a restoring step (library.py:84-109).
- Temporary vs long-term: not distinguishable, since no preference is attached to Branch W worlds.
- Diversity: demonstrated on 5 hand-picked runs, one model, one scene. The live-run object use is narrow (mug/book/bowl).
- Contradictions: the validator prevents physically inconsistent plans. Semantic contradictions between a label and its effect (e.g., "make tea" while moving the mug) are not checked.
- Future leakage: none into an observation, since there is none; the generation prompt sees only the initial world.
- Realism: never validated against data. Dataset-backed records are provenance-annotated but are single-move deterministic transitions, with no frequencies estimated (dataset_pool.py:12-15).
- Only demonstrated diversity, not validated realism.

---

SECTION 8: ASSETS WORTH PRESERVING AND NEXT STEPS

Preserve (no rewrites):
- world/ and activities/templates.py/sequence.py: small, validated, immutable.
- open_generation.py plan validator and open_generation_vlm.py artifact logging (manifest, hashes, attempts).
- Import-boundary tests (tests/architecture).
- ObservationHistory and all preferences/* models, including the held-out-stream pattern in contextual_spatial.py.
- PrplLab3DGrounder for visualization only.
- The paired-scenario builder and its validator as the seed of a scenario set.
- docs/activity_world_v0.md as the template for writing a problem setting.

Dependency-ordered plan (none implemented):
1. Clarify the problem setting: decide §9 Q1–Q4. Write the setting as three items (problem class, method form, metrics) separate from any component names.
2. Method-agnostic interface: a minimal reset()/act(observation)->intent|None seam with history owned by the method; keep run_closed_loop as the adapter for the existing learners.
3. Minimal benchmark: a single-room world in world/ plus a clock, one hidden "in use" flag per object, a deterministic projector, and robot MoveEvents applied to the same state. Start with the reading pair as scenario 1.
4. Baselines and oracle: no-op, random, fixed-convention, a zero-shot LLM agent over the same serialized observation; an oracle that reads the hidden flag. Report with and without intervention cost to see whether the gap exists.
5. Integrate existing methods: wrap ContextualFrequencyPreferenceModel + tolerance policy as one Method, then add activity awareness only if a gap appears.

---

SECTION 9: OPEN RESEARCH DECISIONS

1. What does a method observe? Placements only, or also timestamps, a human location, or activity labels? Implication: with placement-only, the reading pair may be unidentifiable (a result, not a bug); with labels, "activity awareness" is read, not inferred.
2. Is the environment interactive or replay? Pre-generated traces (cheap, comparable across methods) versus a human model that reacts to the robot (needs a human/activity simulator, and breaks trace reuse).
3. What is a bad intervention? Moving an in-use object, a move the resident undoes, or a misplacement relative to the preference. Each implies a different hidden variable and metric. Implication: decides whether any scalar score can separate "wait" from "act".
4. Is "resting preference" separate from "observed frequency"? Keep observed ≈ preferred (clean but trivializes the activity story), or define the preference independently of the activity process (needs a generator where the two can disagree).
5. Household distribution and splits. Hand-picked households versus sampled ones; held-out households versus held-out days. Required before any "personalization is necessary" claim.
6. Role of the VLM. Generator of fixed benchmark instances (frozen, hashed) versus part of the live environment. Affects reproducibility and cost.
7. Time model. Event-ordered (current) versus a clock with durations; whether decisions are fixed-interval or event-triggered.
8. Cost model. Per-move cost, per-interruption penalty, and whether LLM tokens or latency count.
9. Are intervention_tolerance, routine_conformity, and Context.activity environment parameters or method inputs? Currently ambiguous, and one is a dead field.

Not run, per instructions: tests, scripts, any model call, any import of project code. Every "works" claim is therefore about what the code says, not about observed behavior.

