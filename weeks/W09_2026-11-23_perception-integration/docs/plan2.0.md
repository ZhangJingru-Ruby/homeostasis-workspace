# W09 Plan 2.0 — Harden the closed loop (Wed 11-18 → Fri 11-20)
Drafted 2026-11-18 · meeting Mon 2026-11-23 (ASSUMED, confirm) · follows `plan.md` (P0–P3 done) and replaces its P4 stretch list.
Status: **E1, E2, E3, S1 approved by Ruby in chat, 2026-11-18.** Each still runs via `/spec` + "go". Detailed parameters for E1/E2 come from the P4 draft spec (`../sessions/2026-11-17_spec_p4-d3b-shelf-geometry.md`, Parts A and C).
**Out of scope here: anything about cuTAMP / the TiPToP planner. It is decided in chat.**

## 1. Starting point [verified 2026-11-17]
- Closed loop: scan `D6r2` → Gemini-ER-2 + SAM-2 → P2c v1.1 scene → KinDER bilevel planner (+D1 patch) → execution in the same env. Held-out seeds 10–19: perceived 10/10 = privileged 10/10.
- Lesson: perception met its own targets (cube 2 mm, shelf 4 mm), yet the pre-registered loop was 0/10. The planner needs shelf z within ~1–2 mm, and the shelf's front is semantic, not geometric. Fixed by D1/D2, decided on dev before held-out.
- Gaps this plan closes:
  - **G1** shelf n_eff = 1: held-out only moves the cube, so D1/D2 are not independently tested.
  - **G2** depth is idealized (zero noise).
  - **G3** planner tolerance is known for one parameter only.
  - **G4** no single pipeline entry point (~19 scripts); `CONTEXT/ARCHITECTURE.md` is stale.

## 2. Goal by Friday
"It works, here is where it breaks, and here is why", with every claim backed by a saved run and a figure. Frozen: scan D6r2, detector, P2c v1.1, D1. PRPL repos untouched.

## 3. Work items
### E1 — Planner tolerance map (G3) · Wed · $0 · ~3 h
- Privileged state, dev seeds 0–2, D1-patched planner. The real env keeps the true shelf; the planner's state perturbs one parameter at a time.
- δ: shelf z, spacing s, board thickness h ∈ ±{1,2,3,5,10} mm; width w, depth d, x, y ∈ ±{10,20,50} mm; support width ±5 mm.
- Output: tolerance per parameter = largest |δ| with 3/3 success on both signs → **V6b** heatmap. [hypothesis] s tolerance < 1 mm, because place height ≈ 2(s + h).
- **D3(b) gate** (Ruby, Wed evening): go if the tolerance on s and h is ≥ 3 mm (≈ P2c shelf error with a known model). Otherwise D3(b) moves to W10 and the gap itself is the reported finding.

### S1 — Single pipeline entry point (G4) · Wed–Thu · ~4 h
- `run_episode(EpisodeConfig)` composes the existing frozen stages: scan → detect (live or cached) → scene → state → plan + execute → evaluate. Same artifacts on disk as today. E2/E3 become configs, not new scripts.
- Acceptance: dev seeds 0–2 R1/R2 action sha256 byte-identical to the P3 dev patched runs; pytest green.
- Also: update `CONTEXT/ARCHITECTURE.md` for the W09 modules; draw **V1** (pipeline, privilege boundary, repo ownership).
- Keep stages composable. Do not pre-design for the embodied human (next week).

### E2 — Shelf-variation set V (G1) · Thu · ≤ $2
- P4 Part C: 6 shelf configs × 2 seeds, seeds 30–41 (never used), all yaw 0, fresh Gemini calls, coverage pre-check per config.
- Arms:
  - R1 privileged, planner given the true config.
  - R2a perceived with D3a: default dims, wrong by design on the spacing/thickness variants, which shows the cost of the prior.
  - R2f frozen v1.0, unpatched: shows whether D1/D2 are needed beyond the default shelf.
- [critique] No V config changes shelf z, so D1 is only exercised through perception error. **Proposed:** a 7th config with shelf z +30 mm on two further unused seeds; cost stays ≤ $2. Confirm in the spec.
- If D3(b) is go: R2b is added on Friday on the **same cached V scans and detections**, after D3(b) is frozen on dev. V point clouds are not inspected while developing D3(b).
- Output: per-config success table plus one GIF per notable case → **V8**; V6 regenerated including V.

### E3 — Depth-noise ablation (G2) · Thu · $0
- Held-out 10–19 cached scans. RGB is unchanged, so the P3 detections and SAM-2 masks are reused.
- Noise on depth only, pre-declared: i.i.d. Gaussian σ ∈ {0,1,2,5,10,20} mm, plus a depth-scaled variant σ = k·z² (parametric, not a calibrated sensor model). Fixed noise seeds.
- Re-run P2c v1.1 → arm R2 closed loop. Measurement only: no method change in W09.
- Output: cube / shelf / layer error and success vs σ → **V7**. Question: does multi-view fusion average the noise below the E1 tolerance?

### Viz safety pack · Wed · ~1.5 h
- V5 MP4 → GIF. V2c map-progress GIF regenerated with D6r2. Rerun screenshots for V3.
- **V5b** failure anatomy: place pose 3 mm inside the board; yaw-π approach from behind the shelf. These are static figures from dev dry-run states, because R2f found no plan and the robot never moved.

## 4. Schedule
| day | items |
|---|---|
| Wed 11-18 | E1 → D3(b) gate · viz safety pack · S1 start |
| Thu 11-19 | S1 regression · E2 (capture, R1 / R2a / R2f) · E3 |
| Fri 11-20 | D3(b): dev → freeze → R2b on cached V (if go), else buffer · REPORTs · V6 / V8 regenerated · freeze |
| Sat–Sun | meeting deck (W08 + W09) |

Cut order if late: D3(b) first, then E3 reduced to σ ∈ {0, 2, 10} mm. E1, S1 and E2 are not cut.

## 5. Visualizations for the meeting
| ID | content | status |
|---|---|---|
| V1 | pipeline diagram: privilege boundary, repo ownership | to do (S1) |
| V2 | scan GIFs (overview, base sweep, wrist look-up) + fused map | have (`experiments/P2a/blindring/acceptance_D6r2/viz/`) |
| V2c | map-progress GIF | have for P1 protocol only; regenerate with D6r2 (Wed) |
| V3 | perceived vs true top-down; Rerun 3D | png + `.rrd` have; screenshots to do (Wed) |
| V4 | detections + masks grid | have (`experiments/P2b/viz/`) |
| V5 | privileged vs perceived, side by side, seeds 10 and 14 | MP4 have; GIF to do (Wed) |
| V5b | failure anatomy (z inside board; yaw-π approach) | to do (Wed) |
| V6 | held-out success bars + per-seed errors | have; regenerate with V (Fri) |
| V6b | KinDER tolerance heatmap | E1 |
| V7 | success and error vs depth noise | E3 |
| V8 | shelf-variation results + GIFs | E2 |
| V9 | two-planner comparison | decided in chat |

## 6. Discipline
- Develop on dev seeds 0–2 only. Held-out 10–19 and V are evaluation only, with no tuning.
- Each V arm runs once. Crashes are handled as in P3: report, fix, re-run, disclose.
- Every figure comes from a saved run, with code SHA and seed in the caption. Paid calls only in E2, Gemini cap $2.

## 7. Open, to decide in chat
- **cuTAMP / TiPToP planner:** scope, feasibility, two-planner comparison, V9. Nothing above depends on it.
- D3(b) go / no-go after E1.
- E2: the 7th shelf-z config; P4 Q2 (no yaw variants) and Q3 (approach + re-scan → W10).
- Confirm the meeting date 2026-11-23.
