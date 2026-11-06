# Experiment W predeclared protocol (frozen before performance inspection)

Source: `origin/feat/pure-agent-step2` at `7cd22a4`; new Experiment W branch. This is a **new experimental version** because the later historical baseline source is unavailable. Three configs are `configs/experiment_w/r{0,1,2}.toml`; generator `ProgramProvider@1`, canonical engine semantics `1`.

- Seeds: 3000–3499 inclusive, 500 matched households for **every** regime and tidy deadline. Same seed and regime across methods. No tuning or dropping seeds after viewing performance.
- Deployment: 14 days, 7 days passive observation, 15-minute decision steps, 3 objects, same household layout, legal places, θ distribution, initial `x0 = theta`, resident access rules, and fixed-reference success-rate definition across all conditions.
- Deadline sensitivity: `G = 30, 60, 120` minutes, crossing each regime. Within a regime, scenario sampling uses the same benchmark id and RNG streams across G. The only G-dependent config field is `deployment.tidy_window_minutes`.
- R0: original `multi_v1_example` temporal parameters copied exactly, except unique benchmark id. R1: same probabilities and sessions, but cooking/reading/tea pause duration draws broadened to 1–12/1–16/1–12 steps. R2: R1 durations plus household-specific beta pause and abandonment probabilities by public workday/weekend context (values pinned in `r2.toml`). No parameters are adjusted after runs.

Methods, all with true θ destination (lexicographically first legal preferred place):

1. `WHERE-Immediate`, `WHERE-Wait30`, `WHERE-Wait60`, `WHERE-Wait90`, `WHERE-Wait120`: at a public resident put-down from HELD to a resting place outside θ, arm one timer per object. At every decision, if that object still rests outside θ and `minute >= putdown_minute + wait`, move it; a resident pickup cancels the timer. If several timers are due, select smallest due minute, then object id. A move consumes the timer. No hidden status is used.
2. `WHERE-ReleaseOracle`: the existing `PrivilegedReactiveOracle`, which moves only currently RELEASED objects outside θ, prioritizing the earliest open deadline. It knows current private status but not future intentions. It is a reactive reference, not a future-aware optimum.
3. `WHERE-PublicGap75`: a minimal public-history timing rule. During the 7 observation days, collect for each object the gap from resident put-down to next resident pickup, using only public placement changes and the public day type at put-down. Retain gaps ≤180 minutes. At intervention, if a matching object/day-type cell has ≥2 gaps, wait its nearest-grid 75th percentile; else if the object has ≥2 gaps across day types, use that 75th percentile; otherwise wait 60 minutes. Clip chosen wait to 30–120 minutes. This choice freezes at intervention start. The θ destination is privileged just as in every compared method; the timing estimate uses no status or release labels.

Primary metric: pooled `HIT / fixed REF` where REF is the policy-independent set from `release_refs(scenario)`. Also report mean mess object-hours, access failures, and robot moves per household. Report every regime × G × method. Pair methods by household seed. No exclusion for unfavorable runs; failures halt rather than silently reduce n.

Timing explanation: record all intervention reference releases, their cause (`put_release`/`end_in_place`), time since last resident put-down, and pause-to-next-access gaps in the same frozen scenarios. Record method-level HIT, PREEMPTED, MISS, CENSORED, TRUNCATED, and robot-origin suppression from the canonical evaluator. A public-context coverage table will show how often `WHERE-PublicGap75` had enough history to use a nonfallback wait.

Figures: vector SVG for pooled fixed-reference SR versus wait by regime and G; vector SVG for mess versus access failures at G=60. Source data CSVs and SHA manifest are required outputs. No full traces or model calls.

Interpretation rules: name the best fixed wait separately for each regime and G from the **predeclared** grid; this is descriptive post-hoc selection, not a tuned policy claim. Do not infer a general advantage from a single seed range or claim a privileged reactive reference is an optimum. Negative and tied results remain in the tables.
