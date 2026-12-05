# Speaker notes — 20261207 Homeostasis 11.0 draft v1
Path legend used in every "Sources" block:
- `W11/` = `weeks/W11_2026-12-07_closing-the-human-loop/` in the workspace repo (ZhangJingru-Ruby/homeostasis-workspace).
- `app:` = application repo ZhangJingru-Ruby/homeostasis, branch `w11-p4-observation-interaction` @ `0dca140` (verified against the remote on 2026-12-04); local worktree `code/homeostasis_p4_worktree`.
- `runs:` = `code/homeostasis_p4_worktree/experiments/w11/p4/runs/` (gitignored heavy outputs on prpl-ws-0).
Tiers: T1 = symbolic household engine (hh2); T3-prpl-sg = KinDER PrplLab3D with sensor-derived observation and reconstructed planning; "privileged" = truth observation + truth planning (Phase III reference). All seconds are simulated seconds from a declared TimeModel, never measured human time.

## S01
### Objective
Open the meeting: this is a first draft of the W11 story, built for discussion, not a frozen result deck.
### Say
"Today I want to show you three things: what we built for the human side of the loop, what building it taught us about how a robot can even get evidence about a person, and where I think the learning study should start. Everything is in simulation, the resident is scripted, and nothing in here is a learned policy yet."
### Sources
W11/sessions/2026-12-04_phase4-final-report.md; W11/docs/2026-12-04_phase4_evidence_dossier.md.

## S02
Act I divider. Keep it short: "First, the system."

## S03
### Objective
Re-anchor on the long-term goal and on the W09 feedback that drove this week.
### Say
"The goal hasn't changed: a real robot that puts objects away when and where a particular person wants, where those WHEN and WHERE are unknown at first and have to be learned quickly from watching and interacting with that person. In W09 I showed a perception-to-manipulation pipeline on Shelf3D with one object. Your feedback was clear: close the human loop before polishing perception, bring in observable human behaviour and different preferences, keep the perception-to-planning interface legitimate, think about object correspondence and reconstruction under partial views, and then come back to the actual Homeostasis question. This deck is organised around that request."
### Mechanism / context
The five items are paraphrases of the W09 meeting: Yixuan on identity of identical objects and view-dependent observability (L65), reconstruct-and-simulate for a planner that needs a full physical model (L80–89), "close the loop and get the human observation in" (L161–164); Tom asking how the human observation will work (L186–194). The ASR transcript has diarized speaker labels, so attribution is inferred (MENTOR_LENS §A).
### Limits
The goal sentence is Ruby's statement of the objective, not a quote from Tom or Yixuan. The formal question in STATE/W07 is narrower: WAIT vs MOVE(one object, place), from public history only, evaluated by (ΔE_H, M_h).
### Likely questions
- "Did you drop the perception work?" No. Phase III–IV re-used the W09 perception stack (A4 depth instances, A5 person detector) inside the loop; we simply stopped tuning it in isolation.
### Sources
weeks/W09_2026-11-23_perception-integration/meetings/20261126_meeting.txt (L65, L80–89, L161–164, L186–194); CONTEXT/MENTOR_LENS.md §A; CONTEXT/STATE.md (canonical question).

## S04
### Objective
Give the audience a concrete mental model of the loop before any mechanism: a resident acting, a robot observing, deciding, moving, and the resident encountering the changed world.
### Say
"Before any boxes and arrows, here is one episode. The coloured figure is a scripted resident doing Interrupted Cooking at the countertop. The robot is parked behind and observes once a minute. When the resident leaves, the robot moves the spice from the prep counter to its storage spot. Then watch what the resident does when they come back and later clean up. Three caveats are in the title: the resident is scripted, the MOVE comes from a hand-set probe rule, not a learned policy, and everything is simulated physics."
### What exactly is shown
- Source: W11/experiments/P4/media/V6_sensor_prpl_full.mp4 (sha256 8f3c9703…), seconds 8.0 → 66.7 (the 8 s explanatory card at the start is cut). Converted to GIF at 10 fps, 1600×900 (W11/slides/draft_v1_build/media/GIF_PROVENANCE.json). Playback speed is the source's: idle household time is compressed (labels "+2 min household time compressed", "+3 min …"), robot execution is shown at 3× and walking at 1.2×, all labelled in the frame.
- Episode: PrplLab3D-o2, sensor-derived tier T3-prpl-sg, household H_AA (Phase III counter households), Interrupted Cooking with the future-B variant forced for the demo, seed 100, distinguishable cube appearance. The video was rendered from the identity-continuity v1 run; the final v2.2 run reproduces the same MOVE epoch, strict outcome, C_H and M_h (15/15 rows identical, WP2 receipt).
- The large view is an evaluator overview camera (EGL render), not a robot sensor. The robot's own sensing is the external corner RGB-D plus its base/wrist cameras (not shown here; see S33).
### Two overlay labels that need a verbal qualification
1. "close-up: side counter (storage)" refers to COUNTER_RIGHT in the Phase III binding (prpl_lab3d_p3_counter), where COUNTER_RIGHT is H_AA's storage spot. In the Phase IV kitchen binding (S08–S09, S38) COUNTER_RIGHT is the resting region and SIDE_COUNTER is the second countertop right of the sink. Same name, different semantic role across bindings. Say "storage spot" when describing this clip.
2. "ROBOT (its own decision)" means the decision was produced by the robot-side policy object (not injected by the evaluator). That policy is ProbeMove(spice, k = 2): MOVE when the resident has not been detected at the counter for two consecutive epochs and the spice is on the workspace. It uses public information only, but it is hand-set.
### Likely questions
- "Is this a learned policy?" No. No learning method is implemented; ProbeMove is a reference probe with a public trigger.
- "Is the robot seeing what we see?" No; the overview is for us. The robot works from RGB-D clusters and a reconstructed planning vector (S17–S19).
### Sources
W11/experiments/P4/media/MEDIA_MANIFEST.json (V6 entries); W11/experiments/P4/WP2/REPORT.md; runs:wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_B_ProbeMove_s100/.

## S05
### Objective
Decompose the clip into the loop's components on one time axis, and show that the human consequence is generated, not scripted.
### Say
"Same episode on one time axis. The resident starts at 2.2 minutes, fetches the spice and bowl from storage, cooks step one until 8.6 minutes, and steps away. In this future B branch the spice is done, but the bowl is still needed. The robot captures RGB-D every minute and waits. At 10 minutes the probe fires and the robot moves the spice back to storage. Planning and execution succeed under the strict check. The resident returns at 12.6, takes the bowl, checks the prep region, and kneads. At cleanup, 23 minutes, the resident looks for the spice where they left it, doesn't find it, and finds it in storage: 4 seconds of search. Without the MOVE, the resident would have spent 6 seconds at 12.7 minutes moving the leftover spice off the prep counter. Net: +2 seconds. One task was removed, one search was added."
### Mechanism
- Resident lane = Resident.advance_to executing the cooking() program (S11). Times from runs:…_ProbeMove_s100/resident_events.json: start 2.22, cook step 1 2.63, suspend 8.61, resume 12.63, "clear PREP: already clear" 12.89, knead 12.94, complete 18.16; cleanup walk 22.98–23.35 min.
- Robot lane: decisions.json shows WAIT every 60 s until t = 600 s; MOVE report: target spice, source COUNTER_LEFT, dest COUNTER_RIGHT, plan_completed, plan length 266 env steps, planning 6.87 s, full_move_strict True, non-target displacement 0.0 mm, policy_why "probe: resident absent 2 epochs".
- "Atomic in household time": the episode scheduler calls the robot between resident primitives; the MOVE's physical execution (26.6 s robot time) does not advance the household clock, and the resident cannot interact with the robot during it (WP1 receipt §E, atomic-scheduler audit).
- Effort lane: MOVE arm C_H = 4.0 s = one "find" inspection at the storage spot during cleanup (the first look at the prep counter is "tidy", not in eq. 1). Never arm C_H = 6.0 s = "recover": when the resident comes back for the bowl (12.7 min) they see the released spice on the prep counter, outside their acceptable set, and relocate it (take 3 s + put 3 s; correction probability 0.8 drawn from the resident-outcome stream). The PREP region is then already clear.
### Interpretation
Even in the "helpful" future the MOVE is not free: it removes a correction task and creates a search, because the resident did not know the robot moved the spice. This is the core of Act II.
### Discrepancy to know
Earlier reports (P2 REPORT, the V9 outcome card, the dossier) describe future B's saving as "clearing removed". In the WP2 PrplLab3D cases the 6.0 s is booked as recover, not clear, in all 4 future-B cases (runs:wp2/priv/privileged/*future_B_Never*/summary.json). The program still requires a clear PREP region; the resident just fixed the spice earlier, during the bowl access. Use "moving the spice aside" on the slide; say "recover" if asked.
### Likely questions
- "Why does the resident search at cleanup if the spice is already in its storage spot?" Because their memory says "prep counter" (where they left it). The unaware resident goes there first (tidy), finds nothing, then searches (find). With an informed resident this 4 s disappears.
- "Is 60 s observation realistic?" It is the integrated loop's epoch; S35–S36 show what 60 s misses.
### Sources
runs:wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_B_{ProbeMove,Never}_s100/{summary.json,resident_actions.jsonl,resident_events.json,decisions.json}; W11/experiments/P4/WP2/loop_sens_distinct.json; W11/experiments/P4/WP1/REPORT.md §E.

## S06
### Objective
Give the complete closed-loop architecture once, with the information boundary visible.
### Say
"On the left, everything private to the resident: a household profile, intentions sampled for today's activities, and the controller that runs the activity program with its own memory and search. In the middle is the shared execution world, the simulated kitchen, where both bodies act. The resident acts in it and finds or doesn't find things in it. On the right is everything the robot has: its perception, a public history of what it observed, the WAIT or MOVE decision, a local look before acting, a reconstructed planning world, and the KinDER bilevel planner with our CounterPick skill. Underneath sits a private evaluator that scores effort, burden and whether a MOVE was strictly correct. It never feeds back into the robot."
### Mechanism (arrows)
- Profile → intentions: draw_intentions samples per (household, seed) from a dedicated RNG stream, so every robot arm sees the same intentions (matched scenario ω).
- Intentions → program/controller: Resident runs the program as a generator of primitives (go, look, take, put, use, wait, …).
- Controller ↔ world: a primitive is decided at its start with the resident's knowledge and takes effect at its end against the actual world (S12).
- World → perception: RGB-D renders from declared cameras (external mount + robot FK cameras) in the PrplLab3D tier; in T1 a declared symbolic observer with a coverage model.
- Perception → public history: typed events (appeared, disappeared, relocated, resident arrived/left, plus resident_feedback events from fb-v1).
- Decision → local look → planning world → BilevelPlanningAgent + CounterPick → execution in the world.
- Evaluator reads the world and the resident's private state; outputs are logged only.
### Interpretation
The robot interacts with the resident only through the physical world and through legitimate messages. That is what makes the human consequences of an intervention real in the simulation: they come from the world the resident encounters, not from a scoring rule.
### Likely questions
- "Is it the same code in symbolic and embodied tiers?" Same resident, profile, meter and history code (hh2); the world adapter (world.py vs prpl_env.py) and the observer (sensor.py / prpl_sensor.py / symbolic observer) differ.
### Sources
app:experiments/w11/p2/hh2/{episode.py, resident.py, profile.py, history.py, policy.py, meter.py, prpl_env.py, prpl_sensor.py, perception_core.py}; W11/docs/2026-12-04_pipeline_explainer.md; CONTEXT/ARCHITECTURE.md (Phase IV section).

## S07
### Objective
State the public/private boundary explicitly (Mentor Lens 2).
### Say
"Same picture, different labels. The robot never reads the household's acceptable places, the sampled future, which objects the resident still needs, what would have happened under another action, or the evaluator's correctness labels. Everything it uses is in its own observations, its own body state, declared priors about the kitchen and camera mounts, and, sparsely, messages the resident chooses to send. The resident, in turn, never reads the robot's policy or history. The only way they learn about a robot MOVE is by being co-located when it happens, or by an explicit 'informed' condition we use as a diagnostic."
### Mechanism
- Resident docstring (resident.py): reads profile, intentions, memory, what it looks at, what it holds; never reads robot policy, PublicHistory, belief, evaluator.
- History whitelist checks in WP4 (0 violations) and leakage tests (tests/test_p4_human_loop.py).
- Probes used in Act II deliberately break this boundary (they read private state) and are labelled as evaluator diagnostics, not policies.
### Likely questions
- "Isn't the declared empty-kitchen depth a leak?" It is a privileged calibration input, listed as such (S48): captured once with all boxes removed. Same for the start identities (S0 seed).
### Sources
app:experiments/w11/p2/hh2/resident.py (module docstring, on_robot_move); W11/experiments/P4/WP4/REPORT.md (Tests); CONTEXT/MENTOR_LENS.md lens 2.

## S08
### Objective
Show how a household's WHERE preference is represented, with a real config excerpt.
### Say
"A household's WHERE is a set, not a single correct place. Household A stores things away: the spice is acceptable only on the side counter. Household B keeps things handy: the spice usually lives on the resting region of the main counter, but the side counter is also fine. The first entry in each list is the habitual place, where this resident puts things back and where clearing sends them. Clearing differs too: A puts obstructions back to the habitual place, B just pushes them aside on the same counter."
### Mechanism
- Exact lines from app:experiments/w11/p2/configs/households_kitchen_p4.toml (v1.1). Shortened: comments trimmed (A: "# stores things away: side counter only"; B: "# keeps things handy: resting region habitual, side counter also acceptable"), `correct_prob = 0.8` elided, and theta.spice for B is re-wrapped over two lines. Values are unchanged.
- profile.theta(obj, context) returns the list; acceptable() tests membership. "Habitual = θ[0]" is how resident.py uses it: put_back destination, clear_region destination when clear_to = "theta", trust assumption, and START expectation in context_v1.
- Context dependence: Θ_h(o, c) supports per-activity entries; this config only defines `default`.
- S0: spice, bowl, mug on SIDE_COUNTER, tin in DRAWER, identical for all households and acceptable to all (no initial-convention leak).
### Limits
Authored by us; not fitted to people. Mug/tin only matter for the tea activity and deployments. Placement A/B also change clear_to (and therefore clearing behaviour), so "placement" is not a pure WHERE factor.
### Likely questions
- "Why is a list ordered?" The order encodes the habit used by the resident's own actions; burden treats all members equally (S27).
### Sources
app:experiments/w11/p2/configs/households_kitchen_p4.toml; app:experiments/w11/p2/hh2/profile.py (theta, acceptable); app:experiments/w11/p2/hh2/resident.py (put_back, clear_region, expected_order).

## S09
### Objective
Introduce the four authored households and be explicit that they are not a clean factorial.
### Say
"We combine two timing habits with two placement habits. Timing A takes short breaks, three to eight minutes, needs the spice again 70 percent of the time, and cleans up afterwards 90 percent of the time. Timing B takes long breaks, 12 to 25 minutes, needs the spice again only 30 percent of the time, and cleans up half the time. Crossed with stores-away versus keeps-handy, that's four households. One caveat matters for interpretation: each preset moves several knobs together, so if K_AA and K_BB differ, we cannot attribute that to WHEN or WHERE alone."
### Mechanism (selected parameters, timing blocks)
- cook_away_min: A [3, 8], B [12, 25] (interruption duration in Interrupted Cooking; pause_min is the Reading analogue: A [3, 8], B [12, 25]).
- future_A_prob: A 0.7, B 0.3 (probability the resident needs the spice again after the break).
- cleanup_prob: A 0.9, B 0.5; cleanup_delay_min: A [2, 6], B [5, 15].
- Also differing: resume_prob (Reading) 0.9 vs 0.4, tea variants (forget 0.1 vs 0.4), steep_min.
- Placement presets: θ lists (S08), clear_to theta vs aside; correct_prob 0.8 in both.
- Households: K_AA = timing A × placement A, K_AB, K_BA, K_BB.
### Interpretation
Every parameter can be set separately in the TOML; the four presets are a convenience for diverse households, not a designed factorial. A learner study that wants to separate WHEN from WHERE learning should vary them independently.
### Limits
Authored simulation configurations, not a database learned from real people. No weekday structure; one schedule per day in deployments (S42).
### Sources
app:experiments/w11/p2/configs/households_kitchen_p4.toml; W11/experiments/P4/WP3/REPORT.md §E ("not independent causal factors").

## S10
### Objective
Separate what is authored from what is generated by interaction, so nobody leaves thinking the human is a general planner or that the outcomes are scripted.
### Say
"Five layers. The profile is persistent and authored. For each activity instance we sample intentions: which variant, how long each step takes, which future. These are drawn once per seed, so every robot arm in a comparison sees exactly the same intentions. The activity program is an authored step structure. It executes through reusable primitives. What actually happens, though, the searching, retrieving, clearing and recovering, is produced by the world the resident encounters. That last layer is what changes when the robot changes the world."
### Mechanism
- draw_intentions(profile, rng): intentions stream from rng_streams(household, seed) = SeedSequence([seed, hash(household)]) → four independent streams (intentions, resident_outcomes, observations, policy). The intentions dict has a sha used to assert matching in meter.paired().
- Endogenous actions are not drawn in advance: resident.acquire, clear_region, maybe_correct, put_back decide from the resident's memory and what it sees.
- Stochastic resident outcomes (e.g. correct_prob draws) come from the separate resident_outcomes stream.
### Likely questions
- "Is all human behaviour scripted?" The activity structure and the intentions are scripted. The behaviour that depends on the world is generated by fixed, declared rules (search orders, correction rule, cleanup rule). No planner, no learned human model.
### Sources
app:experiments/w11/p2/hh2/profile.py (rng_streams, draw_intentions); app:experiments/w11/p2/hh2/activity.py (module docstring); app:experiments/w11/p2/hh2/meter.py (paired).

## S11
### Objective
Explain Interrupted Cooking and the two futures the robot cannot see.
### Say
"This is the cooking program, simplified. The resident fetches the spice and the bowl, puts them on the prep counter and does step one. Then they step away. At that moment the private recipe decides what is still needed. The bowl is always parked because it's still needed. The spice is still needed only in future A. When they come back, future A takes the spice and bowl again and continues. Future B needs the bowl and a clear prep region to knead. The robot has to decide while the resident is away, and it does not know which future it is in."
### What the pseudocode simplifies (read before presenting)
Real function: app:experiments/w11/p2/hh2/activity.py, cooking(r, act, v), lines 98–156.
- `acquire("spice"); acquire("bowl")` = a loop over both objects with `r._set_commit(act, o, "held")` and `hows[o] = yield from r.acquire(act, o)` (START context by default). If either is not found the activity is abandoned (_abandon drops held objects at the current zone).
- After acquiring, the resident walks to the workspace zone; that walk is charged "retrieve" if any object had to be searched for, else "activity".
- "put both on the prep counter" = put("bowl", WS, slot=SP) and put("spice", WS, slot=SQ): bowl to the park slot, spice to the prep slot of COUNTER_LEFT (the workspace role).
- Commitments: "in_use" during step 1; at suspension bowl → "parked_needed", spice → "parked_needed" (A) or "released" (B). These commitments drive the burden indicator g_t(o) (S27) and the probe triggers (S28); the robot never sees them.
- Away: go(AWAY), wait(away_s), go(workspace zone). away_s comes from cook_away_min.
- Future A: acquire spice and bowl with ctx="RESUME" (each; abandon if not found), then use(cook2_s), then put both back on the worktop. Future B: acquire bowl with ctx="RESUME", clear_region(PREP, keep_held=("bowl",)), put bowl in PREP (abandon if PREP still occupied), use(cook2_s).
- End: event "complete", go(AWAY). Cleanup is NOT in cooking(): Resident._main runs it after the program if intentions say cleanup.do: wait cleanup delay, then for each object released by this activity put_back unless the resident believes it already sits at an acceptable place.
### Authored vs world-dependent
Authored: step order, which objects each step needs, which future, durations. World-dependent: whether acquire finds the object at the expected place, how many looks it takes, whether clear_region finds obstructions, whether the resident corrects a misplaced object it sees (probabilistic), whether cleanup is needed.
### Edge cases
If the robot moved the bowl in future B, the RESUME access searches. If the robot put something into the PREP region, clear_region moves it (clear effort). If an object is never found, the activity is abandoned. All are possible outcomes.
### Sources
app:experiments/w11/p2/hh2/activity.py#cooking; app:experiments/w11/p2/hh2/resident.py#_main; W07 Interrupted Cooking example (CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md §C).

## S12
### Objective
Make the key modelling point physical: consequences arise when the executed world contradicts the resident's expectation.
### Say
"Here is the mechanism in one sentence: each primitive is decided at its start with the resident's own knowledge, and takes effect at its end against the actual world. So if nothing moved, resuming future A is three nominal actions: walk, look, take, zero effort. If the robot moved the spice while the resident was away and they don't know, the look at the prep counter fails, they look in the next place, find it, take it. W07's effort metric charges exactly the part after the expectation failed: 4 seconds of finding and 3 of retrieving, 7 seconds."
### Mechanism
- Resident.advance_to(T): pops the next primitive from the program generator, assigns t_start/t_end, and when t_end ≤ T executes its effect at t_end. Feasibility is checked then (e.g. take fails if the object is no longer there), so a robot MOVE between start and end is encountered, not foreseen.
- memory_first acquire (default, legacy p2-v1): go to remembered placement (nominal), look (nominal); if present take (nominal). Else search_order (θ list, then all placements, current zone first) with every go/look charged "find" and the take charged "retrieve".
- Durations: TimeModel t_inspect 4 s, t_take 3 s, t_put 3 s, walking = route length / 1.0 m/s. The prep counter and the storage spot are in the same zone in this binding, so the walk between them is 0 s.
- The demo's numbers: runs:…future_A_ProbeMove_s100/resident_actions.jsonl: 762.5–766.5 inspect spice @COUNTER_LEFT (activity, absent), 766.5–770.5 inspect @COUNTER_RIGHT (find), 770.5–773.5 take (retrieve).
### Limits
Uncalibrated time constants; placement-level memory (no slot or pose memory); one resident.
### Likely questions
- "Why isn't the failed first look charged?" That is the frozen eq. 1 attribution (p2-v1). The candidate diagnostic attr_v2 charges it as find (+4 s on WHEN-error cells), reported beside, never merged (WP3 §D).
### Sources
app:experiments/w11/p2/hh2/resident.py (module docstring "Time semantics", advance_to, acquire, _acquire_memory_first); runs:wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_A_ProbeMove_s100/resident_actions.jsonl.

## S13
### Objective
Explain why where the resident looks first matters for Homeostasis, with the RESUME case.
### Say
"Whether a MOVE costs effort depends on where the person looks first. When resuming an activity, a person plausibly looks where they left the thing. In this example, household B, the robot moved the spice to the side counter while they were away. They look at the prep counter, then at its habitual resting place, then at the rest of the acceptable set, where they find it. Here our old model and the new one agree."
### Mechanism
- context_v1 RESUME: expected_order = [remembered] + θ list (dedup). First inspected place = the expectation (nominal); all further looks = find; then fallback_order (declared placements, zone order or seeded random); never re-inspects a place within one access; never reads true state.
- Legacy memory_first ignores context: [remembered] → θ default list → all placements (current zone first). Same order in this example.
- The scenario on the slide is illustrative (mechanism), not a specific run. The side counter is in another zone (SIDE_FRONT), so going there adds walking (route length / 1 m/s) charged to find.
### Limits
These search orders are configurable behavioural hypotheses (W05 formulation §e.1 distinguishes fresh and resumption access), not validated human behaviour. Memory is placement-level.
### Sources
app:experiments/w11/p2/hh2/resident.py (expected_order, _acquire_context, search_order, fallback_order); W11/experiments/P4/WP3/REPORT.md §A–B.

## S14
### Objective
Show the START context and why the search hypothesis changes the cost of an acceptable-but-non-habitual WHERE.
### Say
"Now the next day. The resident even knows the spice is on the side counter, because we told them. But they start a new activity, and in the context-conditioned model a person starting something reaches for the habitual place first. So they walk to the resting region, it's not there, then go to the side counter. Under the old memory-first model they go straight to where they remember it, so it's free. Same knowledge, different cost. The difference comes purely from which human hypothesis we assume. I'll quantify this in Act II."
### Mechanism
- context_v1 START: expected_order = θ list (habitual first) + remembered; if search_cfg.recent_s is set and the resident's own memory of the object is more recent than recent_s, the remembered place goes first (candidate recency mechanism; not set in the reported runs).
- Habitual cleanup is a third context (CLEANUP): legacy put_back (go to remembered place → look; absent → search or trust).
### Interpretation
If a learner chooses WHERE, the cost of "acceptable but not habitual" is not knowable from the preference set alone: it depends on the person's search behaviour. A learner must either model it or measure it (WP3 Mentor Lens 7).
### Sources
app:experiments/w11/p2/hh2/resident.py#expected_order; W11/experiments/P4/WP3/REPORT.md §B–C (two-session example K_AB s150: 0.0 vs −8.8 s; multi-seed matrix on S30).

## S15
### Objective
Explain how the resident's memory changes, and flag the witnessing artefact.
### Say
"The resident's memory is one believed place per object. It changes in four ways: by their own actions, take and put; by inspections, they see what is where they look and notice absence; by being informed, which is a diagnostic condition where we tell them the robot moved something; and by witnessing a MOVE when co-located. Cleanup is its own context: after an activity they wait, then put released objects back to the habitual place. That is tidy time, not counted in effort. If the object is not where they left it, they either search or, in the 'trust' variant, assume it was put away. One honest caveat: our legacy witnessing rule fired only when the resident had already started walking away, 80 out of 80 times, so we don't rely on it."
### Mechanism
- _mem(obj, value, source) with provenance: own_action | inspection | inspection(absent) | witnessed | informed | assumption(trust); logged in mem_log.
- on_robot_move: if placed and (awareness == informed, or awareness == witnessed and co-located under the witness rule) → memory := destination. Legacy rule "colocated": resident zone ∈ {source zone, dest zone}; zone updates at the END of a walk, so a resident who just left still counts. Candidate "colocated_idle" excludes mid-walk and would count 0 of those 80.
- put_back(obj): go to remembered (tidy), look; present → carry to θ[0] (tidy); absent → trust (memory := θ[0], stop) or search (find); found acceptable → nothing; found elsewhere → carry to θ[0] (recover if searched).
- _main skips put_back for objects the resident believes are already acceptable ("believed-tidy skip").
### Limits
Awareness conditions (unaware / informed / witnessed) and reaction (search / trust) are declared assumptions, not learned or validated.
### Sources
app:experiments/w11/p2/hh2/resident.py (_mem, look, on_robot_move, put_back, _main); W11/experiments/P4/WP3/REPORT.md §A (witnessing audit: 2,072 MOVEs under 'witnessed', 80 counted, 80/80 mid-walk).

## S16
### Objective
Show extensibility honestly: what a new activity reuses and what is still authored.
### Say
"To test whether the human model generalises beyond cooking, we added tea. Fetch a mug and a tea tin, scoop, release the tin, leave the mug parked while it steeps, come back and drink, and sometimes forget it. It needed one program function of about forty lines, one registry and requirements entry, and one timing block per habit. Everything else, the search, the memory, the commitments, the meter, the matched intention draws, was reused unchanged. What's not automatic: we don't synthesise activities from language, new objects need scene bindings, perception and manipulation support, and the resident still does one activity at a time."
### Mechanism
- The excerpt is real code with elisions marked "…": the omitted lines bring both objects to the worktop (go to workspace; put mug at the prep slot, tin at the side slot), set both "in_use", use(scoop_s), and at the end go(WZ), use(drink_s), put the mug, complete, go away.
- make_room(r, act, 2) (from scenarios.py) clears leftovers on the worktop first; it was needed for multi-day deployments where yesterday's objects can block today's put-downs (WP5 bug 1).
- Registration: PROGRAMS = {"reading", "cooking", "tea"} and REQUIREMENTS["tea"] in activity.py; [timing.A/B.programs.tea] in households_kitchen_p4.toml (variants steep_return / forget, scoop/steep/drink durations); profile.draw_intentions gained a generic, config-driven branch (legacy branches untouched).
- The tin's habitual place is the DRAWER (resident-only). Tea runs in T1 and dep-v1, not in PrplLab3D.
### Limits
Arbitrary concurrent activities are unsupported: Resident._main runs activities sequentially.
### Sources
app:experiments/w11/p2/hh2/activity.py#tea (lines 159–210); app:experiments/w11/p2/hh2/scenarios.py#make_room; W11/experiments/P4/WP3/REPORT.md §E.

## S17
### Objective
Bridge from the household-level decision to physical motion, with the information source of each stage.
### Say
"On the robot side, the decision is one line: move the spice to that place. Executing it took 266 low-level steps in the demo. In between are eight stages: capture RGB-D, turn depth into object instances with identities, turn observations into a public history, decide WAIT or MOVE, take one close look at the target, build a planning world, plan and execute with the KinDER bilevel planner and our CounterPick skill, and finally, on the evaluator side only, a strict check of what actually happened. Region-level knowledge is enough to decide; grasping needs millimetre poses, hence the local look."
### Mechanism
Stage-by-stage code: PrplSensorObserver.views (capture), perception_core (A5 person, A4 depth instances, identity), history.py (typed events), policy.py / p4/probes.py (decision), PrplSensorObserver.local_look (nearest instance with margin test, W09 fit_cube on its own masks), build_prpl_planning_obs (NaN-built vector + ledger), kinder_bilevel_planning agent + counter_skill.counter_models, PrplCounterWorld.robot_move (strict). Demo MOVE: plan length 266, planning 6.87 s.
### Likely questions
- "Is the decision layer learned?" No. Today it is a probe or a baseline (Never, WaitK, BeliefRef). Choosing WAIT/MOVE from evidence is the research question of Act III.
### Sources
W11/docs/2026-12-04_pipeline_explainer.md (table rows 1–11); W11/experiments/P4/WP2/REPORT.md.

## S18
### Objective
Explain perception mechanically and why detection is not identity.
### Say
"Each depth pixel becomes a 3D point using the camera intrinsics and the camera's pose: a declared mount for the wall camera, the robot's own forward kinematics for its cameras. Points closer than a declared empty-kitchen depth form clusters of box size; each cluster is an instance with a position and colour. But an instance is not 'the spice'. Identity comes from continuity: the box that was here a minute ago is the same box. If the resident carries both boxes away and puts them back, identity has to be re-established: by colour if the boxes look different, and if they look identical, the robot says 'ambiguous' and refuses to act."
### Mechanism
- Pinhole back-projection X = (u − c_x)·Z/f_x, Y = (v − c_y)·Z/f_y, then camera-to-world transform. Base camera 640×360, 52° FOV; wrist 640×360, 42°.
- Background subtraction against a declared empty-scene depth captured once with all boxes removed (privileged calibration).
- Identity seeded once from the declared start arrangement S0. TimedTracker rules (continuity v2.2): A4 tick rule ≤ 90 s keeps an identity; after > 90 s unobserved, re-identify by appearance with a competitor-consistency check; instances off the support surface (in a hand / in the air) never consume a household identity; lookalike ambiguity sets → state "ambiguous" (not "wrong").
- Absence is reported only from positive evidence (the place was visible and empty).
### Interpretation
For Homeostasis, WHEN evidence about an object requires knowing which object the person touched. Lookalike objects carried out of view lose their names; the robot can act only on what it can re-identify.
### Likely questions
- "What happens with identical objects?" They fail closed: in WP2, 0/7 MOVEs, identity ambiguous in 150–158 of 162 object-epochs after the hand-carry; 0 wrong reports. Before the continuity fix, one control (N1, 300 s unwatched swap of lookalikes) made the robot move the bowl instead of the spice; the strict contract caught it (S49).
- "Do you track held objects?" No. Held-object inference is unsupported.
### Sources
app:experiments/w11/p2/hh2/perception_core.py; app:experiments/w11/p2/hh2/prpl_sensor.py; W11/experiments/P4/WP2/REPORT.md §A + identity-continuity table.

## S19
### Objective
Make the execution-world vs planning-world distinction precise (Mentor Lens 3: reconstruct and simulate).
### Say
"Two worlds. The execution world is the simulator where the resident and robot actually act: true poses, the resident's body, physics. The planning world is what the robot builds for its planner: a 50-number state vector that starts as unknown and is filled field by field from permitted sources. Its own joint state from proprioception. The kitchen pose from the declared configuration. Box size and type from a declared object model. The target pose from the local wrist-camera look. The other box from what it sees now, or its last-known position as an obstacle, or it's left out. If an unseen box was last seen at the destination, the conservative mode refuses. To check we don't copy truth, we perturbed every true non-robot field: the planning vector didn't change at all."
### Mechanism
- build_prpl_planning_obs(world, sensor, target, dest, look, occupancy, occ_s=600, t): out = NaN vector; robot fields copied from the true vector (robot fields only = proprioception + gripper); refuses if the robot is grasping; prpl_lab pose from env config; cube half-extents/type from config; target pose from _fit on local-look masks; other cubes: detected now → fit on their masks; else conservative: last-known pose as obstacle if seen ≤ 600 s ago, REFUSE if last seen at the destination; else excluded (OFF_POSE, "unknown-as-absent; declared risk"). Every field's source is written to the ledger in the MOVE report.
- The demo MOVE ledger: cube0 (spice) "LOCAL LOOK fit (1368 pts, own masks; placement COUNTER_LEFT)", cube1 (bowl) "perceived now (1892 pts)", occupancy "exclude" (the legacy mode). Evaluator-side planning-pose error: ≤ 1.9 mm / 0.2°.
- Truth-perturbation control (named "T1" in the controls file; not the symbolic tier): all non-robot true fields perturbed (σ 0.5) → planning vector bit-identical. Scope: it shows the vector does not read object truth; it does not test perception accuracy.
### Limits
Declared fixture geometry and object model are priors, not observations. Open-loop: execution feedback does not re-enter the plan. Unknown obstacles: conservative mode is opt-in; the 7/7 loop ran in "exclude" mode; control N4 shows "exclude" succeeded once only by chance.
### Likely questions
- "Where does the planning state come from?" This table. Nothing about object poses is read from the simulator.
- "How does verification in the model differ from success in the world?" The planner verifies collision-free motions in its reconstruction; success in the world is judged by the strict contract (S48) on simulator truth.
### Sources
app:experiments/w11/p2/hh2/prpl_sensor.py#build_prpl_planning_obs (lines 237–297); runs:wp2/sens_distinct/sensor/…_ProbeMove_s100/summary.json (moves[0].planning_ledger); W11/experiments/P4/WP2/REPORT.md §C, §E; W11/experiments/P4/WP2/wp2_controls.json.

## S20
### Objective
Explain the bilevel planner and why CounterPick was needed, without a debugging report.
### Say
"We reuse KinDER's BilevelPlanningAgent; we didn't write a new TAMP method. At the top it finds a symbolic skill sequence: pick the spice from the left counter, place it on the right. Underneath, for each skill it samples continuous parameters, like where the base stands and how the arm approaches, and collision-checks every motion in the planning world. It plans once and executes open-loop. We had to add one skill: the upstream pick is a floor pick. For a cube on a countertop its base pose lands inside the counter, and its descent isn't collision-checked. CounterPick mirrors the already-verified upstream place geometry: drive in front, approach to a pre-grasp in front of and above the cube, slide in, close, lift, retreat, retract. The place is the upstream one."
### Mechanism
- CounterPick (app:experiments/w11/p3/counter_skill.py), mode "top" (the floor-pick EE orientation, collision-checked): 1 navigate: base target in front of the cube (d ∈ [0.53, 0.62] m, lateral ±0.10 m, sampled), facing the counter; collision-checked base planning. 2 approach: collision-checked plan to a pre-grasp approach_dy = 0.10 m in front and pre_dz above, target included as obstacle, then a straight collision-checked EE slide to the grasp pose (grasp_dz 0.005 m) with the target excluded. 3 close: the env grasps iff exactly one object is in the EE marker zone. 4 lift: lift_dz = 0.06 m. 5 retreat: retreat_dy = 0.15 m back toward the robot. 6 retract: collision-checked joint plan to HOME holding the object. Then transfer + upstream Place (front approach, base 0.9 m in front, pre-place 0.1 m).
- Symbolic operators come from the G1-A region models (OnCounterLeft/Right, PickCounterLeft/Right, PlaceLeft/Right); only the PickCounter controllers are replaced.
- The side-view figure is schematic (positions not to scale).
### Evidence
Phase III: planner 30/30 strict + 9/9 refusals; countertop cooking loop 28/28 strict (W11 README). Phase IV: sensor tier 7/7 (S21).
### Sources
app:experiments/w11/p3/counter_skill.py (module docstring, PARAM_RANGE, counter_models); W11/experiments/P3/WP1/REPORT.md; pinned kinder-baselines 0c13d8b, kindergarden 3f57bb6 (STATE.md).

## S21
### Objective
Give the representative validation numbers with their scope, once.
### Say
"What did we verify? With distinguishable cubes, all seven sensor-derived MOVEs in the PrplLab3D cooking loop passed the strict check, at the same decision epoch as the privileged reference, with identical human outcomes in all seven cases. With identical-looking cubes, the default in KinDER, the robot lost identity once the resident carried both, reported ambiguity, and never acted. That's a safe failure, not re-identification. And the scope is narrow: two cubes, one transition, a lot of declared geometry, one-minute epochs, open-loop execution, a resident body that doesn't collide."
### Numbers
- Cases: H_AA seeds 100, 101 × futures A/B, H_AB seed 100 × A/B, H_AA seed 102 future B = 7 (3 future A, 4 future B). Future A: C_H 7.0 s vs Never 0.0; future B: 4.0 vs 6.0 (S25). Sensor tier = privileged tier in C_H and M_h, 7/7.
- Sensor tier, distinct: 0 wrong placement reports in 1,138; resident detected at every counter epoch (12–16 of 12–16), 0 false positives; planning-pose error ≤ 1.9 mm / 0.2°.
- Lookalike: 0 attempted / 7; identity ambiguous 150–158 of 162 object-epochs after hand-carry; outcome = Never outcome.
- Controls: P1–P3 (sources prep / park / side, adjacent object) 3/3 strict; N2 resident in front during local look → refused; N3 stale belief → refused; N4 unknown occupancy at destination: conservative → refused, exclude → strict by chance.
- One live adjacency case (H_AA fB s100): after placement + resident cleanup, spice and bowl ≈ 1 cm apart → merged cluster → both "unknown" (not wrong) for the rest of the episode.
### Limits (where they apply)
Two cube proxies; one counter transition (COUNTER_LEFT → COUNTER_RIGHT); declared kitchen geometry, object model, camera mounts, identity initialisation (S0), empty-scene calibration; 60 s epochs; MOVE atomic in household time; open-loop planning and execution; non-colliding resident proxy (no safety claim); unknown-obstacle handling incomplete. Do NOT merge this with the symbolic four-object kitchen (WP3–WP6) or the 5 s observation replay (WP1): they are separate experiments.
### Likely questions
- "Do the 7/7 hold under the final tracker?" Yes: outcomes identical under continuity v1, v2 and v2.2 (15/15 rows). The video is from the v1 run.
### Sources
W11/experiments/P4/WP2/REPORT.md §D–E; W11/experiments/P4/WP2/{loop_priv.json, loop_sens_distinct.json, loop_sens_lookalike.json, wp2_controls.json}.

## S22
Act II divider: "Building this loop exposed two things: helping is about consequences for a person, and getting evidence about the person is itself hard."

## S23
### Objective
Recover the W07 motivation: correct placement is not help.
### Say
"Back in W07 we moved from tidying to helping. A correct placement and a successful manipulation do not mean the robot helped. The same physical MOVE can be harmful, if the person comes back for the object and has to search; helpful, if the next step needs the counter clear; neutral, if they were told, or nothing needed it; or a trade-off, if it saves effort now but leaves the object where this household doesn't want it. So WHEN and WHERE have to be judged by consequences for this particular person."
### Interpretation
This is the science thread for Act II (Mentor Lens 7): placement accuracy is the wrong objective; consequence for the person is the right one, and it is household-specific.
### Sources
CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md §1; weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md.

## S24
### Objective
Show the matched demonstration: the same MOVE under two futures.
### Say
"Four panels, all PrplLab3D, household H_AA, seed 100. Top row is future A, bottom row future B. Left column, the robot never acts. Right column, the same sensor-derived MOVE at 10 minutes. One warning: each panel compresses idle household time on its own, so the panels are not synchronised. Compare outcomes, not instants. Watch the top right: when the resident comes back for the spice, it's not on the prep counter."
### What exactly is shown
- Source: W11/experiments/P4/media/V9_matched_pairs_grid.mp4 (sha256 ccaaf341…), seconds 0 → 62 (the final 6 s outcome card is cut; its numbers are redrawn natively on S25). GIF at 10 fps, 1600×900; each quadrant is 800×450 in the GIF.
- Never quadrants: privileged-tier runs (no MOVE). MOVE quadrants: sensor tier, continuity v1 run; outcomes identical under v2.2.
- Overlay naming: "side counter (storage)" = COUNTER_RIGHT in the Phase III binding (H_AA's storage spot).
### Sources
W11/experiments/P4/media/MEDIA_MANIFEST.json (V9); local per-quadrant renders runs:media/V9_{A,B}_{never,move}.mp4.

## S25
### Objective
Quantify the matched demonstration and show where the seconds come from.
### Say
"Effort saved is Never minus MOVE. In future A the resident needs the spice again: without the robot that costs nothing; with the MOVE they look in storage for 4 seconds and take it for 3, minus 7 seconds. In future B, without the robot the resident spends 6 seconds moving the leftover spice off the prep counter. With the MOVE that's gone, but at cleanup they look where they left it and then find it in storage, 4 seconds. Plus 2 seconds. And burden is unchanged in A, because the spice was still needed, and slightly reduced in B. These are simulated action times from a declared time model, not measured human time savings. The animation matters more than the magnitudes."
### Numbers and meaning
- 7 matched cases (3 future A, 4 future B), every case identical: A: C_H(Never) 0.0, C_H(MOVE) 7.0 (find 4.0 + retrieve 3.0) → ΔE_H −7.0 s. B: C_H(Never) 6.0 (recover), C_H(MOVE) 4.0 (find) → ΔE_H +2.0 s. Sensor-derived = privileged in all 7.
- Burden, seed 100: A M_h 0.0636 in both arms → ΔM_h 0.000; B 0.0576 → 0.0400 → ΔM_h +0.0177 (≈ +0.018).
- Resident model: legacy memory-first search, unaware, cleanup reaction "search". Not pooled statistics: n = 1 per (household, seed, future); every case gives the same seconds because the scene is deterministic given the future.
### Important discrepancy
Future B's 6.0 s in the Never arm is booked as recover (the resident corrects the released spice it sees during the bowl access), not clear. Earlier write-ups said "clearing removed". The program's need for a clear PREP region is real; the resident simply removed the spice earlier.
### Likely questions
- "Are these measured human time savings?" No. Simulated action durations from TimeModel (look 4 s, take/put 3 s, walk 1 m/s).
- "Why is B only +2?" Because the unaware resident pays a verification search later. With an informed resident that search would not happen under this model, but WP2 only ran the unaware resident; the T1 analogue (informed vs unaware) is on S29/S51.
### Sources
W11/experiments/P4/WP2/REPORT.md §D; runs:wp2/priv/privileged/*/summary.json (effort.by_category_s); V9 outcome card (W11/experiments/P4/media, last 6 s of V9).

## S26
### Objective
Define the two outcomes with the exact approved W07 equations.
### Say
"Two outcomes. Human Effort asks: did the intervention change what the person had to find, retrieve, clear, or recover? C_H sums the durations of those actions in an episode. ΔE_H compares against the matched no-intervention reference: same exogenous scenario, the robot simply never acts. Habitual tidy-up is not counted. Preference Burden asks how long the arrangement stayed unacceptable to this household. D_h is the fraction of resting objects outside the household's acceptable set at time t, and M_h averages it over the horizon. We keep them separate, no scalar."
### Full definitions (W07, verbatim structure)
- (1) C_H(π;ω) = Σ_k ( t_k^find + t_k^retrieve + t_k^clear + t_k^recover ): non-overlapping executed human action intervals in the four categories. find = searching (walks + inspections after an expectation failed); retrieve = taking a found object and bringing it back to where it is needed; clear = removing obstructions from a required region; recover = relocating a released object found at a non-acceptable placement. Not in eq. 1, reported separately: tidy (habitual put-back), activity (nominal program actions), idle.
- (2) ΔE_H(π) = E_ω[ C_H(π_0;ω) − C_H(π;ω) ], π_0 = Never, same intentions sha and same horizon T (meter.paired asserts matching). Positive = effort saved.
- (3) D_h(X_t, c_t) ∈ [0, 1], 0 if the arrangement is acceptable; X_t = joint arrangement, c_t = activity context (program of the live activity, else "default").
- (4) M_h(π) = E_ω[ (1/T) ∫_0^T D_h(X_t^π, c_t) dt ] — exact piecewise-constant integral over recorded state changes.
- (5) D_h = (1/|O|) Σ_o g_t(o) · 1[ ℓ_t(o) ∉ Θ_h(o, c_t) ]; g_t(o) = 1 iff o is not held by the resident and not required by an unfinished activity (private commitment state; robot actions never set it). ℓ_t(o) is written l_t(o) on the slide.
- (6) report (ΔE_H ↑, M_h ↓) as a pair. On plots we show ΔM_h = M_h(Never) − M_h(π) so that up = better.
### Interpretation
Effort is event-based (what the person had to do); burden is exposure-based (how long the home violated this person's expectations), and it captures preference even when no later retrieval happens.
### Sources
CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md §2 (eq. 1–7, design of record); app:experiments/w11/p2/hh2/meter.py (unchanged in Phase IV); app:experiments/w11/p2/hh2/resident.py (EFFORT_CATS).

## S27
### Objective
Make burden semantics concrete: in-use objects don't count, and two acceptable places can differ in effort.
### Say
"Burden only counts objects at rest. While the spice is held or still needed by an unfinished activity, it contributes nothing, that's the g term. In future B the spice is released when the resident steps away at 8.6 minutes. Without the robot it sits off the acceptable set on the prep counter until the resident picks it up at about 12.8 minutes. With the MOVE it's put away at 10. That difference, 4.2 versus 1.4 minutes, for one of two objects over an 80-minute horizon, is the +0.018 you saw. Second point: burden can't tell two acceptable places apart. In household K_AB both the resting region and the side counter are acceptable: identical burden, but 4.0 versus 9.8 seconds of effort in the embodied run, because of where the person looks."
### Mechanism and numbers
- Never arm: spice released at 516.8 s (8.61 min); the resident's recover takes it at 766.5–769.5 s (held from 769.5 s = 12.83 min, so g = 0 from then) and puts it at the storage spot at 772.5 s. MOVE arm: MOVE at 600 s. Spice exposure ≈ 4.22 vs 1.39 min; difference 2.83 min × ½ object weight ÷ 80 min (T = 4800 s) = 0.0177, exactly M_h 0.0576 − 0.0400. The bowl's later exposure (released at 18.16 min until cleanup) is the same in both arms.
- Equal-burden example: WP6 embodied WHERE probes, K_AB (both destinations acceptable): timely MOVE to habitual COUNTER_RIGHT C_H 4.0 s vs acceptable SIDE_COUNTER C_H 9.8 s, M_h 0.0053 both; privileged tier, memory_first, n = 1 per cell; C_H and M_h identical to the T1 counterpart in 12/12 embodied cells.
### Interpretation
Burden encodes preference sets; effort encodes access consequences. A WHERE learner that only minimises burden will be indifferent between acceptable places that cost the person very different effort.
### Limits
Burden is blind to premature MOVEs (g = 0 while needed); the resting-arrangement expectation g_t is private, so the robot can't observe when burden starts.
### Sources
runs:wp2/sens_distinct/sensor/prpl_counter_H_AA_cooking-future_B_{Never,ProbeMove}_s100/{resident_actions.jsonl, burden_segments.json, summary.json}; W11/experiments/P4/WP6/REPORT.md "Embodied (2)"; W11/experiments/P4/WP6/embodied_where_probes.json.

## S28
### Objective
Present the controlled probe study as a test of the metrics, not of methods.
### Say
"We don't have a learning method yet, so the question for this experiment is: do these two metrics distinguish meaningfully different interventions? Each matched scenario fixes a household and a seed, so the activity intentions are identical in every arm. Against the Never reference we place exactly one MOVE of the spice, chosen by WHEN: premature while it's still needed, timely after release but before the household's own cleanup, or delayed after the activity; and by WHERE: habitual, acceptable but not habitual, or not acceptable. We also vary the resident's assumptions: aware or not, how they search, and whether they verify or trust at cleanup. These probes read the resident's private state, so they're evaluator diagnostics, not policies."
### Design details
- T1 kitchen binding prpl_kitchen_p4, robot destinations COUNTER_RIGHT and SIDE_COUNTER (WHERE comparisons are symbolic; SIDE_COUNTER embodied evidence on S38), households K_AA/K_AB/K_BA/K_BB, Interrupted Cooking, target spice, dev seeds 140–179 (40 per household). Arms: Never; premature × 3 WHERE; timely × 3 WHERE; delayed × habitual. Resident factors: awareness {unaware, witnessed, informed} × search {memory_first, context_v1} × cleanup reaction {search, trust}. 15,360 rows. All activities completed in every arm.
- A class without a robot destination for a household, or a trigger that never holds, is recorded as not applicable / missed (no forced action). Premature never fires in future B (the spice is released at suspension); delayed fires only when the household skipped its own cleanup.
- Disclosed design change: "delayed" v1 (≥ 15 min after RELEASE) fired before future B's clearing step; redefined before interpretation to ≥ 20 min after the activity completes; v1 output kept.
- 'witnessed' rows were run but omitted from the figures because of the timing artefact (S15).
### Sources
W11/experiments/P4/WP6/REPORT.md; W11/experiments/P4/WP6/design_and_cells.json; app:experiments/w11/p4/probes.py (module docstring, DELAY_S = 1200).

## S29
### Objective
Show that the two metrics see different failure mechanisms, without implying a frontier.
### Say
"Four representative cells. Moving the spice prematurely to its habitual place, while it's still needed, costs about 9 seconds of effort for an unaware resident, and burden doesn't move, because burden doesn't apply to an object that's still needed. A timely MOVE to the habitual place in future B helps on both axes for an informed or trusting resident. A timely MOVE to a place the household doesn't accept saves effort here, because the counter is clear, but costs burden. A delayed MOVE, after the household's own clearing opportunity, saves no effort but reduces burden. WHEN errors show up in effort, WHERE errors in burden, missed opportunities only in burden. These are four separate cells, not points on one matched trade-off curve."
### Numbers (receipt_table.json, cells_context_v1; pooled over households where the probe fired)
- premature → habitual, future A, unaware (search or trust): ΔE_H −8.93 ± 1.80 s, ΔM_h +0.0001, n = 86, 0 help / 86 harm. attr_v2 −12.93. Informed: 0.0 (access-walk diagnostic −0.96 s).
- timely → habitual, future B, informed or trust: +7.65 ± 1.79 s, ΔM_h +0.0577, n = 74, 74 help. (unaware + search: +4.59 ± 2.28.)
- timely → non-acceptable, future B, informed: +9.6 s (sd 0), ΔM_h −0.0723, n = 34, 34 help on effort; the resident's later correction adds +10.4 s of tidy, excluded from eq. 1.
- delayed → habitual: 0.0 s; ΔM_h +0.0879 (future A, n = 22 per resident-factor cell) and +0.0742 (future B, n = 4).
- Pooled n counts episodes (household × seed), not independent people; sd comes only from exogenous duration draws; no inferential statistics.
### Discrepancy to know
The dossier quotes "wrong WHEN −10.6 s" and "−0.071"; those are single WP3 examples (K_AA s141, K_BA s141). The slide uses the pooled WP6 cells (−8.9 s, −0.072).
### Supported vs unsupported
Supported at T1 under the scripted resident: eq. 1 assigns WHEN errors to effort and eq. 5 assigns WHERE errors to burden. Unsupported: anything about real human effort; any ranking of methods (benchmark audit: construct circularity, since resident and meter share one scripted model).
### Sources
W11/experiments/P4/WP6/receipt_table.json; W11/experiments/P4/WP6/REPORT.md (Results, Benchmark audit).

## S30
### Objective
Show that intervention consequences depend on assumed human behaviour.
### Say
"Two examples where the robot does the same thing and only the resident assumption changes. Left: a timely MOVE to the habitual place in future A, correct by both WHEN and WHERE. If the resident is unaware and verifies at cleanup, it costs 3.7 seconds. If informed, or if they trust it was put away, it costs nothing. Right: moving the spice to a place this household accepts but doesn't use habitually. Next day, under memory-first search, it's free. Under context-conditioned search, where people start activities by reaching for the habitual place, it costs 7.5 seconds on average. We wrote these hypotheses down ourselves. This shows the metric is sensitive to them; it says nothing about which is true for real people."
### Numbers
- Left (WP6, context_v1, future A, timely → habitual, n = 86): unaware + search −3.65 ± 2.27 s (64 harm / 22 neutral); informed 0.0; unaware + trust 0.0. ΔM_h +0.050 in all three.
- Right (WP3 two-session matrix, dep-v1, K_AB + K_BB × seeds 140–179, 80 matched pairs per cell, day-1 ΔE_H): memory_first + informed 0.0 (80/80 neutral); context_v1 (informed or unaware) −7.5 ± 4.1 s (73 harm / 7 help). Not shown: memory_first + unaware −3.2 ± 5.5 s.
### Interpretation
For a learner, the human model is not a nuisance parameter: awareness and search change the sign of the same MOVE's effort. Either the learner infers these per household, or the study fixes them and says so.
### Metric limitations to mention if asked (detail on S31)
Extra nominal walking may be uncharged; corrections inside habitual tidy-up are excluded; burden doesn't apply while an object is needed; times are not calibrated against people; the witnessing mechanism has a timing artefact.
### Sources
W11/experiments/P4/WP6/receipt_table.json; W11/experiments/P4/WP3/REPORT.md §C; W11/experiments/P4/WP3/two_session_matrix.json; figP4_4 (inspected only, not used).

## S31
### Objective
Be explicit about what the metrics can't see.
### Say
"Six limitations we documented rather than patched. An informed resident walks further to the new place, and that walk counts in no category. If a bad placement is fixed during habitual cleanup, that's tidy time and invisible to eq. 1. Burden is zero while an object is needed, so premature MOVEs cost no burden. The time model is declared, not measured. The witnessing rule is an artefact. And the resident and the meter come from the same scripted model, so we can't claim anything about real human effort. There's no human-subject validation yet."
### Details
- Uncharged walking: paired access-time diagnostic d_access −1.0 to −1.8 s in WP6 premature-informed cells.
- Tidy-hidden: future B informed non-acceptable: +10.4 s tidy.
- attr_v2 (failed expected-location access charged as find) changes only WHEN-error cells (+4 s); reported beside the frozen p2-v1 metric, never replacing it (Ruby decision pending, final report §8 g).
- Horizon convention: an effort action in progress at T is not charged (p2-v1); audited in Phase III WP4.
### Sources
W11/experiments/P4/WP6/REPORT.md (Blind spots, Benchmark audit); W11/experiments/P4/WP3/REPORT.md §A, §D; app:experiments/w11/p2/hh2/meter.py (horizon_in_progress).

## S32
### Objective
Major transition: obtaining human evidence is itself a scientific problem. Introduce the three levels.
### Say
"While wiring the human into the loop, we hit a second problem: getting evidence about the person at all. There are three different questions. Is a person there? Which object is where? Did the person use, move, or finish with an object? Answering the first doesn't answer the others. In our replay study, the wall camera detected the resident every time, and the robot parked behind them never did. With distinguishable objects, identity was recovered 82 to 100 percent of the time; with identical-looking objects, only 1 to 5 percent after the resident had handled them. And for interactions, we matched 23 to 48 of 48 non-use events depending on the configuration, while 'use' itself has no recogniser at all."
### Numbers (WP1, distinguishable objects unless stated)
- Person detected: O3/O4 external 55/55 (5 s stream 644/644); O0 park pose 0/55; O1 54/108; O2 0/61. Person visibility was 100 % geometric everywhere; "detected" is the implemented A5 output.
- Objects identified (of resting-object captures): O0 82 %, O1 59 %, O2 76 %, O3 60 s 82 %, O3 5 s 100 % (7,363/7,363). Lookalike: 16–323 of 622–7,363 = 1–5 %, 0 wrong reports.
- Events: 48 non-use events (retrieve, park, resume, put-back, clear, relocate, leave) over 4 traces; recognised 23–48 depending on configuration; 16 'use' events: geometric visibility only.
### Interpretation
For WHEN learning, the robot needs interaction history and object identity, not presence detection. This is an information limit, not just a pose-estimation problem.
### Sources
W11/experiments/P4/WP1/REPORT.md §C–E + Interpretation; W11/experiments/P4/WP1/wp1_table.json.

## S33
### Objective
Show actual camera evidence: the same instant from four viewpoints.
### Say
"This cycles through ten moments of a recorded cooking trace, replayed in PrplLab3D. The big image is our evaluator overview, not a robot sensor. The four small images are what each camera actually renders, with the detector output: green boxes are depth instances, white is the person decision. Watch the onboard wrist view behind the resident: person 'unknown', and the prep slot hidden whenever the resident stands in front of it. The external views see over the resident."
### What exactly is shown
- Source: W11/experiments/P4/media/V1_observation_comparison.mp4 (sha256 8ebdb15b…), 10 moments × 3 s holds; GIF = 10 frames × 3 s at 1600×900. No interpolation; this is a slideshow of real renders.
- Replay of hh2 T1 trace H_AA seed 100 future A (Never policy), robot images with TinyRenderer (the A5 calibration renderer), overview with EGL. Per-frame detectors without tracking (identity continuity is not applied in V1). Distinct object colours are a declared variant.
- Provenance detail: frame footers say "app d8566d1" (rendered at that commit), while the media manifest lists code SHA 0dca140. The per-frame detector outputs do not depend on the later continuity commits; still, note it.
### Sources
W11/experiments/P4/media/MEDIA_MANIFEST.json (V1); W11/experiments/P4/media/keyframes/V1_observation_comparison_m00–m09.png.

## S34
### Objective
Explain the physical reasons onboard observation struggles at a counter.
### Say
"A side view of the counter. The robot's base camera sits at 34 centimetres, pitched 45 degrees down, so it sees floor, never the 83-centimetre worktop. The wrist camera can see the counter only in a declared 'observe' arm pose, which lifts it to about 1.26 metres. But the resident stands between the robot and the counter, so the prep slot is hidden from the park pose. Our person detector was tuned on Shelf3D views at 2 to 3 metres and misses a person at 1 metre. Getting another viewpoint means driving: 13 seconds between views in the two-view routine, 114 metres per 80 minutes. A camera on the wall at 1.95 metres simply looks over the resident."
### Details
- Geometry from the PyBullet AABB probe (WP1.A): countertop Cabinet1.003 x ∈ [−0.19, 0.72], y ∈ [1.39, 2.02], top 0.828 m; upper cabinets z ≥ 1.25 m. Robot park P_back (0.30, 0.20, π/2); resident COUNTER_FRONT (0.15, 1.02); external corner mount (−0.12, 1.05, 1.95), ceiling (0.30, 0.90, 2.45).
- Base camera 640×360, 52°, 0.335 m, pitched 45° down. Wrist 640×360, 42°; in the home arm configuration it looks at the robot's own base, hence a declared observe configuration (elbow −1.3 rad) from a small FK grid: 5/5 counter slots in view from P_back when nobody stands there.
- Static study (16 scenes × 5 viewpoints): from P_back the prep slot is "unobserved" when the resident stands front-left or front-right (spice 262–324 px vs 1,370 px absent); touching objects merge into one cluster from every viewpoint; held objects never reported.
- The figure is a schematic side view in the y–z plane (the external corner camera is laterally offset in x).
### Sources
W11/experiments/P4/WP1/REPORT.md §A, §C; W11/experiments/P4/WP1/static.json.

## S35
### Objective
Present the observation-configuration study as a scoped feasibility study with two comparisons.
### Say
"We replayed four recorded cooking traces and rendered, at each capture's own timestamp, what different observation configurations would see. Two comparisons. At the same one-minute sampling: parking behind the resident matched 32 of 48 events; driving to two viewpoints every minute matched fewer, 23, and cost 114 metres of driving; looking again only when the evidence is unclear matched 32 for 19 metres; one elevated wall camera matched 40 with no motion. Second, the same wall camera at 5 seconds instead of 60 matched all 48. So under these configurations, moving the robot to look did not buy more evidence, and sampling rate mattered most."
### Experimental design
- 4 traces = hh2 Interrupted Cooking T1 runs (Never policy), H_AA / H_BB × dev seeds 100–101, 80 min each, plus a declared use-and-return micro-trace (S36). Robot-side images TinyRenderer, identity continuity v2.2, distinguishable object appearance (declared variant).
- Configurations: O0 fixed onboard (P_back, base + wrist every 60 s); O1 two-view routine (P_left + P_right every epoch, nearest first); O2 bounded adaptive (O0 + ≤ 1 extra side view per epoch on a PUBLIC trigger, budget 20 per 80 min); O3 external corner RGB-D every 60 s; O3-5s every 5 s; O4 = O0 + O3.
- Costs from declared kinematics (base 0.5 m/s, rotation 1.0 rad/s, arm reconfiguration 2 s, capture 0.5 s): O1 113.7 m and 438 s of declared observation time per 80 min; O2 18.8 m, 142 s. Every onboard configuration keeps the robot within 1 m of the resident ~13.5 min per episode: an interference proxy, not annoyance.
- Event metric: public observation-derived events matched to evaluator events (retrieve, park, resume, put-back, clear, relocate, leave). It is not general human-action classification.
### Qualifications (must be said)
Replay, not concurrent simulation: the resident does not react to the robot's observation motion and the robot motion is not executed (V2 teleports the robot along the declared path). The onboard person detector has a near-range calibration mismatch (0/55 is partly a detector problem). The 48 events exclude 16 'use' events (no recogniser). Lookalike objects: identity lost after handling in every configuration (S50). Processing cost: 5 s stream ≈ 12× (214.5 s vs 18.2 s per 80 min).
### Do not claim
That active observation is fundamentally inferior to external sensing. The conclusion is scoped to these configurations, this kitchen, this detector.
### Likely questions
- "Does the observation study actually execute robot motion?" No: travel and time are computed from declared kinematics in a replay.
- "Why do we need an external camera?" In this kitchen and with this detector, it was the only configuration that saw the person and recovered all non-use events; it is a declared infrastructure + privacy assumption (S46).
### Sources
W11/experiments/P4/WP1/REPORT.md §B, §D/E; W11/experiments/P4/WP1/wp1_table.json; W11/experiments/P4/media/V2 (inspected, not embedded).

## S36
### Objective
Temporal observability: identical snapshots can hide an interaction.
### Say
"A tiny example that matters a lot for WHEN learning. The resident arrives at 130 seconds, takes the spice at 133, uses it for 20 seconds, and puts it back in the same slot at 159, then leaves at 175. A camera sampling every 60 seconds captures at 120 and 180: both snapshots show the spice in its place. They're identical, so there is no evidence anything happened. A 5-second stream sees it leave and come back, though 'use' itself is still not recognised. The robot needs interaction history, not just the arrangement."
### Mechanism
Declared micro-trace in obs_study.micro_use_and_return: walk AWAY → COUNTER_FRONT 100–130 s; take 133–136; use 136–156; put back (same slot) 156–159; leave 175–205. Every 60 s configuration has no capture during the visit; O3/O4 see the resident walking away (geometric) but don't recognise it; the 5 s stream recognises pick-up and put-back from bracketing captures, and the departure.
### Interpretation
WHEN evidence is about the timing of interactions. Accurate snapshots can still miss them: this is an information limit of the sampling, not a pose-estimation problem. It interacts with censoring (S43): a missed interaction can make an interval look longer than it was.
### Sources
app:experiments/w11/p4/obs_study.py#micro_use_and_return; W11/experiments/P4/WP1/REPORT.md (use-and-return micro-trace); W11/experiments/P4/media/V2 (micro panel, inspected).

## S37
Act III divider: "Given those findings, where should the learning study start?"

## S38
### Objective
Propose a focused initial physical setting, with verification status per region.
### Say
"My proposal is to start with a bounded kitchen workspace with nearby storage, the wall-run kitchen we already have. A prep region where the resident works, a resting region next to it, the sink, and a side counter as nearby storage. The resident leaves and returns. Prep-to-resting MOVEs are strictly verified, 30 of 30 privileged and 7 of 7 sensor-derived. The side counter is planner-supported, but only 5 of 7 strict; two MOVEs had one collision-reverted step. So the two destinations are not equally reliable. Drawers and cabinets are out: no open/close skill. For sensing I'd propose one elevated RGB-D camera at 0.2 Hz or faster for the household picture, the wrist camera only for the pre-MOVE local look, the robot parked away from where the person stands, and distinguishable objects."
### Details
- Region table (WP1 §A): COUNTER_LEFT prep (strict: P3 30/30; P4 sensor 7/7 + 3/3 controls); COUNTER_RIGHT resting (same); SIDE_COUNTER (second countertop right of the sink): one added symbolic region over the unchanged upstream Place; placed 7/7, strict 5/7 (side_counter_audit 3/3 strict isolated + 12 embodied WHERE episodes with 6/8 strict); DRAWER / upper cabinets: geometric only; FLOOR not storage.
- Stale comment: the header of app:experiments/w11/p2/configs/prpl_kitchen_p4.toml still says SIDE_COUNTER is "geometric only in the embodied tier (no verified MOVE)". It predates the WP6 side-counter audit. The receipts are the evidence. The same header gives the second countertop x ∈ [1.64, 2.25]; WP1 §A says [1.64, 2.91]. Minor; flag for cleanup.
- Proposed park pose "away from the standing position" is a recommendation; all reported runs parked at P_back, ~1 m behind the resident.
### This is a proposal
It is a research choice to discuss, not a decision; the general Homeostasis formulation (WAIT / MOVE(o, ℓ), ΔE_H and M_h, public history, F1) does not change.
### Sources
W11/experiments/P4/WP1/REPORT.md §A + Recommendation; W11/experiments/P4/WP1/side_counter_audit.json; W11/experiments/P4/WP6/REPORT.md "Embodied (2)"; W11/experiments/P4/media/V3_kitchen_scope.png (inspected, not embedded).

## S39
### Objective
Show what the narrower scope keeps and defers, and the alternatives.
### Say
"The point is to narrow the physical scope without removing the scientific difficulty. We keep several meaningful objects, several activities, household-specific acceptable places, uncertain future needs, partial observation, real intervention consequences and sparse feedback. We defer whole-home navigation, cross-room tracking, arbitrary manipulation, full activity recognition, and, initially, re-identifying identical objects. The alternatives I'd like your view on: an island layout, where the robot could face the resident across the counter (we only checked visibility); investing in onboard perception instead of a wall camera; the installation and privacy cost of a camera that sees the person; and whether identity should be part of the problem rather than assumed away."
### Counterarguments (WP1 receipt)
(a) external camera = installation + privacy cost (it continuously sees the person); a robot-only deployment needs onboard event sensing we don't have; (b) evidence is from a replay with a non-colliding proxy and cubes; (c) the corner view mis-fits far objects (29–32 mm / 90° at COUNTER_RIGHT), hence the onboard local look; (d) 12× processing at 5 s; (e) 'use' and held objects unrecognised even at 5 s; (f) distinguishable objects avoid, rather than solve, re-identification; (g) island: render-only box 0.9 × 0.6 m; ceiling sees both objects; onboard sees at most one with the counter-tuned observe pose; not manipulated.
### Sources
W11/experiments/P4/WP1/REPORT.md (Recommendation, counterarguments, §C island); W11/docs/2026-12-04_phase4_evidence_dossier.md §8.

## S40
### Objective
Return to the learning objective: what legitimate information channels exist.
### Say
"What can the robot learn from? Three channels. Passive observation: what the resident does with objects while the robot waits, informative about placement habits and timing. WAITing also keeps the WHEN evidence uncensored. Implicit interaction evidence: what happens after the robot acts, for example the resident retrieves the object again or moves it. But its cause is ambiguous: a relocation might mean wrong place, wrong time, or just the search path, so we must not treat it as a known preference correction. And explicit sparse feedback: occasional messages the resident chooses to send, like 'I was still using that', 'please leave it here', 'put it here instead'. All three exist as events in the public history; no learner uses any of them yet. Silence is not consent, and ASK and INFORM are not robot actions at this stage."
### Mechanism
- history.py emits typed events (appeared, disappeared, relocated, resident arrived/left) with basis observed/inferred; fb-v1 adds resident_feedback events with basis explicit, kept apart.
- FeedbackEvidence and HouseholdBelief are reference accumulators (not learners).
### Status label
claim_status = interpretation: the three-channel framing is our proposal for the learner study; the event types are implemented.
### Sources
app:experiments/w11/p2/hh2/history.py; app:experiments/w11/p2/hh2/feedback.py; app:experiments/w11/p2/hh2/belief.py; W11/experiments/P4/WP4/REPORT.md.

## S41
### Objective
Show the feedback mechanism and why it is legitimate.
### Say
"Here is how a message gets generated. It starts from something the resident actually experiences, here: they resume cooking, look for the bowl where they left it, and it isn't there. With some probability they say 'I was still using that.' The message is delivered at the next robot epoch as a typed public event, marked as explicit feedback, and the robot records it as WHEN evidence about the bowl, linked to its own last MOVE of the bowl. The fact that the bowl moved is also seen as an observation event, but that stays a separate record. Feedback is never generated from the evaluator's correctness labels; an old trigger that did that was replaced. And generating feedback never changes the resident's actions: 0 of 960 episodes changed their outcome."
### Mechanism
- Opportunities (fb-v1, resident side, private inputs): still_using = failed RESUME expected-location access + found where they did not leave it (WHEN content); leave_here = witnessed MOVE of an object an unfinished activity needs (WHEN); not_there / put_instead (50/50) = non-resume access or cleanup finds it where they did not leave it, outside Θ (WHERE −/+); thanks = same, inside Θ and not needed (WHERE for that destination only, does not certify WHEN).
- Modes: none (0 messages); occasional (still_using 0.5, leave_here 0.5, not_there 0.3, put_instead 0.3, thanks 0.2; 70–111 delivered per 80 episodes); budget1 (≤ 1 per episode). ≤ 1 per (object, kind) per episode; separate seeded RNG stream; delivery at the next robot epoch; feedback time is not effort.
- Example (V7 trace): K_AA seed 140, unaware, occasional: resume access fails at 1043.7 s → still_using(bowl) → delivered 1080 s → when_hold[bowl] += 1, linked to the robot's MOVE at 360 s; the implicit 'relocated' event at 1080 s is separate.
- Recovered history: W05 Appendix A had CORRECTION, COMPLAINT, GOOD_JOB; GOOD_JOB fired after a "useful" robot move, an evaluator label, so it was replaced.
- Bug found in WP5: across sessions the resident's "where I left it" fell back to S0, producing feedback with no robot involvement; fixed; Never deployments now produce 0 feedback.
### Limits
Probabilities declared, not calibrated; message vocabulary authored; no learner consumes feedback; ASK/INFORM deferred.
### Likely questions
- "What's the difference between feedback and observed behaviour?" Feedback is an explicit, typed, resident-initiated statement about WHEN or WHERE content; observed behaviour is the robot's own inference from what it sees, whose cause is ambiguous.
### Sources
app:experiments/w11/p2/hh2/feedback.py (module docstring, MODES); W11/experiments/P4/WP4/REPORT.md; W11/experiments/P4/WP4/wp4_aggregate.json; W11/experiments/P4/media/V7_sparse_feedback_trace.png (inspected, not embedded).

## S42
### Objective
Explain why longitudinal deployment is needed and what the protocol is.
### Say
"Independent reset episodes can't study household-specific learning: everything resets. So we restored our original design: one household, seven observation days and then seven execution days, in one persistent world. On observation days the robot's policy runs, but every MOVE is blocked, and it only observes. On execution days it can WAIT or MOVE, and keeps accumulating experience. Object arrangement, the resident's memory and the robot's experience carry over from day to day. We ran 96 symbolic deployments, 1,344 sessions, with perfect continuity, and a short three-session embodied check in PrplLab3D. We have not run 14 continuous embodied days, and there's no learning across days yet."
### Definitions
activity instance (one program run) ⊂ session/day (own clock and exogenous schedule: tea in 0–15 min + cooking_seq in 60–75 min, 4 h measured horizon, 60 s epochs, then an unmeasured end-of-day tail where the resident finishes its agenda) ⊂ deployment (7 + 7 days, S0 once). Not carried: unfinished activity commitments (an incomplete activity is recorded; its objects stay). Independent reset episode = run_episode default, kept for matched experiments and regression.
### Numbers
96 deployments = 4 households × {Never, WaitK, BeliefRef} × {memory_first, context_v1} × 4 seeds (160–163); continuity 96/96; nothing HELD across sessions; observation-phase MOVEs executed 0 (blocked proposals 0–5,484 per cell); days with carry-over per cell 2–31 (e.g. K_AA Never s161 day 10 starts with the bowl on the prep counter → 9.6 s clearing that day). Embodied: one PrplLab3D env, 3 consecutive execution sessions (cooking_seq, 2 h each, ProbeMove spice, privileged tier, seed 104): arrangement continuity 3/3, physical state not reset, 3/3 strict MOVEs.
### Reference baselines (not methods; if asked)
BeliefRef lowers execution-phase M_h vs Never (K_AA 0.107 → 0.049; K_BA 0.233 → 0.095) while C_H rises (K_AA 81 → 139 s); WaitK raises both in K_AA/K_BA.
### Still to audit before a formal learner study
Open temporal intervals at the day boundary, global time semantics across sessions, tracker continuity across sessions in the sensor tier, cross-session evidence handling (IntervalLedger, F1 clarification). Three deployment-only bugs were found and fixed (full worktop → objects HELD across sessions; infeasible profile capacity → households v1.1; cross-session feedback provenance).
### Discrepancy to know
The WP5 receipt header says "embodied continuity NOT run", while its body and wp5_embodied.json report the 3-session check as done. The body + JSON are the evidence; the header line is stale.
### Sources
app:experiments/w11/p2/hh2/deployment.py (module docstring); W11/experiments/P4/WP5/REPORT.md; W11/experiments/P4/WP5/{wp5_aggregate.json, wp5_embodied.json}.

## S43
### Objective
Introduce intervention-conditioned censoring (approved F1) and the proposed clarification, without proposing an estimator.
### Say
"One more difficulty that comes from the robot's own actions. Suppose the resident puts an object down and leaves at time s_i. If the robot waits, it eventually sees when the resident comes back for it: τ_i is observed. If the robot moves the object at m_i, it can never find out when the resident would have come back under the no-touch continuation. All it learns is that it was longer than m_i minus s_i. What it sees afterwards, a retrieval from the new place or a search, is a different event. So the data the robot learns WHEN from depends on its own past decisions, and WAIT versus MOVE becomes an exploration–exploitation trade-off, without any new action. That part was approved last week as F1. The proposed clarification, not yet approved, is about partial observation: an interval only counts as right-censored if we actually confirmed the object stayed on the workspace at every observation. Otherwise it's interval-censored or missing."
### F1 (approved 2026-12-03)
A parked interval i opens when o is seen resting on the workspace while the resident is not detected there (s_i, public). τ_i (private) = time until the resident next interacts with o under the no-touch continuation (∞ if none before T). A MOVE at elapsed time m_i makes τ_i unobservable; at best the robot observes (min(τ_i, m_i), 1[τ_i ≤ m_i]) with T-censoring. R1: censored intervals are data ("τ > m"), not "no return"; the reference accumulator's p_return currently excludes censored_robot intervals (complete-case), which is unbiased only if censoring is independent of τ, which it isn't (MOVEs depend on the same history). R2: report resolved vs censored counts. R3: evaluate over the whole experience from e = 1, never only at convergence.
### C1–C4 (PROPOSED, Ruby decision)
C1 origin at s_i; presence without an observed interaction neither resolves nor restarts. C2 valid right-censoring only if o was observed on the workspace at every robot observation in [s_i, m_i] under a declared coverage assumption; otherwise interval-censored or missing. C3 unobserved ≠ negative. C4 observed events are interval-censored by the observation schedule.
### Connection to S36
Missed interactions (a 20 s use-and-return between snapshots) make a resolved interval look censored or longer; partial observation and censoring interact.
### Do not present
Any survival model, Bayesian model or RL algorithm; none is selected (F1 §3).
### Sources
W11/docs/2026-12-03_formulation-addendum-F1_when-censoring.md; W11/docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md; W11/experiments/P2/REPORT.md (G3 censoring counts 4–12 per household by e5).

## S44
### Objective
State the next scientific question in one sentence.
### Say
"So the question I'd like the next stage to answer is: how can a robot efficiently learn household-specific WHEN and WHERE decisions from limited, partially observable, intervention-dependent evidence and sparse feedback? Every word comes from something we hit this week. Short interactions and 'use' go unseen. The robot's own MOVEs censor the WHEN evidence. The consequence of a MOVE depends on how the person searches and whether they know. And feedback is sparse, and silence means nothing."
### Interpretation
This is the science-thread slide for Mentor Lens 7: the engineering of Acts I–II defines exactly which evidence a learner can legitimately obtain and which confounders it must handle. No learning method is selected yet.
### Sources
W11/docs/2026-12-04_phase4_evidence_dossier.md §2; F1 addendum; this deck S32–S43.

## S45
### Objective
Separate verified, scoped/candidate and open, so the advisors know what we're actually claiming.
### Say
"To be precise about status: verified, at the stated tier, are the sensor-derived MOVEs with distinguishable cubes, the metric separation under the scripted resident, the deployment protocol's continuity, and the feedback channel's generation rules. Scoped or candidate: context search, fb-v1 and dep-v1 are candidates, not defaults; the side counter is 5 of 7 strict; the observation study is a replay; identical objects fail closed but aren't re-identified. Open: there is no learning method yet; human time isn't calibrated and nothing is validated with people; 'use' and held objects aren't recognised; the F1 clarification and cross-session time semantics need a decision; and we have to decide which human model the learner assumes."
### Notes on "verified"
Verified means "receipt + code + test at that tier", not REVIEWED: Phases I–IV are EVIDENCE_READY, none REVIEWED by Ruby yet (STATE.md). Lens verdicts: Lens 1 (general case) CONCERN throughout: one kitchen, two cube proxies, authored households.
### Sources
W11/sessions/2026-12-04_phase4-final-report.md §2, §6, §8; W11/docs/2026-12-04_phase4_evidence_dossier.md §8; CONTEXT/STATE.md.

## S46
### Objective
Ask for three decisions, each with a reasoned recommendation.
### Say
"Three decisions I'd like your input on. One, physical scope: I recommend we start the learning study in the bounded wall-run kitchen, keeping the general formulation, with an island layout as a later variant. Two, information assumptions: I recommend we assume one declared elevated RGB-D at 0.2 Hz or faster, a wrist local look before acting, and distinguishable objects; treat 'use' as unobserved; and report the information budget with every result. Three, direction: I recommend we design the learner study on the symbolic 7+7 deployment, with censoring-aware WHEN estimation, WHERE learned from placements plus feedback, and the human's search and reaction modelled as household parameters, using the sensor tier as an embodied check. What I'm least sure about is the second: what is the minimum human–object evidence a WHEN/WHERE learner actually needs?"
### Why these recommendations (evidence)
1. Scope: prep → resting strictly verified in both tiers; side counter partially; the kitchen keeps every Homeostasis difficulty (S39); whole-home adds navigation/tracking problems orthogonal to WHEN/WHERE.
2. Information: only the external stream saw the person and recovered all non-use events (S35); 60 s misses short interactions (S36); lookalikes fail closed (S21); privacy/installation is the cost, stated.
3. Direction: censoring is structural (S43); human-model sensitivity is large (S30); dep-v1 gives the persistent data unit (S42); T1 is fast enough for matched learner studies and the 7/7 sensor tier matches T1 outcomes in the embodied checks (WP6 12/12 tier-consistent).
### Open sub-questions (from the final report §8)
(d) identity: distinguishable objects vs re-identification as part of the problem; (e) human model fixed or inferred; (f) dep-v1 + fb-v1 as the learning protocol; (g) attr_v2 beside eq. 1?; (h) IntervalLedger + F1 C1–C4, default embodied tier.
### Status
All three are proposals for discussion; none is approved. Do not record them as decisions until Ruby (and the advisors) decide.
### Sources
W11/sessions/2026-12-04_phase4-final-report.md §3, §8; W11/docs/2026-12-04_phase4_evidence_dossier.md §8 (questions 1–7).

## S47
Backup divider.

## S48
### Objective
Answer "what does strict mean?" and "what is still privileged?".
### Details
Strict contract (PrplCounterWorld.robot_move, evaluator side, simulator truth): intended target only grasped (grasped_sequence == [target]); final placement = intended region; trajectory-max non-target displacement < 5 mm; hand empty; 0 collision-reverted steps; full retreat. Placement alone ("placed = True") is not strict: the side counter has placed 7/7 but strict 5/7.
Privileged inputs remaining in the sensor tier: empty-scene background depth (captured once with all boxes removed), the S0 identity seed, declared kitchen geometry / object model / camera mounts, and the strict scoring itself (never fed back to the robot).
### Sources
app:experiments/w11/p2/hh2/prpl_env.py (robot_move); W11/experiments/P4/WP2/REPORT.md §B, §D; W11/docs/2026-12-04_pipeline_explainer.md row 10 + "What is still privileged".

## S49
### Objective
Answer "what happens when identity is ambiguous?" with the honest history.
### Details
- N1 control: lookalike swap while unobserved for 300 s. Pre-fix, the A4 tick rule treated a track seen at the previous tick as continuous however long ago; the robot moved the BOWL instead of the spice (non-target displaced 1,502 mm); the strict contract flagged it. Fixed in v1 (time restriction); now refused as ambiguous.
- v2 (tick rule ≤ 90 s, appearance + competitor consistency), v2.1 (rest rule, no effect: hypothesis wrong), v2.2 (off-support instances never consume a household identity; root cause instrumented: lookalikes swapped in the resident's hand between 5 s captures): failing trace lookalike 230 wrong → 0; distinct 5 s stream 1,915/1,915.
- The frozen A4 code is untouched; rules live in the perception_core wrapper. Live WP2 loop identical under v1/v2/v2.2 (15/15 rows). Known residual risk: within-epoch (< 90 s) lookalike swaps are undetectable by snapshots.
### Sources
W11/experiments/P4/WP2/REPORT.md (Controls; identity-continuity table); W11/experiments/P4/SOURCES.json (archived v1/v2 outputs).

## S50
Full WP1 table for questions (distinguishable objects). Columns: person detected (of present captures), objects identified (of resting captures), non-use events recognised (of 48), base travel per 80 min, time within 1 m of the resident. Views and processing time per configuration are in the receipt (O3-5s: 961 views, 214.5 s processing vs O3 81 views, 18.2 s). Lookalike row summary on the slide. Source: W11/experiments/P4/WP1/REPORT.md §D/E; wp1_table.json.

## S51
Probe cells with n, for questions about S29–S30. All from receipt_table.json cells_context_v1. "help/harm" = episodes with ΔE_H > 0 / < 0. Delayed: n = 22 (future A) and 4 (future B) per resident-factor combination; fired only when the household skipped its own cleanup (most episodes: missed). Premature never fires in future B (not_fired_by_arm_future: 444/444). Witnessed rows omitted (artefact). Source: W11/experiments/P4/WP6/receipt_table.json.

## S52
Search-order detail for questions about S13–S15. memory_first = legacy p2-v1 default (byte-identical G4_v2 regression after the change); context_v1 = candidate, not default. recent_s (recency) is off in all reported runs. fallback "random" uses a separate seeded stream (search_rng). Memory is placement-level. Source: app:experiments/w11/p2/hh2/resident.py; W11/experiments/P4/WP3/REPORT.md §B.
