# Evidence dossier — W11 Phase II learner-ready Homeostasis system (for the 2026-12-07 meeting)
Built 2026-12-03 with `.claude/skills/experiment-dossier-builder` (contract: snapshot → project map → run inventory → result ledger → claims → negatives → figures → gaps). Status EVIDENCE_READY, not REVIEWED by Ruby. All numbers below link to a file under `weeks/W11_2026-12-07_closing-the-human-loop/experiments/P2/` (abbrev. `P2/`).

## 1. Snapshot
| Item | Value |
|---|---|
| App repo / branch | `ZhangJingru-Ruby/homeostasis` · `w11-learner-ready` (base `w11-integration @ f0974f1`); latest SHA in the final report |
| Workspace | `ZhangJingru-Ruby/homeostasis-workspace` · `main` |
| Pinned deps | `kindergarden @ 3f57bb6`, `kinder-baselines @ 0c13d8b` (unmodified; process-scoped runtime patches P1/P2 from G0 + application-side PrplLab3D model components) |
| Environment | prpl-ws-0 (Ubuntu 24.04), `code/homeostasis/.venv` python 3.11, CPU only; $0 |
| Run window | 2026-12-03 09:01–(final report) UTC |
| Seeds | dev 100–199; reserved 1000–1099 (unopened; enforced by `hh2.check_seed`) |

## 2. Project map (question → mechanism → measurement)
Question of record (Tom W07): a robot that puts objects away **when** and **where** the resident wants, both learned from limited observations. Phase II builds the substrate, not the learner.
- Household side (private): `hh2/profile.py` (4 households = timing habit × placement preference; Θ_h(o, c) sets), `hh2/activity.py` (Reading, Interrupted Cooking), `hh2/resident.py` (controller + executor + TimeModel; reactions from encountered world state).
- World: `hh2/world.py` (SymbolicWorld), `hh2/shelf_env.py` (KinDER Shelf3D+ o5), `hh2/prpl_env.py` (PrplLab3D-o2); bindings `configs/{shelf3d_plus_p2, prpl_lab3d_p2}.toml`; coverage calibration `configs/shelf3d_plus_p2_coverage.json`.
- Robot side (public): `hh2/history.py` (observers, typed events), `hh2/belief.py` (per-household memory, reference accumulator), `hh2/policy.py` (WAIT/MOVE baselines).
- Measurement: `hh2/meter.py` (W07 eq. 1–5 + completion + A4-analogue); frozen A4 evaluator untouched.
- Runners: `run_meter.py` (G4), `run_series.py` (G3), `run_series_embodied.py`, `demo_embodied.py` / `make_gifs.py` (G5/G6), `run_prpl_slice.py`, `prpl_audit.py` (G1-A), `g1b_standard_gif.py`, `gif06_sg_loop.py`, `calibrate_coverage.py`, `figures.py`.

## 3. Run inventory
| Family | Tier | Runs | Output |
|---|---|---|---|
| G1-A PrplLab3D audit | T2-prpl privileged | 21 + 9 (R2) attempts | `P2/G1A/run1`, `run2_R2` |
| G1-B reproduced frozen G1 rollout | T2 | 1 | `P2/G1B/` |
| G4 meter matrix (declared / calibrated coverage) | T1 | 4 hh × 20 seeds × 4 policies + 6 TimeModel variants × 2 policies, ×2 coverages | `P2/G4`, `P2/G4_v2` |
| G3 series (declared / calibrated) | T1 | 4 hh × 6 episodes × 4 policy families, ×2 | `P2/G3`, `P2/G3_v2` |
| Embodied demos (GIF 01–04) | T2 | 8 episodes | `P2/G6/gifs/episodes` |
| Embodied feasibility (3 worktop slots → L4/L3) | T2 | 8 MOVEs | scratch receipts quoted in `P2/REPORT.md` §2 (not archived) |
| Embodied series H_BB | T2 | 2 × 6 episodes | `P2/G5_series` |
| PrplLab3D slice | T2-prpl | 36 episodes + 3 rendered | `P2/G5_prpl` |
| Sensor-grounded reference (reproduced V1-SG) | T2 sg_full+recon | 1 | `P2/G6/gif06` |

## 4. Result ledger (candidate numbers for slides)
| # | Number | Definition | Source |
|---|---|---|---|
| L1 | floor→counter L/R strict 6/6; upstream floor→counter 3/3; counter-sourced 0/18 | strict = completed · region · only target grasped · others < 5 mm · hand empty · 0 reverts | `P2/G1A/REPORT.md`, `run1/attempts.jsonl`, `run2_R2/attempts.jsonl` |
| L2 | GIF00 reproduction identical (history, metrics, MOVEs) | byte/JSON equality | `P2/G1B/receipt.json` |
| L3 | Shelf3D+ L4 strict 4/4, L3 placed 4/4 strict 0/4, non-target 0 mm | MC-v1 windows | `P2/REPORT.md` §2 (feasibility run log) |
| L4 | Never C_H 3.3 s, M_h 0.119; WaitK ΔE_H −18.1 s, ΔM_h +0.049; Oracle ΔE_H −7.4 s, ΔM_h +0.088; C_H+tidy Never 33.6 vs Oracle 29.0 | means over 80 matched scenarios | `P2/G4/meter_summary.json` |
| L5 | future A Immediate ΔE_H −39.5 s; future B Oracle ΔE_H −3.8 s / +8.1 s incl. tidy | by program/variant | `P2/G4/meter_summary.json` `by_program_variant` |
| L6 | sensitivity: ΔE_H(WaitK) −12.8…−28.3 s; ΔM_h 0.049–0.050 | one-at-a-time TimeModel | `P2/G4/meter_summary.json` `timemodel_sensitivity` |
| L7 | embodied = symbolic for H_AA Cooking-B (6.0 s / 0.0639; 28.38 s / 0.0642) | same intentions | `P2/G6/gifs/episodes/*/summary.json`, `P2/G4` rows |
| L8 | same probe MOVE, embodied Shelf3D+ H_AA: future A C_H 0 → 15.8 s; future B 6.0 → 8.4 s, M_h 0.064 → 0.023 | per episode | `P2/G6/gifs/manifest.json`, episodes |
| L9 | PrplLab3D slice 36/36 runs, 29/29 MOVEs strict; probe future A ΔE_H −9.9/−13.9 s; future B +0.5/−0.5 s with ΔM_h +0.011…+0.085 | per matched seed | `P2/G5_prpl/slice_rows.json` |
| L10 | WHERE evidence by placement preference; robot-censored WHEN samples 4–12 per household by e5 | cumulative per household | `P2/G3/series.json`, `P2/G3_v2/series.json` |
| L11 | slot coverage: L3:a 39 px, L4:a 0 px, L2:a/b/c 156/284/119 px | max seg px over 2 poses, τ = 50 | `configs/shelf3d_plus_p2_coverage.json` (app repo) |
| L12 | pytest 273/273 | full suite | `P2/G6/pytest_full_97f158a.txt` |
| L13 | GIF06 reproduction identical (MOVE tick 10, refusals 3,4,5,9) | vs frozen RECON demo | `P2/G6/gif06/receipt.json` |

## 5. Candidate claims (scope-limited)
- C1 [verified, T1+T2]: the resident engine produces object-specific, requirement-driven consequences of robot actions (search/retrieve, clearing, recovery) without reading robot labels. Counter-evidence: scripted futures and probabilities are designed by us.
- C2 [verified, T1]: the W07 meter is computable from executed action logs and arrangement timelines; hand cases pass; outcomes are reported as a pair.
- C3 [verified, T2-prpl]: the same household engine runs in PrplLab3D with strictly verified floor→counter manipulation to two destinations. Scope: floor staging proxy; countertop-sourced manipulation unsupported.
- C4 [verified, T1; partial T2]: persistent per-household memory accumulates legitimate public evidence and changes later decisions; WHEN evidence is censored by the robot's own actions.
- C5 [interpretation]: with an unaware resident who tidies by habit, no tested policy (including a privileged oracle) saves eq.-(1) seconds on average; the sign flips if habitual tidy-up is counted. This is a measurement-definition question, not a policy result.

## 6. Negatives, failures, confounders
Countertop-sourced manipulation failed after two repairs; L3 retreat reverts persist; symbolic declared coverage was wrong (fixed via calibration, v1 kept for provenance); evaluator baseline bug found and fixed (bookkeeping only); embodied PrplLab3D observation is privileged; walking is interpolated (not collision-checked); held objects jump at walk ends in some frames; robot "sees" panel line is the last epoch observation (time lag by design).

## 7. Figures and demos
`P2/figures/fig1…fig8, figM` (generated by `figures.py`; conceptual ones titled CONCEPTUAL); GIFs `P2/demo/GIF00…GIF06` (lite, 640 px; SHA-256 of full versions in `P2/demo/gif_manifest.json`); full-resolution MP4 per episode next to each episode folder.

## 8. Prioritized evidence gaps → next experiments
1. Calibrate TimeModel (published human timing or a small user study) before any human-seconds claim.
2. Ruby decision on tidy-in-C_H; then recompute L4/L5 (no new runs needed: logs have categories).
3. Learner study design: WHEN with exploration (robot-censoring), WHERE under viewpoint limits (calibrated coverage); held-out partition 1000–1099 untouched.
4. Sensor-grounded object channel inside the hh2 loop (port `sg_full` observers to the WorldPort).
5. PrplLab3D countertop pick skill (collision-checked front band base sampling + counter-aware retreat) and observation poses.
