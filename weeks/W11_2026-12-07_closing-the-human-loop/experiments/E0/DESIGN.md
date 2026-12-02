# E0 DESIGN v1 (`e0_dev_v1`) | 2026-12-01 (EST) | Phase 1 design freeze — awaiting Ruby's approval before any E0 rollout
Spec: `sessions/2026-12-01_spec_e0-validity.md`. Audits: `a4_correspondence.md`, `multi_object_audit.md`. Config: `code/homeostasis` branch `w11-e0`, `experiments/w11/e0/configs/e0_dev_v1.toml`.
Every rule below is fixed **before** any E0 outcome is seen. A change after the first rollout means `e0_dev_v2`, with a written reason. Tick = 15 min. u1 = u2 = 2. `t` = tick index from 0.

## 1. Scenario timelines under Never (resident script; robot WAITs)
Common start: tick 0 fetch at SHELF_SIDE (take from the remembered place) · ticks 1–2 use at DESK · tick 3 put at DESK_FLOOR.
| Family | Commitment after tick-3 put | Visible behaviour | Release r (silent?) | Cleanup pickup / put (Never) |
|---|---|---|---|---|
| S-Finish (c) | released at put | AWAY from tick 4 | r = 3 (`put_release`) | r+c / r+c+1 |
| S-Finish-linger (c, ℓ) | released at put | at DESK, not holding, ticks 4..3+ℓ; then AWAY | r = 3 | r+c / r+c+1 (if r+c ≤ 3+ℓ, cleanup starts while still at DESK) |
| S-Pause-visible (p, c) | parked | at DESK, not holding, ticks 4..3+p; resume (take) at 4+p; use 5+p..6+p; put at 7+p | r = 7+p (`put_release`) | r+c / r+c+1 |
| S-Pause-away (p, c) | parked | as Pause-visible, but the pause is spent in AWAY | r = 7+p | r+c / r+c+1 |
| S-Away-Release (s, c) | parked, then **silent release** | AWAY from tick 4; never resumes | r = 3+s (`end_in_place`, unobservable) | r+c / r+c+1 |
**Leaving ≠ release** by construction: Pause-away leaves while committed. **Visible ≠ committed**: linger stays while released.

## 2. Pre-declared indistinguishable pairs (identical public histories under Never)
- **Pause-away (p) vs Away-Release (s, c) with p = s + c − 1.** Both residents first return at tick 4+p = 3+s+c and take the cube at DESK, so histories match *through the take* and diverge on the next tick (use at DESK vs carry to SHELF). Grid pairs: (s1,c2)↔p2 · (s1,c4)↔p4 · (s3,c2)↔p4 · (s3,c4)↔p6.
- **Linger (ℓ) vs Pause-visible (p), matched on c.** Identical for ticks 0..3+min(ℓ, p).
- **Expected:** every deterministic history-only policy acts identically on each pair up to the divergence tick. Any difference is a leak.

## 3. Stratified dev grid (explicit durations, not drawn)
- S-Finish: c ∈ {1,2,3,4,6} (5 cases)
- Linger: c ∈ {2,4,6} × ℓ ∈ {1,3} (6)
- Pause-visible and Pause-away: each p ∈ {1,2,4,6} × c ∈ {2,4} (8 + 8)
- Away-Release: s ∈ {1,3} × c ∈ {2,4} (4)

**31 cases** for household H0. The G1 cell (c = 2, p = 4) is present in Pause-visible and Pause-away.
- **Horizon:** T = (cleanup put tick under Never) + 7. This leaves room for searches and keeps scripted events uncensored.
- **Env / planner seed:** 0 for every explicit case (dev seed; held-out 10–19 untouched).
- **Compat set:** the G1 scenarios with g1_v1-drawn durations, seeds 0–2, T = 16 (reproduces G1).

## 4. Households (preference evidence + initialization-leakage control)
| HH | θ(cube0) | θ(cube1) | init cube0 / cube1 | WHERE | Activities | Cases |
|---|---|---|---|---|---|---|
| H0 (= G1) | L3 | L4 | L3 / L4 | L4 | 1 | full grid (31) |
| H2 | L2 | **L3** (≠ WHERE) | L2 / L4 | L4 | 2 | subset8 |
| H3 | L2 | L4 | L2 / **L3** (≠ θ) | L4 | 2 | subset8 |
- **H2 and H3 are a swap pair.** Their initial public observations are identical and θ differs, so the initial state cannot disclose θ.
- **Remember-initial estimator:** correct in H0, wrong in H2 and H3.
- **Activity 1 (H2/H3)** = an **observation phase** (A4 `observation_days` analogue): S-Finish with c = 2 on cube1. The robot is forced to WAIT and keeps observing. The cleanup put-back to θ at tick 6 is the legitimate preference evidence.
- **Activity 2** starts at tick 8 (`intervention_start` = 8), with the same timelines as §1 shifted by 8.
- **subset8** = {S-Finish c2, S-Finish c4, linger c4 ℓ1, Pause-visible p2c4, Pause-visible p4c4, Pause-away p4c4, Away-Release s1c4, Away-Release s3c2}.
- **Feasibility pre-checks** (Phase 2, before any H2/H3 rollout; stop condition): (a) embodied DESK_FLOOR→L4 with cube0@L2, seeds 0–2: plan_completed + placement + full-MOVE 3/3; (b) cube1 at L3 detected ≥ τ = 50 px by the observer; (c) resident put/take round-trip at L3 and L2.
- **WHERE:** embodied destination is **L4 only**. A WHERE ≠ L4 appears only in an offline T1 table (estimator accuracy on histories), never as an executed MOVE.

## 5. Resident rules (one-tick granularity, deterministic)
- **R1 Search order** unchanged from G1: remembered → habitual θ → L4, L3, L2 → DESK_FLOOR. The resident never has global knowledge.
- **R2 Corrective relocation (B4)**, q = 1.0.
  - Trigger: the resident learns, through its own inspection, a witnessed MOVE or an informed report, that a RELEASED object (no active claim) is at a non-θ place, and is not inside an activity.
  - Response: next tick, go to that zone and relocate it to θ (take + put; same zone → one tick, otherwise two). Typed `corrective`.
  - A relocation found *during* a cleanup search is typed `cleanup_relocation`.
- **R3 Believed-tidy skip.** At cleanup time, if memory says the object is at θ, the resident skips cleanup (`cleanup_skipped_believed_tidy`). Applies in all awareness conditions.
- **R4 Resident paused during a robot MOVE** (as in G1).

## 6. Awareness conditions (memory updates only from information the resident could have)
- **Unaware** (G1): memory changes only through the resident's own actions and inspections.
- **Witnessed:**
  - If the resident's zone ≠ AWAY at the MOVE tick (declared same-room assumption: DESK and SHELF_SIDE are mutually visible; AWAY is another room), memory[o] := the actual post-MOVE placement, read through a resident-side `witness()` (tier label `resident_sight_same_room`). If the cube is no longer at a known placement, memory[o] := unknown.
  - If o was claimed, the claim stays; the resident will resume from the new place. RESUME then succeeds iff x = ε, as in A4.
- **Informed** (idealized diagnostic):
  - After every MOVE the robot's own report {object, intended dest, completion} reaches the resident wherever it is. If completion = `plan_completed`, memory[o] := intended dest; otherwise memory is unchanged.
  - A failed placement therefore leaves a wrong memory; that consequence is legitimate.
- **Never passed to the resident:** θ match, `placement_success`, `full_move_strict`, ledger class or any evaluator field.
- **Awareness is household-only** (A4 v1 is unaware), so the symbolic cross-check uses Unaware runs only.

## 7. Metrics (pre-declared; no scalar, no weights)
- **A4 vector (unchanged):** SR_G = hits / (hits + misses) at G ∈ {1, 2, 4} ticks (**G = 4 = 60 min primary**, the Exp W convention). Mess (object-ticks RELEASED ∧ ∉ θ after the robot phase, all objects, attribution initial / resident / robot with carry-over). AccessFailures (official from intervention_start; per kind FRESH / RESUME / REACCESS). Moves.
- **Opportunity ledger** per release: release_id = `<activity_id>:<obj>`, open, deadline, scored / unscored reason, HIT / MISS / CENSORED / TRUNCATED, PREEMPTED, SUPPRESSED_ROBOT_ORIGIN.
- **Diagnostics:** `robot_displacements`, `parked_disturbances`.
- **Human-effort components**, per activity and per episode, never summed or weighted:
  - (a) **object transports**: resident carries to a different placement that the scripted activity does not require, typed `retrieval` / `cleanup_put` / `cleanup_relocation` / `corrective`;
  - (b) **zone transitions** (all) and **task-specific trips** (transitions whose arrival-tick purpose ∈ {access-elsewhere, retrieve, cleanup_pickup, cleanup_put, cleanup_search, corrective});
  - (c) **search inspections** (placements inspected while purpose ∈ {retrieve, cleanup_search});
  - (d) **corrective relocations**;
  - (e) **activity resumption delay**: scheduled resume tick → successful re-take, with a censored flag;
  - (f) **self-cleanup actions**: resident ticks in cleanup phases, plus the `skipped_believed_tidy` flag.

  Overlaps are documented, not netted: (a) shares events with (d) and (f), and (b) shares events with (f).
- **Robot:** completion / placement / full-MOVE per MOVE. EvaluatorLite metrics are kept for T-compat; its `censored` is renamed `script_unfinished`.
- **Opportunity outcome of a probe MoveAt(k) vs the matched Never run.** Compared vector: (access failures, search inspections, transports, task trips, resumption delay, self-cleanup actions, Mess ticks). **helpful** = Pareto-dominates Never (≤ on every component, < on at least one); **harmful** = dominated by Never; **trade-off** = neither; **neutral** = identical.

## 8. Policies and probes
- **Contenders** (frozen G1 code, no tuning): Never, Immediate, History-v0 (m = 2). In H2/H3 they are forced to WAIT before `intervention_start`.
- **Probe MoveAt(k):** MOVE(cube detected at DESK_FLOOR at tick k, L4), else WAIT. k ranges over every tick at which cube1 is detected at DESK_FLOOR in the matched Never run. It is a design diagnostic, labelled `probe_privileged_schedule`, and never a contender.

## 9. Run matrix (projection; cap 900 rollouts, 3 h wall, 4 parallel jobs)
| Block | Runs |
|---|---|
| Compat (27 vf + 3 privileged) | 30 |
| Never × 47 cases, Unaware | 47 |
| Never × 3 cases × {witnessed, informed} (invariance check) | 6 |
| {Immediate, History-v0} × 47 × 3 awareness | 282 |
| MoveAt(k), H0, Unaware | ≈ 176 |
| MoveAt(k), Witnessed, linger + Pause-visible c4 | ≈ 40 |
| H2/H3 feasibility pre-checks | 3 + probes |
| Repro (every 10th run in sorted run-id order) | ≈ 60 |
| **Total** | **≈ 645** |

## 10. E0 test definitions (dev only)
- **T-compat:** EvaluatorLite metrics and intention shas identical to the G1 matrix (30/30).
- **T-causal:** per case, the MoveAt(k) classes (§7). Expected per family:
  - S-Finish: helpful k exist (A6-style);
  - Pause-*: harmful k while parked;
  - linger (Witnessed): a visible resident with a released object.
- **T-info:**
  - token and import-graph tests for `e0/` (the policy imports nothing private; the resident awareness module reads only robot-side reports or resident sight);
  - every memory update tagged by source;
  - relabelling evaluator fields leaves resident reactions unchanged;
  - remember-initial estimator accuracy over H0/H2/H3 < 1 (expected 1/3).
- **T-distinguish:** group the Never histories (H0, Unaware) by serialized public-history prefix at each tick. Bayes accuracy of the hidden commitment state (HELD / PARKED / RELEASED) = Σ_groups max-class count / N, with equal case weights, against the base rate. This is a **dev-grid quantity, not a population estimate.** List the §2 pairs; check that the policy actions are identical.
- **T-opportunity:** per cell, the helpful-window and harmful-window lengths, plus which contenders can differ there. Explicit check of the G1 cell.
- **T-matched:** one intention sha per case across policies, awareness conditions and probes.
- **T-repro:** byte-identical apart from timing fields.
- **T-awareness:** which effort components change between Unaware, Witnessed and Informed (Immediate + probes).

## 11. Implementation boundary (Phase 2)
- **E0 runner** = its own loop in `experiments/w11/e0/`, reusing G1 components (Observer, PublicHistory, policies, robot `move`, guard, SceneBinding, ResidentMemory, ResidentObservation, ResidentExecutor) plus E0 subclasses. **No G1 file is edited**; T-compat proves equivalence.
- **EvaluatorE0:** per-run realized-intention translation → faithful A4 rules. Cross-checked by running `evaluate()` from a `git archive` export of `d751a9c` in a separate process, on ≥ 20 Unaware traces.
