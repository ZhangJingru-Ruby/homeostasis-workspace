# W11 Phase II — evidence receipt (G1–G6): learner-ready Homeostasis system
2026-12-03 · Work (autonomous sprint under Ruby's GO) · status **EVIDENCE_READY** (not REVIEWED) · $0 · dev seeds 100–199 only (1000–1099 reserved, never opened; `check_seed` raises).
Code: `homeostasis w11-learner-ready` (from `w11-integration @ f0974f1`); package `experiments/w11/p2/hh2`; per-artifact SHAs in each `CODE_SHA`. Frozen code untouched: `git diff f0974f1 -- src experiments/w11/{g0,g1,e0,a4,a5,a6,e1,e2,e3,e4,recon}` empty; `w11-g1-frozen` diff for g1+src empty.
Tiers: **T1** symbolic world (declared or calibrated coverage; identity privileged) · **T2** embodied KinDER Shelf3D+ o5 (visibility-filtered decision, privileged planning) · **T2-prpl** PrplLab3D-o2 (privileged observation + planning, floor→counter only). Tags [verified] / [interpretation] / [hypothesis] / [missing evidence].

## 1. What exists now [verified]
| Component (plan §2) | Implementation | Evidence |
|---|---|---|
| HouseholdProfile ×4 (timing A/B × placement A/B), shared public reset S0 | `configs/households_p2.toml`, `hh2/profile.py` | identical first observation in all 4 households (G3 check) |
| ActivityProgram: Reading (finish / pause_resume / pause_abandon / mug) and Interrupted Cooking (future A / B) | `hh2/activity.py` over shared primitives | all variants complete under Never (tests; embodied GIF 01–03) |
| Primitives navigate · inspect · take · carry · use · put_down · wait · clear · put_back · recover · abandon | `hh2/resident.py` | action records with formula per primitive |
| Per-object commitments (held / in_use / parked_needed / released), g_t, context c_t | `Resident.commit`, `g()`, `context()` | attribution test; bowl harm vs spice help in future B |
| TimeModel (v_walk 1.0 m/s, t_inspect 4 s, take/put 3 s; declared, uncalibrated) | `TimeModel` | route-length arithmetic test |
| WorldPort: SymbolicWorld · ShelfWorld · PrplWorld (same interface) | `hh2/world.py`, `shelf_env.py`, `prpl_env.py` | guard: 0 violations, robot untouched by resident writes in every embodied run |
| PublicHistory + typed events (observed / inferred / robot_self; actor `unknown` when unseen) | `hh2/history.py` | token test 0 problems in all runs |
| HouseholdBelief + BeliefStore (per household) + reference accumulator | `hh2/belief.py` | isolation + accumulator tests; G3 |
| Policies Never · Immediate · WaitK · BeliefRef(-observe2) · ProbeMove (probe) · OracleRelease (privileged) | `hh2/policy.py` | import test: no private module imported |
| EffortBurdenMeter (eq. 1–5), completion, A4-analogue | `hh2/meter.py` | 6 hand-computed meter tests |
| EpisodeSeries | `hh2/series.py`, `run_series*.py` | G3 + embodied series |
| W03-layout renderer | `hh2/render.py` | GIF 00–06 |

## 2. Gate results
**G1-A PrplLab3D audit** (`G1A/REPORT.md`): floor→counter (upstream) 3/3 strict, floor→counter LEFT/RIGHT 6/6 strict; counter-sourced 0/18 strict after repairs R1 (front-approach sampler) + R2 (frame conditions) → stopped; counter→floor unsupported. [verified]
**G1-B renderer** (`G1B/REPORT.md`): frozen G1 rollout reproduced byte-identically (history, metrics, MOVEs) and rendered in the W03 layout. [verified]
**G2 Human engine** [verified at T1 + T2]: both programs through shared primitives; ≥ 2 participating objects per activity (book+mug, spice+bowl); footprint clear-region gates progress (future B: spice in PREP → clear 6 s aside / 8.9–14.8 s to θ); world differences → different reactions (moved object → search/retrieve; robot-placed at non-acceptable → recover; still-needed bowl moved → retrieve); Never completes all non-abandon variants; abandonment logged (`pause_abandon`); private-boundary tests pass.
**G4 Meter** (`G4/`, symbolic, 4 households × 20 seeds, 80 matched scenarios per policy; Never = passive robot, same intentions sha and T = 4800 s) [verified]:
| policy | C_H (eq.1) s | ΔE_H s | M_h | ΔM_h | C_H + tidy (diagnostic) s | completion ≠ Never |
|---|---|---|---|---|---|---|
| Never | 3.3 | 0 | 0.119 | 0 | 33.6 | — |
| Immediate | 29.8 | −26.5 | 0.061 | +0.058 | 49.2 | 0 |
| WaitK (k = 5 min) | 21.4 | −18.1 | 0.069 | +0.049 | 45.1 | 0 |
| OracleRelease (privileged) | 10.7 | −7.4 | 0.031 | +0.088 | 29.0 | 0 |
Per variant: future A is where premature MOVEs cost most (Immediate −39.5 s); the privileged oracle reduces burden in every variant (+0.028 … +0.224) but saves eq. (1) seconds on average in none, because an unaware resident's own habitual put-back becomes a search (tidy → find). Counting tidy, the oracle saves 4.6 s per episode on average (8.1 s in future B). TimeModel sensitivity (v_walk 0.7/1.4, t_inspect 2/8, handling 5): sign pattern unchanged; |ΔE_H(WaitK)| 12.8–28.3 s, most sensitive to t_inspect; ΔM_h invariant (0.049–0.050). Calibrated-coverage rerun (`G4_v2`) identical (these policies read only worktop/desk visibility).
**G3 Learner-ready experience** (`G3/` declared coverage, `G3_v2/` calibrated coverage; 4 households × 6 episodes; BeliefRef-observe2 + matched Never/WaitK/BeliefRef series) [verified at T1]: memory persists across episodes, households isolated (test + `episodes_seen`); identical first observations; WHERE evidence separates by placement preference independent of timing (v1: A → L4, B → L3); later MOVEs cite stored evidence ("WHERE L3 from 1 obs"); WHEN evidence = returns / put-backs / no-return / robot-censored. **Finding:** once the robot acts, its own MOVEs censor the WHEN evidence (censored counts 4–12 per household by e5) — an exploration requirement for any future learner [interpretation]. With calibrated coverage the book's L3 put-backs become invisible (slot L3:a 39 px < τ) and the bowl's L2 put-backs visible → WHERE evidence differs between tiers.
**G5.1 Shelf3D+ embodied loop** [verified at T2]: resident → guarded world writes → robot RGB-D views at 2 poses (seg-pixel gating) → typed events → belief → policy → real MOVE (privileged planning, GDR) → resident encounters result. Feasibility: L4 strict 4/4, L3 placed 4/4 / strict 0/4 (retreat reverts, = G0), 0 mm non-target displacement from all 3 worktop slots. Embodied = symbolic for H_AA Cooking-B (Never 6.0 s / 0.0639; WaitK 28.38 s / 0.0642). Evaluator fix during G5: MOVE baseline row refreshed before each MOVE (stale non-target baseline after resident writes; could not affect frozen G1/E0 evidence, where the resident moves only the target). Embodied EpisodeSeries H_BB: `G5_series/` (see §5).
**G5.2 PrplLab3D slice** (`G5_prpl/`, 36/36 runs completed, H_AA/H_AB × futures A/B × Never/WaitK/ProbeMove × seeds 100–102) [verified at T2-prpl]: same hh2 engine via a roles binding (workspace = floor STAGING area, an abstract preparation proxy; storage = COUNTER_LEFT/RIGHT). **29/29 MOVEs strict** (0 reverts, only target grasped, others 0 mm). Same probe MOVE (spice → counter): future A ΔE_H −9.9 s (H_AA) / −13.9 s (H_AB), ΔM_h 0; future B ΔE_H +0.5 s / −0.5 s, ΔM_h +0.075…+0.085 / +0.011…+0.033. Not a countertop-sourced cooking loop (unsupported, G1-A).
**G6 verification**: pytest **273/273** at `97f158a` (251 legacy incl. G1/E0/E1/A5/sg-loop leakage + 22 Phase II); reproduction of 2 frozen runs byte-identical (G1 rollout; sg_full+recon V1-SG run: MOVEs, history, A4 vector); E0 T-compat and W09 S1 not re-run (code identity verified instead) [verified].

## 3. Benchmark audit (quick triage; `.claude/skills/benchmark-audit`)
| Risk | Evidence | Why it matters | Smallest repair |
|---|---|---|---|
| Seconds are simulated, uncalibrated | TimeModel constants declared | ΔE_H magnitudes are not human seconds | keep counts + seconds; calibrate from literature/user data before any human-effort claim |
| eq. (1) excludes habitual tidy-up | Oracle ΔE_H −7.4 s vs +4.6 s with tidy | the sign of "help" depends on a definition Ruby has not fixed | Ruby decision (§6); report both until then |
| Symbolic coverage ≠ embodied visibility | calibration: L3:a 39 px, L4:a 0 px, L2 visible | T1 WHERE-evidence availability is optimistic in v1 | use calibrated coverage (v2) for T1 learner studies |
| Scripted futures and probabilities designed by us | profile TOML | outcome rates are design choices, not data | treat T1 numbers as mechanism checks; no policy ranking claims |
| Small n per cell (20 seeds × 4 households; 3 seeds PrplLab3D) | G4/G5 | no variance-based claims made | none needed for engineering validation |
| Privileged observation in PrplLab3D; privileged identity everywhere | tiers | provenance | label (done); sg loop remains the sensor reference |
Claims to narrow now: "helpful MOVE" only as (ΔE_H, ΔM_h) per matched scenario at a stated tier; no "learns WHEN/WHERE" claim (reference counts only).

## 4. Mentor Lens (after implementation)
1 General case **CONCERN**: 4 objects, 2 programs, 4 households, 2 envs — but one resident, cube proxies, fixed slots, scripted futures. 2 Provenance **PASS**: policy/belief import + token tests; events carry basis; actor `unknown` preserved (embodied L3:a put-back → `disappeared, actor unknown`). 3 Reconstruct-and-simulate **CONCERN**: new loop plans on the true observation vector (privileged); sensor-derived reconstruction only in the W11 sg loop (GIF 06). 4 Patch vs mechanism **PASS** (reactions from requirements + encountered world; R1/R2/roles/coverage calibration are mechanisms) with one evaluator bookkeeping fix. 5 Minimal information **PASS** (two fixed views; counts as reference). 6 Causal validity **PASS**: matched intentions (sha asserted in every pair), same horizon, completion never worse than Never (0/240), same physical MOVE flips sign across futures. 7 Science relevance **PASS**: substrate exposes the WHEN censoring problem and viewpoint-dependent WHERE evidence a learner must handle. 8 One sentence: "the resident cooks, parks the spice and walks away; if the robot shelves it, the resident who needs it again spends ~10–40 s searching, the resident who needs the counter clear saves the clearing, and the arrangement matches the household's taste for longer."
No BLOCKER.

## 5. Embodied EpisodeSeries (H_BB, Shelf3D+, seeds 100–105; `G5_series/series_embodied.json`) [verified]
Persistent memory across 6 real episodes (BeliefRef-observe2) + matched Never series; 4 real MOVEs, all strict (L4); guard violations 0; history problems 0. Final embodied WHERE memory: spice L3 ×2, bowl L2 ×1, book none (its L3:a put-backs are not visible from the 2 poses → events `disappeared, actor unknown`).
**Cross-tier check:** symbolic with **calibrated** slot coverage (`G3_v2`) reproduces the embodied episodes exactly in **12/12** (C_H, M_h, MOVE target + destination); symbolic with **declared** coverage (`G3`) in **10/12** — the 2 mismatches are e2/e3 where v1 "saw" the book's put-back to L3 and moved it to L3 (M_h 0.155 / 0.026) while the embodied robot, lacking that evidence, used the default L4 (M_h 0.252 / 0.145). Interpretation: WHERE learnability is viewpoint-limited; T1 learner studies should use calibrated coverage.

## 6. Open decisions for Ruby (none taken autonomously)
**Decided 2026-12-03 (Ruby):** (a) tidy is NOT in C_H (eq. 1 as written; tidy/C_H+tidy stay diagnostics); (b) calibrated slot coverage = default T1 tier for Shelf3D+ (code default not yet switched; G3_v2/G4_v2 are the headline T1 outputs, G3/G4 superseded comparison). Consequences recorded in the 2026-12-03 decision note (`sessions/2026-12-03_research_p2-decisions-ab.md`). Still open: (c), (d), Phase I review.
(a) Whether habitual self-cleanup belongs in C_H (eq. 1 vs eq. 1 + tidy); (b) adopt calibrated slot coverage as the default T1 tier; (c) whether to treat WHEN-evidence censoring (exploration) as part of the learner's problem statement; (d) PrplLab3D: invest in a countertop pick skill (new skill, not a parameter fix) vs keep the floor-staging proxy.
