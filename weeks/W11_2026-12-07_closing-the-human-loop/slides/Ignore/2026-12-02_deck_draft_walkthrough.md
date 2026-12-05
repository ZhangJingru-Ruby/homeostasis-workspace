# W11 deck draft — "Closing the Human Loop: From Manipulation to Assistance" | Mon 2026-12-07 (Tom, Yixuan)
DRAFT produced 2026-12-02 under Ruby's overnight delegation. Ruby builds the .pptx (python-pptx is not installed, and installs are not authorized). Every number is **[verified]** from the REPORT named on the slide unless tagged. Figures are in `slides/figures/` or `experiments/*/viz/`. Each slide has: claim · figure · caption (provenance + scope) · one physical sentence · limitation.

## Story arc (science first; engineering only where it answers a question)
Headline → the loop and what is real vs privileged → the benchmark is valid → **the same action helps or harms** → **does human information matter?** → seeing with the robot's own sensors → a changing world → personalization → what still breaks → what we learned and next steps.

---
### 1. Headline
- **Claim:** We closed the human loop in simulation, and the first scientific lesson is uncomfortable. A robot can tidy at the right time and still not reduce the resident's work, unless the resident knows it happened.
- One sentence: "Moving a released object saves the resident the carry, not the walk."

### 2. The loop and its three worlds — `slides/figures/V2_three_worlds_provenance.png` + V1 GIF `experiments/G1/rollouts/S-Finish_Immediate_s0/loop.gif` + **V1-SG** `slides/figures/V1-SG_sensor_grounded_loop.gif` (same loop seen only through the robot's own cameras: sensor-derived human/object values, refusal while the resident stands at the desk, MOVE planned in the perceived world at t10)
- Resident (private intentions) → robot observations → public history → WAIT/MOVE → embodied MOVE (KinDER, W09 planner + GDR) → resident reacts.
- Caption: red = privileged. In the main runs, objects are visibility-filtered (privileged gating + identity) and MOVE planning uses true state. Sensor-grounded: the human channel (A5); the planning world in the RECON slice only.
- Limitation: turn-based, one scripted resident, Shelf3D+ only.

### 3. An interactive resident: commitment ≠ visibility — `experiments/E0/viz/V-E0a_factorial_timelines.png`
- Five families from one simulator: Finish, Finish-linger (visible but done), Pause-visible, Pause-away (gone but not done), Away-Release (silently done while away).
- One sentence: "Leaving is not releasing, and staying is not using."

### 4. Is the benchmark valid? (E0) — `experiments/E0/viz/V-E0c_history_information.png`, `E0/REPORT.md`
- Leakage 0; real A4 `evaluate()` 1794/1794 equal; T-repro 59/59; T-compat 30/30 with G1; 563/563 MOVEs full-MOVE.
- Hidden commitment is recoverable from public history only partly: Bayes 0.61 → 1.0 between ticks 4 and 10. Pause-away and Away-Release are indistinguishable for 2–4 ticks (4/4 declared pairs).
- Initialization does not leak θ: H2/H4 share the declared initial state, and their histories split only at the put-back (8/8, predicted).
- Errata disclosed (DESIGN addendum v1.1).

### 5. One action, three human outcomes — `slides/figures/V7_paired_wait_move.png`, `experiments/E3/viz/V-E3_one_action_two_outcomes.png`
- Same intentions, same MOVE, three results:
  - while parked → access failure + search + retrieval trip;
  - after release, resident unaware → −1 carry, +1 search, Mess −2;
  - after release, resident in the room → cleanup skipped (helpful).
- E3 over 217 matched probes: unaware post-release MOVEs are a trade-off **100/100**; parked-then-resumed are harmful 68/68; parked-but-never-resumed are a trade-off 8/8 (harm needs a future resumption).
- Limitation: the +1 search follows from the declared memory-first search rule.

### 6. Where the timing opportunities are — `experiments/E0/viz/V-E0b_opportunity_map.png` + `V-E0bw_opportunity_map.png`
- Unaware: 0/176 probe timings Pareto-dominate WAIT; harmful = every MOVE while parked.
- Witnessed: helpful timings exist (10/41), next to harmful ones in the same cells.

### 7. Does human information matter? (E1, primary) — `experiments/E1/viz/V9_E1_ablation_heldout.png`, `E1/REPORT.md`
- Five information conditions, one threshold template each, equal grids, no tuning. Held-out: 50 cases (seeds 10–19), 1300 embodied runs; dev → held-out replication.
- **Human history removes every premature MOVE when the pause is visible** (Pause-visible: access failures 10 → 0 for k = 2). Elsewhere it buys nothing (Away-Release, negative control) or costs Mess (linger +2.2 per case: the resident is visible but already done).
- On the front, human history dominates object history for access-failure budgets 2–19 (AF ≤ 10: Mess 55 vs 155). The privileged commitment reference still reaches Mess 0 at AF 0, the residual no public signal closes.
- **Clock confound, tested:** clock-only looked best at low budgets because every scripted activity started at t0. With randomized onsets (fresh seeds 20–29) that advantage vanishes at the lowest budgets, partly persists at AF ≤ 6, and the human-history result replicates (`V9_E1_ablation_heldout_onset.png`).
- One sentence: "Watching the resident helps only when what they are doing shows whether they are done."

### 8. Seeing the human with the robot's own camera (A5) — `experiments/A5/viz/V-A5f_closed_loop_decision_effects.png` (+ V-A5a)
- Detector from robot RGB-D: nominal 80/80; human-sized decoy 10/20 FP. In the loop: 54/54 runs identical to vf.
- Occluded desk: the sensor says "cannot see" (vf says "not there"), yet History-v0 still moves early in 9/9 cases. The failure comes from the policy reading "unseen" as "absent", not from the detector.
- Limitation: proxy-specific exact-grey gate; not general human detection.

### 9. A world that changes: stale beliefs and identity — `experiments/A6/viz/V5_A6_stale_belief_glance.png`, `experiments/A4/viz/V3_A4_correspondence_suite.png`
- A6: with one pose per tick, 46/46 MOVE decisions rest on stale beliefs; one look before acting cancels 7 (the resident had taken the object). A glance verifies *where*, not *whether the resident is done*.
- A4: lookalike objects after an unwatched interval → explicit ambiguity sets (truth in set 12/12) instead of 12 confident errors (position-only baseline). Adjacent objects are silently missed (unsupported).

### 10. Reconstruct and simulate: closing the loop on the robot's own sensors (Yixuan) — `slides/figures/V-SG_sensor_grounded_loop.png`, `experiments/RECON/REPORT.md`
- One MOVE planned in a world built from the robot's depth: cube poses perceived (1.3 / 2.1 mm), shelf and cube size declared. Outcome = privileged on 10/10 paired planner seeds (one perception sample).
- Whole loop on robot sensors (`sg_full+recon`): human from A5, objects from A4 (tracker labels, no sim ids), planning world reconstructed.
  - 18 runs; 15/15 MOVEs full-MOVE; 18/18 outcomes identical to the tier with privileged object perception.
- Emergent failure: the robot cannot reconstruct the scene while the resident stands next to the object (54/84 attempts refused: an extra cluster). It waits, which *looks* like social caution but is a perception artefact (it skips harmful MOVEs only when the human happens to be adjacent).
- One sentence: "The robot plans the move in the world it saw, and refuses when what it sees doesn't add up."

### 11. Where do things go? (E2) — `experiments/E2/viz/V-E2_preference_evidence.png`
- Put-back events carry the preference (return-event correct 55/55 replayed embodied histories); initialization does not (H2/H4).
- A wrong WHERE turns the robot's tidy into the resident's chore: 6 corrective relocations, or persistent Mess.
- Caveat: the abstract sweep's frequency result is set by a declared rest time.

### 12. What still breaks (failure atlas, E4) — `slides/figures/V10_failure_atlas.png`, `experiments/E4/REPORT.md`
- Matched single-component replacements: true commitment removes **203/203** runs with access failures; a clear view restores the value of human history; true WHERE restores hits; resident awareness turns trade-offs into help.
- Execution is reliable on average but layout-dependent: 2 761 MOVEs placed correctly in the main sets (108 retreat reverts on seed 19); env seed 25 lost placement in 87 onset-control MOVEs.
- Unsupported, stated: adjacent objects (silent miss), clock confound (scripted onsets), shelf-sourced picks.
- One sentence: "What breaks is what the robot cannot know, not what it cannot do."

### 13. What we learned and what comes next (science thread)
- [interpretation] Help is a property of the *pair* (robot action, resident knowledge), not of the action. Next question: should the robot **tell** the resident, and when is it worth one message?
- [hypothesis] Human-history value concentrates in visible pauses; elsewhere the commitment is hidden from any public signal.
- Decisions for Tom/Yixuan: (1) adopt "awareness" as a first-class experimental factor? (2) S-Two-Object next week, or a sensor-grounded full loop? (3) does the +1-search human model match their intuition?

### Backup
B1 E0 errata + H4 (`DESIGN_addendum_v1.1.md`) · B2 configs, seeds, SHAs (`sessions/2026-12-02_overnight-final-report.md`) · B3 A5 Stage 1–2 metrics · B4 evaluation distribution `e1_eval_v1` · B5 autonomous decisions requiring Ruby's approval.

## Mentor Lens deck review (pre-freeze, draft; 2026-12-02 ~09:00)
- **Lens 2/3 per figure: PASS (draft).** Every figure caption states provenance (vf / sg / privileged planning / reconstructed), population, SHA. V2 shows that the planning world = truth in the main runs.
- **Lens 7: PASS.** Science thread on slides 1, 5–7, 12–13.
- **Lens 8: PASS.** One physical sentence on slides 1, 3, 5, 7, 8, 9, 10, 11, 12.
- **Lens 6: CONCERN** to say aloud: E1 clock confound; RECON presence-gate confound; Unaware search rule drives the +1 search.
- **Not frozen:** all delegated decisions await Ruby's review; G5 (build, rehearse) is Ruby's.
