# A4 REPORT — multi-view instance correspondence (structural suite) | 2026-12-02 08:00–08:10 EST | overnight delegation, $0
Spec `sessions/2026-12-02_spec_a4-instance-correspondence.md` (written after the seed-0 debugging; see its timing note). Code `homeostasis w11-integration @ 35d8f40`: `experiments/w11/a4/{cube_tracker.py, a4_harness.py, a4_suite.py, a4_viz.py}`. Commands: `a4_suite.py --out A4 --seeds 0,1,2` (64 s); baseline `--ignore-gap`. Evidence `a4_suite.json` (per tick: instances, labels, how, GT, track status), `a4_summary.json`, `viz/V3_A4_correspondence_suite.png`.
**Tier.** Robot-side detection and identity: RGB-D + FK camera geometry + a declared empty-scene depth per fixed pose. Idealized simulated depth. Simulator segmentation is used **only** by the scorer. Not connected to the W11 decision loop (the loop still uses vf identity = privileged correspondence).
## Results (seeds 0–2, counts over all ticks) [verified]
| Case | Outcome |
|---|---|
| C1 one object, multi-view | 9/9 instances, 3 views per instance, 0 duplicates |
| C2 two same-category objects | 18/18, 0 switches |
| C3 full occlusion → reappearance | occluded tick: track `unobserved` (not `missing`), 0 false deletions; reappearance re-identified 3/3 |
| C4 identical-looking, watched | identities kept by position, 0 switches |
| C5a identical, exchanged unwatched | post-gap instances **ambiguous 6/6, truth in set 6/6**, 0 confident wrong identities |
| C5b identical, unwatched, NOT exchanged | ambiguous 6/6 (truth in set). Cost of the rule, and physically irreducible: the robot cannot know nothing happened |
| C5c distinct, exchanged unwatched | re-identified by appearance 6/6, 0 switches |
| C6 moved while unwatched | re-identified 6/6 |
| C7 adjacent pair (~6 cm) — declared stress | **12/12 silent misses**: one oversized cluster is rejected by the size gate and no flag is raised |
## Interpretation and limits
- [interpretation] The rule "identity by position only while watched" turns the unanswerable case (identical objects after an unwatched interval) into an explicit ambiguity instead of a confident error. It answers Yixuan's identity question for this structural set.
- [confounder] Easy geometry: shelf-slot placements far apart, idealized depth, a static background, mean-chromaticity appearance (distinct only because the textures differ).
- **Baseline (measured, `a4_suite_baseline_position_only.json`, `--ignore-gap`):** position-only identity makes 6/6 confident wrong identities in C5a **and** 6/6 in C5c (distinct objects: position overrides appearance), and gets C5b right (6/6 confident). The gap-aware rule turns C5a 6 errors → 6 honest ambiguities and C5c 6 errors → 6 correct, at the cost of C5b 6 confident-correct → 6 ambiguous.
- **Missing:** integration with A6 / the decision loop; touching objects.
**Failure-mode coverage.** Implemented: multi-view dedup, occlusion → unobserved, re-identification by appearance, ambiguity sets. Detected-only: none. **Unsupported:** touching or adjacent objects (silent miss), objects larger than 0.12 m, poses without a background depth, appearance under lighting change.
**Mentor Lens.** 1 **CONCERN** (two cubes, slots, static room) · 2 **PASS** (no ids at inference; GT only in the scorer) · 3 **NA** · 4 **CONCERN**: the identity rule is a mechanism; the size gate yields a silent failure (unsupported, not detected) · 5 **PASS** (4 fixed poses) · 7 **PASS** (identity across views and time, the advisor's question) · 8 **PASS** (one sentence in the spec). No BLOCKER for the scoped claim; **BLOCKER** for "sensor-grounded identity in the W11 loop" (not integrated).
