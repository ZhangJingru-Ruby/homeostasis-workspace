# P3 WP3 — Sensor-derived observation and reconstructed planning in hh2 (receipt)
2026-12-03 · app `w11-p3` @ `448fbbb` (runs; see `CODE_SHA`) · `hh2/sensor.py`, `experiments/w11/p3/run_sg_loop.py`, `tests/test_p3_sensor.py` · Shelf3D+ (KinDER o5) · dev seeds 100–101 (reused) · $0.
New tier **T3-sg**: sensor-derived observation + reconstructed planning. The existing vf and privileged tiers are unchanged and stay the default.

## 1. Interface audit [verified, code]
| hh2 input | Phase I source reused | Mapping in T3-sg |
|---|---|---|
| Human zone states | A5 human detector (`a5/human_detector.py`, frozen `a5_v1_params.json`) on the robot's RGB-D. FK cameras from whitelisted proprioception. | Identical schema. AWAY is `unobserved`. |
| Object placement | A4 depth clusters (`a4/cube_tracker.detect_view`, `fuse`) against a declared empty-scene depth per view. | Placement from declared binding geometry, with an asymmetric sensor tolerance. |
| Object identity / ambiguity | A4 `Tracker` (position continuity, appearance re-ID, lookalikes → ambiguity sets) | Tracks are **seeded with object names at the declared public S0**. Ambiguous → `None` + `object_state=ambiguous`, never a guess. |
| Coverage, unknown vs absent | A4 `visible()` + new positive-evidence rule | `not_detected_covered` only if ≥ 1 view shows the declared empty depth at the last-known position. Otherwise `unobserved`. |
| Timestamps / freshness | per-epoch observation (turn-based) | Optional pre-execution glance (`glance`, off by default). |
| Reconstructed planning world | RECON (`recon/recon_move.py`) **audited, not reused as is**: `perceived_obs` copies the TRUE observation vector and overwrites only perceived cube poses, so every unperceived object's true pose leaks. | New `build_planning_obs`: starts from NaN. Robot fields = proprioception. Shelf = declared config prior. Object model declared. Household objects = perceived pose (W09 `fit_cube`) if `detected`, else EXCLUDED (parked outside the room). Unidentified instances become obstacles. Per-field ledger. Refusal if the target is not `detected`. |
| Pre-grasp pose accuracy | idea of W09 close views / Mentor Lens 5 | **Local look**: one declared close pose per robot source placement (background calibrated before the episode). Refit before planning; refuse if the target is not found within 15 cm. |
Unknown-as-absent review of policies: `Policy._absent_for` counts `unobserved` epochs as "resident absent". This is harmless for the vf and symbolic tiers (DESK always covered). For T3-sg it is a declared assumption: the human channel never returned `unobserved` for DESK in these runs. A covered-only variant would be a separately labelled diagnostic; it was not built (no evidence of need). `candidates` uses only objects seen on the workspace, so it is conservative.

## 2. Information-provenance ledger (planning input, per field)
- `robot.*`: proprioception. The ONLY fields read from the true observation vector.
- `shelf.pose`: declared fixture prior (env config).
- `cubeN.model`: declared object model.
- `cubeN.pose`: perceived (W09 `fit_cube`, local look) for identified objects. Otherwise "NOT PERCEIVED → excluded (declared risk)", or a perceived anonymous obstacle (e.g. the distractor at L2).
- Remaining privileged inputs in T3-sg (listed): the calibration step moves every object out of the scene to capture the empty-scene depth (privileged scene control at setup); the identity seed is the public S0 arrangement; the binding placement geometry is declared. Robot-execution scoring (MC-v1 on truth) and the resident's own world access are evaluator/resident side. The planner-slot naming (`cube_of`) only labels which vector slot carries the perceived target; it carries no information.
- Truth-perturbation test: perturbing every non-robot field of the true vector by +0.37 leaves the planning vector bit-identical. Excluded objects sit at the park pose, never at truth.

## 3. Closed-loop results (matched vf/privileged vs T3-sg; same household, intentions sha, policy, seed) [verified]
| Case | vf + privileged planning: C_H s / M_h / MOVEs | T3-sg: C_H s / M_h / MOVEs (outcome) |
|---|---|---|
| H_AA Cooking B, WaitK, s100 | 28.38 / 0.0642 / bowl, spice (strict) | 14.38 / 0.0634 / spice @1440 s (selective-strict; plan pose err ≤ 1.0 mm, 0.1°) |
| H_AA Cooking B, ProbeMove, s100 | 8.38 / 0.0229 / spice @660 s | 14.38 / 0.0634 / spice @1440 s (selective-strict) |
| H_AA Cooking A, WaitK, s100 | 22.38 / 0.0337 / bowl, spice | 8.38 / 0.0328 / spice (selective-strict, 0.6 mm) |
| H_AA Cooking B, WaitK, s101 | 29.76 / 0.0564 / bowl | 6.00 / 0.0553 / **no MOVE** (bowl and spice ambiguous) |
| H_BB Cooking B, WaitK, s100 | 29.76 / 0.1970 / bowl, spice, bowl | **29.76 / 0.1970 / same 3 MOVEs**, all selective-strict |
Every cooking activity completed in every run.

Observation integrity against the evaluator-only vf shadow (computed from the same renders, never read by the robot), 405 epochs:
- **642 detected object reports, 0 wrong placements or identities, 0 detections that vf did not also have.**
- 168 withheld (156 ambiguous, 12 unobserved).
- Human channel 405/405 equal. (`integrity.json`, `sensor_diag/`.)

Interpretation:
- [interpretation] The sensor tier is conservative. When the resident moved two lookalike cubes during one unwatched interval, identity became an explicit ambiguity set, so the robot acted later or not at all. That changed the decisions relative to the privileged-identity tier.
- Without such ambiguity (H_BB), T3-sg reproduced the privileged loop exactly.
- With the declared WaitK and ProbeMove triggers, the later MOVEs happened to lower C_H. That is not a policy claim.

Outcome categories, reported separately (`outcome_class` per MOVE):
- executed: 6 MOVE executions (6/6 selective-strict);
- reconstruction refusal: target ambiguous / not perceived (0 MOVE attempts reached this — WaitK never proposed an unseen object);
- perception failure (local look miss): 0; stale-belief cancellation: test-only (glance off in the loop);
- planning failure: 0; execution failure: 0 after repair 2.
- Intentional WAIT vs uncertainty-driven WAIT: not separable for WaitK (it only proposes visible candidates). [missing evidence]

## 4. Repairs and the anti-spiral budget (root cause: grasp pose accuracy)
- First loop: `no_grasp`, planning pose error 37.9 mm / 45° from the two fixed coverage poses.
- Repair 1 (points from the instance's own masks instead of a 9 cm radius) did not change the error. The diagnosis was wrong: the cause was not contamination.
- Repair 2 (declared local look): 1 mm / 0° at all three WORKTOP slots in a direct test, and in the loop ≤ 1.0 mm / 0.1°, with 5/5 MOVEs strict.

Budget exhausted at 2 repairs. No further perception tuning.

## 5. Structural tests (`tests/test_p3_sensor.py`, 7, simulator-backed)
- schema and states;
- single moved object re-identified;
- two lookalikes moved unwatched become ambiguous, and planning refuses;
- object occluded is `unobserved`, not "not seen in a covered region";
- planning input never reads truth beyond proprioception (perturbation test, plus perceived-pose accuracy < 3 cm);
- adjacent objects are never mis-identified (they merge: a declared A4 limitation);
- glance cancels a stale belief.

The positive-evidence absence rule was added after the occlusion test exposed `not_detected_covered` for a merged or occluded object.

## 6. Limits (do not over-read)
- One environment, 5 cases, 2 dev seeds, cube proxies (lookalikes by construction). The resident proxy does not occlude like a real human in every view.
- The empty-scene depth requires a privileged calibration step. Identity at S0 is seeded.
- Held objects are not inferred in T3-sg (they merge with the resident cluster).
- PrplLab3D has no sensor tier (privileged observation there).
- No claim of general sensor-grounded autonomy.

## Mentor Lens (after implementation)
- 1 General case — **CONCERN**: identical cubes, fixed poses, 5 cases.
- 2 Provenance — **PASS**: per-field ledger and perturbation test; evaluator-only data prefixed `_eval_`.
- 3 Reconstruct-and-simulate — **PASS** at this scope: the planning world is built only from proprioception, declared priors and perceptions. The verification gap (plan OK, grasp missed) was observed, diagnosed and closed with one local view.
- 4 Patch vs mechanism — **PASS**: ambiguity sets, the positive-evidence absence rule and the local look are mechanisms; the local pose is declared.
- 5 Minimal information — **PASS**: one local view, not a rescan.
- 6 Causal validity — **PASS**: matched intentions per pair.
- 8 One sentence — "the robot now decides from what its own cameras show and plans from what it measured; when two identical objects were moved while it wasn't looking, it says 'I don't know which is which' and waits instead of guessing."
