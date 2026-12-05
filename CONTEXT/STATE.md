# STATE as of 2026-12-04 (after deck draft v2) — W11 Phases I–IV EVIDENCE_READY; deck draft v2 awaiting Ruby review; nothing REVIEWED
## Canonical formulation (W07 + addendum F1, 2026-12-03) — unchanged
**Q:** when and where should a household robot intervene (WAIT / MOVE one object) to maintain hidden household-specific placements without disrupting unfinished activities? Public history only.
- Outcomes are a pair, no scalar: **ΔE_H** (W07 eq. 1–2; tidy not counted) and **M_h** (eq. 3–5). F1: robot MOVEs right-censor WHEN evidence. PROPOSED only: F1 clarification C1–C4.
**Meeting:** Mon 2026-12-07 ~22:30 CST (Tom, Yixuan). Deck: `weeks/W11_…/slides/20261207 - Homeostasis 11.0 - ZJR - draft v2.pptx` (28 slides = 24 + 4 backup, 898 visible words, W09 density; v1 rejected by Ruby, kept). Review + render pending.
## Where we are ($0; dev seeds 100–199 only; 1000–1099 reserved, unopened)
- **App:** `homeostasis w11-p4-observation-interaction` @ `0dca140` (from `w11-p3 @ 0c0f478`, tag `w11-p3-2026-12-03`); pytest 325/325; G4_v2/G3_v2 byte-identical.
- **Phase IV** (`sessions/2026-12-04_phase4-final-report.md`, dossier `docs/2026-12-04_phase4_evidence_dossier.md`, explainer `docs/2026-12-04_pipeline_explainer.md`, receipts `experiments/P4/WP1–WP6`):
  - WP1 observation (replay on actual PrplLab3D renders): 5 s external stream = 100 % object identity + 48/48 events (distinct objects); 60 s configs 23–40/48; onboard park pose 0/55 person detections; 2-view routine 114 m / 438 s per 80 min; lookalikes fail closed. Proposed setting: wall kitchen + elevated RGB-D ≥ 0.2 Hz + wrist local look + distinguishable objects.
  - WP2 sensor-derived PRPL CounterPick loop: 7/7 strict, outcomes identical to privileged; lookalikes 0/7 (ambiguous); identity tracker v2.2 after 3 found defects (one caused a wrong-object MOVE pre-fix).
  - WP3 context search (START habitual / RESUME remembered): acceptable non-habitual WHERE costs 0.0 vs −7.5 s next day by hypothesis; "witnessed" = mid-walk artefact (80/80); tea activity added.
  - WP4 fb-v1 sparse feedback (W05 App. A recovered, GOOD_JOB replaced); WP5 dep-v1 7+7 (96 deployments, continuity 96/96, embodied 3-session check); WP6 probes (15,360 T1 + 12 embodied, 2 destinations): effort sees WHEN, burden sees WHERE, blind spots documented.
  - Media V1–V9 (1080p30, machine QA only, no human visual QA).
- **Deck draft v2** (`sessions/2026-12-04_deck-draft-v1.md`, storyboard beside the pptx): authoring found report discrepancies [verified, not yet corrected]: WP2 future-B +2.0 s = avoided recover 6.0 − added find 4.0 (not "clearing removed"); COUNTER_RIGHT = storage (P3 binding, V6/V9) vs resting region (prpl_kitchen_p4); stale headers in prpl_kitchen_p4.toml (SIDE_COUNTER) and WP5 receipt (embodied run).
- **Earlier phases:** Phase III `sessions/2026-12-03_phase3-final-report.md`; Phase II `experiments/P2/REPORT.md`; Phase I `sessions/2026-12-02_overnight-final-report.md` (none REVIEWED).
- **Deck tooling (2026-12-04):** `.claude/skills/ruby-research-slides` v0.2. Template editing on the pinned `pptx` skill. Static gate = inspector `--strict` + `validate.py --original` + placeholder grep, incl. a Mentor Lens deck-freeze gate (science + limitations slides, claim_status/info_source, lens 2/3/7/8 verdicts). Static render on prpl-ws-0 via `render_deck.sh` (LibreOffice; Consolas substituted, width-conservative). Exact typography + Morph/GIF playback on Ruby's Mac: not yet run. Session note `sessions/2026-12-04_ruby-research-slides-v02.md`.
## Next steps (in order)
1. Ruby: review Phase IV (final report §8 decisions a–h) and Phase III/I; choose questions for Tom/Yixuan (dossier §8).
2. Monday deck: Ruby reviews draft v2 (storyboard "Claims for Ruby's review": 3.6 proposals, 2.5, 2.8 wording, 2.2 recover framing); render on prpl-ws-0 (`render_deck.sh`) and inspect PNGs; Mac typography + Morph/GIF playback; then freeze. Style rule (Ruby): W09 density, ~25 slides, ≤ ~35 visible words/slide, detail in notes/backup.
3. After the meeting: learner-study design on dep-v1 (T1) with the sensor tier as embodied check (reaction/search model, exploration, censored-data estimator).
## Known confounders / limits
- Simulated seconds (declared TimeModel); scripted resident; authored households; cube proxies; non-colliding resident proxy (no safety claim); proximity = proxy, not annoyance.
- WP1 is a REPLAY (resident does not react to observation motion); 'use' and held objects not recognised; identity requires distinguishable objects; external camera = privacy/installation assumption.
- PRPL sensor tier: background calibration, S0 identity seed, declared geometry/mounts privileged; SIDE_COUNTER strict 5/7; drawers/cabinets unsupported.
- Deck skill: session pastels 1.41–1.71:1 contrast on `#EBE8DF` (palette unchanged, Ruby's call); delegated v0.2 choices await Ruby's review.
## Code / env (prpl-ws-0)
- Worktrees: `code/homeostasis_p4_worktree` (w11-p4-observation-interaction), `homeostasis_p3_worktree` (w11-p3), `homeostasis_p2_worktree`, `homeostasis_int_worktree`, `homeostasis_dev_worktree`. Heavy outputs: `code/homeostasis_p4_worktree/experiments/w11/p4/runs/` (gitignored).
- Frozen tags: `w11-p3-2026-12-03 = 0c0f478`, `w11-p2-2026-12-03 = 3adbec2`, `w11-overnight-2026-12-02 = 4faa6f0`, `w11-e0-frozen = 14dd32f`, `w11-g1-frozen = d6c65dd`. Pinned `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`. Python `code/homeostasis/.venv/bin/python`.
- Slides: `.claude/skills/pptx` @ `anthropics/skills c82f95b`, venv `.claude/skills/pptx/.venv` (gitignored; reinstall `ruby-research-slides/scripts/install_pptx_skill.sh`). Render host: apt `libreoffice-impress` 24.2.7 (`/usr/bin/soffice`); no Consolas installed.
## Pointers
W11 README · Phase IV final report + dossier + explainer · `experiments/P4/*/REPORT.md` · `CONTEXT/MENTOR_LENS.md` · `CONTEXT/ARCHITECTURE.md` (Phase IV section) · `.claude/skills/ruby-research-slides/SKILL.md`.
