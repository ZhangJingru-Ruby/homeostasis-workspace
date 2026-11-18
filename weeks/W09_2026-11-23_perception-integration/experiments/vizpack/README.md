# W09 viz safety pack · 2026-11-18 · prpl-ws-0
Plan 2.0 §3 "Viz safety pack" (Ruby: do it before S1). All figures come from saved runs. Scripts are in `homeostasis` `experiments/w09/`.

| ID | file | source / how | caption notes |
|---|---|---|---|
| V5 GIF | `../P3/heldout/viz/V5_seed{10,14}_R1_over_R2.gif` | ffmpeg from the P3 V5 MP4s (R1 strip stacked over R2; 10 fps; 1280×480) | Each strip shows overview / base / wrist cameras. Held-out seeds; R1 privileged vs R2 perceived; both succeed. |
| V2c | `V2c_seed10_D6r2_map_progress.{gif,mp4}`, `…_final.png` | `v2c_progress_d6r2.py` on P3 held-out seed 10 (frozen D6r2 scan, 48 views) | Dashed boxes = GT, evaluator only. After the base sweep the base panel shows the last base frame (D6r2 stores the base camera only in S1). |
| V3 | `V3_rerun_{N_seed0,S_corner_a}_overview.png`, `V3_rerun_N_seed0_shelf_closeup.png` | `v3_rerun_shots.py` (pixi env, rerun 0.27.3 `--screenshot-to`, fixed-eye blueprint, cropped) on the P2c `.rrd` files | Points: fused map colored by height (blue low → orange high). Boxes: green = GT (evaluator), blue = estimated shelf, red = estimated cube. Labels = detection hypotheses. The S_corner_a close-up was **pixel-identical** to N_seed0's (same shelf, same fixed scan: shelf n_eff = 1) and was dropped. |
| V5b | `V5b_failure_anatomy.png` (+ `V5b_diag.json`) | `v5b_failure_anatomy.py`: diag = single-factor re-run, planning only, unpatched planner, P3 dev seeds 0–2; plot = to-scale geometry from the code formulas + E1 g0 | [verified 2026-11-18] **Each factor alone is sufficient for "No plan"**: v1.0 shelf z (+3.1 mm) alone 0/3, v1.0 yaw −π alone 0/3. P3 had logged only the joint failure; its single-factor diagnosis had stayed in scratchpad. |

Files: `manifest.json` (SHA256; MP4s gitignored).
