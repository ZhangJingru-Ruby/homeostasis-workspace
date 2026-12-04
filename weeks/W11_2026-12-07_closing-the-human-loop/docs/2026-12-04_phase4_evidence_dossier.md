# Phase IV evidence dossier — what a household robot can physically learn from (draft for Ruby's review, 2026-12-04)
Status: EVIDENCE_READY, not reviewed; for building the Monday deck (do not freeze without Ruby). Every number links to a receipt under `experiments/P4/`. Tiers: T1 = symbolic household engine; T2/T3 = KinDER PrplLab3D (simulated physics, cube proxies, non-colliding resident proxy). Seconds are simulated (declared TimeModel), not calibrated human time.

## 1. Where W09 left us
W09 showed perception → manipulation; Yixuan asked to close the human loop first (scenarios with different preferences), Tom asked how human observation would work. W11 Phases I–III built the loop: a scripted resident, a public-history robot (WAIT / MOVE), real countertop MOVEs (CounterPick) and the W07 Effort/Burden meter.

## 2. The question for this phase
What human behaviour, observation configuration and interaction mechanism does a robot need to learn useful WHEN and WHERE decisions from limited, physically obtainable information? Detecting a resident is not observing what they did with an object.

## 3. Finding 1 — observation is the bottleneck, and it has a physical cost (WP1)
Replay of 4 recorded cooking traces on actual PrplLab3D renders, six declared configurations, measured at three levels (`experiments/P4/WP1/REPORT.md`, figP4_1–3, V1–V3):
| | person detected | objects identified | events recognised (of 48) | robot travel / observing per 80 min | robot < 1 m from resident |
|---|---|---|---|---|---|
| robot parked behind the resident (O0) | 0/55 | 82 % | 32 | 0 m / 41 s | 13.5 min |
| robot visits two viewpoints every minute (O1) | 50 % | 59 % | 23 | 114 m / 7.3 min | 13.5 min |
| robot looks again only when its own evidence is unclear (O2) | 0 % | 76 % | 32 | 19 m / 2.4 min | 13.5 min |
| one wall camera, every 60 s (O3) | 100 % | 82 % | 40 | 0 | 0 |
| the same camera every 5 s | 100 % | **100 %** | **48** | 0 | 0 |
(distinguishable objects; with identical-looking objects every configuration reports "ambiguous" after the resident handles them — 0 wrong reports, but almost no identity.)
- **Seeing a person is not seeing what they did.** The robot's own view 1 m behind the resident never detects them; external views always do, yet with identical objects still cannot say which object was used.
- **A 20 s use-and-return between two 60 s snapshots is invisible** (identical snapshots); the 5 s stream sees it.
- **Looking costs.** Moving to look (O1) drives 114 m per 80 min and recognises fewer events than one fixed camera; any onboard park pose keeps the robot within 1 m of the resident for 13.5 min.
- **Identity is the binding constraint.** Two hand-swap failures of our tracker were found and fixed this sprint (the robot once moved the wrong object; the strict check caught it); identical objects now fail closed.
- Proposed setting: wall-run kitchen + one declared elevated RGB-D at ≥ 0.2 Hz + wrist local look before a MOVE + distinguishable objects (counterarguments in the receipt: privacy/installation, replay not concurrent, use/held objects still unrecognised).

## 4. Finding 2 — the sensor-derived loop works on the actual countertop when objects can be re-identified (WP2)
- External RGB-D + the robot's own local look + a planning vector built from NaN with a per-field ledger → BilevelPlanningAgent + CounterPick: **7/7 strict MOVEs**, same decision epoch and **identical human outcomes** to the privileged reference (future A −7.0 s, future B +2.0 s). 0 wrong placements in 1,138 reports; resident detected at every counter epoch; planning-pose error ≤ 1.9 mm / 0.2°.
- With identical-looking objects (KinDER default cubes) the robot loses identity once the resident carries both objects, reports "ambiguous" and **never acts** (0/7). Before a continuity fix, a 300 s unwatched swap of lookalikes made it move the wrong object (the strict check caught it); now refused.
- Unknown occupancy: a conservative mode refuses when an unseen object was last seen at the destination; the legacy unknown-as-absent mode succeeded once only by chance.
- Plain-language pipeline: `docs/2026-12-04_pipeline_explainer.md`; V6 card + video.

## 5. Finding 3 — the human side decides whether a MOVE helps (WP3, WP4)
- **Search depends on context.** A resident resuming an activity looks where they left the object; one starting an activity looks where it habitually lives (restored from our W05 formulation). Same MOVE to a place the household *accepts* but does not use habitually: next-day cost **0.0 s** under memory-first search (informed) vs **−7.5 ± 4.1 s** under context-conditioned search (T1, 2 households × 40 seeds, 80 matched pairs per cell; figP4_4).
- **Witnessing is fragile.** In the legacy rule, all 80 "witnessed" MOVEs in the metric matrix happened after the resident had started walking away (zone updates at walk end) — the awareness model needs a physical definition before a learner relies on it.
- **Distinct failure mechanisms, same physical MOVE** (T1, matched): wrong WHEN −10.6 s effort / 0 burden; shared-knowledge failure (right time, right place, resident unaware) −5.8 s; informed resident 0.0 s; helpful before a clearing step +9.6 s; WHERE error with effort gain but burden loss (+9.6 s / −0.071).
- **Explicit vs implicit evidence.** fb-v1: sparse resident-initiated messages generated only from what the resident experiences (e.g. "I was still using that" after a failed resume access); delivered as typed public events, kept apart from observation-derived events; 0/960 episodes changed their outcome; silence is never consent. The historical GOOD_JOB trigger used an evaluator label and was replaced.
- Profiles are authored configurations; a new kitchen activity (tea) needed one program function, one registry entry and one config block.

## 6. Finding 4 — learning has to happen over days, not reset episodes (WP5)
dep-v1 restores the 7 observation + 7 execution-day design with one persistent household: 96 complete deployments (1,344 sessions), continuity 96/96, no MOVE executed in observation days, objects left one day change the next day's effort. Three failure modes appeared only in continuous deployment (full worktop, profile capacity, feedback provenance) and were fixed. Embodied check: 3 consecutive sessions on one PrplLab3D env, 3/3 strict MOVEs, physical state not reset.

## 7. Finding 5 — what Effort and Burden can and cannot see (WP6)
15,360 matched T1 episodes with evaluator-specified probes (not methods) + 12 embodied episodes with two verified destinations (identical to T1 in 12/12):
- Effort detects WHEN errors (premature: −8.9 to −14.6 s) and shared-knowledge failures; burden is blind while the object is still needed.
- Burden detects WHERE errors (−0.07 to −0.17); for an informed resident the correction lands in habitual tidy, which eq. 1 excludes.
- A delayed MOVE after the household's own clearing opportunity only reduces burden (+0.07 to +0.09), never effort.
- Choosing between two acceptable places shows up only in effort (embodied: 4.0 vs 9.8 s, same burden).
- Candidate attribution `attr_v2` (count the failed expected-location look as search) adds 4 s to WHEN errors only; reported beside, not replacing, the frozen metric.

## 8. Verified capabilities · limits · next decisions
Verified: sensor-derived PRPL loop with re-identifiable objects (7/7 strict); external + onboard observation study on actual renders; context-conditioned human search; sparse feedback channel; continuous 7+7 deployment; metric validation matrix; second countertop destination (placed 7/7, strict 5/7).
Not supported / not claimed: held-object or use recognition; lookalike identity across hand-carry; concurrent observation (replay only); human-safety (non-colliding proxy); annoyance (proximity is a proxy); cabinets/drawers; a learning method; calibrated human time.
**Questions for Tom and Yixuan** (proposed, for Ruby to choose):
1. Physical scope: wall-run kitchen (prep + resting + side counter) as the first setting — or an island layout that the robot can view across?
2. External sensing: is a declared fixed RGB-D (ceiling/corner) an acceptable deployment assumption, given privacy (it sees the person) and installation cost?
3. Minimum human–object evidence: state changes at 60 s snapshots vs a 5 s external stream vs explicit feedback — which is the minimum a WHEN/WHERE learner needs?
4. Identity: require distinguishable objects (realistic for real kitchens) or model re-identification as part of the problem?
5. Human model: which search hypothesis (memory-first vs context-conditioned) and which reaction (search vs trust) should the learner study assume — or treat as household parameters to infer?
6. Protocol: is 7 observation + 7 execution days with sparse feedback the right unit for the first learning experiment?
7. Readiness: begin the learning method on dep-v1 (T1) with the sensor tier as the embodied check?
