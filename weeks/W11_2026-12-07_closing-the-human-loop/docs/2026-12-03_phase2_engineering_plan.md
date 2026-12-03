# W11 Phase II — Learner-ready Homeostasis: engineering plan, architecture contract, decision record
Version 1.0 · 2026-12-03 (Work, autonomous sprint) · Status: **APPROVED → IN_EXECUTION**
Authorization: Ruby, "W11 Phase II — Autonomous Learner-ready Homeostasis Engineering Sprint" GO message, 2026-12-03 (approves Revised Plan v3.0, D1–D11, five WPs, Minimum/Target/Stretch). Deadline 2026-12-04 00:00 UTC (08:00 SGT). $0.
Predecessors (kept, not edited): Phase I plan `docs/detailed_plan.md`, Phase I checklist archived as `docs/plan_phase1_archive.md` (35/37), overnight report `sessions/2026-12-02_overnight-final-report.md`, learner-ready brief `docs/2026-12-03_learner-ready_decision_brief.md` (gap map §2, recovered W07 equations §0).
Code: `homeostasis` branch `w11-learner-ready` from `w11-integration @ f0974f1` (worktree `code/homeostasis_p2_worktree`). Frozen refs untouched: tags `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`; branch `w11-sg-loop @ 66d2157`. Pinned `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b` (clean, read-only).

## 1. Approved decisions (D1–D11) — record
| ID | Decision (as approved) | How this sprint implements it |
|---|---|---|
| D1 | Execute the revised Target scope; keep fallbacks + stop conditions | Gates G0–G7 below; fallbacks in §5 |
| D2 | Recover W07 Human Effort; report simulated human action seconds + counts; not real-human effort | `TimeModel` (declared, uncalibrated constants) + counts kept |
| D3 | PrplLab3D = major priority; audit source→destination incl. countertop-sourced; no cabinet/drawer assumption | G1-A audit before choosing the slice |
| D4 | Clear regions from object footprint occupancy + geometry, not counts | `SceneBinding.clear_regions`, xy-footprint overlap test |
| D5 | Expose legitimately observed relocations/interactions/behaviour; no private intent/labels | typed `PublicEvent`s with `basis` = observed / inferred; token tests |
| D6 | Extensible interaction interface; canonical WAIT/MOVE kept; INFORM/ASK interface-only or privileged diagnostic | `Interaction` protocol; only WAIT/MOVE reach the policy loop |
| D7 | EpisodeSeries is core; memory persists per household, isolated across households | `EpisodeSeries` + `BeliefStore` keyed by household id; isolation test |
| D8 | Legacy ticks kept; new explicit action-time intervals; household vs simulated action vs wall time | §3 time semantics |
| D9 | ≥ 2 genuinely participating objects, independent commitments, object-specific attribution | per-object `Commitment`; Reading (book+mug), Cooking (spice+bowl) |
| D10 | Engineering-first evaluation; no policy-superiority matrices | bounded matched examples only |
| D11 | Frozen W11 evidence untouched; A4 evaluator unchanged; Effort/Burden meter alongside; protocols distinguishable | new package `experiments/w11/p2/hh2`, protocol id `p2-v1` on every record |

## 2. Architecture contract (logical responsibilities; not 15 packages)
Provenance tags used in code, logs and figures: **private** (resident/household), **public** (robot observation), **robot_self** (robot's own action reports), **prior** (declared geometry / defaults), **truth** (simulator; evaluator + privileged diagnostics only), **diagnostic**.
| # | Component | Responsibility | Owns state | Reads | Must never read | Reuses / new |
|---|---|---|---|---|---|---|
| 1 | HouseholdProfile | Θ_h(o,c) sets, timing habits, activity repertoire, awareness, correction/self-cleanup rules, physical params | profile (private) | config | — (robot never reads it) | E0/G1 `rcfg` → new `hh2/profile.py` + `configs/households_p2.toml` |
| 2 | ActivityProgram | step structure: zone, required objects, required clear region, duration key, on_missing, park/suspend semantics, consequences | static | — | — | phases hard-coded in `ResidentBehavior` → new `hh2/activity.py` |
| 3 | ResidentController | agenda (onsets), program execution, suspend/resume/abandon, reactions to encountered world state, per-object commitments, memory | resident private state | profile, programs, own memory, own local inspections, own outcomes | robot policy, history, belief, evaluator, robot-correctness labels | E0 behaviour (frozen) → new `hh2/resident.py` |
| 4 | HumanExecutor | primitive feasibility + effects; sole human-side world writer; action records with duration formula provenance | holding | world port (local), time model | robot state | `ResidentExecutor` + `StateWriteGuard` → `hh2/executor.py` |
| 5 | HumanEmbodiment | visible proxy along a declared route (visual interpolation, not collision-checked), held-object attachment | proxy pose | binding routes | — | G0.7 proxy / G1 embodiment, + path interpolation |
| 6 | World + EnvAdapter | `WorldPort`: object poses, footprints, guarded writes, robot MOVE, capability declaration | execution world | — | — | `SymbolicWorld` (T1, tests/series), `ShelfWorld` (T2, KinDER Shelf3D), `PrplWorld` (slice) |
| 7 | SceneBinding + spatial requirements | zones, placements = support regions with slots, routes, clear regions, footprint geometry; env-specific config | prior | env geometry | — | G1 `SceneBinding` → `hh2/binding.py` (+ per-env TOML) |
| 8 | Observer / WorldTracker | robot observation with an explicit tier: privileged / visibility_filtered (coverage-gated) / sensor_grounded (A5/RECON reference) | observations | robot sensors or declared coverage | private state | G1 `Observer`, A5 `sg_human`, A6 tracker |
| 9 | PublicHistory + interaction evidence | whitelisted observations + typed events (appeared, disappeared, relocated with actor ∈ {robot_self, not_robot (inferred), unknown}, resident_seen, held_inferred, robot_report) | public | observer output, own reports | private, truth | G1 `PublicHistory` → `hh2/history.py` |
| 10 | HouseholdBelief (learner slot) | persistent per-household evidence; reference accumulator (WHERE counts, WHEN return gaps); isolated by household id | belief (public-derived) | PublicHistory only | private, truth, evaluator | new `hh2/belief.py`; algorithm NOT chosen |
| 11 | HouseholdPolicy | WAIT / MOVE(o, ℓ) | — | PublicHistory, belief, capability list, prior default WHERE | θ, profile, intentions | G1 policies → `hh2/policy.py` (Never, Immediate, WaitK, BeliefRef) |
| 12 | PlanningSceneBuilder + ManipulationExecutor | plan + execute MOVE (privileged planning in Shelf3D+ and PrplLab3D; RECON = perceived-world reference) | robot | planning obs (tier-labelled) | resident private state | `shelfplus.execute_move`, `recon_move`, new prpl adapter |
| 13 | Evaluator + EffortBurdenMeter | A4 (frozen, legacy schema) + W07 meter: C_H (1), ΔE_H (2), D_h/M_h (3–5), completion/abandon, A4-analogue | — | everything (evaluator) | — (never read by robot) | `EvaluatorE0` unchanged; new `hh2/meter.py` |
| 14 | EpisodeSeries | N episodes per household, explicit reset semantics, persistent belief, separate household/episode ids + RNG streams | series log | profile (to run resident), belief store | — | new `hh2/series.py` |
| 15 | Demonstration renderer | W03 layout (900×560 scene + 500 px panel + 190 px timeline) from traces; evaluator annotations labelled as such | — | traces | — | W03 `render_generated_activity_demo.py` (layout) → `hh2/render.py` |
Environment-independent: 1–4, 9–11, 13–14 and the renderer core. Environment-specific: 5–8, 12 (bindings + adapters).

## 3. Time semantics (D8)
- **Household clock** `t` (seconds, float) — when activities and decisions happen. Robot decision epochs every Δ_r (declared, `p2-v1`: 60 s).
- **Simulated action time** — each human primitive occupies `[t_start, t_end]` from `TimeModel` (walk = route length / v_walk; handling, inspection constants). Robot MOVE: simulated duration = env steps × declared dt (recorded; the MOVE is applied atomically at its decision epoch — assumption, §6).
- **Computational wall time** — logged only, never used in metrics.
- Legacy 15-min ticks remain in G1/E0 code; `hh2` does not use them. Non-overlap: the resident is one agent executing primitives sequentially; the meter asserts it.

## 4. Gates (execution order; details in `sessions/2026-12-03_spec_phase2-sprint.md`)
G0 alignment (this doc) → G1-A PrplLab3D audit ∥ G1-B renderer → G2 Human Activity Engine v2 (Reading, Interrupted Cooking, multi-object) → G4 meter (built with G2: needs action records) → G3 households × EpisodeSeries × reference accumulator → G5 embodied Shelf3D+ loop + PrplLab3D slice/fallback → G6 verification + GIFs 01–06 + figures 1–8 → G7 evidence dossier + slide-ready content → final report + `/end`.
Seeds: Phase I used 0–2, 10–19, 20–29 (not held-out any more). Phase II development namespace **100–199**; reserved future evaluation **1000–1099** (never opened this sprint; a test asserts no run uses it).

## 5. Fallbacks and stop conditions
PrplLab3D: if countertop-sourced manipulation is unsupported after the audit + ≤ 2 evidence-based application-side repairs → keep Shelf3D+ as the complete system, ship a labelled PrplLab3D partial demo (exact missing transition). Embodied integration: if the embodied loop cannot host the new engine in time, the symbolic world (T1) carries the measurements and the embodied loop carries the demonstrations, both labelled. Anti-spiral and mandatory stop conditions as in the GO message §18–19.

## 6. Assumptions declared up front [interpretation]
Shelf3D+ "workspace" is an abstract floor preparation-zone proxy (not a countertop); objects are 0.10×0.05×0.05 m cubes labelled as semantic proxies (book, mug, spice, bowl); proxy human is visual-only and non-colliding; robot MOVE is atomic in household time; Shelf3D+ robot can pick only from the floor and place on shelf layers L4 (primary) / L3 (flagged) / L2 (unreliable) (G0); TimeModel constants are simulated, uncalibrated.
