# E0 PATCHES | 2026-12-02
**No existing file was edited.** `git diff --name-only w11-g1-frozen..w11-e0` lists only new files under `experiments/w11/e0/**` and `tests/test_e0_{evaluator,info}.py`.
- G1 (`experiments/w11/g1/**`, `g1_v1.toml`, `EvaluatorLite`), G0, W09 package `src/homeostasis/**` and all upstream deps: untouched.
- E0 reuses G1 by import and subclass only. `ResidentBehaviorE0(ResidentBehavior)` and `ResidentMemoryE0(ResidentMemory)` subclass G1; the runner is E0's own loop.
- T-compat shows the E0 loop + E0 resident reproduce the G1 matrix 30/30 (`tests/T-compat.json`). W09 S1 / G0 regressions were therefore not required (spec A4).
- Symbolic A4 engine: read-only `git archive` export of `d751a9c` under `symbolic_export/`, run by `/usr/bin/python3` in a separate process. No install, no edit.
