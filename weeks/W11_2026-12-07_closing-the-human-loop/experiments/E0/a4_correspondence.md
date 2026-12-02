# A4 ↔ household correspondence | E0 Phase 0, task 1 | 2026-12-01 (EST) | read-only audit [verified by reading code]
Sources:
- symbolic A4 engine `code/homeostasis-at-home-backup @ d751a9c`: `src/homeostasis/benchmark/evaluate.py` (cited as **E:**line) and `model.py` (**M:**line);
- household loop `code/homeostasis @ w11-g1-frozen (d6c65dd)` `experiments/w11/g1/household/`: `evaluator.py` (**EL**), `resident/behavior.py` (**BH**), `resident/executor.py` (**EX**), `resident/memory.py` (**MEM**).

## 1. A4 semantics as implemented (not as remembered)
- **Event order.** Events are ordered by (minute, phase, seq), with phase 0 = resident, 1 = robot, 2 = bookkeeping (E:118, M:216–219). `step_end` at m = t·dt resolves misses first, then counts Mess (E:186–202).
- **Status** is derived, not a label: HELD if x = HELD; PARKED if an unfinished activity claims the object; otherwise RELEASED (M:256). Every object starts RELEASED.
- **Memory ε** is set only by a resident PUT (M:368) and cleared on ACCESS (M:326). The A4 resident is unaware: robot moves never change ε.
- **ACCESS** (M:313–360):
  - kind: FRESH if the object is not claimed by the activity, RESUME if it is claimed and paused since put-down, otherwise REACCESS (M:320);
  - success: FRESH succeeds iff x ∈ θ ∪ {ε}; RESUME and REACCESS succeed iff x = ε (M:224);
  - **whatever the outcome, the object becomes HELD at once** (M:326). A failed access is a counted event with zero-time retrieval, and later intentions keep their exogenous minutes.
- **Opportunity:**
  - **opening** (E:145–169): a status change to RELEASED with x ∉ θ (cause `put_release` or `end_in_place`); deadline r+G (E:154); scored iff r ≥ intervention_start and the last placement actor is the resident (E:149). Otherwise unscored, as `pre_intervention` or `robot_origin`.
  - **HIT:** a robot placement change into θ while open (E:137).
  - **CENSORED:** *any* resident access, successful or not, while open (E:181).
  - **MISS:** at `step_end` when deadline ≤ m (E:194).
  - **TRUNCATED:** still open at the horizon.
- **SR** = hits / (hits + misses). CENSORED and TRUNCATED are excluded; SR is `None` if there are no hits or misses (E:290).
- **Mess** (E:196–202): dt at each `step_end` for every object that is RELEASED and ∉ θ. Official from intervention_start; before that it counts as `observation_mess`.
  - Attribution (E:126–139): `initial` if x0 ∉ θ; `resident` after a resident put ∉ θ; `robot` after a robot move out of θ (E:134).
  - Carry-over: a robot move between two non-θ places keeps the previous label. HELD, or a move into θ, clears it.
- **AccessFailures:** the official count is failed accesses at m ≥ start, all kinds (E:178). Per-kind diagnostics cover all phases. **Moves** = valid robot actions (E:184).
- **Diagnostics:** `robot_displacements` = the robot moves a RELEASED object out of θ (E:128); `parked_disturbances` = the robot moves a PARKED object (E:130).
- **Reference releases** (E:213–255, M:583): a static no-robot replay of the intentions defines the REF set.
  - PREEMPTED = a REF release where the object is already in θ at the release instant (the robot moved it while it was PARKED) (E:232).
  - SUPPRESSED_ROBOT_ORIGIN = a REF release whose last actor was the robot (E:237).
  - E:226 asserts that realized release minutes equal the replay.

## 2. Mapping
| A4 term | Household (G1) event | G1 trace field | EvaluatorLite | Gap → E0 decision |
|---|---|---|---|---|
| dt, minute | tick = 15 min | `tick` | — | match |
| intervention_start | robot may act from tick 0 | — | — | 0 for single-activity cases. H2/H3: start of activity 2; activity 1 = observation phase, robot forced to WAIT (A4 `observation_days` analogue) |
| HELD / PARKED | executor `holding` / `committed` ∧ not held | `holding`, `committed` | used | match (both private) |
| RELEASED | activity done, or never claimed | `released`, phase | `released` = `released_at` set ∧ not committed | **differs**: the initial state is RELEASED in A4 but not in EL. Matters only if init ∉ θ (H2/H3) |
| put_release / put_keep | put1 (S-Finish), put2 / put1 (S-Pause-*) at DESK_FLOOR | outcome `put` + phase | implicit | match |
| end_in_place | silent release (new S-Away-Release) | — | — | E0 adds; unobservable to the robot |
| ACCESS FRESH | fetch; cleanup pickup / cleanup search (a household mini-activity) | purpose `fetch` / `cleanup_*` | not an access | **differs**: A4 counts a failed cleanup pickup (x ∉ θ ∪ {ε}) as an access failure; EL counts only purpose `access` |
| ACCESS RESUME | resume after a pause | purpose `access` | `access_failures` | count matches. **Timing differs**: in the household a failure leads to a search (ticks), then retrieval; in A4 retrieval takes zero time |
| REACCESS | none in G1 scripts | — | — | NA |
| ε | `ResidentMemory.last_known` (MEM) | memory log | — | match for Unaware. Witnessed / Informed are household extensions (A4 v1 has no robot→ε path), so the cross-check uses Unaware only |
| opportunity, deadline | release with x ∉ θ | — | **missing** | E0 implements |
| HIT | MOVE leaves the object in θ while open | `placements` after MOVE | missing | judged on the execution-world placement after the MOVE, not on `completion` |
| CENSORED | resident access (cleanup pickup) while open | — | missing | E0 implements. **Name collision**: EL `censored` means "script unfinished at T"; E0 renames it `script_unfinished` |
| MISS / TRUNCATED | deadline passed / open at T | — | missing | E0 implements; G pre-declared (DESIGN §7) |
| SR_G | — | — | missing | E0 |
| Mess | ticks RELEASED ∧ ∉ θ after the robot phase | `released_off_theta` | `released_off_theta_ticks` | **differs**: active object only, no initial mess, no attribution. E0 covers all objects, with attribution |
| Moves | MOVE attempts | `moves` | `moves.attempted` | match. Physical completion / placement / full-MOVE are household-only, reported separately |
| robot_displacements / parked_disturbances | MOVE out of θ / MOVE of a parked object | — | missing | E0 diagnostics |
| PREEMPTED | MOVE while parked, object in θ at release | — | missing | **semantics differ** (§3, item 1) |
| REF release set | static no-robot replay | — | — | **deviation** (§3, item 2) |
| search, cleanup, transports, trips | household only | resident events | partly | no A4 counterpart → effort components (DESIGN §7), reported separately |

## 3. Declared household deviations (not bugs; carried into DESIGN and the cross-check)
1. **PREEMPTED.**
   - In the household, a MOVE while PARKED leads to a failed resume, then search and retrieval. The resident then puts the object at DESK_FLOOR, so a release with x ∉ θ still happens, later.
   - A4 PREEMPTED arises only when the object sits in θ at the release instant. In E0 that happens only in S-Away-Release (a silent `end_in_place` after the robot moved the object into θ).
2. **Time-exogeneity.**
   - Household intentions shift after a disruption: search ticks delay use2, put2 and the release. The static REF replay (E:226 assert) therefore fails on disrupted runs.
   - The cross-check uses a *per-run realized* intention list: an ACCESS at the tick of the actual take, with ε = the resident memory at the first attempt.
   - The shift itself is reported as an effort component (activity resumption delay).
3. **Search and conditional cleanup.**
   - In A4, cleanup is an exogenous intention.
   - In the household, a cleanup that finds the object already at θ performs no access (`cleanup_unneeded`); in A4 terms the opportunity was already a HIT.
   - A cleanup that finds the object at a non-θ robot place relocates it. That is a FRESH access failure, then a put into θ.

## 4. EvaluatorLite metrics classified
- `access_failures`: **matching** for RESUME; **missing** FRESH failures during cleanup.
- `moves.attempted`: **matching**.
- `released_off_theta_ticks`: **differing** Mess analogue.
- `censored`: **differing**, same name with a different meaning.
- Household-only (no A4 counterpart, kept as diagnostics): `search_inspections`, `retrievals`, `cleanup_transports`, `resident_transports`, `cleanup_unneeded`, `not_found`, `household_consequence` (first-interaction attribution; ignores intermediate MOVEs and other objects).
- **Missing:** opportunity ledger, HIT / MISS / CENSORED / TRUNCATED, SR_G, PREEMPTED, Mess attribution, `robot_displacements`, `parked_disturbances`.

**Verdict:** EvaluatorLite is a household diagnostic, not a validated A4 evaluator. G1 numbers stay valid as *diagnostic counts* within G1's scope.
