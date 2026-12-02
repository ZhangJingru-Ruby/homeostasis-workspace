# E0 runtime projection (written after the pilot, before the matrix) | 2026-12-02
Pilot (`runs_pilot/index_pilot.json`, 3 runs, 4 jobs): 6.4 s (Never, T=13), 8.6 s (Immediate, T=13), 12.5 s (Immediate, H2, T=23).
Matrix (DESIGN §9): 30 compat + 47 Never + 6 Never-invariance + 282 contenders + ≈176 probes + ≈45 Witnessed probes + ≈60 repro ≈ 646 rollouts.
Projection at ≈ 12 s/run (T up to 31), 4 jobs: 646 × 12 / 4 ≈ 32 min wall. **Cap: 900 rollouts / 3 h → within cap; proceed.**
Disk ≈ 70 KB/run → ≈ 45 MB.
