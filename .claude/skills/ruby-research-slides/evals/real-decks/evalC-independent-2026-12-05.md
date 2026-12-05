# W11 deck (meeting 2026-12-07): Gate A + Gate B, evaluation run of `ruby-research-slides` v0.3

Status: evaluation artefact, not a real deck build. Gates A and B ran back to back without Ruby's stops. The questions I would have asked at each stop, and the assumptions I made instead, are listed at the end of each gate.
Inputs: `skill/SKILL.md` and `references/*`, `content_brief.md` (treated as knowledge, not as a slide list) and `agreed_narrative.md` (authoritative for beats, order and emphasis).
Also read, to check claims: `CONTEXT/STATE.md`, `CONTEXT/MENTOR_LENS.md`, `docs/2026-12-04_phase4_evidence_dossier.md`, `experiments/P4/WP1/REPORT.md`, `WP6/REPORT.md`, parts of `WP2`–`WP5/REPORT.md`, `experiments/P4/media/MEDIA_MANIFEST.json`, and `households_kitchen_p4.toml` plus `hh2/activity.py#cooking` in `code/homeostasis_p4_worktree`. I confirmed the worktree is at `0dca140` and clean.
Markers: **†** = a path cited from the brief or receipts that I did **not** open in this run. ★ = key finding.

---

# GATE A: Narrative and selection (`<stem>-narrative.md`)

## A.1 Audience and what they already know
- **Who:** Tom (advisor) and Yixuan (mentor), both TAMP and robotics experts who have followed the project since W01. *Assumed:* nobody else presents, and Greg is not attending.
- **What they already know:**
  - the W09 deck: a perception-grounded mobile-manipulation pipeline, GDR placement and two planners
  - the W07 formulation ("From Tidying to Helping": Interrupted Cooking, ΔE_H and M_h). Tom liked both the activity and the metrics.
  - their own W09 feedback (MENTOR_LENS §A): close the human loop before polishing perception, handle different preferences, explain how human observation works, and answer how a full physical simulation is reconstructed from partial views
- **What they don't know yet:**
  - the whole W11 system (Phases I–IV)
  - the F1 censoring addendum (approved by Ruby 2026-12-03, without them)
  - the observation study and the identity failure
  - the proposed kitchen scope
  - the fb-v1 feedback channel and the dep-v1 7+7 protocol

## A.2 What they should leave with (three things)
1. The human loop is closed: a scripted resident with a private model and a robot that uses only public information act in one world, and a sensor-derived MOVE executes physically when objects can be told apart.
2. Building the loop showed that the hard part is the evidence, not the manipulation. The same MOVE helps or hurts depending on a future the robot cannot see, and the human evidence that would reveal that future is physically hard to get (identity, sampling rate, viewpoint).
3. We propose to narrow the physical setting (a bounded kitchen, an external camera, distinguishable objects, a 7+7 persistent deployment) while keeping the WHEN/WHERE learning problem intact, and we need their decision on that.

## A.3 Narrative: beats in Ruby's agreed order
Pattern: weekly progress, structured in the three acts Ruby agreed. Beats are her bullets; I split two bullets into two messages each.

| Beat id | One sentence | Key | Main slides | Minutes (assumed) |
|---|---|---|---|---|
| `recap` | W09 reached manipulation, and you asked us to close the human loop, so that is this week's objective | | 1 | 1.0 |
| `loop-demo` | The complete resident–robot loop runs in PrplLab3D (scripted resident, probe decision, simulation) | | 1 | 1.5 |
| `architecture` | The resident's private model and the robot's public history meet only through the shared physical world | | 1 | 1.5 |
| `human-model` | Placement is set-valued per household, activities are authored scripts with a private branch, and search depends on context | | 3 | 3.0 |
| `robot-pipeline` | MOVE becomes motion through a planning world rebuilt from permitted sources, giving 7/7 with distinct objects and refusal with lookalikes | | 2 | 2.0 |
| `same-move` | The same MOVE changes the resident's effort by −7.0 s or +2.0 s depending on her future | ★ | 2 (1 build) | 2.0 |
| `effort-burden` | Effort sees WHEN errors and Burden sees WHERE errors; the resident's knowledge can flip the sign | ★ | 2 (1 build) | 2.5 |
| `observation` | Seeing her is not seeing what she did. In our tests, moving the robot to look did not pay, sampling rate dominated, and short interactions vanish between snapshots | ★ | 5 (2 builds) | 5.0 |
| `bounded-kitchen` | Proposed: a bounded wall-run kitchen with an elevated external camera, which keeps the same WHEN/WHERE problem in a smaller world | ★ | 1 | 2.0 |
| `learning-channels` | The robot can learn from passive observation, from what happens after its MOVE, and from sparse feedback, and never from the private cause | | 1 | 1.5 |
| `deployment` | Learning is studied over 7 observation days plus 7 execution days in one persistent household, not in reset episodes | | 1 | 1.5 |
| `learning-question` | MOVEs censor the robot's own WHEN evidence, which raises the next question: how to learn WHEN/WHERE from limited, intervention-dependent evidence | | 1 | 1.5 |
| `decisions` | Three decisions today (scope, sensing, first learning study), each with a proposed answer | | 1 | 2.0 |

## A.4 Questions for the advisors
Each question is phrased so it can be answered in the meeting. The proposed answers are Ruby's to approve; the deck labels them "Proposed".
1. **Physical scope:** start with the bounded wall-run kitchen (prep, resting, side counter) and keep the general formulation unchanged? *Proposed: yes. An island layout stays an alternative and is in backup.*
2. **Sensing assumption:** is a declared elevated external RGB-D at ≥ 0.2 Hz, together with distinguishable objects, an acceptable first assumption, with re-identification deferred? *Proposed: yes. Privacy and installation cost are stated.*
3. **First learning study:** design the WHEN/WHERE learner on dep-v1 (symbolic tier), with the sensor tier as the embodied check, using passive, implicit and sparse-feedback evidence and treating censoring explicitly? *Proposed: start the design.*

The dossier's §8 Q5 (which human search model to assume) and Q7 (readiness) fold into Q3 and are covered in its notes.

## A.5 Budget
- **Messages: 18.** W09 had 14, W03 18, W07 13.
- **Main slides: 23** = 1 cover + 18 message slides + 4 Morph build states + 0 dividers.
- **Backup slides: 8.**
- **Speaking time:** ≈ 27 min under the assumed 25–30 min slot, followed by discussion.
- **Visible native words:** target ≤ 400 across the main deck, no slide above ~35.
- **Excess over W09 (+4 messages), one line each:**
  - `architecture`: the advisors have never seen the W11 system, and the information boundary is Lens 2 and 3.
  - Search, as a separate message: it is the mechanism behind the −7.0 s harm in `same-move`; without it the sign flip is unexplained.
  - Planning world, as a separate message: it answers Yixuan's open W09 question ("reconstruct and simulate", Lens 3).
  - Channels and 7+7 on separate slides: they are two separate agreed-narrative bullets, and both feed decision 3.
- **Section balance:**
  - Act I: 8 slides, ≈ 9 min
  - Act II: 9 slides, ≈ 9.5 min
  - Act III: 5 slides, ≈ 8.5 min

  "Built" never exceeds "found plus where next".
- **Placement:**
  - The first key finding is on slide 10 (43 % of the main deck), and the observation finding starts on slide 14 (61 %).
  - The focused-setting proposal is on slide 19 (83 %). That is later than the "first half to two thirds" rule, because Ruby's agreed narrative places it in Act III. This is flagged, not silently resolved.

## A.6 Evidence checks done at Gate A (selection depends on them)
| Claim in brief | Result |
|---|---|
| WP6 table (−8.9 s / ≈0; +7.7 s / +0.058; +9.6 s / −0.072; 0 s / +0.074…+0.088) | **[verified]** against the WP6 receipt. Missing qualifiers: the −8.9 s row is *future A, unaware* (the informed resident gives 0.0 s), and the delayed MOVE "fired only when cleanup was skipped (most episodes: missed)". |
| Dossier §5 numbers (−10.6 s, −5.8 s, −0.071) differ from the WP6 numbers | **[verified]** cause: dossier §5 quotes WP3 single-seed examples (K_AA/K_BA s141, n = 1), and WP6 reports pooled cells. The slides use the WP6 pooled cells; the WP3 numbers are omitted. |
| −7.0 s / +2.0 s, 7/7 strict, 0/7 lookalike | **[verified]** in the WP2 receipt (L17–19). STATE gives +2.0 = avoided recover 6.0 − added find 4.0 (that goes in the notes). |
| Observation table (32/23/32/40/48 of 48; 0/114/19/0/0 m) | **[verified]** in the WP1 receipt (113.7 m and 18.8 m before rounding). |
| Use-and-return: 20 s between 60 s snapshots | **[verified]** in WP1 (visit 130–175 s, same slot). |
| TOML excerpt `theta.spice` for A and B | **[verified]** in `households_kitchen_p4.toml` L63 and L71. Representative parameters: `cook_away_min` A [3,8] / B [12,25], `future_A_prob` 0.7/0.3, `cleanup_prob` 0.9/0.5. |
| `cooking()` pseudocode in the brief | **[verified: differs from the code]**: future A re-acquires **both** spice and bowl in the RESUME context. Future B acquires the bowl, clears PREP keeping the bowl, and abandons the activity if PREP stays occupied. The branch is a sampled private variant (`future_A`/`future_B`), not `intention.needs_spice_again`. |
| Side counter "5/7 strict" | **[verified]** in WP6 and WP1 (placed 7/7, strict 5/7). |
| 96 deployments; 3-session embodied check | **[verified]** in WP5 L9 and L19 (1,344 sessions, 96/96 continuity). The WP5 header still says "embodied continuity NOT run", a stale header already logged in STATE. |
| WP3 0.0 s vs −7.5 ± 4.1 s | **[verified]** in WP3 L25 and in the WP6 benchmark-audit row (80 matched pairs per cell). |
| COUNTER_RIGHT | **[verified discrepancy, STATE L14]**: it is *storage* in the P3 binding used by V6 and V9, but the *resting region* in `prpl_kitchen_p4`. It affects the wording on slides 8, 10 and 19. |
| Onboard person detection 0/55 | **[verified]**: a near-range detector calibration miss, not invisibility (100 % geometric visibility). The camera-comparison slide must say so visibly. |

## A.7 Selection: every brief item in one bin
Bins 1–4 are in the table. Bin 5 (omitted) is the list in A.8. Slide numbers refer to Gate B.

| Brief item (§) | Bin | Where and why |
|---|---|---|
| Overarching goal; W09 recap; the five W09 feedback points (5.1) | essential | #2: map plus 4 objective fragments. The goal sentence goes in the notes. |
| Loop demonstration: resident, objects, observation, WAIT/MOVE, manipulation, reaction (5.2) | essential | #3, from V6. The qualifiers "scripted · probe · simulation" stay visible. |
| Architecture and public/private boundary; the five forbidden information types (5.3) | essential | #4. The full list of forbidden types goes in the notes; the visible slide marks it with the red ✗ group. |
| Different MOVE → different world → different behaviour (5.3) | evidence | #4, as the label on the loop arrow |
| Acceptable vs habitual placement, set-valued (5.4) | essential | #5 |
| Two timing × two placement profiles = 4 authored households (5.4) | evidence | #5, one caption line |
| TOML excerpt, shortened (5.4) | notes | #5. The drawing shows the same content (see QA-9). |
| Representative parameters; presets change several parameters at once; not factorial (5.4) | notes | #5 (LIMITS) |
| Five layers: profile, intention, program, primitives, world-conditioned behaviour (5.5) | notes | #6 (MECHANISM) |
| Interrupted Cooking with futures A/B; the robot doesn't know the branch (5.5) | essential | #6 |
| "Script authored, outcomes generated by the world" (5.5) | essential | #6, as the slide's message |
| Pseudocode of `cooking()` (5.5) | evidence | #6, adapted to the real code (A.6) |
| Controller timing and when actions take effect (5.5) | notes | #6 |
| START/RESUME search (context_v1); legacy memory-first model kept (5.6) | essential | #7, labelled a hypothesis |
| Search sequence, fallback order, memory provenance, recency; habitual cleanup context (5.6) | notes | #7 |
| Tea extensibility (5.7) | notes | #6, IF ASKED: one function of about 40 lines, a registry/REQUIREMENTS entry and a config block; `draw_intentions` got a generic branch; deployments needed `make_room`; still authored; no concurrent activities (QA-5) |
| MOVE(spice, COUNTER_RIGHT) vs physical motion (5.8) | essential | #8 |
| Sensor observations: RGB-D, intrinsics, depth → 3D, background and geometry priors (5.8) | notes | #8 (DETAIL) |
| Detection vs identity; correspondence; public-history construction (5.8) | notes | #8 and #9; visibly carried by the 0/7 lookalike result |
| WAIT/MOVE decision; the learning algorithm is future work (5.8) | evidence | the "probe, not learned" qualifier on #3 and #8 |
| Local observation before a MOVE; region-level vs pose-level information; ≤ 1.9 mm / 0.2° (5.8) | notes | #8. The visible tag is "wrist look". |
| Execution world vs planning world; provenance of each field; built from NaN (5.8) | essential | #8 |
| Truth-perturbation test and its scope; unknown-occupancy modes (5.8) | notes | #8 (LIMITS) |
| KinDER BilevelPlanningAgent, reused rather than a new TAMP method (5.8) | evidence | #8, one label |
| CounterPick mechanism (5.8) | backup | B7, plus one physical sentence in the notes of #3 |
| 7/7 strict sensor-derived; outcomes identical to privileged; lookalikes 0/7 (5.8) | essential | #9 |
| Earlier wrong-object failure (5.8) | notes | #9: it explains why identity matters; the strict check caught it |
| Limits: 2 cube proxies, declared priors, 60 s epochs, open-loop execution, non-colliding proxy, unknown obstacles (5.8) | evidence | #9, as a short visible qualifier; the full list goes in the notes |
| Symbolic kitchen, 5 s replay and 7 MOVEs are separate experiments (5.8) | notes | #9 and #15: the tier is stated per slide and never merged |
| W07 motivation: correct placement ≠ help (6.1) | essential | #10 |
| V9 matched demonstration (6.1) | evidence | #10 |
| −7.0 s / +2.0 s, simulated (6.1) | evidence | #11 |
| Human Effort and Preference Burden as two separate outcomes, no scalar (6.2) | essential | #12 (axis definitions) |
| Equations eq. 1–3; matched Never reference; tidy excluded (6.2) | backup | B2 and the notes of #12 |
| Resting-arrangement expectation; in-use vs released objects; two acceptable places with equal burden but different effort (6.2) | notes | #12. The embodied 4.0 vs 9.8 s result (n = 1) goes under IF ASKED. |
| Purpose of the probe study; probes ≠ policies (6.3) | evidence | #12 caption |
| Matched design and 15,360 episodes (6.3) | backup | B3 |
| The four WP6 cells (6.3) | evidence | #12 |
| Shared-knowledge failure: a correct WHEN/WHERE MOVE still costs effort when the resident is unaware (6.4) | evidence | #13 (build) |
| Search-hypothesis sensitivity: 0.0 s vs −7.5 ± 4.1 s (6.4) | backup | B4 (QA-4) |
| Metric limitations: uncharged walking, tidy excluded, burden 0 while an object is needed, uncalibrated time, witnessing artefact (6.4) | notes | #12 and #13 (LIMITS); B2 |
| Three levels: person, object, interaction (6.5) | essential | #14 |
| PRPL camera comparison (6.5) | evidence | #14, V1 |
| Physical factors: camera height and pitch, occlusion, wrist configuration (6.5) | backup | B6; one sentence in the notes of #14 |
| Observation configuration study, fixed vs moving vs external (6.6) | essential | #15 |
| Sampling rate: the same camera at 60 s vs 5 s (6.6) | essential | #16 (a build of #15 that carries the second comparison) |
| Qualifiers: replay, declared kinematics, detector mismatch, 48 events exclude "use", matching ≠ recognition, lookalikes, proximity ≠ annoyance (6.6) | evidence | Visible: "replay · declared kinematics · distinguishable objects", plus "detector calibration" on #14. The rest goes in the notes of #15 and B5. |
| Use-and-return between snapshots (6.7) | essential | #17 |
| Why it matters for WHEN: interaction history, not arrangement (6.7) | evidence | #18, one label; the full argument is in the notes |
| Bounded kitchen with nearby storage (7.1) | essential | #19 |
| What the setting keeps and avoids (7.1) | notes | #19 |
| Regions; resident leaves and returns; side counter strict 5/7 (7.1) | evidence | #19 |
| Candidate observation setup: elevated RGB-D, wrist look, park pose, distinguishable objects (7.1) | evidence | #19 |
| Alternatives: island, onboard perception, installation, privacy, identity scope (7.1) | backup | B8, mentioned in the notes of #23 |
| Three channels: passive, implicit, explicit sparse feedback (7.2) | essential | #20 |
| fb-v1 details: experience-tied feedback, not from labels; silence ≠ consent; ASK/INFORM excluded; no learner yet (7.2) | evidence | #20 shows "silence ≠ consent · candidate · no learner yet"; the rest goes in the notes |
| Why reset episodes are insufficient; instance / episode / session / deployment (7.3) | notes | #21 |
| 7+7 protocol and what persists (7.3) | essential | #21 |
| 96 symbolic deployments; 3-session embodied check (7.3) | evidence | #21 |
| 4 h day, unmeasured tails, no carried commitments, temporal semantics still under audit (7.3) | notes | #21 (LIMITS) |
| Intervention-conditioned censoring (7.4) | essential | #22, folded into the `learning-question` beat (QA-3) |
| The F1 clarification is proposed, not approved; missed interactions complicate censoring (7.4) | notes | #22 |
| The next research question (7.4) | essential | #22, as a visible statement |
| Verified / scoped / open (7.5) | backup | B1, with visible qualifiers on each claim slide |
| Three discussion topics with a recommendation (7.5) | essential | #23 |
| Claim-boundary table (§10) | notes | applied as visible qualifiers and LIMITS on every slide; not a slide of its own |
| Authoring constraints (§8, §9, §12) | — | carried into Gates B–E as constraints. They are rules, not content. |

## A.8 Omitted (nobody needs these in this meeting)
1. Phase I–IV chronology, plan versions and GO/acceptance checklists.
2. Git, worktrees, tags and SHAs on slides. SHAs appear only in the notes' SOURCES lines.
3. Test inventories (pytest 325/325) and byte-identity regressions (G4_v2/G3_v2).
4. Tracker iterations v1 → v2.2 (the one wrong-object case stays in the notes of #9).
5. CounterPick debugging history.
6. Renderer implementation (TinyRenderer vs EGL); at most one provenance phrase in the notes of #14.
7. The full 15,360-episode matrix, per-household cells and every other WP6 row.
8. `attr_v2` candidate attribution. No message needs it.
9. The WP3 single-seed examples (−10.6 s, −5.8 s, −0.071), superseded by the WP6 pooled cells.
10. The 16-scene × 5-view static occlusion grid; only its conclusion survives, in B6.
11. Depth-cluster merging of touching objects and the live adjacency case. No claim depends on them.
12. Feedback schema internals and the W05 Appendix A trigger probabilities.
13. Reference-policy deployment outcomes (Never, WaitK, BeliefRef) and blocked-proposal counts.
14. Camera calibration parameters, detector thresholds and the FK grid for the observe configuration.
15. Per-configuration processing times (only "12× processing at 5 s" goes in the notes of #16).
16. Phase II/III media, `V6_sensor_prpl_full`, and the local-only V9 quadrant videos.
17. Generated PNG figures and cards (figP4_1–7, V3, V4, V5, the V6 card, V7). The task bans them; they are used only as drawing references.
18. Deck-tooling history and the rejected drafts.
19. Cost ($0) and the seed-namespace policy (dev seeds 100–199; holdout unopened).
20. Stale headers in `prpl_kitchen_p4.toml` and the WP5 receipt. These are source fixes, reported to Ruby, not deck content.
21. The human-model literature check and the learner-ready decision brief (not in this brief, and not needed).

## A.9 Gate A stop: questions I would have asked Ruby → assumption made instead
| # | Question | Assumption used |
|---|---|---|
| QA-1 | Speaking time, and who attends? | 25–30 min, then discussion; Tom and Yixuan only |
| QA-2 | 18 messages / 23 main + 8 backup vs your "~20 slides" (memory) or "~25 slides" (STATE)? If you want ~15 messages, the cuts would be: search → notes of #10; #9 → a build of #8; #21 merged into #20. | Keep 18 and justify the excess (A.5) |
| QA-3 | Your agreed narrative does not name censoring (F1). Can I fold it into "return to the WHEN/WHERE learning question"? | Yes, as slide #22 |
| QA-4 | Human-behaviour sensitivity: show the shared-knowledge point as a build on #12 and move the WP3 0.0 vs −7.5 s result to backup? | Yes |
| QA-5 | Tea only in the notes (your narrative does not mention it, but the brief does)? | Yes |
| QA-6 | Is "the missed-interaction example" the use-and-return trace (V2) or the identity hand-swap (H_AA s101, 900 s)? | Use-and-return (it matches brief §6.7 and V2) |
| QA-7 | Will you put proposed answers on #23? They are consequential decisions. | They appear marked "Proposed" |
| QA-8 | COUNTER_RIGHT means *storage* (P3, V6, V9) in one place and *resting* (P4) in another. Which wording do you want? | "COUNTER_RIGHT" on #8 and #10, with a note; "resting" on #19 |
| QA-9 | The brief wants a visible TOML excerpt; the skill forbids code beside a diagram that says the same thing. | The excerpt goes in the notes |
| QA-10 | Give the observation problem the deck's one question divider ("Can the robot see what she did?")? | No divider; the Act II colour and a question title carry the transition |

---

# GATE B: Visual storyboard (`<stem>-storyboard.md`)

## B.0 Deck-wide visual decisions
- **Sessions and colours:**
  - Act I "1. Closing the Human Loop" (#2–9): pink `F49BA1`
  - Act II "2. Helping Requires More Than Manipulation" (#10–18): blue `A8C4DA`
  - Act III "3. Learning from Limited Human Evidence" (#19–23): green `A9D18E`

  Subsections are numbered in the titles, and there are no dividers.
- **Four reused native drawings,** so that Morph and the audience's memory do the linking:
  - **MAP**: the W09 project map, redrawn natively as a monospace tree; used in #2 and #23
  - **ARCH**: a two-world information strip; used in #4 and #20
  - **KITCHEN**: a front elevation of the PrplLab3D wall-run kitchen with true left-to-right order: pantry · prep (COUNTER_LEFT) · resting (COUNTER_RIGHT) · sink · side counter. Used in #5, #7, #8, #19, B6 and B8.
  - **TIME**: a horizontal axis with real units; used in #18, #21 and #22
- **Red sketched outline:** at most one target per slide, named in each row.
- **Media,** to be converted at Gate D under the provenance rules, keeping the source resolution and cadence:
  - V6 clip: 30 s segment
  - V9 grid: 68 s, 2×2 at 960×540, quadrants not time-synchronised
  - V1: a slideshow of 10 moments × 3 s holds, so convert at the hold time
  - V2: the micro-panel segment, a 9 s hold

  V9 and V6 at native cadence will be large, so MP4 embedding is a candidate (QB-2).
- **Notes** follow the SAY / MECHANISM / DETAIL / EXPERIMENT / LIMITS / SOURCES / IF ASKED order.

## B.1 Storyboard
`(~n w)` = estimated visible native words, excluding the title.

| # | beat | objective (one sentence) | dominant visual (mechanism) | visible content (labels, numbers only) | evidence | link prev → next |
|---|---|---|---|---|---|---|
| 1 | — (`cover`) | Name the week. | template cover | "Homeostasis at Home 11.0" · "Closing the Human Loop" · ZJR · 2026-12-07 | — | → where we left off |
| 2 | `recap` (`recap`) | Last time perception reached manipulation; you asked us to close the human loop. | MAP (`map`): the W09 closing map redrawn natively; red outline on the "human observation / human loop" branch | T "Where We Left Off" · node labels · "close the human loop" · "different households" · "legit perception → planning" · "back to WHEN / WHERE" (~18 w) | W09 deck `20261123 - Homeostasis 9.0- ZJR.pptx` slides 19–20 †; MENTOR_LENS §A | ← W09 bookend · → "here it is running" |
| 3 | `loop-demo` (`gif`) | The full loop runs: she cooks and leaves, the robot looks and moves the spice, and she returns to a changed kitchen. | `demo`: the V6 clip owns the content area. `media_annotation`: 4 numbered markers on what to watch. Red outline: the MOVE moment. | T "1. Closing the Human Loop" · ① leaves ② robot looks ③ MOVE spice ④ returns · caption "scripted resident · MOVE by diagnostic probe · simulation · idle time compressed" (~20 w) | `experiments/P4/media/V6_sensor_prpl_clip.mp4` (trace H_AA future B, ProbeMove s100, 14–44 s; v1-continuity run, identical under v2.2) · verified · real observation (sim sensors) | ← objective · → who knows what |
| 4 | `architecture` (`mechanism`) | The resident's private model and the robot's public history meet only through the shared world. | ARCH (`flow`): private side (profile · intention · commitments → resident controller) \| shared kitchen \| public side (observations → history → WAIT/MOVE → planning world → KinDER → execution). Evaluator box below, private. The boundary is a dashed line. Red ✗ group on the forbidden arrows. | T "1.1 Who Knows What" · "private" · "shared world" · "public" · "evaluator only" · ✗ · loop label "other MOVE → other world → other behaviour" (~20 w) | `docs/2026-12-04_pipeline_explainer.md` †; `hh2/episode.py`, `history.py` † · verified (receipts) · all four Lens 2 sources colour-coded | ← demo · → what is private: households |
| 5 | `human-model` (`comparison`) | Households differ in where an object may rest: a set of places, one of them habitual. | KITCHEN ×2 (`spatial` / `comparison`): rows A and B aligned; the spice's acceptable regions shaded and the habitual one outlined bold. Red outline: B's two acceptable places. | T "1.2 Where Things Belong" · "A: stores it away" · "B: keeps it handy" · "habitual" · "acceptable" · caption "× 2 timing profiles (away 3–8 vs 12–25 min) → 4 authored households · not human data" (~25 w) | `code/.../configs/households_kitchen_p4.toml` [placement.A/B] L60–72, [timing.*], [households] @0dca140 · verified config · declared prior | ← private side · → what she will need next |
| 6 | `human-model` (`mechanism`) | The activity is an authored script whose branch (her future) is private, while what each step costs comes from the world she finds. | `code`: about 10 lines of pseudocode simplified from `cooking()`; red outline on the `if future == "A"` branch; one bracket over the structure ("authored") and one over the `acquire()` calls ("world decides") | T "1.3 What She Will Need Next" · "simplified from activity.py: cooking()" · "future: sampled, private" · "robot acts while she is away" · "authored" · "world decides" (~22 w excluding code) | `hh2/activity.py#cooking` L98–158 @0dca140 · verified (code read) | ← households · → what acquire does when the object moved |
| 7 | `human-model` (`mechanism`) | When the spice isn't where she expects, she searches, and where she looks first depends on whether she is resuming or starting. | KITCHEN (household B) (`spatial`): resident figure with a numbered path ① expected spot (empty) → ② → ③ found. Two aligned rows: RESUME vs START. Red ✗ on the empty spot. | T "1.4 Where She Looks First" · "RESUME → where she left it" · "START → habitual place" · "miss → search seconds" · tag "behavioural hypothesis (context_v1)" (~20 w) | `experiments/P4/WP3/REPORT.md`; `hh2/resident.py` (expected order) † · hypothesis-labelled model; implementation verified per receipt | ← acquire() · → the robot side |
| 8 | `robot-pipeline` (`mechanism`) | A household MOVE becomes motion only through a planning world rebuilt from permitted sources, never copied from the simulator. | KITCHEN counter pair (`flow` on the layout, aligned): execution world (left: true cubes and resident) vs planning world (right: each element tagged with its source). Camera arrows feed the planning world. Red ✗ on a "copy truth" arrow. A KinDER arrow returns to the execution world. | T "1.5 From MOVE to Motion" · "MOVE(spice, COUNTER_RIGHT)" · "proprioception" · "declared geometry" · "object prior" · "sensor estimate" · "wrist look" · "unknown → refuse" · "KinDER bilevel (reused)" · "✗ copy truth" (~22 w) | `experiments/P4/WP2/REPORT.md` L8, L23; `hh2/prpl_sensor.py`, `prpl_env.py` † · verified (receipt) · real observation + declared prior + estimated belief | ← search · → does it work on sensor data? |
| 9 | `robot-pipeline` (`finding`) | With distinguishable objects the sensor-derived loop moves the right object every time; with lookalikes it refuses. | big-number pair (`number`): "7/7" over two differently coloured cubes → "0/7" over two identical cubes. Red outline on "0/7". | T "1.6 On Sensor Data" · "7/7 strict MOVEs" · "same outcomes as privileged" · "0/7: identity ambiguous → no MOVE" · "2 cube proxies · declared calibration · fails closed ≠ re-identifies" (~25 w) | WP2 REPORT L17–20 · verified · real observation (sim sensors) + declared prior | ← planning world · → did that MOVE help? |
| 10 | `same-move` ★ (`comparison`) | The same countertop MOVE can help or hurt, depending on which future she is in. | V9 2×2 GIF grid (`comparison` / `demo`): rows future A/B, columns Never/MOVE. `media_annotation`: row and column labels. | T "2. Same MOVE, Two Futures" · "Never" · "MOVE" · "A: needs spice again" · "B: needs prep clear" · caption "panels not time-synchronised · simulation" (~20 w) | `experiments/P4/media/V9_matched_pairs_grid.mp4` (68 s) · verified · Never = privileged run; MOVE = sensor tier | ← 7/7 · → the consequence |
| 11 | build of #10 | Add the consequence per row. | `build`: the grid shrinks left; two big numbers appear right, aligned with the rows. Red outline on −7.0 s. | "−7.0 s" · "+2.0 s" · "effort saved (simulated s)" (~6 w) | WP2 REPORT L17; WP6 "Embodied (1)" | → which metric sees what |
| 12 | `effort-burden` ★ (`finding`) | Effort and Burden detect different errors: WHEN errors cost effort, WHERE errors cost burden, a missed chance costs only burden. | `quantitative`: a 2-D plot with labelled quadrants; x = effort saved ΔE_H (s), y = burden reduction ΔM_h. Four **unconnected** points with direct labels (not a frontier). Red outline: the trade-off point. | T "2.1 Two Metrics, Different Errors" · "too early −8.9 s" · "timely +7.7 s · +0.058" · "wrong place +9.6 s · −0.072" · "too late 0 s · +0.07–0.09" · caption "evaluator probes, not policies · symbolic · scripted resident" (~28 w) | `experiments/P4/WP6/REPORT.md` results table (`receipt_table.json`) · verified at T1 · simulator truth (evaluator) | ← one MOVE, two futures · → her knowledge matters too |
| 13 | build of #12 | Add one point: right time and place, but she didn't know, so effort is lost. | `build`: one point appears; the red outline moves to it | "right time + place, unaware: −3.7 s" (~7 w) | WP6 row "timely → habitual, A, unaware · search" | → can the robot even observe her? |
| 14 | `observation` ★ (`evidence`) | Seeing the person is not seeing which object she used or what she did with it. | `demo`: V1 camera comparison (the same instant from the onboard park pose, wrist, corner and ceiling cameras). `media_annotation`: per-panel outcome labels, plus a three-step ladder at the side. Red outline on the "interaction ?" rung. | T "2.2 Seeing Her ≠ Seeing What She Did" · "person ✗ · objects ✓" (onboard) · "person ✓ · objects ✓" (external) · ladder "person → object → interaction ?" · caption "replay · onboard miss = detector calibration" (~25 w) | `experiments/P4/media/V1_observation_comparison.mp4`; WP1 REPORT §C, §D/E · verified (replay) · real observation (sim renders) | ← metrics need evidence · → what it costs to get |
| 15 | `observation` ★ (`finding`) | Moving the robot to look did not buy evidence: a fixed wall camera recognised more events with no travel. | `quantitative` scatter: x = robot travel per 80 min (m), y = events recognised of 48. Four labelled points (60 s configurations). Red outline on "two views/min". | T "2.3 Does Moving to Look Pay?" · "parked onboard 32" · "two views/min 23 · 114 m" · "look when unsure 32 · 19 m" · "wall camera 40 · 0 m" · caption "replay · declared kinematics · distinguishable objects" (~28 w) | WP1 REPORT D/E table · verified (replay) | ← levels · → sampling rate |
| 16 | build of #15 | Same wall camera, sampled every 5 s. | `build`: a point at (0, 48) with an arrow from the 60 s wall-camera point; the red outline moves to it | "every 5 s: 48/48" (~4 w) | WP1 table, O3 5 s row | → what happens between snapshots |
| 17 | `observation` ★ (`evidence`) | A 20 s use-and-return between two 60 s snapshots leaves the snapshots identical. | `demo`: the V2 micro-panel segment owns the content area; one caption | T "2.4 Between Two Snapshots" · "60 s snapshots: identical" · "5 s stream: take · put back" · caption "replay · declared trace" (~14 w) | `experiments/P4/media/V2_observation_motion_missed_events.mp4` (micro panel); WP1 "use-and-return micro-trace" · verified (replay) | ← 48/48 · → put it on a time axis |
| 18 | build of #17 | Place it on time: this is what WHEN learning misses. | `build` (W09 6→7 pattern): the clip shrinks left; a TIME axis appears right (120 … 180 s, visit bar 130–175 s, 60 s ticks above, 5 s ticks below), with a red bracket on the unseen use | "120 s" · "180 s" · "use 20 s" · "unseen at 60 s" · "WHEN needs interaction history" (~14 w) | WP1 micro-trace | → (Act III) where to study this |
| 19 | `bounded-kitchen` ★ (`next`) | Proposed first setting: a bounded wall-run kitchen with an elevated external camera, a smaller world with the same WHEN/WHERE problem. | KITCHEN (`spatial`, true order and proportions from the WP1 §A AABBs): regions named; external RGB-D at the corner with its frustum; robot park pose away from her standing spot; an in/out arrow for the resident. Red outline on the camera. | T "3. A Bounded Kitchen (Proposed)" · "prep" · "resting" · "side counter (strict 5/7)" · "elevated RGB-D ≥ 0.2 Hz" · "wrist look before MOVE" · "distinguishable objects" · "she leaves and returns" (~25 w) | WP1 REPORT §A + recommendation; WP6 embodied (5/7) · hypothesis / Proposed · declared prior | ← snapshots + identity · → what the robot can learn from here |
| 20 | `learning-channels` (`mechanism`) | The robot can learn from three legitimate channels, none of which reveals her private reason. | ARCH reused from #4 (`flow`, moving highlight): three numbered arrows into the public history; the red ✗ stays on the evaluator → robot arrow | T "3.1 What Can the Robot Learn From?" · "① watch" · "② after a MOVE: re-fetch / relocate" · "③ 'I was still using that.'" · "silence ≠ consent" · caption "candidate fb-v1 · no learner yet" (~25 w) | `experiments/P4/WP4/REPORT.md` (0/960 outcome change); `hh2/feedback.py` † · channel verified; learning benefit = missing evidence | ← setting · → over what time unit |
| 21 | `deployment` (`mechanism`) | Learning is studied over days in one persistent household: observe for 7 days, then WAIT/MOVE for 7. | TIME (`temporal`): a 14-day axis in two shaded phases, carry-over arrows between days, one day expanded to "4 h". Red outline on the phase boundary. | T "3.2 Days, Not Reset Episodes" · "days 1–7 observe · no MOVE" · "days 8–14 WAIT / MOVE" · "carried: arrangement · her memory · robot experience" · "96 deployments (symbolic)" · "3-session embodied check" (~26 w) | `experiments/P4/WP5/REPORT.md` L5–10, L19–23 · verified at T1; embodied = 3 sessions | ← channels · → zoom into one execution day |
| 22 | `learning-question` (`science`) | Every MOVE hides when she would next have used the object, so the robot censors its own WHEN evidence, which makes the next learning problem hard. | TIME (`temporal`): two aligned rows, WAIT vs MOVE, from put-down to next use; in the MOVE row a red bracket marks "censored"; grey gaps mark unobserved stretches. The question statement sits below. | T "3.3 The Robot Censors Its Own Evidence" · "WAIT: next use seen" · "MOVE: next use censored" · statement "How can a robot learn household-specific WHEN and WHERE from limited, partially observable, intervention-dependent evidence and sparse feedback?" (~30 w) | `docs/2026-12-03_formulation-addendum-F1_when-censoring.md` †; STATE L4 · interpretation (approved F1); the proposed clarifications are not shown | ← one execution day · → decisions |
| 23 | `decisions` (`next`) | Three decisions today, each with our proposed answer. | MAP from #2 (`map`, bookend Morph as in W09 19→20): the red outline moves to "learning WHEN / WHERE"; three numbered decisions at the lower right | T "What's Next?" · "1 Scope: bounded kitchen first? → Proposed: yes" · "2 Sensing: external camera + distinct objects? → Proposed: yes, identity later" · "3 Study: learner on 7+7 + sensor check? → Proposed: start design" (~32 w) | dossier §8 (7 questions → 3) · Proposed, for Ruby to approve | ← question · → discussion and backups |
| B1 | backup (`limitations`) | What is verified, what is scoped, what is open. | a three-column table (here the table is the comparison) | verified: sensor loop 7/7 (distinct) · observation study (replay) · search contexts · fb-v1 channel · 7+7 protocol · metric matrix. Scoped: side counter strict 5/7 · embodied deployment 3 sessions. Open: lookalike identity · use/held recognition · concurrent observation · learning method · calibrated time · safety | dossier §8; STATE "known limits" | IF ASKED "what is actually verified?" |
| B2 | backup (`mechanism`) | The exact W07 definitions and their blind spots. | native equation text (eq. 1–3) plus three short blind-spot labels | C_H, ΔE_H, M_h · "tidy excluded" · "informed walking uncharged" · "burden 0 while needed" · "simulated seconds" | WP6 REPORT; `hh2/meter.py` † | "what exactly do the metrics measure?" |
| B3 | backup (`comparison`) | How the probe study was built and what each plotted point pools. | a small design tree (arms × resident factors) plus a five-row table of the plotted cells with n | "15,360 symbolic episodes" · "4 households × seeds 140–179" · "n per cell 4–86" · "probes read private state by design" | WP6 REPORT (design, results, benchmark audit) | "are these policies? how many runs?" |
| B4 | backup (`comparison`) | The search hypothesis alone decides whether an acceptable but non-habitual place is free. | `quantitative` strip plot of day-1 ΔE_H per matched pair, two aligned strips | "memory-first, informed: 0.0 s (80/80 neutral)" · "context-conditioned: −7.5 ± 4.1 s (73 harm / 7 help)" · "80 pairs per cell" | WP3 REPORT L25; WP6 benchmark-audit row | "does the human model matter?" |
| B5 | backup (`comparison`) | The full observation comparison, including person detection, proximity and lookalikes. | a table: 6 configurations × 5 measures, one highlighted row | numbers from the WP1 D/E table, plus the lookalike line (0 wrong; 1–5 % identified) | WP1 REPORT D/E | "what about identical objects? annoyance?" |
| B6 | backup (`mechanism`) | Why the onboard view fails at the counter. | KITCHEN side view (`physical`): base camera 0.335 m pitched 45° vs the 0.83 m counter top; wrist observe configuration at 1.26 m; the resident occluding the prep slot | "0.335 m · 45°" · "counter 0.83 m" · "wrist 1.26 m" · "occluded: she stands front-left / right" | WP1 REPORT §A, §C | "why an external camera?" |
| B7 | backup (`mechanism`) | How CounterPick takes an object off a countertop. | `physical` side view in 3–4 states of one drawing: approach above → grasp → lift and retreat → transfer → place | phase labels only | CounterPick implementation † (**not inspected; needed before Gate D**) | "how does it pick from a counter?" |
| B8 | backup (`comparison`) | Scope alternatives and their risks (for decisions 1–2). | two aligned KITCHEN copies: wall-run vs island (visibility concept), with sensing options marked | "island: faces her · observe pose undeclared · visibility only" · "external camera: privacy · installation" · "onboard-only: no event sensing yet" · "distinct objects avoid, not solve, re-ID" | WP1 REPORT §C (island), counterarguments (a)–(g) | "why not an island? why not onboard?" |

## B.2 Counts and checks
- **Main deck:** 23 slides = 1 cover + 18 message slides + 4 build states (#11, #13, #16, #18), with 0 dividers.
- **Backup:** 8 slides.
- **Required roles:**
  - `science`: #22
  - `next`: #19 and #23
  - `limitations`: B1 only (backup). The limitations themselves are on each claim slide as visible qualifiers.
- **Visible words:** ≈ 455 estimated across #2–23, including captions and excluding titles and code. This is above my own ≤ 400 target and above W09 (293). The first trims at Gate C would be the captions on #3, #12 and #15.
- **Composition mix:**
  - media-led: #3, #10, #14, #17
  - spatial or flow drawings: #4, #5, #7, #8, #19, #20
  - quantitative: #12, #15
  - number: #9
  - code: #6
  - temporal: #21, #22
  - map: #2, #23

  No slide uses a text panel or a grid of boxes.
- **Placement:** see A.5. The decisions come before the end of the speaking time.

## B.3 Proposed Gate C samples (three different visual challenges)
- #7: a spatial behavioural mechanism (KITCHEN with a search path)
- #8: an information flow drawn on the physical layout (planning vs execution world)
- #15 → #16: a quantitative finding with a Morph build

## B.4 Gate B stop: questions I would have asked Ruby → assumption made instead
| # | Question | Assumption used |
|---|---|---|
| QB-1 | Act colours pink / blue / green? | Yes |
| QB-2 | V9 (68 s, 1080p30, 2×2) and V6 (30 s) as GIFs at source cadence will be very large. Embed MP4 instead (needs a Mac playback check), or trim the GIF? Use all 10 V1 moments or 2–3? | Decided at Gate C; trim to the relevant segment first; keep 30 fps |
| QB-3 | Is a native time axis appearing beside a shrunken GIF (#18) acceptable under `media_annotation`? | Yes, following the W09 6→7 precedent |
| QB-4 | Quadrant plot of selected WP6 cells (#12): acceptable if the points are unconnected and condition-labelled, or would you prefer two aligned bar rows (effort, burden)? | Quadrant plot |
| QB-5 | Redraw the W09 map natively, given the brief's ban on reusing previously generated PNGs? Is the W09 slide 20 map (highlight on human observation) the right starting state? | Native redraw from W09 slide 20 |
| QB-6 | KITCHEN as a front elevation (true order) or a top-down view? | Front elevation; the side view only in B6 |
| QB-7 | Titles as questions (W09 style) or as statements? | Mixed: questions where the slide answers one (#15, #20) |

---

# Where the skill was unclear

1. **Brief as knowledge vs brief as instructions.**
   - SKILL.md L14 says: "Ruby's explicit instructions and her agreed narrative for this deck. A content brief is a knowledge source, not a slide list."
   - This brief contains many explicit directives: "Show a concise real configuration excerpt" (§5.4), "Create this architecture figure directly in PowerPoint" (§5.3), and the ban on reusing PNGs (§8.1).
   - The skill gives no test for which brief sentences are binding instructions (precedence 1) and which are content (selection bins). I had to decide case by case; QA-9 is one example.
2. **The one-page Gate A cannot hold "every item".**
   - `narrative-planning.md` L33 says "Put every item into exactly one bin".
   - L68 says the deliverable is "at most about one page".
   - A 46 KB brief yields about 70 items, so both cannot hold at once, and the skill doesn't say whether the table may be an appendix or how fine an "item" is.
3. **The placement rule vs the agreed narrative.**
   - `narrative-planning.md` L50 says: "Key findings appear within the first half to two thirds of the main deck".
   - L18 says an agreed narrative "is authoritative".
   - Ruby's narrative calls the focused setting a major finding, but it sits in Act III, so it must land at about 83 %. No rule says which wins, or whether a proposal counts as a "key finding".
4. **The storyboard row is missing fields that later gates need.**
   - `archetypes.md` L33 defines 7 columns.
   - It has no column for role, session or colour, title, focal or red-outline target, `claim_status` / `info_source`, or media segment and conversion. The manifest and inspector require all of these at Gate D (`morph-media-qa.md` L71–84).
   - "visible content (labels, numbers only)" also cannot hold a `science` slide's question statement (#22).
   - Backup-row columns are unspecified beyond "marked `backup`" (L37).
5. **GIF annotation vs build pattern.**
   - `morph-media-qa.md` L34–40 allows labels, arrows and the outline next to a GIF, "It does not allow tables, charts or other pictures".
   - `design-language.md` L41 and L57 endorse the W09 6→7 pattern (figure shrinks, annotations appear).
   - It is unclear whether a native time axis or plot beside a GIF (#18) counts as a "chart".
6. **Budget sources disagree, and time has no default.**
   - SKILL.md L90 and `narrative-planning.md` L51 give W09 as "20 slides, ~14 messages, ~300 native words".
   - Ruby's rules elsewhere say "~20 slides, ≤35 words/slide" (memory) and "~25 slides" (STATE L19). The skill doesn't mention the per-slide word cap.
   - L15 and L47 say "Ruby decides the time" and "Ask Ruby when unknown", but there is no default for autonomous or evaluation mode.
   - L48's formula "Slides = messages + Morph build states + cover + rare dividers + backup" mixes backup into a count that the rest of the skill treats as main-deck only.
7. **Continuity conflicts with the PNG ban and the "one architecture view" rule.**
   - `design-language.md` L52: "The recap reuses the same system map from week to week". The W09 map is an image ("image + freeform", L36), and this task bans reusing generated PNGs.
   - `morph-media-qa.md` L42 says only to follow the task restriction, not how to keep continuity.
   - `scientific-visual-grammar.md` L66 ("Use one architecture view per deck") leaves open whether the project map and the system architecture are one "view" or two.
8. **What counts as a message vs a build.**
   - SKILL.md L51: "Mark Morph build states as builds, not as new messages".
   - `archetypes.md` L17 defines `morph` as "a build state of the previous slide".
   - Neither covers a slide that reuses an earlier drawing (by Morph or by duplication) to carry a *new* message (#7 reusing #5, #20 reusing #4, #23 reusing #2), or whether a build that adds a second result (#16: a sampling-rate comparison) is a "new message".
9. **Beat granularity.**
   - `narrative-planning.md` L29: "The beats of an agreed narrative become the manifest's `narrative.beats`".
   - Ruby's narrative has 3 acts and 13 bullets. The skill doesn't say whether a beat is an act or a bullet, which changes `slide_budget` and the audit's attention-per-beat numbers.
10. **Two Gate A lists that don't match, and a 12 vs 14 pt floor.**
    - SKILL.md L35–40 omits the "open choices for Ruby" that `narrative-planning.md` L76 requires.
    - SKILL.md L102 sets the floor at "No visible text under 12 pt", while `scientific-visual-grammar.md` L106 calls "small text (under 14 pt)" an anti-pattern.
