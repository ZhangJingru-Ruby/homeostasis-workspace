# P4 WP6 receipt — controlled metric validation (Effort / Burden), symbolic matrix
Status EVIDENCE_READY. Question: do W07 eq. (1)–(5) separate meaningful intervention consequences? NOT a method comparison: every non-Never arm is an evaluator-specified probe (`p4/probes.py`, tier `diagnostic_probe`, reads private state). W07 eq. 1–5 recovered from `CONTEXT/sources/2026-11-09_notion_from-tidying-to-helping.md` = `hh2/meter.py` (unchanged).

## Design (declared before running)
T1 symbolic kitchen (`prpl_kitchen_p4`, robot destinations COUNTER_RIGHT + SIDE_COUNTER — SIDE_COUNTER is not embodied-verified, so WHERE comparisons are symbolic per GO fallback); households K_AA/K_AB/K_BA/K_BB; Interrupted Cooking; target spice; seeds 140–179. Arms: Never; premature × {habitual, acceptable-non-habitual, non-acceptable}; timely × {same}; delayed → habitual. Resident factors: awareness {unaware, witnessed, informed} × search {memory_first, context_v1} × cleanup reaction {search, trust}. 15,360 episodes; matched intentions per (household, seed). A class without a robot destination for that household, or a trigger that never holds, is recorded as not applicable / missed (no forced action).
Design change (transparent): the first "delayed" trigger (≥15 min after RELEASE) fired before future B's clearing step, i.e. it did not match the GO definition; redefined (≥20 min after the activity COMPLETES) before interpretation; v1 output kept (`SOURCES.json`).

## Results (`receipt_table.json`; context_v1, pooled over households where the probe fired; n per cell 4–86; all activities completed in every arm)
| intervention | future | resident | ΔE_H mean ± sd [s] | ΔM_h | reading |
|---|---|---|---|---|---|
| premature → habitual | A | unaware | −8.9 ± 1.8 (attr_v2 −12.9) | ≈0 | WHEN error: effort only |
| premature → habitual | A | informed | 0.0 (access walk −1.0) | ≈0 | uncharged nominal walking |
| premature → non-acceptable | A | unaware | −14.6 (attr_v2 −18.6) | ≈0 | burden blind while still needed |
| timely → habitual | B | unaware · search | +4.6 ± 2.3 | +0.058 | help, partly eaten by verification search |
| timely → habitual | B | informed / trust | +7.7 ± 1.8 | +0.058 | help in both |
| timely → habitual | A | unaware · search | −3.7 ± 2.3 | +0.050 | shared-knowledge harm despite correct WHEN+WHERE |
| timely → non-acceptable | B | informed | +9.6 | −0.072 | trade-off: effort saved, burden ↑; the resident's correction adds +10.4 s TIDY (excluded from eq. 1) |
| timely → non-acceptable | A/B | unaware · trust | 0.0 / +9.6 | −0.106 / −0.174 | trusting resident never corrects: burden only |
| timely → non-acceptable | A | informed | 0.0 | 0.0 | moving between two non-acceptable places changes nothing until cleanup |
| timely → acceptable non-habitual | B | unaware · search | +1.3 ± 4.9 | +0.070 | mixed (21 help / 19 harm) |
| delayed → habitual | A/B | any | 0.0 | +0.074 … +0.088 | after the clearing opportunity only burden remains; fired only when cleanup was skipped (most episodes: missed) |
Search model: 4/66 single-episode cells differ (START accesses happen before any MOVE); the search effect appears across sessions (WP3 two-session).
**Supported claims [verified at T1]:** effort detects WHEN errors and shared-knowledge failures; burden detects WHERE errors; awareness/reaction assumptions flip the sign of effort for the same physical MOVE; delayed MOVEs only reduce burden. **Blind spots [verified]:** (i) informed residents' extra walking (nominal) is uncharged; (ii) correction done inside the habitual cleanup is tidy, hence invisible in C_H (future B informed: +10.4 s tidy); (iii) burden is 0 while an object is needed, so premature MOVEs cost burden nothing.

## Embodied
(1) Same MOVE, two futures (WP2, verified COUNTER_LEFT → COUNTER_RIGHT): privileged and sensor tier give identical C_H/M_h (future A −7.0 s, future B +2.0 s); V9 grid + outcome card.
(2) **Embodied WHERE** (`embodied_where_probes.json`; target reached): second destination SIDE_COUNTER (second countertop right of the sink) via existing skills + one added symbolic region (`side_counter_audit.json`: 3/3 strict isolated). 12 matched PrplLab3D episodes (K_AA/K_AB × futures A/B × Never / timely→habitual / timely→non-acceptable or acceptable-non-habitual; privileged tier, memory_first): **C_H and M_h identical to the T1 counterpart in 12/12**; 8/8 MOVEs placed, **6/8 strict** (two SIDE_COUNTER MOVEs had one collision-reverted step each, correct placement, 0 mm non-target) → SIDE_COUNTER = placed 7/7, strict 5/7 overall: planner-supported, not fully strictly verified.
Readings [verified, embodied, n = 1 per cell]: K_AB (both destinations acceptable): habitual COUNTER_RIGHT vs acceptable SIDE_COUNTER → same M_h (0.0053) but C_H 4.0 vs 9.8 s — the choice between two acceptable places shows up only in effort. K_AA: habitual SIDE_COUNTER C_H 5.8 s / M_h 0.039 vs non-acceptable COUNTER_RIGHT C_H 19.4 s / M_h 0.070 (Never 0.0 / 0.068).

## Mentor Lens
6 Causal validity PASS (matched, probes declared, all attempts reported, no frequency tuning) · 1 General case CONCERN (one activity family, declared TimeModel seconds) · 7 Relevance PASS (identifies which signals a learner's objective can and cannot see) · 8 PASS ("a MOVE costs effort when someone later looks where it used to be; it costs burden while it sits where they do not want it").

## Benchmark audit (quick triage, `benchmark-audit` skill, 2026-12-04)
| Risk | Evidence location | Why it matters | Repair / status |
|---|---|---|---|
| Construct circularity: the meter's categories and the resident's search behaviour come from the same scripted model | `hh2/resident.py`, `hh2/meter.py` | "effort detects WHEN errors" is partly true by construction; says nothing about real human effort | claims narrowed to "under the scripted resident model, eq. 1 assigns …"; human-data validation = missing evidence |
| Pooled cells across 4 households; near-deterministic outcomes (sd 0 in many cells) | `receipt_table.json` | n counts episodes, not independent people; variation = exogenous duration draws only | report as mechanism demonstrations with per-cell n, no inferential statistics; per-household cells in `summary.json` |
| Two-session WHERE × search claim rested on n = 1 | WP3 two-session example | an example is not a pattern | **repaired**: `WP3/two_session_matrix.json`, 80 matched pairs per cell (K_AB, K_BB × seeds 140–179): day-1 ΔE_H = 0.0 s (memory_first, informed; 80/80 neutral) vs −7.5 ± 4.1 s (context_v1; 73 harm / 7 help) |
| "witnessed" awareness is a timing artefact (80/80 witnessed MOVEs happened mid-walk) | WP3 audit | witnessed cells ≈ unaware cells; not evidence about observed presence | witnessed panels omitted from figP4_5; caveat in WP3 |
| Post-hoc trigger redefinition (delayed) | `SOURCES.json` (v1 kept) | possible analyst degree of freedom | disclosed; v2 matches the GO wording; v1 output retained |
| Embodied WHERE cells n = 1 | `embodied_where_probes.json` | cannot support pattern claims | stated as tier-consistency evidence (12/12 identical to T1), not as estimates |
| Leakage | probes read private state by design | would invalidate a policy claim | none made: probes are evaluator diagnostics, labelled |
**Claims narrowed:** all WP6 statements are conditional on the scripted resident, declared TimeModel and authored households; no statement about real human effort, no method ranking.
