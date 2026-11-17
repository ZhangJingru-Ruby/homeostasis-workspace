# Spec P2a — blind-ring scan fix + local OWLv2 install · 2026-11-17
Go: Ruby direct instruction 2026-11-17 ("fix the blind ring problem and download local OWLv2"). Part of P2 (plan.md D2, D6). Thresholds below are PROPOSED, to be frozen before held-out.

## Context
- P1 protocol `W09-P1-D6r` (`src/homeostasis/perception/scan.py`): S1 base 2π sweep (16 ckpt) + S2 wrist raise 1.2 rad + 2π sweep; base+wrist captured each ckpt.
- Session note (ad hoc, not in P1 script): floor observed 27% at r 1.4–1.6 m, 44% at 1.6–1.8 m; 80% of cube spawn square (seed 0).
- Shelf3D: cube spawn x,y ∈ [-1,1]² (`shelf3d.py:58-61,187-190`), robot start (0,0,0), shelf (2.0,2.4). Base cam offset (0.2525,0,0.335), pitch −π/4, vFOV 52.2°; wrist vFOV 41.8°; 640×360.
- [interpretation, unverified] base cam floor footprint ≈ r 0.37–1.2 m ⇒ spawn-square corners (r≤1.414) rely on wrist; S2 raise overshoots mid range.

## Part A — blind-ring fix (homeostasis venv; code repo `code/homeostasis` branch `w09-perception`)
A1 Diagnose: define coverage metrics in code and reproduce/explain the 80% figure. (a) floor coverage per 2 cm cell, per radial annulus 0–3.5 m (0.2 m bins), split by phase × camera; (b) feasible spawn mask = spawn square minus cells where the cube cannot spawn (derive from `sample_collision_free_object_poses` + robot geometry — read the code, don't guess); (c) say where the gap is (near-robot / far corners / between checkpoints).
A2 Cube-visibility metric (the one that matters for detection): for cube-center grid (≤5 cm) over the feasible spawn region × yaws {0, π/4, π/2, 3π/4}, best-over-views visible cube pixels (in frame, unoccluded incl. robot self-occlusion). Any implementation, but validate against rendered oracle segmentation on dev seeds 0–2 (report agreement for the best view).
A3 Choose protocol from predeclared candidates: (a) P1 unchanged; (b) intermediate wrist raise before S1 (θ grid) so the S1 wrist view covers the far ring; (c) extra sweep at intermediate wrist pitch; (d) checkpoint count variants of (b)/(c). Selection rule: minimum env steps s.t. ≥99% of feasible (cell, yaw) pairs have best-view visible cube area ≥200 px, AND S2 shelf coverage not worse than P1 (S2 layer-1 views ≥3 & max layer-1 px ≥ P1). If nothing passes, report the Pareto front and STOP (base translation = D6(iii), Ruby decides).
A4 Implement as new `ScanProtocol` named `W09-P2-D6r2`; P1 protocol stays reproducible and existing tests unchanged. Add unit tests. Re-run scan+fusion on seeds 0–2 with the new protocol: P1 acceptance still holds (robot pts ≤1%, cube/shelf voxel dist), before/after coverage maps + radial plot + scan GIF.
A5 No leakage: protocol selection may use robot model, camera config, fixed start, and spawn bounds (task-level prior — tag this; PrplLab3D won't have it). No per-episode object pose in estimator code.

**Amendment 2026-11-17 (main thread, after the v1 scores were seen; disclosed in `experiments/P2a/blindring/REPORT.md`):** the A3 aggregate-99% rule picked `b_pre3_k16`, which has a 0-px patch at r≈0.3 m. Replaced by rule v2: every feasible (cell, yaw) must be seen at ≥200 px in ≥2 views, S2 shelf coverage must not get worse, then min views → min env steps → max min-second-best px. Result: `W09-P2-D6r2` = `c_mid3_k16`.

## Part B — local OWLv2 (TiPToP pixi env `references/tiptop/.pixi`, py3.12, torch 2.7.1/cu129)
B1 Freeze env before (pip/uv list) → file. B2 dry-run `transformers` + `openai`; abort if any existing package other than click/idna would change (torch, numpy must not change). B3 install; freeze after; diff.
B4 Download `google/owlv2-large-patch14-ensemble` and `google/owlv2-base-patch16-ensemble` to the default HF cache; record revision SHAs + sizes.
B5 GPU smoke test (functional only, NOT bake-off evidence; no threshold/prompt tuning): one P1 seed-0 view, fixed queries ["a book", "a shelf"]; record top boxes/scores, warm latency, peak GPU memory; overlay PNG.
B6 Regression: TiPToP P0 import check (SAM-2, cuRobo, cuTAMP) + `p1_tiptop_crosscheck.py` still pass.

## Constraints
Dev seeds 0–2 only; seeds 3–9 and held-out 10–19 untouched. No paid API calls. Do not modify `kindergarden` or `tiptop` repos (env install excepted). Part A must not use the pixi env while Part B runs (skip .rrd). No git commit (main thread reviews, then commits). Bulk data gitignored + SHA256 manifest.

## Outputs
`weeks/W09_2026-11-23_perception-integration/experiments/P2a/{blindring,owlv2}/` — REPORT.md (commands, results table, deviations, claims tagged [verified]/[interpretation]/[hypothesis]/[missing evidence]), metrics.json, viz/.
