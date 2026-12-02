# Session 2026-12-01/02 (EST) — E0 Phase 0–1 + A5 Stages 1–2 (Work, Claude Code)
**Trigger:** Ruby "go" on `2026-12-01_spec_e0-validity.md` and `2026-12-01_spec_a5-sensor-human-observation.md` (v1.0), recommended order. G1 frozen: annotated tag `w11-g1-frozen` → `d6c65dd` (local, not pushed).
## E0 (branch `w11-e0`, `bf81abb`) — PAUSED for Ruby's DESIGN approval (spec pause point)
- Phase 0: `experiments/E0/{SHAS, a4_correspondence, multi_object_audit}.md`.
  - EvaluatorLite = household diagnostic, not A4.
  - Missing: opportunity ledger, SR_G, PREEMPTED, Mess attribution.
  - Differing: FRESH access failures in cleanup, initial-state mess, `censored` name collision.
  - Household deviations: A4 retrieval is zero-time, while household search shifts later events (the REF-replay assert fails), so the cross-check uses a realized-intention Scenario on Unaware runs only. PREEMPTED arises only in S-Away-Release.
- Phase 1: `E0/DESIGN.md` + `experiments/w11/e0/configs/e0_dev_v1.toml` (committed before any E0 rollout; DESIGN sha256 `ea6053fd…` in the commit message).
  - Key choices for Ruby:
    - H2 / H3 swap pair: cube0 → L2, identical initial observation, different θ;
    - activity 1 in H2/H3 = an observation phase (robot forced WAIT, A4 `observation_days` analogue);
    - Pause-away (p) ≡ Away-Release (s, c) through the shared take when p = s + c − 1;
    - G = 4 primary;
    - probe classes by Pareto dominance (no scalar);
    - Witnessed = same-room rule;
    - believed-tidy cleanup skip.
  - Phase 2 must start with the H2/H3 feasibility pre-checks (MOVE to L4 with cube0@L2 is unverified).
## A5 (branch `w11-a5`, `f116b5d` → `c98f1bd`) — Stages 1–2 done; Stage 3 waits for the E0 freeze
- 796 G1 frames labelled.
- 1920 RGB-D views rendered (seeds 200–219, 24 conditions; `A5/data` gitignored, with a manifest).
- Classical detector (depth zone volume + exact-grey colour gate + 3D extent), with coverage measured from depth-based occlusion of declared zone volumes.
- Params frozen 04:35:59Z; test split opened 04:36:02Z.
- **Results:** nominal 80/80, absent FP 0/20 (CI ≤ 0.16, not established ≤ 0.02), zone 80/80 → promotion PASS on point estimates. Heavy occlusion: 19/20, with the miss reported as `unobserved:occluded`. **White capsule decoy: 10/20 FP.** Confidence 0.971 stated vs 0.938 measured. G1 RGB-only: 133/133, 0/66 FP.
- **Limits:** the colour gate S ≤ 0 is a rendering artefact; static scene; detects "a tall grey thing in a zone".
- **Deviations:** floor recolour → pale floor cover (pre-render); fitting rules v1.1 changed on calibration only (max-margin τ, plateau κ, tercile bins), before the test split was opened.
## Not done / next
- E0 Phases 2–3 (after Ruby approves DESIGN).
- A5 Stage 3 + regressions (after the E0 freeze).
- `/end`: STATE, DECISIONS (G1 freeze tag, E0 DESIGN choices, A5 v1.1 rules), README, workspace commit + push (incl. `.gitignore` A5/data and tag push).
