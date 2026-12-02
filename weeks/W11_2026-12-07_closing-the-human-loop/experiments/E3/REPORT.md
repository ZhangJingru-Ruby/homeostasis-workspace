# E3 REPORT — intervention consequences (target) | 2026-12-02 08:15–08:25 EST | overnight delegation, $0, no new rollouts
Source: matched E0 runs (frozen `w11-e0-frozen = 14dd32f`): 176 Unaware + 41 Witnessed MoveAt(k) probes vs Never on identical intentions, plus contender runs × awareness (E0 T-awareness). Script `homeostasis w11-integration experiments/w11/e3/{e3_consequences.py, e3_viz.py}` → `e3_probe_deltas.json`, `viz/V-E3_one_action_two_outcomes.png`. Policy-level fronts: `experiments/E1/REPORT.md`.
**Question.** For the same physical MOVE, which human-effort components does the robot remove, which does it add, and what decides the sign?
## Results: mean change of ONE MOVE vs the matched WAIT run [verified]
| Hidden state at the MOVE tick | Awareness | n | Pareto class | Components that change (mean Δ) |
|---|---|---|---|---|
| RELEASED | unaware | 100 | trade-off 100 | transports −1, **search +1**, Mess −2.39; task trips 0, self-cleanup ticks 0 |
| RELEASED | witnessed | 24 | helpful 10, trade-off 14 | transports −1, search +0.58, trips −0.67, self-cleanup −0.83, Mess −2.5 (helpful iff the resident saw it) |
| PARKED, never resumed (silent release later) | unaware | 8 | trade-off 8 | as RELEASED: transports −1, search +1, Mess −3 |
| PARKED, will resume | unaware | 68 | harmful 68 | access failure +1, search +1, retrieval +1, trip +1, resumption delay +1, zone transitions +2 |
| PARKED, will resume | witnessed | 17 | harmful 17 | retrieval +1, trip +1; **no access failure, no search** |
## Findings
1. [verified, this benchmark] **Tidying without reducing burden.** An unaware resident still walks to clean up after a correct, well-timed MOVE. The robot removes the carry and adds a look, and the walk is unchanged. Mess goes down in 100/100 such probes; no effort component goes down except transports.
2. [verified] **Awareness changes consequences, not timing.** For the same MOVE, a witnessing resident skips the cleanup (helpful) or knows where to retrieve the object (no failure, no search).
3. [verified] **Harm requires a future resumption, not just a commitment.** MOVEs on PARKED objects that are never resumed (silent release) are not harmful.
4. Negative controls: S-Finish (no interrupted activity) has 0 harmful timings. Pause-away vs Away-Release has identical public histories before divergence, yet the same MOVE is harmful in one and a trade-off in the other: the consequence is decided by hidden state the robot cannot observe there (T-distinguish).
## Competing explanations / confounders
- The +1 search comes from the declared R1 rule (memory-first search, then habitual θ). A resident who checks θ first would show no search cost. The result is conditional on this model of human search.
- "Witnessed" = declared same-room visibility; "informed" = idealized messaging. Neither is a validated human model.
- Single object, deterministic durations, dev grid only (not population rates).
**Mentor Lens.** 1 **CONCERN** (one object, scripted R1–R4) · 2 **PASS** · 6 **PASS** (matched intentions, probe = labelled privileged diagnostic, unfavourable finding kept) · 7 **PASS** (the central "help vs disrupt" question) · 8 **PASS** ("a tidy the resident does not know about still costs them a look").
