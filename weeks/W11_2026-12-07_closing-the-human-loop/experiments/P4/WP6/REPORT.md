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
Matched PrplLab3D pairs (verified countertop transition only): see WP2 — privileged and sensor tier give identical C_H/M_h for the same MOVE (future A −7.0 s, future B +2.0 s); V9 grid. WHERE (two destinations) not embodied.

## Mentor Lens
6 Causal validity PASS (matched, probes declared, all attempts reported, no frequency tuning) · 1 General case CONCERN (one activity family, declared TimeModel seconds) · 7 Relevance PASS (identifies which signals a learner's objective can and cannot see) · 8 PASS ("a MOVE costs effort when someone later looks where it used to be; it costs burden while it sits where they do not want it").
