# P3 WP5 — Effort-positive household scenarios (candidate benchmark extension; receipt)
2026-12-03 · app `w11-p3` @ `448fbbb` · `hh2/scenarios.py`, `experiments/w11/p3/wp5_seq.py`, `wp5_demo.py` · $0.
- T1 symbolic, calibrated coverage (default tier); embodied pair on Shelf3D+ (vf observation, privileged planning).
- Dev seeds 100–119 (reused dev namespace) · W07 eq. 1–5 unchanged; tidy not in C_H · **CANDIDATE extension, not an approved benchmark**.

## 1. Mechanism (one sentence)
A later task needs free worktop space for its own objects. If leftovers from an earlier activity fill it, the resident must first take them away to their place; that is **clear** effort (task-required), not tidy (habitual).
- **Mechanisms combined:**
  - A: delayed or omitted habitual self-cleanup, using the household's EXISTING `cleanup_prob` / `cleanup_delay_min`, unchanged;
  - B: sequential activities sharing one preparation surface;
  - C: leftovers obstruct later necessary work.
- **Programs:** `cooking_seq` = `make_room(2 slots)` followed by the unchanged Interrupted Cooking program.
- **Intentions:** Reading, then cooking_seq 25–45 min later (gap declared in code before any run). Drawn on a separate RNG stream (P2 draws untouched), from each household's own probabilities. The same intentions sha for every policy.
- **What the robot knows:** it sees only the worktop and never the second activity.

## 2. Results (T1, 4 households × 20 seeds = 80 matched scenarios per cell) [verified]
| Reaction | Policy | mean C_H s | mean ΔE_H s | mean ΔM_h | help / zero / harm (ΔE_H) | MOVEs placed/attempted |
|---|---|---|---|---|---|---|
| — | Never | **5.29** (100 % clear) | 0 | 0 | — | 0 |
| trust | OracleRelease-capable (privileged) | 0.00 | **+5.29** | +0.115 | 33 / 47 / **0** | 184/184 |
| search | OracleRelease-capable | 11.6 (find) | −6.31 | +0.115 | 14 / 11 / 55 | 184/184 |
| trust | WaitK (k = 5) | 28.6 | −23.3 | +0.025 | 0 / 9 / 71 | 286/345 |
| search | WaitK | 41.4 | −36.2 | +0.057 | 0 / 2 / 78 | 290/336 |
| trust | ProbeMove(book) (probe) | 9.2 | −3.9 | −0.027 | 9 / 46 / 25 | 80/80 |
| search | ProbeMove(book) | 16.8 | −11.5 | +0.012 | 9 / 7 / 64 | 80/80 |
- Completion never differs from Never, except in 1 trust-oracle cell. 15 activities are abandoned (scripted `pause_abandon`), and 7 are incomplete at T (the second activity runs late).
- 18/80 episodes end with an action in progress at T; none is an effort action (horizon audit: 0 s uncharged).

**Where the headroom comes from**:
- Reading cleanup omitted (27/80): mean C_H(Never) 6.46 s, up to 29.5 s per episode. The privileged reference saves +6.46 s (trust) or +3.35 s (search), with ΔM_h +0.222.
- Reading cleanup done (53/80): C_H(Never) 4.70 s, from the existing future-B PREP clearing. The reference saves +4.70 s under trust, but **−11.23 s** under search: the unaware resident's own habitual put-back becomes a verification search.

All four trade-off types occur: helpful (oracle, cleanup omitted), harmful (WaitK; oracle under search when cleanup would have happened), neutral (oracle under trust, cleanup done: ΔE_H 0, ΔM_h > 0), and effort–burden trade-offs (ProbeMove: help/M− 7, harm/M+ 47 under search).

**Embodied pair** (Shelf3D+, H_BB seed 107, reaction trust, sha `58ff729d4f19e37f`; `embodied_pair_H_BB_s107_trust.json`):
- Never: C_H 29.52 s (clearing two leftovers), M_h 0.301.
- OracleRelease-capable: C_H 0, M_h 0.038, so ΔE_H **+29.52 s**, ΔM_h +0.263.
- Identical to T1. 3 MOVEs placed: 1 strict, 2 to L3 placed-not-strict (the known L3 retreat-revert limitation from G0/P2).

## 3. Interpretation and limits
- [interpretation] The extension raises C_H(Never) from 3.3 to 5.3 s, still small. Headroom is real but concentrated in episodes where the household skips its habitual cleanup. Whether a correct MOVE helps depends on (i) whether the resident would have tidied anyway, a household-specific **WHEN** pattern visible in history, and (ii) the reaction to a missing object (search vs trust, as in Phase II).
- [interpretation] This gives the learner a concrete WHEN target: act when this household tends to leave things.
- [missing evidence] No human data for cleanup rates, gap distribution or reactions. Only one scenario family (Reading → Cooking) and one surface. Seconds are simulated (declared TimeModel). The frequencies were not tuned; any further frequency change needs Ruby's approval before it is run.
- **Negative finding:** the mean headroom stays bounded by the frequency of omitted cleanup. Without it (cleanup done), a passive robot is near-optimal for an unaware, searching resident.

## Mentor Lens
- 1 General case — **CONCERN**: one scenario family, 4 scripted households.
- 6 Causal validity — **PASS**: matched intentions; frequencies declared before running; Never = same horizon; no policy tuned; no future requirement visible to the robot.
- 7 Science relevance — **PASS**: it exposes a learnable WHEN signal (household cleanup habit).
- 4 Patch vs mechanism — **PASS**: a requirement-driven program, not a scripted reaction.
- 8 One sentence — "if yesterday's book is still on the worktop when dinner starts, someone has to move it; the robot can do that only if it learns which households leave things out."
