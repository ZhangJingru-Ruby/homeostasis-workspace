# W09 final sprint — visualization index (2026-11-19)
All figures and GIFs are generated from saved run artifacts; no schematic is presented as data. SHA256: `SHA256SUMS.txt`. Code: homeostasis `w09-final` (figure scripts `experiments/w09/f_viz_*.py`). Earlier W09 visuals (V1, V2c, V3, V5, V5b, V6b/V6c, V7, V8, S2 G3 GIF) are unchanged and live in their own experiment folders.

| ID | file | shows | source runs / seeds | code SHA | meeting readiness |
|---|---|---|---|---|---|
| V9-0 | `V9-0_contract.png` | MC-v1 valid vs invalid placements, each case tied to an observed run (E1, S2 F3) | schematic + E1 logs | `e6e8c2a` | ready (label "schematic") |
| V9-B1 | `V9-B1_gdr_vs_base.png` | Guarded-descent release vs open-loop place: held-out depth noise (a) and dev belief-error windows (b, 81/81 predictions) | `B_place/{dev,heldout}`; held-out seeds 10–19 (E3 configs), dev 0–2 | runs `13a5d45`, fig `9fddabe` | ready |
| V9-A | `V9-A_planner_comparison.png` | Same-robot comparison, MC-v1 stage funnel, 5 arms × {D1 privileged, D2 perceived}, n = 10 each; planning latency and steps | `D_compare/eval/`; held-out seeds 10–19 | runs `104d607` | ready; caption must say "hybrid (shared nav), shelf n_eff = 1" |
| V9-C | `V9-C_placement_anatomy.png` | Release gap at the first release attempt per arm/mode vs KinDER's 0–5 mm band; mechanism (sphere padding, perception bias) | `D_compare/eval/`; seeds 10–19 | runs `104d607` | ready |
| V9-B | `V9-B_paired_execution_seed10_R2.gif` (+ masters `V9-B_master_{K,Hnat,HnatGDR}_seed10_R2.mp4`) | REAL executions, same scene (held-out seed 10, perceived): K strict (gap 4.14 mm); H-nat release refused (9.55 mm); same cuTAMP plan + GDR0 strict (2 descents, 1.54 mm). Board-2 close-up render (read-only camera) | re-executions of the frozen eval plans; MC-v1, final geometry, steps and K plan sha identical to the evaluation (checked) | `570f2e8`+ | ready; seed chosen by the rule declared in EXEC_LOG before the results |

Not produced: an integration-gates fallback figure. It was not needed, because the comparison ran (Level 3 and Level 4 at the stated scope).
