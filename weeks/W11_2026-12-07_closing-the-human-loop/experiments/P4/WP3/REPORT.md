# P4 WP3 receipt — activity-conditioned human search, memory provenance, attribution audit, activity extension
Status EVIDENCE_READY (not reviewed). App `w11-p4-observation-interaction` (see SOURCES.json for the SHA). Tier T1 symbolic, binding `prpl_kitchen_p4`, households `households_kitchen_p4` v1.1. Dev seeds 140–179 (+150 two-session); reused dev namespace, not holdout.

## A. Audit of the frozen behaviour [verified, code read]
- `Resident.acquire` (p2-v1): remembered placement (category `activity`) → θ(o, default) → all placements, current zone first (deterministic); identical for start and resume. Memory is **placement-level** (no slot/pose).
- The first failed inspection at the remembered placement and the walk to it are charged `activity`, not `find` (eq. 1 counts only what follows).
- Witnessing = resident's current zone ∈ {source zone, dest zone}; the zone updates at the END of a walk, so a resident who has just started walking away still "witnesses" (audit field `mid_walk` in `witness_log`).
- **Witnessing audit (WP6 matrix, `witness_log`):** of 2,072 MOVEs under `witnessed` awareness, 80 counted as witnessed — and **80/80 happened while the resident was already walking away** (zone updated only at walk end). Under the legacy rule "witnessed" therefore means "the MOVE happened just after the resident started leaving", not observed presence; the candidate `colocated_idle` would count 0. Awareness results labelled "witnessed" should be read with this caveat.
- Recovered history: W05 formulation §e.1 distinguishes fresh access (remembered ∪ θ) from resumption access (remembered only) — the start/resume split is not new, it was lost in hh2.

## B. Mechanism added (versioned, default = legacy byte-identical)
`search_model="context_v1"`: START = habitual θ first (recent own memory first if `recent_s` set), RESUME = remembered first, CLEANUP = legacy put-back + declared reaction; fallback = declared placements, zone order or seeded RNG (`search_rng`, separate stream); never re-inspects; never reads true state. Programs mark RESUME accesses explicitly. Memory provenance log (`own_action | inspection | inspection(absent) | witnessed | informed | assumption(trust)`). Opt-in access-chain annotation (`meta` on records). Candidate witness rule `colocated_idle` (not mid-walk).
Legacy check: G4_v2 `meter_rows.jsonl` + `meter_summary.json` byte-identical after the change; pytest legacy 301/301.

## C. Matched examples (`wp3_examples.json`, Never vs probe on the same intentions sha)
| example | household · seed | ΔE_H p2-v1 | ΔE_H attr_v2 | ΔM_h | mechanism |
|---|---|---|---|---|---|
| wrong WHEN (premature → habitual) | K_AA s141, unaware | −10.6 s | −14.6 s | 0.000 | RESUME expects prep counter → find 5.8 s + retrieve 4.8 s |
| shared knowledge (timely → habitual) | K_AA s141, unaware, search | −5.8 s | −5.8 s | +0.015 | own cleanup expects prep counter → verification search |
| same, resident informed | K_AA s141 | 0.0 | 0.0 | +0.015 | memory updated → no search |
| combined WHEN + WHERE | K_AA s141, unaware | −14.6 s | −18.6 s | 0.000 | premature + not acceptable |
| no added effort despite MOVE | K_AA s141, trust | 0.0 | 0.0 | +0.015 | resident assumes it was put away |
| helpful (clear avoided) | K_BA s141, informed | +9.6 s | +9.6 s | +0.068 | future B prep region already clear |
| WHERE: effort ↑ burden ↓ | K_BA s141, informed | +9.6 s | +9.6 s | −0.071 | non-acceptable place before the clearing step |
**Two-session (dep-v1, K_AB s150, informed; spice → SIDE_COUNTER = acceptable but not habitual):** day-1 ΔE_H = 0.0 s under `memory_first`, **−8.8 s** under `context_v1` (START looks at the habitual COUNTER_RIGHT first). Whether an acceptable WHERE is free depends on the search hypothesis [verified at T1; hypothesis status of the human model unchanged]. **Multi-seed check** (`two_session_matrix.json`, K_AB + K_BB × seeds 140–179, 80 matched pairs per cell): day-1 ΔE_H = 0.0 s (memory_first, informed; 80/80 neutral), −3.2 ± 5.5 s (memory_first, unaware), −7.5 ± 4.1 s (context_v1, informed or unaware; 73 harm / 7 help).

## D. Effort-attribution audit
Frozen p2-v1 unchanged. Candidate diagnostic `attr_v2` = C_H + failed expected-location access (walk + inspection → find), computed from access chains, asserted disjoint from eq.-1 categories (no double count). WP6: attr_v2 changes only WHEN-error cells (premature: +4 s harm per failed expectation); WHERE/awareness cells unchanged. A second blind spot remains: after an informed/witnessed MOVE the longer nominal walk to the new place is charged to no category (paired access-time diagnostic `d_access` −1.0 to −1.8 s in WP6 premature-informed cells) — reported, not added to any metric.

## E. Profile / activity extensibility
Profiles are authored TOML (not a learned database). Timing A/B jointly vary pause, resumption, futures and cleanup; placement A/B also vary clearing (`clear_to`) → not independent causal factors. New kitchen activity **`tea`** (mug + tin; START accesses, release, steep away, RESUME access, drink; variant `forget`): needed one program function (≈40 lines), one registry + REQUIREMENTS entry, one `[timing.*.programs.tea]` block; `draw_intentions` gained a generic config-driven branch (legacy branches untouched). Deployments additionally needed `make_room` (leftovers on the worktop) — a cross-session requirement the frozen programs do not handle (they ignore failed put-downs).

## Mentor Lens (after implementation)
1 General case CONCERN (one kitchen, 4 authored households, placement-level memory) · 2 Provenance PASS (memory log; probes labelled privileged) · 4 Patch vs mechanism PASS (contexts are a configurable mechanism; tea added without engine change) · 6 Causal validity PASS (matched sha; endogenous search) · 7 Relevance PASS (WHERE cost depends on search hypothesis → learner must model it or measure it) · 8 Physical explanation PASS ("a resident looks where they expect it; the expectation depends on whether they are resuming or starting").
