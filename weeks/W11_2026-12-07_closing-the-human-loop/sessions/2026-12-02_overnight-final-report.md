# W11 overnight sprint — final report | 2026-12-02, 07:21 → ~09:25 EST | Work (Claude Code) under Ruby's delegation, $0
Control file `sessions/2026-12-02_overnight-sprint.md`. Every number below is **[verified]** against the REPORT it cites unless tagged. **Nothing here is an approved scientific conclusion**: all freezes and protocol choices were delegated and need Ruby's review (§7).

## 1. Executive summary
- **Accomplished.** The whole approved W11 target scope was executed except B5 (judged not meaningful) and S-Two-Object (deferred), plus two stretch items: a reconstructed planning world and a fully sensor-grounded loop.
  - Phase I: E0 frozen. Phase II: A5 Stage 3. Phase III: A6, A4, RECON. Phase IV: B3/B4/C2 receipts. Phase V: E1 dev + held-out + robust + onset control (fresh seeds 20–29), E2, E3, E4. Figures for every V-item; deck draft.
  - ≈ 4 900 embodied rollouts (E0 incl. H4 and repro 700; E1 3 806 incl. onset control; A5 Stage 3 + 3 regression reruns 180; A6 124; RECON 74), 0 failed runs in every manifest.
- **Why it ended.** The approved target scope was complete at ~09:25 EST, well before the 19:00 deadline. The remaining items are Ruby's decisions (review, deck build) or deferred by stated reason. No stop condition fired; no blocker.
- **Critical milestones.**
  - G2 (E0 validity): **PASS (delegated freeze)**.
  - G3 (E1): **executed, held-out once after the freeze**.
  - G4 (evidence freeze): tag `w11-overnight-2026-12-02`.
  - G5 (deck): draft only.
- **Headline findings [this benchmark].**
  1. Under an unaware resident, no robot MOVE timing is a pure help: a correct tidy saves the carry but adds a search (E0 0/176; E3 100/100).
  2. Human observation history helps only where behaviour reveals the commitment: it removes every premature MOVE in visible pauses, costs Mess where it misleads (linger), and is worth nothing once the desk is occluded (E1).
  3. Failures are mostly informational (E4: true commitment removes 203/203 access-failure runs). Execution is reliable on average but layout-dependent: 2 761 MOVEs placed correctly in the main sets, while env seed 25 lost placement in 87 MOVEs of the onset control.

## 2. Engineering results
| Capability | Status | Evidence |
|---|---|---|
| E0 benchmark (5 families, 3 awareness conditions, EvaluatorE0) | frozen `w11-e0-frozen = 14dd32f` | `experiments/E0/REPORT.md`: A4 evaluate() 1794/1794 (+216/216 v2), T-repro 59/59, T-compat 30/30, leakage 0 |
| H4 initialization-swap control (`e0_dev_v2`) | done | `E0/DESIGN_addendum_v1.1.md` |
| `sg_human` observer (A5 Stage 3) | in loop | `A5/REPORT.md` §Stage 3: 54/54 = vf nominal; held-out layouts 10 740/10 740 |
| 1-pose scheduler + WorldTracker + glance (A6) | in loop (vf identity) | `A6/REPORT.md` |
| Instance correspondence + ambiguity sets (A4) | structural suite, not in loop | `A4/REPORT.md` |
| E1 information-ablation policies + runner + analysis | frozen before runs | `E1/REPORT.md` |
| Reconstructed planning (slice, in-loop `+recon`) and `sg_full` (human + objects + planning from robot sensors) | in loop (9 dev cases) | `RECON/REPORT.md` |
| E2/E3/E4 analyses, V-figures | done | `E2,E3,E4/REPORT.md` |
**Tests / regressions** (merged `w11-integration @ 4faa6f0`): pytest **251/251**; E0 compat block 30/30 byte-identical to frozen E0 (also checked on `0f018eb` before held-out); `git diff w11-g1-frozen..HEAD -- src experiments/w11/{g0,g1}` empty (W09 / G0 / G1 untouched; upstream deps untouched); static leakage tests for every new information path (`test_a5_sg_observer`, `test_e1_policies`, `test_sg_loop_leakage`).
**Unsupported (stated):** S-Two-Object; B5 resource interruption; object perception in the main E1 runs (vf); WHERE ≠ L4 embodied; shelf-sourced picks; adjacent objects (silent miss); aware residents in sensor-grounded runs; noisy depth.

## 3. Scientific findings (question → result → interpretation → confounders → what it does / does not establish)
**E0 validity.** Can the benchmark tell good from bad timing from public history?
- Yes. MOVE on PARKED is harmful (68/68 probes), MOVE after release is a trade-off (108). Hidden commitment is recoverable only partly (Bayes 0.61 → 1.0, ticks 4–10). Pause-away ≡ Away-Release for 2–4 ticks. Initialization does not leak θ (H2~H4 split at tick 6, 8/8).
- **Unaware: 0/176 helpful timings**; Witnessed: helpful and harmful coexist (stop condition not triggered).
- Confounder: the +1 search follows from the declared memory-first search rule. Errata disclosed (DESIGN addendum v1.1). Dev grid only.

**E1 information ablation (primary).** Does human history carry decision value?
- Held-out (1300 runs): D_k − C_k AF −0.14 … −0.26 per case (CIs exclude 0) and Mess +0.18 … +1.10. Concentrated in Pause-visible (D2: AF 10 → 0); linger costs +2.2 Mess per case; Away-Release 0 (negative control).
- Robust: an occluded desk turns D into C exactly. Privileged reference: Mess 0 at AF 0, but still +50 searches.
- **Clock confound** (scripted onsets) → onset control v1.1 (§3b).
- Does not establish: population rates, aware residents, sensor-grounded objects in E1, richer policies.

**E1 v1.1 onset control** (`e1_eval_v2_onset`, fresh held-out seeds 20–29): clock artefact **partially supported**; human-history effect replicated (§3b).

**E2 preference.** Put-back events identify θ (return-event 55/55 on embodied histories); initialization does not (H2/H4 0.5). Frequency in the abstract sweep is set by a declared θ-rest constant (caveat). A wrong WHERE converts a robot MOVE into 6 corrective relocations or persistent Mess.

**E3 consequences.** Over 217 matched probes, the hidden state at the MOVE and the resident's awareness determine the sign:
- RELEASED, unaware → −1 transport / +1 search (100/100);
- witnessed → helpful 10/24;
- PARKED and resumed → harmful (68/68 unaware; 17/17 witnessed, but no failure or search);
- PARKED, never resumed → trade-off 8/8.

**E4 attribution.** True commitment removes 203/203 AF runs; clear view restores human-history value; true WHERE restores hits. Execution: 2 761 MOVEs placed (108 retreat reverts on env seed 19), but env seed 25 reverted placement in 87/1003 onset-control MOVEs. Bottleneck = information, with layout-dependent execution failures (2 of 20 held-out layouts).

**A5 / A6 / A4 / RECON.**
- A5: the sensor says "cannot see" under occlusion, yet the policy reads it as "absent" (9/9 put-tick MOVEs; 4 of them on PARKED objects ×2 tiers).
- A6: one look before acting cancels 7/46 stale MOVEs, all real.
- A4: ambiguity sets instead of 12 confident errors; adjacent objects silently missed.
- RECON: perceived-world planning = privileged 10/10 (one perception sample). In-loop, 54/84 reconstructions are refused when the resident is adjacent (presence-gate confound). `sg_full`: 18/18 = sg_human tier, 15/15 full-MOVE.

**Candidate narratives (from the brief).**
| Narrative | Verdict |
|---|---|
| (i) tidy without reducing burden | **supported** (E0, E3) |
| (ii) structural expansion exposes hidden failure modes | **supported** (A4 C7, A6 stale, RECON refusal, seed-19 retreat) |
| (iii) human history valuable only when decision-relevant | **supported** (E1 by family, robust) |
| (iv) awareness changes consequences | **supported** (E3, T-awareness) |
| (v) perception errors propagate into decisions | **supported with nuance**: the propagation runs through the policy's treatment of `unobserved` (A5, E1 robust) and through reconstruction refusal (RECON), not through detector errors on nominal scenes |

## 4. Visualization inventory
- E0: `experiments/E0/viz/V-E0a_factorial_timelines.png` (V8/B6), `V-E0b_opportunity_map.png`, `V-E0bw_opportunity_map.png`, `V-E0c_history_information.png`, `V-E0d_effort_components.png`, `V-E0e_households_preference_evidence.png`.
- E1: `experiments/E1/viz/V9_E1_ablation_heldout.png`, `V9_E1_ablation_dev.png` (+ onset: `V9_E1_ablation_heldout_onset.png`).
- E2 / E3 / E4: `experiments/E2/viz/V-E2_preference_evidence.png`, `E3/viz/V-E3_one_action_two_outcomes.png`, `E4/viz/V10_failure_atlas.png`.
- A4 / A5 / A6: `experiments/A4/viz/V3_A4_correspondence_suite.png`, `A5/viz/V-A5f_closed_loop_decision_effects.png` (+ V-A5a–e), `A6/viz/V5_A6_stale_belief_glance.png`.
- Deck figures: `slides/figures/V2_three_worlds_provenance.png`, `V7_paired_wait_move.png`, `V-SG_sensor_grounded_loop.png`, `V10_failure_atlas.png`.
- Earlier demo: `experiments/G1/rollouts/S-Finish_Immediate_s0/loop.{gif,mp4}` (V1).
- Deck draft: `slides/2026-12-02_deck_draft_walkthrough.md` (python-pptx not installed; installs not authorized).
- Every figure caption states tier / provenance, population and SHA. Figures were inspected; 8 layout or labelling defects were found and fixed, including one misleading panel (V-E0d mixed 3-case and 47-case bars).

## 5. Mentor Lens summary
**Verified capabilities (scoped):** E0 benchmark; sensor-derived human channel; stale-belief glance; ambiguity-aware identity; perceived-world MOVE planning (slice); sensor-grounded loop on 9 dev cases.
**Concerns:**
- lens 1 (one object, H0, scripted, idealized depth) everywhere;
- lens 6 confounds: E1 clock (→ onset control), RECON presence gate, R1 search rule;
- lens 4: `unobserved` → `absent` in every policy.
**BLOCKERs (for claims, not for work):** general human detection; sensor-grounded planning *beyond the 9-case loop and the slice*; sensor-grounded identity in E1 (vf); any population-level rate.

## 6. Remaining plan
- **Completed with receipts:** 35/37 `plan.md` items.
- **Negative / unfavourable findings, kept:** Unaware 0 helpful timings; human-history Mess cost; clock confound; occlusion collapse; reconstruction refusal; seed-19 retreat; adjacent-object miss; DESIGN errata.
- **Partial:** E2 (abstract sweep caveat); RECON in-loop (dev cases, Unaware).
- **Deferred (reasoned):** B5; S-Two-Object (needs per-object commitment semantics + cross-object attribution; risk to evaluator definitions = stop condition).
- **Blocked:** none.
- **Ruby:** G5 deck build / rehearsal.

## 7. Decisions made under delegation (all need Ruby's review)
1. **E0 freeze** + reading of the stop condition (Witnessed strata have helpful and harmful timings; Unaware none, treated as a finding).
2. **H4 / `e0_dev_v2`** added before v1 outcomes were seen.
3. **`e1_eval_v1`:** dev-grid ranges, H0 only, Unaware, families uniform, seeds 10–19.
4. **E1 protocol:** one threshold template per condition, equal grids; no tuning; constrained fronts + paired contrasts.
   - No AF = 0 selection rule: it would have hidden intermediate timings.
   - Policies read `unobserved` as `absent` (G1 History-v0 convention).
5. **E1 robust arm** (C2 / C4 / D2 / D4 × sg_human ± occluder).
6. **E1 v1.1 onset control** with **new held-out seeds 20–29** (a new evaluation version, fresh data).
7. **Scope deferrals:** B5 not meaningful; S-Two-Object deferred.
8. **A6 design:** one pose per tick; glance pose S2-6; labelled harness guard; per-pose coverage from G1 calibration.
9. **A4 design:** background-depth detector; every unwatched gap → appearance re-identification or an ambiguity set.
10. **RECON:** declared priors (shelf, cube size, object count, empty-scene depth); target by role; refuse-and-wait on an inconsistent count.
11. **Evidence storage:** E1 raw runs as deterministic tar.gz (+ sha256); large crosscheck inputs gitignored with sha256.
12. **Branch topology:** `w11-integration` (E0 + A5 + everything), `w11-sg-loop` merged into it; tag `w11-overnight-2026-12-02`.

**Process incidents (honest):**
- The final report header time was written ahead of the real clock and has been corrected; the sprint ended at ~09:25 EST.
- A runner hook was edited at 07:49 while E1 dev / Stage 3 jobs imported it. Additive, 0 errors; regression 30/30 afterwards.
- Several report numbers were wrong on first write and corrected after recount (E0 probe totals, tick-4 Bayes, repro n; A4 ambiguity count; E1 H-c comparison; E4 MOVE coverage).
- The A4 harness texture bug was found on seed 0 before evaluation.
- The first RECON slice launch died silently after one run (a second env in the same process; stderr was piped away). It was relaunched with one process per run, like E0.
- The RECON support-plane bug was found on seed 0 before evaluation.

## 8. Recovery information
- **Application** (`ZhangJingru-Ruby/homeostasis`, all pushed and verified with `git ls-remote`):
  - `w11-integration @ f0974f1` (final). Evidence-freeze tag `w11-overnight-2026-12-02` → `4faa6f0`; after the tag only 4 additive files changed: `a65c7bc` onset control, `b347ea4` demo GIF builder, `f0974f1` V10 row; pytest 251/251 on `f0974f1`;
  - `w11-sg-loop @ 66d2157`; `w11-e0 @ 14dd32f` (= tag `w11-e0-frozen`);
  - tag `w11-overnight-2026-12-02` → `4faa6f0`; G1 `w11-g1-frozen = d6c65dd`.
  - Worktrees: `code/homeostasis_int_worktree` (w11-integration), `code/homeostasis_dev_worktree` (w11-sg-loop); main checkout `code/homeostasis` on `w11-e0`.
- **Workspace** (`homeostasis-workspace` main): see the last commit of this session (pushed).
- **Running jobs:** none. All background runs finished, and every manifest shows 0 failed / 0 pending.
- **Exact next action (Ruby):** read §1, §3 and §7; approve or revise the delegated decisions; then build the deck from `slides/2026-12-02_deck_draft_walkthrough.md`.

## 3b. E1 v1.1 onset control (1300 runs, 0 failures; `experiments/E1/REPORT.md` §onset)
- **Predeclared readout** (min Mess at AF ≤ b): b = 0: A = B = C = D = 157; b = 2: A 157, B 115, C 157, D 157; b = 6: A 100, B 84, C 157, D 123.
- **Verdict:** the clock advantage at the lowest budgets was a scripted-onset artefact (gone at b ≤ 2). Bounded onsets still leave elapsed-time information at b = 6, so the criterion fails there: **partially supported**.
- Human history replicates on fresh seeds (Pause-visible AF −1.0 per case; linger Mess +1.9).
- New execution failure: env seed 25, 87/1003 MOVEs `collision_reverted` (placement lost), matched across conditions; a post-hoc sensitivity without seed 25 gives the same pattern.
