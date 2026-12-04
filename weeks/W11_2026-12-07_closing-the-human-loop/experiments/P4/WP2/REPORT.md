# P4 WP2 receipt — sensor-derived PrplLab3D CounterPick loop (tier T3-prpl-sg)
Status EVIDENCE_READY (not reviewed). KinDER PrplLab3D-o2, binding `prpl_lab3d_p3_counter`, households `households_prpl_p3_counter`, Interrupted Cooking, ProbeMove(spice, k=2, public trigger) — the Phase III stage-F setting. Dev seeds 100–102 (reused P3 seeds).

## A. Shared perception interface (D6) [verified, code]
`hh2/perception_core.py` = environment-independent: A5 humans over declared zone volumes, A4 depth instances + identity seeded at declared S0 with **time-based continuity** (cont_s 90 s), lookalike ambiguity sets, positive-evidence absence, sensed placement, per-object freshness, one call = one capture instant. Shared functions are imported from `hh2/sensor.py` (frozen T3-sg file unchanged). Environment-specific: `hh2/prpl_sensor.py` (PrplLab3D state encoding `prpl_robot_fields`, FK cameras, rigs, calibration, planning encoder, sensor world). Not built: a second household/perception system.

## B. PRPL sensor mode
Observation `combined` = declared external corner RGB-D (pantry-side wall, 1.95 m; WP1 O3) + robot base/wrist RGB-D at the park pose P_back (WP1 O0); robot parks with real env motion (`goto`). Before a MOVE: local look from P_back (wrist + base) → nearest instance with margin test → W09 `fit_cube` on its own masks. Pose-fit test (resident absent): onboard P_back 1.0–1.7 mm / 0.0°, ceiling 1.7–3.8 mm, corner 2.4–2.5 mm except the far COUNTER_RIGHT object (29–32 mm / 90° — too few oblique points), hence the onboard local look.
Modes kept distinct: privileged (truth obs + truth planning, P3) · sensor-derived reconstructed (this) · onboard-only / external-only observation selectable (`mode`). Remaining privileged inputs: empty-scene background calibration, S0 identity seed, declared geometry / object model / camera mounts, evaluator-side strict scoring.

## C. Reconstruction + unknown occupancy
Planning vector built from NaN: robot fields (proprioception + gripper), `prpl_lab` pose = declared config prior, cube model declared, target = local-look fit, non-targets = perceived now, else `exclude` (unknown-as-absent, legacy) or `conservative` (last-known obstacle ≤ 600 s; REFUSE if an unknown-state object was last seen at the destination). Per-field ledger in every MOVE report. Truth perturbation (T1): all non-robot true fields perturbed (σ 0.5) → planning vector bit-identical. BilevelPlanningAgent is open-loop [verified, agent.py]: plans once at reset; execution feedback does not re-enter the plan.

## D. Loop results (`loop_*.json`; strict = intended target only, right region, trajectory-max non-target < 5 mm, hand empty, 0 reverted steps, full retreat)
| tier | appearance | cases | attempted | executed | strict | outcome vs privileged |
|---|---|---|---|---|---|---|
| privileged (P3 reference, re-run) | — | 7 | 7 | 7 | 7 | future A −7.0 s, future B +2.0 s (= P3 stage F) |
| sensor-derived | distinct (declared) | 7 | 7 | 7 | **7** | same MOVE epoch, identical C_H and M_h in 7/7 |
| sensor-derived | lookalike (KinDER default) | 7 | 0 | 0 | 0 | never acts: identity ambiguous 150–158/162 object-epochs after hand-carry → Never outcome |
Sensor tier, distinct: 0 wrong placement reports / 1,138; resident detected at every counter epoch (12–16/12–16), 0 false positives; planning-pose error ≤ 1.9 mm / 0.2°. One live adjacency case (H_AA fB s100): after the robot's placement and the resident's cleanup, spice and bowl ended ≈1 cm apart → merged depth cluster → both reported unknown (not wrong) for the rest of the episode.

## E. Controls (`wp2_controls.json`, direct MOVE calls)
P1–P3 sources prep / park / side (other object adjacent): **3/3 strict**. N1 lookalike swap while unobserved (300 s) → refused as ambiguous — **after a fix**: pre-fix the A4 tick rule treated a track seen at the previous tick as continuous however long ago, and the robot moved the BOWL instead of the spice (non-target displaced 1,502 mm; the strict contract flagged it). N2 resident in front of the target during the local look → refused. N3 stale belief (target gone) → refused. N4 unknown occupancy at the destination: `conservative` → refused; `exclude` → executed strict *by chance* (the sampled place avoided the hidden bowl) — no safety claim. T1 truth perturbation → identical.

## Repairs (bounded) and identity-continuity history
(1) Local-look association gate 0.15 m wider than object spacing (0.13 m) → nearest neighbour + margin (succeeded).
Identity continuity (shared core; the frozen A4 code is untouched, rules live in the wrapper):
| version | rule | evidence that triggered the next step |
|---|---|---|
| v1 | continuity extended to tracks seen ≤ 90 s ago + N1 restriction (seen at the previous capture but > 90 s ago → not continuous) | N1 fixed (pre-fix: wrong object moved). WP1 replay: wrong identities (distinct 10–20 per config, lookalike 5 s stream 230) |
| v2 | A4 tick rule ≤ 90 s, no extension except never-confirmed S0 seeds; post-hoc appearance + competitor consistency | distinct: 0 wrong, more correct (O3 30 → 96, O1 30 → 182 on the failing trace); lookalike 5 s stream still 230 wrong |
| v2.1 | + rest rule (a match that moved > 5 cm is re-identified) | no effect on the 230 (hypothesis wrong) — attempt 1 for this cause |
| **v2.2** | + **off-support instances (in a hand / in the air) never consume a household identity** (instrumented cause: lookalikes swapped IN THE RESIDENT'S HAND between 5 s captures) | failing trace: lookalike 230 wrong → 0 (fails closed: ambiguous); distinct 5 s stream 1,132 → 1,915/1,915 correct, events 12 → 13/13 — attempt 2, succeeded |
The live WP2 loop gives identical outcomes under v1, v2 and **v2.2** (15/15 rows: same MOVE epochs, strict outcomes, C_H, M_h; distinct 0 wrong / 1,138 reports; lookalike 0 attempts, 0 wrong / 60). Controls re-run under v2.2: identical verdicts. V6/V9 were rendered from the v1 run — same physical execution. All reported WP1/WP2 numbers use v2.2; v1/v2 outputs are archived (`SOURCES.json`).

## Limits
Two cube proxies; one counter transition (COUNTER_LEFT → COUNTER_RIGHT); resident proxy non-colliding; empty-scene calibration privileged; held objects not inferred; within-epoch (< 90 s) lookalike swaps are undetectable by snapshots (declared risk).

## Mentor Lens
1 General case CONCERN (2 objects, 1 transition; lookalike case fails closed) · 2 Provenance PASS (ledger, perturbation test) · 3 Reconstruct-and-simulate PASS at scope (NaN-built vector; open-loop execution) · 4 Patch vs mechanism PASS · 5 Minimal information PASS (one local look; external view for tracking) · 6 Causal validity PASS (matched intentions, same consequences as privileged) · 7 Relevance PASS (identity is the binding constraint for physically obtainable WHEN/WHERE evidence) · 8 "The robot can act on what it can re-identify; identical objects carried out of view lose their names."
