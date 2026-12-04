# P4 WP1 receipt — kitchen workspace and observation feasibility (actual PrplLab3D RGB-D, timestamp-aware REPLAY)
Status EVIDENCE_READY (not reviewed). App `w11-p4-observation-interaction` (SHA in `../SOURCES.json`). Code `p4/kitchen_rig.py`, `obs_configs.py`, `obs_study.py`, `wp1_table.py`; perception = `hh2/perception_core.py` with identity continuity **v2.2** (history in WP2 receipt). Traces: hh2 Interrupted Cooking (T1 runs, Never policy) H_AA/H_BB × dev seeds 100–101 + one declared use-and-return micro-trace. Robot-side images rendered with TinyRenderer (the A5 calibration renderer); evaluator overviews with EGL. Proxy non-colliding: no safety claim. Replay ≠ concurrent simulation.

## A. Bounded physical setting on the actual PrplLab3D geometry [verified: PyBullet AABB probe 2026-12-04]
Wall-run kitchen: base cabinet + countertop (Cabinet1.003) x∈[−0.19, 0.72], y∈[1.39, 2.02], top 0.828 m, three drawers; upper cabinets z ≥ 1.25 m above it; tall pantry x∈[−1.0, −0.16]; sink unit x∈[0.72, 1.64]; second countertop (Countertop1 / .001) x∈[1.64, 2.91], top 0.83 m; corner drawer unit + stove x≈1.9–3.3, y≈−0.3–1.4. Robot home (0.3, 0.0, π/2). Cameras: base 640×360, 52°, 0.335 m high pitched 45° down (never sees the 0.83 m countertop); wrist 640×360, 42° (looks at the robot's own base in the home arm configuration → a declared "observe" arm configuration from a small FK grid: elbow −1.3 rad lifts the wrist camera to 1.26 m, 5/5 counter slots in view from P_back).
| region (binding `prpl_kitchen_p4`) | geometric | planner-supported | strictly verified | semantic |
|---|---|---|---|---|
| COUNTER_LEFT prep region (resident workspace) | yes | yes (OnCounterLeft; CounterPick source) | yes (P3 30/30; P4 sensor 7/7 + 3/3 controls) | workspace |
| COUNTER_RIGHT resting region | yes | yes | yes (same) | temporary accessible resting |
| SIDE_COUNTER (second countertop right of the sink) | yes | yes with one added symbolic region over the unchanged upstream Place (P4 audit) | placed 7/7, **strict 5/7** (2 MOVEs with one reverted step) | nearby open storage (W07 "rack") |
| DRAWER / upper cabinets | yes (articulated links) | no (no open/close skill) | no | closed storage (resident-only in T1) |
| FLOOR | yes | yes (upstream floor pick) | floor→counter (G1-A); counter→floor refused | not storage |
Resident standing positions (declared): COUNTER_FRONT (0.15, 1.02), SIDE_FRONT (1.95, 1.00), AWAY. Robot observation poses (declared): P_back (0.30, 0.20, π/2), P_left (−0.45, 0.65, 0.85), P_right (0.95, 0.75, 2.45). External mounts (declared infrastructure): corner (−0.12, 1.05, 1.95) and ceiling (0.30, 0.90, 2.45).

## C. Static geometry / occlusion study (`static.json`; figP4_1; images in the run dir)
16 declared scenes (objects apart / touching / both on the prep counter / one held × resident absent / front-left / front-mid / front-right / at the sink) × 5 viewpoints, implemented observer (A5 + A4) per viewpoint, 0 wrong object placements anywhere.
- **Person:** external corner and ceiling: 9/9 present cases detected, 6/6 absent/elsewhere cases "not detected (zone visible)". Onboard P_back / P_left: the frozen A5 detector (calibrated on Shelf3D+ views at 2–3 m) reports **unknown** for a resident 0.8–1.2 m away despite 28k–90k proxy pixels in view; P_right detects only front-mid.
- **Occlusion by the resident:** from P_back the prep slot is hidden when the resident stands front-left or front-right (spice 262–324 px vs 1,370 px absent → "unobserved"); which slot is hidden depends on the standing position. External views are unaffected.
- **Merging:** touching objects merge into one depth cluster from every viewpoint (both "unobserved"); objects 3 cm apart merge from the oblique P_right view only.
- **Held object:** never reported by the implemented observer (held-object inference unsupported); the held cubes are visible as clusters next to the resident in the ceiling view (evidence available, not recognised).
- **Island candidate** (render-only box 0.9 × 0.6 m, visibility only): the ceiling camera sees both objects with the resident on the far side; the onboard cameras with the counter-tuned observe configuration see at most one object — a freestanding layout lets the robot face the resident across the island, but the observe pose would need its own declared configuration. Not manipulated; no collision claim.

## E (part). Atomic-scheduler audit [verified, code read]
`episode.run_episode` calls `observer.observe(t)` once per 60 s epoch and the resident only advances in `resident.advance_to(t)` before it; T3-sg drives to two poses INSIDE `observe` → observation motion takes zero household time, both views are fused as one instant, and a resident who moves meanwhile is never seen moving. Robot MOVEs are likewise atomic. This sprint uses the approved fallback: **timestamp-aware acquisition REPLAY** (each capture rendered at its own timestamp; costs from declared kinematics) — not a concurrent simulation.

## B. Observation configurations (declared, `obs_configs.py`; no learned observation actions)
O0 fixed onboard (P_back, base + wrist every 60 s) · O1 two-view routine (P_left + P_right every epoch, nearest first) · O2 bounded adaptive (O0 + ≤ 1 extra side view per epoch on a PUBLIC trigger — resident detected at the workspace with a tracked object unobserved/ambiguous, or an object's last detection > 300 s old; budget 20 / 80 min; test checks the trigger's inputs) · O3 external corner RGB-D every 60 s · O3-5s the same camera every 5 s (stream-like) · O4 = O0 + O3 at the same instant. Declared kinematics for cost: base 0.5 m/s, rotation 1.0 rad/s, arm reconfiguration 2 s, capture 0.5 s.

## D/E. Observability levels and costs (`wp1_table.json`; 4 traces × 80 min; 48 non-use events: retrieve, park, resume, put-back, clear, relocate, leave)
Distinct object appearance (declared variant):
| config | person detected (of present) | objects identified (of resting captures) | events geometric / informative / **recognised** | base travel | declared obs. time | robot < 1 m from resident | views | processing |
|---|---|---|---|---|---|---|---|---|
| O0 fixed onboard | **0/55** | 510/622 (82 %) | 0 / 42 / 32 | 0 m | 40.5 s | 810.5 s | 162 | 23.8 s |
| O1 2-view routine | 54/108 | 733/1243 (59 %) | 0 / 42 / 23 | 113.7 m (rot 129.6 rad) | 438 s | 810.8 s | 324 | 61.9 s |
| O2 bounded adaptive | 0/61 | 535/702 (76 %) | 0 / 42 / 32 | 18.8 m (10.75 extra views) | 142 s | 810.3 s | 184 | 28.0 s |
| O3 external 60 s | 55/55 | 510/622 (82 %) | 0 / 42 / 40 | 0 | 0 | 0 | 81 | 18.2 s |
| **O3 external 5 s** | 644/644 | **7363/7363 (100 %)** | 23 / 48 / **48** | 0 | 0 | 0 | 961 | 214.5 s |
| O4 onboard + external | 55/55 | 510/622 (82 %) | 0 / 42 / 40 | 0 m | 40.5 s | 810.5 s | 243 | 41.4 s |
Lookalike objects (KinDER default, identical orange cubes): **0 wrong reports in every configuration**; identity is lost after the resident handles both objects and is reported ambiguous (objects identified 16–323 of 622–7363 = 1–5 %); events recognised 6–18/48; O2 spends its whole budget (20 extra views, 34 m) because ambiguity keeps triggering it. Person detection and costs as above.
Person visibility was 100 % geometric in every configuration; "person detected" is the implemented A5 output. 'use' events (16) have no implemented recogniser: geometric visibility only.

**Use-and-return micro-trace** (resident takes the spice from its slot, uses it 20 s, puts it back in the SAME slot; visit 130–175 s): every 60 s configuration has no capture during the visit — take / use / put-back not even geometrically observed, the bracketing snapshots are identical; external O3/O4 see the resident walking away (geometric) but do not recognise it. The 5 s stream sees take + use, recognises the pick-up and the put-back from bracketing captures, and the departure.
**Missed-event example:** H_AA s101 future B 900 s — the resident swaps which object is in hand within 5 s; with lookalikes the robot now reports both as ambiguous (before the identity fix it reported the wrong object for 570 s; WP2 receipt).

## Interpretation [interpretation]
1. **Person ≠ object ≠ event.** The onboard park pose 1 m behind the resident is the one view that never detects them (close-range miss of the frozen detector) yet still identifies objects 82 % of the time; the external views detect the person 100 % — yet with lookalike objects they identify almost nothing after handling. Event recognition needs both identity and temporal sampling.
2. **Sampling rate dominates.** Same camera, 60 s → 5 s: recognised events 40 → 48/48 and identification 82 → 100 % (distinct). Short interactions (use-and-return) are invisible to any 60 s configuration.
3. **Moving the robot to look is expensive and does not pay here.** O1 drives 114 m and spends 7.3 min observing per 80 min for fewer recognised events than a fixed external camera; O2 is cheaper (19 m) but no better than O0 on events. Every onboard configuration keeps the robot within 1 m of the resident for ~13.5 min per episode (parked pose next to the standing position) — an interference proxy, not annoyance.
4. **Identity is the binding constraint**, not visibility: with identical-looking objects no configuration recovers identity after handling; with distinguishable objects the 5 s external stream is complete.

## Recommendation for the initial setting (PROPOSED; for Ruby and the advisors)
Wall-run kitchen (prep region + resting region + nearby side counter), one declared elevated external RGB-D (corner or ceiling) streaming at ≥ 0.2 Hz for person / object / event evidence, the robot's own wrist camera only for the pre-MOVE local look (pose fit, WP2), distinguishable household objects, and a robot park pose away from the standing position.
Counterarguments: (a) an external camera is installation + privacy cost (it sees the person continuously) — a robot-only deployment would need onboard event sensing that we do not have; (b) evidence here is from a replay with a non-colliding proxy and cube objects, not concurrent physics; (c) the corner view mis-fits far objects (WP2 pose test) — hence the onboard local look; (d) 12× processing at 5 s; (e) 'use' and held objects remain unrecognised even at 5 s; (f) distinguishable objects avoid, rather than solve, re-identification; (g) an island layout may let an onboard camera face the resident — only a visibility concept here.

## Acceptance (GO WP1)
Mandatory: actual PRPL camera images ✓ (V1, static views) · fixed / bounded active / external comparisons ✓ · occlusion examples ✓ (static C) · person / object / event separated ✓ · cost diagnostics ✓ · missed-event example ✓ · recommendation ✓ · HD side-by-side visualisation ✓ (V1, V2, V3). Target: actual bounded adaptive routine ✓ (replay) · alternative counter geometry: island visibility only · timestamp-aware acquisition ✓ (replay fallback) · meaningful WHERE destinations: SIDE_COUNTER planner-supported, placed 7/7, strict 5/7.

## Mentor Lens
1 General case CONCERN (one kitchen, two cube proxies, 4 traces, declared mounts) · 2 Provenance PASS (every capture timestamped; replay labelled; evaluator segmentation never reaches the observer) · 3 Reconstruct PASS at scope (replay world from the recorded trace) · 4 Patch vs mechanism PASS (configurations declared; O2 trigger public; identity rules are mechanisms) · 5 Minimal information PASS (the study IS this question; one camera at 5 s suffices for the evaluated events with distinguishable objects) · 6 Causal validity CONCERN (replay: the resident does not react to the robot's observation motion) · 7 Relevance PASS (defines which WHEN/WHERE evidence a learner can physically get) · 8 "Seeing a person is not seeing what they did; identity and sampling rate decide what can be learned."
