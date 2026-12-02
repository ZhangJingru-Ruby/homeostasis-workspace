# E2 REPORT — preference evidence (target) | 2026-12-02 08:10–08:25 EST | overnight delegation, $0
Spec `sessions/2026-12-02_spec_e2-preference-evidence.md` (written before running). Code `homeostasis w11-integration @ 0f018eb` `experiments/w11/e2/{e2_preference.py, e2_viz.py}`. Command: `e2_preference.py --e0 <E0> --out E2`. Evidence `e2_results.json`; figure `viz/V-E2_preference_evidence.png`. Three evidence levels, kept separate.
## (a) Offline replay on embodied E0 public histories (Never, Unaware) [verified]
| Household | n | convention (L4) | remember-initial | frequency | return-event |
|---|---|---|---|---|---|
| H0 (θ = L4, full Never history) | 31 | 1.0 | 1.0 | 0.645 | 1.0 |
| H2 (θ = L3) | 8 | 0 | 0 | 0 † | 1.0 |
| H3 (θ = L4, init L3) | 8 | 1.0 | 0 | 0 † | 1.0 |
| H4 (θ = L4, init = H2's) | 8 | 1.0 | 1.0 | 0 † | 1.0 |
† **Undetermined.** In the 8-tick observation window DESK_FLOOR and θ are each seen twice; the declared first-seen tie-break picks DESK_FLOOR. This is not evidence that frequency fails. H0's 0.645 is genuine: long DESK_FLOOR dwell in Pause / Away-Release cases outweighs the θ rest within the horizon.
## (b) Abstract T1 sweep (declared generator; 54 cells × 300 households) [verified as computed]
- Return-event: ≈ 1.0 whenever returns happen and are seen (r = 1, o = 1); falls to the convention rate (≈ 0.33) when r = 0; degrades gracefully with o = 0.5 (0.73–0.99 with 3 activities).
- Remember-initial: ≈ 0.65–0.68 at o = 1 (= 0.5 + 0.5 × 1/3 by construction) and ≈ 0.4 at o = 0.2. Independent of behaviour.
- Frequency: 1.0 only at dwell 1 with r = 1; ≈ 0 for dwell ≥ 4. **Caveat:** the generator keeps the object at θ for a fixed 2 ticks per return and varies only the DESK_FLOOR dwell, so this panel shows the mechanism (active use vs rest), not a regime-general rate. Long rests at θ, typical of real homes, would favour frequency. Rest time was **not varied**: missing regime.
## (c) Embodied consequence of a wrong WHERE (E0 contender runs, 8 cases each) [verified]
- Immediate, Unaware: H2 (θ = L3, MOVE → L4) hits 0 / misses 5, Mess 36; H4 (θ = L4) hits 6, Mess 0. Same MOVEs (11/11 full-MOVE in both), same timing (H2/H4 actions identical 56/56).
- Witnessed / Informed H2: 6 corrective relocations L4 → L3 by the resident: the robot's tidy becomes the resident's chore.
## Interpretation (plan H3)
- [interpretation] Supported for this setting: observed put-back events carry the preference; initialization does not (H2/H4 swap). Without returns, no public estimator beats the convention.
- [interpretation] A wrong WHERE converts a robot MOVE into resident effort (corrective relocation) or persistent Mess. Personalization is a precondition for help, not a refinement.
- **Not shown:** embodied MOVE to any WHERE ≠ L4; realistic rest/use statistics; multi-object or shared-location households.
**Mentor Lens.** 1 **CONCERN** (one object, three layers, a declared generator with a fixed θ rest) · 2 **PASS** (estimators read public sequences; θ used only for scoring) · 6 **CONCERN**: the generator fixes the θ-rest duration, which decides the frequency result (stated; not tuned after seeing results) · 7 **PASS** · 8 **PASS** ("the robot learns where things go by watching where the resident puts them back").
