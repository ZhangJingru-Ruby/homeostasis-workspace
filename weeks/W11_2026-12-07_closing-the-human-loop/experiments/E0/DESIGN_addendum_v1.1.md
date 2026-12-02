# E0 DESIGN addendum v1.1 | 2026-12-02 (EST) | errata + H4 (e0_dev_v2) | Work, under Ruby's overnight delegation
`DESIGN.md` (v1, approved 2026-12-02) is **not edited**. This file corrects two textual errors found after the runs and records the H4 control. No config field, rule, metric or run of `e0_dev_v1` changes; every v1 result stays valid.

## E1. §4 "H2 and H3 … initial public observations are identical" — wrong as written; the correct statement is weaker
- **Declared initial states differ** [verified, config]: H2 init cube1 = L4, H3 init cube1 = L3 (θ swapped: H2 θ = L3, H3 θ = L4).
- **The robot never observes cube1's initial placement** [verified, 8/8 subset8 cases]: the resident fetches cube1 at tick 0, before the first robot observation. H2 and H3 Never public histories are identical for ticks 0–5 and first differ at tick 6, the observation-activity cleanup put-back to θ (`tests_v2/T-H4-swap.json`).
- Consequence: the declared initial state is an A4 `x0` analogue used only by the offline *remember-initial* estimator; it is not a robot observation. H2/H3 do not form a swap pair for that estimator (a "remember the other layer" rule is right on both).
- **Fix (v2):** H4 = H2's exact declared initial state (cube0 L2, cube1 L4) with θ(cube1) = L4 (H2: L3). Predeclared and committed before any v1 contender/probe outcome was inspected (`homeostasis@49c1be1`, spec `sessions/2026-12-02_spec_e0-completion-h4.md`).
- **Result** [verified]: H2~H4 Never histories first differ at tick 6 in 8/8 cases, as predicted. So no initialization leak reaches the robot before the legitimate put-back evidence. Any function of the declared initial state is right on exactly one of H2/H4. remember-initial: H0 1, H2 0, H3 0, H4 1. last-observed-layer-before-start: 1.0 on H2/H3/H4 (undefined on H0).
- **Side finding** [verified]: H3 and H4 public histories are identical over the whole horizon (8/8). They differ only in the unobserved declared initial placement and share θ, so to the robot H3 ≡ H4.

## E2. §2 "Linger (ℓ) vs Pause-visible (p), identical for ticks 0..3+min(ℓ,p)" — wrong when cleanup starts during the linger
- The v1 formula predicts first divergence 4 + min(ℓ, p). It fails in **5/16** grid pairs (the Phase-2 note said 6/16; the full Never runs give 5/16) [verified, `tests/T-distinguish.json`].
- **Derived rule (matches 16/16)** [verified]. Both residents stand at DESK, not holding, from tick 4.
  - Linger's first visible change is at t_L = min(3 + c, 4 + ℓ): a take at DESK (cleanup pickup) if 3 + c ≤ 4 + ℓ, otherwise leaving.
  - Pause-visible's first visible change is the resume take at t_P = 4 + p.
  - First divergence = min(t_L, t_P), except when both are takes at the same tick: then t + 1 (the next tick shows carry-to-shelf vs use-at-desk).
- Hidden-commitment ticks inside the identical prefix: 2–4 per pair (RELEASED vs PARKED). Immediate and History-v0 act identically on every pair before divergence (16/16).
- Pause-away ↔ Away-Release (p = s + c − 1): first divergence 5 + p as predicted, 4/4, with 2–4 hidden-different ticks.

## E3. §10 T-causal expectation "S-Finish: helpful k exist" — not met under Unaware (a finding, not an erratum)
- Under Unaware, no MoveAt(k) is Pareto-helpful in any H0 cell (0/176). Every post-release MOVE has the same vector vs Never: transports −1, search inspections +1, Mess −1…−6. The unaware resident still goes to clean up, finds DESK_FLOOR empty and looks at θ.
- Under Witnessed (declared subset), helpful k exist (linger c4: 6/8; Pause-visible c4: the first post-release tick, 4/4 cells). Each Pause-visible c4 cell has both helpful and harmful k, so the spec stop condition "no stratum with both a helpful and a harmful timing" is **not** triggered.
- Nothing was changed in response. Reported in `REPORT.md`.
