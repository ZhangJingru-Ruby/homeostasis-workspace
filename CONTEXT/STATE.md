# STATE as of 2026-12-05 (after ACT II + ACT III build) — W11 Phases I–IV EVIDENCE_READY; Monday deck = ACT I approved + ACT II/III drafts + PROVISIONAL full draft (29 slides); nothing else REVIEWED
## Canonical formulation (W07 + addendum F1, 2026-12-03) — unchanged
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only.
- Outcomes are a pair, no scalar: **ΔE_H** (W07 eq. 1–2; tidy not counted) and **M_h** (eq. 3–5). F1: robot MOVEs right-censor WHEN evidence. PROPOSED only: F1 clarification C1–C4.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Deck built from Ruby's three act briefs (`slides/ACT I|II|III/… Slides Instruction.md`), not from the older v1/v2 drafts (those are in `slides/Ignore/`).
## Deck (W11 `slides/`; skill ruby-research-slides v0.3.1)
- **ACT I** `ACT I/…ACT I draft.pptx` (10 slides, pink): Ruby-approved visual direction; file untouched (sha256 `b5d98580…`).
- **ACT II** `ACT II/…ACT I-II draft.pptx` (ACT I + 10 blue slides): V9 original MP4 (click-to-play), one genuine V1 instant (3 crops), native scatter / bars / timelines; report `ACT II/2026-12-05_ACT-II_implementation-report.md`. Not reviewed.
- **ACT III** `ACT III/…ACT III draft.pptx` (8 green slides) + **`ACT III/…full draft.pptx`** (cover + I + II + III = 29, PROVISIONAL; ACT I-II parts byte-identical); report `ACT III/2026-12-05_ACT-III_implementation-report.md`; cross-act log `ACT III/2026-12-05_cross-act-correction-log.md`.
- QA [verified]: inspector --strict 0 errors (full draft: only ACT I 1-7's own warnings), validate PASSED, renders + contact sheets reviewed. NOT verified: Morph, MP4 playback, Consolas typography in PowerPoint (3.3 / 3.5 titles wrap only in the DejaVu preview).
- Only factual change to earlier acts: ACT II 2-1 label "resting" → "storage" (V9 is a P3-binding run). ACT I needed none.
## Open discrepancies (flagged, frozen receipts not edited)
- WP1 use events = **14** in `wp1_table.json` vs "16" in WP1 REPORT and ACT III brief §8.3 (notes use 14).
- Dossier §5 −10.6 / −5.8 s stale (WP6 receipt −8.93 / −3.65); WP5 REPORT opening "embodied NOT run" outdated (wp5_embodied.json: 3/3); prpl_kitchen_p4.toml stale SIDE_COUNTER header.
- WP2 future-B +2.0 s = avoided recover 6.0 (Resident.maybe_correct) − added find 4.0 [verified from action records].
## Evidence base ($0; dev seeds 100–199 only; 1000–1099 reserved, unopened)
- **App:** `homeostasis w11-p4-observation-interaction` @ `0dca140`; pytest 325/325.
- **Phase IV** (`sessions/2026-12-04_phase4-final-report.md`, dossier `docs/2026-12-04_phase4_evidence_dossier.md`, receipts `experiments/P4/WP1–WP6`): WP1 replay observation (5 s external 48/48 non-use events; 60 s 23–40/48; onboard 0/55 person detections; 2-view 114 m / 80 min); WP2 sensor PRPL loop 7/7 strict (lookalikes 0/7); WP3 context search; WP4 fb-v1 feedback (0/960 outcome changes); WP5 dep-v1 7+7 (96/96); WP6 probes 15,360 T1 + 12 embodied.
- Earlier: Phase III `sessions/2026-12-03_phase3-final-report.md`; Phase II `experiments/P2/REPORT.md`; Phase I `sessions/2026-12-02_overnight-final-report.md` (none REVIEWED).
## Next steps (in order)
1. Ruby: review ACT II + ACT III (subjective) and the cross-act log; decide density trims (2-2, 2-3, 3-4, 3-6B above reference max) and whether to keep the cover.
2. Ruby's Mac check on the full draft: fonts / title fit, every Morph pair, V9 click-to-play, ACT I GIFs; rehearse (~22–24 min); then freeze.
3. At the meeting: the three 3-6B decisions (physical scope, minimum human evidence, intervention-dependent evidence).
4. After the meeting: learner-study design on dep-v1 (T1) with the sensor tier as embodied check.
## Known confounders / limits
- Simulated seconds (declared TimeModel); scripted resident; authored households; cube proxies; non-colliding resident proxy; proximity ≠ annoyance.
- WP1 is a REPLAY; use / held objects not recognised; identity needs distinguishable objects; external camera = privacy / installation assumption.
- PRPL sensor tier: declared geometry/mounts privileged; SIDE_COUNTER strict 5/7; drawers unsupported. Cross-day WHEN intervals and global clock not carried in dep-v1.
## Code / env (prpl-ws-0)
- Worktrees: `code/homeostasis_p4_worktree` (w11-p4), `homeostasis_p3_worktree`, `homeostasis_p2_worktree`, `homeostasis_int_worktree`, `homeostasis_dev_worktree`; heavy outputs `code/homeostasis_p4_worktree/experiments/w11/p4/runs/` (gitignored).
- Frozen tags: `w11-p3-2026-12-03 = 0c0f478`, `w11-p2-2026-12-03 = 3adbec2`, `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen`, `w11-g1-frozen`.
- Slides: build scripts `slides/ACT II/act2_build/`, `slides/ACT III/act3_build/` (run with `.claude/skills/pptx/.venv/bin/python`; ACT III imports ACT II and ACT I modules read-only); render via LibreOffice 24.2.7 (no Consolas). `slides/ACT I/act1_build/build_act1.py` root path is stale after the folder move (one-line fix if ACT I is ever rebuilt alone).
## Pointers
W11 README · act implementation reports + cross-act log · Phase IV final report + dossier · `CONTEXT/MENTOR_LENS.md` · `.claude/skills/ruby-research-slides/SKILL.md`.
