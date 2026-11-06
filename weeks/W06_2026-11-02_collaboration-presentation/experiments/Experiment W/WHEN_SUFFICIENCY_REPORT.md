# Experiment W — Is fixed waiting sufficient? (31 Oct 2026)

**Answer.** Under the original temporal distribution (R0) with a 60-minute tidy deadline, true WHERE plus a fixed 60-minute wait reaches **94.1%** fixed-reference SR; the release-aware reference reaches **99.9%**, a **5.86 percentage-point** gap (paired household bootstrap 95% CI **5.22–6.52**). Thus fixed waiting captures most benchmark SR under this distribution, but the remaining timing gap is real. Broader pause durations (R1) and household/context timing (R2) reduce fixed-60 SR to **84.5%** and **84.0%**, widening the gaps to **15.22** and **15.77 points**. This shows distribution sensitivity and room for temporal reasoning. It does **not** demonstrate that a public-history policy can close that room: the single predeclared public adaptive rule performed worse.

## Design, provenance, and complete results

- New experimental version on dedicated branch/worktree `experiment-w` / `W_worktree`; benchmark base `7cd22a4`, frozen run source commit `2e66ec3faa0b780a918fa874a1ccf256d3d1e191`. The later historical baseline source is unavailable, so these are **not** an exact reproduction of the 2026-10 historical 500-household run.
- Predeclared [`experiment_w/FROZEN_PROTOCOL.md`](experiment_w/FROZEN_PROTOCOL.md); configs [`r0.toml`](configs/experiment_w/r0.toml), [`r1.toml`](configs/experiment_w/r1.toml), [`r2.toml`](configs/experiment_w/r2.toml). Resolved G-specific configs and all nine canonical SHAs are recorded in [`manifest.json`](outputs/experiment_w_v2/manifest.json). Fixed seeds **3000–3499**; 500 matched households for every regime × G × method; 14 days each, 7 passive + 7 intervention, 15-minute steps, same three-object household, legal actions, θ distribution, and `x0 = theta`.
- R0 copies the original temporal distribution. R1 broadens cooking/reading/tea pause draws to 15–180/15–240/15–180 minutes. R2 retains those broad draws and adds household-specific beta pause/abandonment probabilities by public workday/weekend. Scenario draws are identical across methods within each regime/G and identical across G except for the deadline field.
- Seven methods: true WHERE + immediate; fixed waits 30/60/90/120; existing privileged reactive release-aware logic (implemented incrementally and smoke-checked action-for-action); and a public-observation-gap 75th-percentile wait, with true WHERE shared across methods. WAIT time is anchored to the latest public resident HELD→resting put-down. SR is `HIT / fixed policy-independent REF`, including preempted and censored releases in REF.
- **All 63 SR/Mess/Access-Failure/Move rows:** [`RESULT_TABLES.md`](outputs/experiment_w_v2/RESULT_TABLES.md) and full-precision [`summary.csv`](outputs/experiment_w_v2/summary.csv). Every household and outcome class is in [`per_household.csv`](outputs/experiment_w_v2/per_household.csv); release-cause/lag classes are in [`release_outcomes.csv`](outputs/experiment_w_v2/release_outcomes.csv). No condition or seed was dropped.

### Main comparison, G = 60 minutes

| Regime | Immediate SR | Fixed 30 SR | Fixed 60 SR | Fixed 60 Mess / hh | Fixed 60 Access fail. / hh | Fixed 60 Moves / hh | Release-aware SR | PublicGap75 SR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| R0 | 79.0% | 86.7% | **94.1%** | 8.72 | 3.19 | 14.49 | 99.9% | 60.5% |
| R1 | 79.4% | 82.2% | **84.5%** | 8.32 | 5.79 | 17.05 | 99.7% | 22.9% |
| R2 | 78.1% | 81.2% | **84.0%** | 8.35 | 5.04 | 16.55 | 99.8% | 30.7% |

## Why 60 minutes works, and when it fails

`ProgramProvider` samples engaged segments, pause occurrence/duration, abandonment, and placements per session; its agenda serializes starts/resumptions with stochastic overlap. A normal `PUT keep=false` releases immediately and visibly. A paused `PUT keep=true` leaves the object **PARKED**; RESUME may pick it up later, while abandonment creates an `END in place` **silent release** with no new public put-down. Resident events happen before robot action at each decision. A move at `release + G` counts as a HIT because expiry runs after the robot phase; a resident pickup at that minute occurs first and censors it.

The fixed-60 policy acts at 60 minutes after the *public put-down*, not after the hidden release. At G=60 it hits almost every immediate release at the inclusive deadline. For a silent release within 60 minutes, it acts after release. If the pause lasts longer than 60 minutes, it tends to move a still-PARKED object before release; the eventual reference release is then PREEMPTED. These are the dominant remaining losses, not ordinary post-release expiry: fixed-60 recorded **zero MISS** in all three G=60 regimes.

| Timing diagnostic (500 households/regime) | R0 | R1 | R2 |
|---|---:|---:|---:|
| Reference releases, immediate / silent | 4,016 / 1,066 | 3,998 / 1,036 | 3,991 / 1,115 |
| Silent release ≤60 min after last put-down | 795 (74.6%) | 291 (28.1%) | 338 (30.3%) |
| Silent release >60 min | 271 (25.4%) | 745 (71.9%) | 777 (69.7%) |
| Realized PAUSE→RESUME/END median / p90 | 45 / 150 min | 105 / 195 min | 105 / 195 min |
| Fixed-60 silent HIT / silent PREEMPTED | 794 / 270 | 291 / 743 | 342 / 773 |

A few long-lag silent releases are still HITs; their individual action paths were not separately audited. Full distributions: [`scenario_timing.csv`](outputs/experiment_w_v2/scenario_timing.csv) and [`pause_duration_hist.csv`](outputs/experiment_w_v2/pause_duration_hist.csv).

## Deadline sensitivity, trade-off, and public evidence

| Regime | G=30 best fixed / gap to release-aware | G=60 best fixed / gap | G=120 best fixed / gap |
|---|---:|---:|---:|
| R0 | 30m: 86.7% / 13.26 pp | 60m: 94.1% / 5.86 pp | 120m: 95.8% / 4.11 pp |
| R1 | 30m: 82.2% / 17.52 pp | 60m: 84.5% / 15.22 pp | 120m: 89.4% / 10.31 pp |
| R2 | 30m: 81.2% / 18.61 pp | 60m: 84.0% / 15.77 pp | 120m: 89.3% / 10.46 pp |

Best fixed is descriptive selection from the **predeclared** 0/30/60/90/120 grid, not a tuned deployable policy. The release-aware reference is privileged and reactive, not future-optimal. Its SR remains ~99.7–99.9% across G. Fixed waits longer than G collapse because normal releases expire before action (for example R0 wait90 at G60: **13.6% SR**). Longer waits reduce access failures but increase mess and risk missing releases: in R0 at G60, moving from wait30 to wait60 changes Mess **4.22→8.72** object-h/hh, Access Failures **6.02→3.19**/hh, and SR **86.7→94.1%**. The full paired gap CIs are in [`paired_gap_ci.csv`](outputs/experiment_w_v2/paired_gap_ci.csv).

The predeclared `PublicGap75` rule uses only first-week public put-down→next-pickup gaps, object, and public day type for WHEN. It is a **negative result**, not evidence that all public adaptation fails: at G60, it chose waits >G on **47.4% / 80.4% / 71.9%** of its put-downs in R0/R1/R2, causing many immediate releases to MISS. Its choices are in [`adaptive_wait_hist.csv`](outputs/experiment_w_v2/adaptive_wait_hist.csv). An exploratory public-only diagnostic finds small predictive value in object/day type for next pickup within 120 minutes (Brier R2 **0.1696→0.1654** versus one global observation rate), but a shrunk household-specific estimate is worse (**0.1688**) than object/day type alone. These signals do not yet establish that hidden RELEASE status is inferable from public history; a better public policy is an open research question. See [`public_signal.csv`](outputs/experiment_w_v2/public_signal.csv).

## Presentation figures and validity limits

- [Figure 1 — SR versus fixed wait across regimes and deadlines](outputs/experiment_w_v2/figure_sr.svg); [Figure 2 — G60 Mess–Access trade-off](outputs/experiment_w_v2/figure_tradeoff.svg). Both are standalone vector SVG; their data are in [`figure_data.csv`](outputs/experiment_w_v2/figure_data.csv).
- The original `x0 = theta` shortcut remains, so all methods receive true WHERE and these results isolate timing. R1/R2 are predeclared synthetic stress regimes, not calibrated household populations. R2 varies household/context **probabilities** while broad durations are shared; it does not add a household-specific duration law. Do not interpret the privileged gap as publicly achievable.
- A first full output at `outputs/experiment_w_v1/` was **invalidated** because timers were mistakenly armed only after intervention began, contrary to the frozen protocol. The observation carryover fix is commit `2e66ec3`; all results and figures above are from the corrected **v2** 31,500-deployment run. The invalid output was retained unchanged and is excluded from scientific conclusions.

**For Greg and Tom:** present R0 as a benchmark where a fixed wait handles most timing cases by construction, with an explicit 5.86-point remaining gap. R1/R2 show that broad pauses make the gap larger, while the failed public adaptive rule leaves public solvability unresolved. The next scientific test is public-history distinguishability of PARKED versus RELEASED states, not another LLM ranking.

**Validation:** minimal smoke checks verified matched scenario draws across G and action-for-action equivalence of the incremental oracle to the canonical oracle; timeout inclusivity, pickup cancellation, and observation-week carryover were checked directly. The corrected run completed 500/500 seeds in all 63 conditions; 31,500 household rows, identical REF within each matched condition, primary CSV SHAs, and both SVG XML files were validated. No full test suite, model call, credential access, KinDER work, merge, or push was performed.
