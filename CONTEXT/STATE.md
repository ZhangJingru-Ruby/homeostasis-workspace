# STATE as of 2026-12-03 ~10:15 UTC — W11 Phase II (learner-ready system) executed autonomously; EVIDENCE_READY, Ruby review pending
## Canonical formulation (unchanged)
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only. Outcomes reported as a pair: **ΔE_H** (W07 eq. 1–2, human seconds of find/retrieve/clear/recover saved vs a passive robot) and **M_h** (eq. 3–5, time-averaged preference burden, set-valued Θ_h); A4 vector kept (frozen evaluator). No scalar.
**Objective of record (Tom, W07):** real robot that puts objects away when and where the resident wants, learned from limited observation; system = engineering contribution.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Deck draft: `weeks/W11_*/slides/phase2_deck/` + storyboard `slides/2026-12-07_phase2_storyboard.md`.
## Where we are (all $0, dev seeds 100–199; 1000–1099 reserved, unopened)
- **Phase II (12-03, Ruby GO D1–D11, Target scope complete):** `homeostasis w11-learner-ready` tag `w11-p2-2026-12-03 = 3adbec2`, package `experiments/w11/p2/hh2`. Activity-grounded resident (Reading, Interrupted Cooking; ≥2 objects; footprint clear region; reactions from encountered world), 4 households (timing × placement, shared reset), EpisodeSeries + per-household memory + reference accumulator, W07 meter, symbolic / Shelf3D+ / PrplLab3D worlds behind one WorldPort, W03-layout renderer. pytest 273/273.
- **Key results** (`weeks/W11_*/experiments/P2/REPORT.md`): same spice MOVE = +15.8 s search/retrieval (future A) vs clearing removed (future B); under eq. 1 no policy incl. a privileged oracle saves seconds on average with an unaware, habitually tidying resident (oracle saves 4.6 s if tidy counts) while burden drops; robot MOVEs censor WHEN evidence; WHERE evidence is viewpoint-limited (calibrated coverage T1 = embodied 12/12).
- **PrplLab3D:** floor→counter LEFT/RIGHT strict 9/9; counter-sourced 0/18 strict after 2 repairs (stopped); slice with floor staging proxy 36/36 runs, 29/29 strict MOVEs.
- **Phase I (12-02 overnight, delegated):** E0–E4, A4–A6, RECON still unreviewed by Ruby (`sessions/2026-12-02_overnight-final-report.md`).
## Next steps (in order)
1. Ruby: review `experiments/P2/REPORT.md` §6 decisions — (a) tidy-up in C_H? (b) calibrated coverage as default T1 tier? (c) WHEN censoring = exploration in the problem statement? (d) PrplLab3D countertop pick skill? — and the Phase I delegated claims.
2. Freeze the deck (Mentor Lens before presentation; storyboard has per-slide claim scope).
3. After the meeting: learner study design on the reserved partition; sensor-grounded objects inside hh2.
## Known confounders / limits
- Seconds simulated (TimeModel declared, uncalibrated); scripted resident and designed futures; cube proxies; proxy non-colliding (no safety claim).
- hh2 planning privileged; PrplLab3D observation privileged; Shelf3D+ decision vf with sim identity; WORKTOP/STAGING are floor preparation proxies.
- L3 strict full-MOVE 0/4 (retreat reverts); shelf- and counter-sourced robot picks unsupported.
## Code / env (prpl-ws-0)
- Worktrees: `code/homeostasis_p2_worktree` (w11-learner-ready), `homeostasis_int_worktree` (w11-integration f0974f1), `homeostasis_dev_worktree` (w11-sg-loop 66d2157). Frozen tags unchanged: `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`. Pinned `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`. Use `code/homeostasis/.venv/bin/python`.
## Pointers
W11 README · `sessions/2026-12-03_phase2-final-report.md` · `experiments/P2/REPORT.md` · `docs/2026-12-03_phase2_evidence_dossier.md` · `docs/2026-12-03_phase2_engineering_plan.md` · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md`.
