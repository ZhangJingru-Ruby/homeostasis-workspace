# Homeostasis | Research evidence freeze (31 Oct 2026)

This package snapshots the **two primary experiments** and the **meeting-ready statements**. It is a **file-level evidence freeze**, not a Git tag, server backup, or claim that unprovided input artifacts are available.

## Decision

**Freeze now. No additional large-scale C-side experiment is required before the 2 November meetings.** Prioritize A5, slide creation, evidence checks, and speaking practice. Running a new Pure Agent dataset, adaptive learner, or full sequential deployment now would introduce a new benchmark version, new failure risks, and potentially unvalidated comparisons without resolving the most important missing question: how much **public** information is decision-relevant.

## Experiments in scope

### E1: Pure Agent snapshot diagnostic

- Protocol: **100 independent stratified single-case requests** with public-only history, using `gpt-6.1-sol`, medium reasoning. Plan SHA-256 **`461d7eec56238f329c173a6eb58e47a71eaa6065ea00fb2953bae60e06a70a70`**.
- Results: **98 valid**, **2 RateLimitError**; of 98 valid, **53 MOVE** and **45 WAIT**. Of MOVEs, **47 RELEASED/outside θ→θ**, **5 PARKED**, **1 RELEASED/outside θ→other**. Reported API usage cost **$1.3633**.
- Local available evidence: score, 100 private case-outcome rows, 21 selected rationale-review entries, independently authored A1 interpretation.
- **Missing** in available local backup: frozen `cases.jsonl`, canonical public history/request payloads, plan file, response cache/ledger, exact case source states. This precludes exact input leakage / paired silent-release equivalence check or replay from this snapshot. No claims of episode-level SR, Mess, access failures, or counterfactual causal consequences.
- Code provenance reported by C0-R: `homeostasis-at-home` local remote-tracking ref `origin/feat/pure-agent-step2`, commit `7cd22a4919bf1d6dd90558d15b81aff34e7e585e` (25 October). **Not reverified against that Git repo here**.

### E2: Experiment W (corrected v2 only)

- Offline experimental version: base `7cd22a4` and result source commit **`2e66ec3faa0b780a918fa874a1ccf256d3d1e191`** on `experiment-w`, per supplied report. The archive contains **report, protocol, 63-row tables, 31,500-row per-household CSV, and two SVGs**.
- 3 temporal regimes × 3 scoring windows G × 7 policies × 500 matched seed runs = **31,500 deployments**, not independent households. Seeds **3000–3499**. 14 days (7 observation + 7 intervention), one symbolic 3-object household structure. All policies share **true WHERE**; current `x0=θ` is intentionally held fixed here.
- G=60: **Wait60** SR **94.1 / 84.5 / 84.0%** in R0/R1/R2 vs **privileged release-aware** **99.9 / 99.7 / 99.8%**. Gaps **5.86 / 15.22 / 15.77 percentage points**.
- Mechanism: WAIT timer is anchored to public put-down. `Wait60` at G=60 has **zero ordinary MISS** in R0/R1/R2 but **270 / 743 / 773 PREEMPTED** reference releases. Silent releases >60 minutes after public put-down increase from **25.4%** to **71.9% / 69.7%**.
- Disruption persists even when SR is high. Wait60 average access failures **3.19 / 5.79 / 5.04 per household** across R0/R1/R2, with at least one such failure in **94.8 / 99.4 / 98.4%** of households during 7 intervention days. These are synthetic simulated access outcomes, not real-world incidences.
- `PublicGap75` underperformed fixed wait: SR at G=60 **60.4 / 22.9 / 30.7%** from 3072/5082, 1155/5034, 1570/5106. One weak rule's failure does **not** establish general lack of public historical signal.
- R1 broadens pause durations; R2 adds household- and public workday/weekend-dependent pause/abandonment **probabilities** with the same broad duration draws. No claim that R2 creates learnable household-specific duration patterns.
- Invalidated v1: observation-week timer carryover error. **Do not use v1 for scientific results.** Report states corrected v2 uses commit `2e66ec3`. The W full test suite was not run; targeted smoke/record consistency tests were reported.
- Missing from this package and not independently verified: nine resolved config canonical SHAs, exact `r0/r1/r2.toml` files, underlying W Python script, `summary.csv`, `release_outcomes.csv`, `public_signal.csv`, full original renderer environment. To claim full source-reproducible freeze, copy these from Claude's W_worktree later. Current freeze is complete for the two meeting evidence sets, **not** complete for exact rerun.

## C2 supporting context (NOT a third major experiment)

One-MOVE-per-step produces occasional order-sensitive HIT/MISS cases in a small retained archive. On 79 saved NoOp traces the fixed-trace slot matching found no shortage, but this is **not** a proof of globally optimal schedule or nonexistence of capacity challenges. Do not make C2 a main Greg slide.

## Data integrity and disclosure

- `presentation/NOV2_SLIDE_CONTENT_FROZEN.md` is clean, safe to copy into slides.
- `sources/pure_agent_RESTRICTED/` includes hidden benchmark labels. **Do not feed those files into the Agent, publish as unblinded benchmark inputs, or include them in public slides.**
- `sources/experiment_w/` holds supplied corrected-v2 data and graphics.
- `SHA256SUMS.txt` hashes every included evidence file (excluding itself and the manifest); `EVIDENCE_MANIFEST.json` records file metadata and experiment scope. They allow local bitwise integrity verification.
- Source evidence was copied, not altered. Original files under `/mnt/data` remain unchanged.

## Freeze policy

The numbers and caveats are frozen **for Nov 2 presentation**. Any later result that contradicts them should be shown as a separately dated amendment, rather than silently rewriting this snapshot. Do not mistake this package for preserving missing Git objects or remote server outputs.
