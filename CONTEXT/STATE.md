# STATE as of 2026-12-03 — W11 Phase II EVIDENCE_READY; §6a/b/c decided (F1 formulation addendum); capable oracle + reaction sensitivity done; §6d + Phase I review pending
## Canonical formulation (W07 + addendum F1, 2026-12-03)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcomes reported as a pair: **ΔE_H** (W07 eq. 1–2, human seconds of find/retrieve/clear/recover saved vs a passive robot) and **M_h** (eq. 3–5, time-averaged preference burden, set-valued Θ_h); A4 vector kept (frozen evaluator). No scalar.
**F1 (Ruby 12-03):** robot MOVEs right-censor WHEN evidence (τ unobservable after MOVE) → WHEN learning includes exploration via WAIT/MOVE; censored intervals are data (R1), report censored vs resolved (R2), outcomes per episode index (R3). `weeks/W11_*/docs/2026-12-03_formulation-addendum-F1_when-censoring.md`.
**Objective of record (Tom, W07):** real robot that puts objects away when and where the resident wants, learned from limited observation; system = engineering contribution.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Deck draft: `weeks/W11_*/slides/phase2_deck/` + storyboard `slides/2026-12-07_phase2_storyboard.md`.
## Where we are (all $0, dev seeds 100–199; 1000–1099 reserved, unopened)
- **Phase II (12-03, Ruby GO D1–D11, Target scope complete):** `homeostasis w11-learner-ready` tag `w11-p2-2026-12-03 = 3adbec2`, package `experiments/w11/p2/hh2`. Activity-grounded resident (Reading, Interrupted Cooking; ≥2 objects; footprint clear region; reactions from encountered world), 4 households (timing × placement, shared reset), EpisodeSeries + per-household memory + reference accumulator, W07 meter, symbolic / Shelf3D+ / PrplLab3D worlds behind one WorldPort, W03-layout renderer. pytest 273/273.
- **Key results** (`weeks/W11_*/experiments/P2/REPORT.md`): same spice MOVE = +15.8 s search/retrieval (future A) vs clearing removed (future B); under eq. 1 no policy incl. a privileged oracle saves seconds on average with an unaware, habitually tidying resident (oracle saves 4.6 s if tidy counts) while burden drops; robot MOVEs censor WHEN evidence; WHERE evidence is viewpoint-limited (calibrated coverage T1 = embodied 12/12; under the calibrated default the book's placement-B preference is unobservable from the 2 fixed poses — spice still separates).
- **Decided 12-03 (Ruby):** (a) tidy NOT in C_H → mean ΔE_H ≤ C_H(Never) = 3.3 s here, ΔE_H ≈ harm measure, benefit in M_h; sign for correct MOVEs rests on the put_back verify-search reaction [hypothesis]. (b) calibrated coverage = default T1 (Shelf3D+), implemented binding-level at app `31d14f2` (G3_v2/G4_v2 byte-identical; pytest 277/277); G3/G4 superseded. Note `sessions/2026-12-03_research_p2-decisions-ab.md`.
- **Reaction sensitivity** (`experiments/P2/G4_reaction_trust/`): resident trusting a missing object (vs verification search) flips oracle ΔE_H −7.4 → +3.3 s and Immediate/WaitK ΔM_h to ≤ 0 — the reaction decides whether robot WHERE errors cost effort or burden; original oracle not capability-aware (bowl 39/39 unacceptable) → `OracleRelease-capable` (app `7f9372e`): ΔM_h +0.089 under both reactions, only eq.-1 cost = verification search (5.8 s). Deck slide 9 = reaction message (figR); fig6 from G3_v2.
- **PrplLab3D:** floor→counter LEFT/RIGHT strict 9/9; counter-sourced 0/18 strict after 2 repairs (stopped); slice with floor staging proxy 36/36 runs, 29/29 strict MOVEs.
- **Phase I (12-02 overnight, delegated):** E0–E4, A4–A6, RECON still unreviewed by Ruby (`sessions/2026-12-02_overnight-final-report.md`).
## Next steps (in order)
1. Ruby: §6d PrplLab3D countertop pick skill? Phase I delegated claims review.
2. Freeze the deck (Mentor Lens).
3. Learner-study design: reaction model dimension, exploration method, censored-data estimator (F1 R1–R3).
3. After the meeting: learner study design on the reserved partition; sensor-grounded objects inside hh2.
## Known confounders / limits
- Seconds simulated (TimeModel declared, uncalibrated); scripted resident and designed futures; cube proxies; proxy non-colliding (no safety claim).
- hh2 planning privileged; PrplLab3D observation privileged; Shelf3D+ decision vf with sim identity; WORKTOP/STAGING are floor preparation proxies.
- L3 strict full-MOVE 0/4 (retreat reverts); shelf- and counter-sourced robot picks unsupported.
## Code / env (prpl-ws-0)
- Worktrees: `code/homeostasis_p2_worktree` (w11-learner-ready), `homeostasis_int_worktree` (w11-integration f0974f1), `homeostasis_dev_worktree` (w11-sg-loop 66d2157). Frozen tags unchanged: `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`. Pinned `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`. Use `code/homeostasis/.venv/bin/python`.
## Pointers
W11 README · `sessions/2026-12-03_phase2-final-report.md` · `experiments/P2/REPORT.md` · `docs/2026-12-03_phase2_evidence_dossier.md` · `docs/2026-12-03_phase2_engineering_plan.md` · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md`.
