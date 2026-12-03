# W11 Phase III evidence package (for Ruby's review; NOT a frozen deck)
2026-12-03 · status EVIDENCE_READY (not REVIEWED) · app `w11-p3` · receipts `experiments/P3/WP{1..5}/REPORT.md` · media `experiments/P3/media/` (+ `MEDIA_MANIFEST.json`).
All results use dev seeds 100–119 (reused dev namespace, NOT held-out evidence). Simulated seconds, scripted resident, cube proxies.

## 1. Slide-ready assets (each row: source · claim · limit · QA)
| Asset | Source trace / data | Tier | Claim supported | Known limits | QA |
|---|---|---|---|---|---|
| `figures/figP3_1_capability.png` | `WP1/matrix_CDE`, `WP1/stageF` | PrplLab3D, privileged planning | counter↔counter strict 30/30 (+ 9/9 correct refusals), 28/28 in the hh2 loop | 3 seeds, cube proxies, one counter | numbers re-read from receipts |
| `figures/figP3_2_provenance.png` | `WP3/integrity.json` | T3-sg Shelf3D+ | planning input built from perception + declared priors; 0 wrong identities in 642 reports | 5 cases, 2 seeds, lookalike cubes | layout inspected |
| `figures/figP3_3_intervals.png` | `tests/test_p3_intervals.py` hand cases | T1 (hand-built) | the frozen reference accumulator misrecords elapsed WHEN evidence (L1–L5) | hand-built sequences | values = test assertions |
| `figures/figP3_4_wp5_headroom.png` | `WP5/rows.json` | T1 | candidate scenario: positive headroom exists, conditional on omitted cleanup and the reaction | candidate, not approved; scripted frequencies | numbers re-read |
| `media/V01…V05_*_presentation.mp4` | re-run P2 configs (`MEDIA_MANIFEST`) | T2 vf + privileged planning (V05: PrplLab3D privileged) | human mechanism, Reading, Cooking, same-MOVE consequences, countertop loop | depicted episodes reproduce frozen P2 / stage-F runs | decoded 1080p30, cadence 21–28 distinct fps |
| `media/V06_sensor_loop_*` | `runs/wp3_sg` (vf + sg traces) | T3-sg vs T2 vf | complete sensor-derived observation → reconstructed planning → strict MOVE → resident reaction | one case shown | decoded (manifest) |
| `media/V07_wp5_sequential_presentation.mp4` | `runs/wp5_demo` | T2 vf, privileged reference | leftover clearing (29.5 s) avoided by the reference | candidate scenario, reaction = trust | decoded (manifest) |
| `media/V08_countertop_move_*` | `runs/wp1_F_matrix` H_AA future-B ProbeMove s101 | PrplLab3D privileged | a strict counter→counter MOVE inside the loop | privileged planning | decoded (manifest) |
| `media/GIF06_v2_*` | Phase I sg_full+recon re-run | T2 sg_full+recon (Phase I) | reference sensor loop with full provenance text | native 1400×750, sparse source frames | decoded |

## 2. Architecture status after Phase III (verified vs unsupported)
| Component | Status | Receipt |
|---|---|---|
| hh2 engine (Reading, Cooking, `cooking_seq` candidate), W07 meter | solid (T1/T2) | P2, P3 WP5 |
| Observation T1 / T2 vf / **T3-sg (A5 human + A4 objects + S0-seeded identity, 5-state)** | T3-sg **solid at WP3 scope** (Shelf3D+) | WP3 |
| Planning: privileged / **reconstructed from perception + declared priors (+ local look)** | reconstructed **solid at WP3 scope**; PrplLab3D still privileged | WP3, WP1 |
| PrplLab3D countertop pick (**CounterPick**) + counter↔counter MOVE | **solid** (privileged planning) | WP1 |
| WHEN evidence: reference accumulator (p2-v1, frozen) / **IntervalLedger v1** | ledger solid (tests + replay); reference has documented L1–L5 | WP4 |
| Post-MOVE observation | p2-v1 default: none (docstring corrected); `p2-v1+pmo` opt-in | WP4 |
| HD visualization (record-then-render) | solid | WP2 |
| Unsupported | counter→floor, cabinets/drawers, held-object inference in T3-sg, PrplLab3D sensor tier, real robot, human data | — |

## 3. Failure atlas (observed modes · handling · status)
| # | Where | Failure mode | Handling | Status |
|---|---|---|---|---|
| 1 | WP1 | upstream pick base pose inside the counter | geometry-derived front approach region | mechanism, verified |
| 2 | WP1 | horizontal approach: fingers touch target (10 cm side), arm stops 7.6 cm short | top-down approach (reachability scan) | fixed |
| 3 | WP1 | planner/env collision-check resolution mismatch → 1–47 reverted steps | execution-consistent replay validation, re-plan ≤ 5 seeds | mechanism, 0 reverts in 58 MOVEs |
| 4 | WP1 | straight retreat blocked | validated retract-only fallback (logged) | handled |
| 5 | WP1 | planner refuses (2/30 attempts in the loop) | no motion; reported as planning failure | detected-only |
| 6 | WP1 | goal already true → upstream assertion | no motion | detected-only (upstream) |
| 7 | WP3 | open-loop grasp miss: 38 mm / 45° pose error from coverage poses | 1 declared local look (~1 mm) | fixed (repair 2/2) |
| 8 | WP3 | object merged with resident / occluder cluster reported as "absent" | positive-evidence absence rule → `unobserved` | fixed (test) |
| 9 | WP3 | lookalikes moved unwatched | explicit ambiguity set, refusal to plan | by design; changes decisions |
| 10 | WP3 | adjacent touching objects merge (A4) | not identified, never mis-identified | detected-only |
| 11 | WP3 | held objects not inferred | `None` + state | unsupported |
| 12 | WP4 | reference accumulator L1–L5 (start loss, presence restart, unobserved → negative, return at arrival → negative, censor timing) | IntervalLedger v1; reference frozen | documented; F1 clarification proposed |
| 13 | WP4 | post-MOVE observation promised but absent | docstring fixed; opt-in `p2-v1+pmo` | fixed (contract) |
| 14 | WP2 | EGL plugin would reroute the robot's own sensor renders | record-then-render in a separate process | mechanism |
| 15 | WP2 | v1 GIF text truncated at 52 chars | wrapped (GIF06 v2) | fixed |
| 16 | tests | G0 P1 runtime patch leaked across tests in one process | fixture restores the original method | fixed (301/301) |
| 17 | WP5 | correct put-away becomes a verification search for an unaware, searching resident | reported per reaction variant | science finding, not a bug |

## 4. One-sentence messages (candidates for slides)
- WP1: "the robot can now take the spice jar from the counter and put it at the other end without touching anything else."
- WP3: "it decides from its own cameras and plans from what it measured — and when two identical things were swapped behind its back, it says so instead of guessing."
- WP4: "an interval now remembers when the object was really parked; 'we did not see it' is never recorded as 'they did not come back'."
- WP5: "leftovers on the worktop are where a robot can genuinely save effort — but only in households that would not have tidied themselves, which is exactly the WHEN a learner must learn."

## 5. Open for Ruby (no decision taken autonomously)
- Adopt the IntervalLedger contract (and the F1 clarification proposal C1–C4) for future WHEN evidence?
- Treat the sequential-activity scenario as a benchmark extension (and with which declared frequencies)?
- Make T3-sg (+ local look) the default embodied tier for learner studies, or keep vf with T3-sg as a robustness tier?
- Include the post-MOVE observation (pmo) in any future protocol (changes the information budget)?
- Phase I claims review; deck freeze (Mentor Lens).
