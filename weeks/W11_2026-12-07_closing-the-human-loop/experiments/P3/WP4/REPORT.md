# P3 WP4 — Temporal evidence and measurement integrity (receipt)
2026-12-03 · app `w11-p3` @ `ad8149c` (+ L5 test, replay/horizon scripts in the next commit) · $0 · T1 symbolic + replay of saved public histories (no new rollouts except the horizon audit on the G4_v2 scenario set, dev seeds 100–119 **reused**) · no formulation change.

## 1. Audit findings on the frozen reference accumulator (`hh2/belief.py`, unchanged) [verified]
Hand-built public-observation sequences through the real `PublicHistory` (tests `tests/test_p3_intervals.py`):
| # | Defect | Hand case | Reference result | Correct (ledger v1) |
|---|---|---|---|---|
| L1 | robot censor during `pending` measured from the resident's return | park 60, back 600, MOVE 660 | elapsed 120 s | 600 s |
| L2 | presence without use restarts the interval | park 60, visit 300–360, use 960 | return gap 540 s | 900 s |
| L3 | unobserved disappearance → `no_return_by_end` | park 60, unseen from 300 | 1 negative | unresolved_unobserved |
| L4 | return gap ends at the resident's arrival, not the observed interaction | park 60, back 600, held 660 | 540 s | 600 s (lb 540) |
| L5 | pick-up seen in the same observation as the arrival is never a return | park 60, held at 600 | 1 negative | observed_return 540 s |
| — | censor elapsed measured at the next observation, not the MOVE | park 60, MOVE 300 | 300 s | 240 s |
| — | failed MOVE (object still on the workspace) counted as censor | MOVE `plan_completed`, placed False | censored | not censored; attempt logged |

**Effect on frozen evidence** (`g3v2_ledger_replay.json`, replay of the saved G3_v2 BeliefRef-observe2 public histories, read-only):
- robot-censored **counts** identical (8/12/9/4 per household);
- censor **elapsed** values differ: the reference is +60 s at almost every censor (next-observation timing). H_BB shows 2700 vs 1560 s (L2), and many ledger censors have elapsed 0 s, i.e. the MOVE happened at the observation that opened the interval (no WHEN information);
- H_AB: the reference's 2 `no_return_by_end` (book) are observed returns (L5; `held_inferred` at 780 s / 1500 s).

Interpretation: the reference `p_return` is biased toward "no return" when the resident picks an object up within one epoch of arriving. G3/G3_v2 claims (memory persistence, isolation, censor counts, WHERE evidence) are unaffected; the WHEN-count figures (fig6) should carry this note. CONCERN, not a blocker: correctable, and the accumulator was never a learner claim.

## 2. Temporal event contract (IntervalLedger v1, `hh2/intervals.py`)
- **Identity and timing:** interval id per (household, episode, object visit). Original start `start_obs`, with the parking time bounded in (`start_lb`, `start_obs`]. All observation times on the workspace are kept. Resident presence is logged per visit (arrive/leave) and never resolves or restarts the interval.
- **Resolution kinds:** `observed_return` · `observed_put_back` · `robot_censored` · `admin_censored_T` · `unresolved_unobserved` · `possible_event`.
  - Every resolution records `t_resolved` and `t_prev`, so the event time is interval-censored in (`t_prev`, `t_resolved`].
  - `elapsed_s` is measured from the original start, with lower bound `elapsed_lb_s`.
  - `robot_censored` uses the MOVE time. `confirmed` = the object was continuously observed on a covered workspace (declared coverage assumption). The record also carries `resident_present` and `t_observed_away`.
  - `admin_censored_T` is measured to the last confirming observation, with T recorded.
- **Information:** public observations and typed events only. The ledger runs beside the frozen accumulator and feeds no policy.
- **Replay:** `ledger_from_history` replays a saved history in the live order (MOVE events attached to the following observation). Its output equals the live ledger (test).

## 3. Post-MOVE observation [verified, code + test]
The `episode.py` docstring promised a post-MOVE observation; the loop never performed one (next observation = next epoch). The docstring has been corrected. `post_move_observation=True` is an opt-in, versioned mode (protocol `p2-v1+pmo`): one extra observation tagged `post_move` at the MOVE time, ingested by belief and ledger, with no extra policy decision. It changes the information budget, so it is never a default. Test: one `post_move` entry per MOVE, 0 history problems, censor seen away at the MOVE time.

## 4. Time-horizon accounting [verified]
Convention p2-v1 (unchanged, now documented):
- A resident action takes effect and is recorded at completion. C_H sums completed effort actions with t_end ≤ T. Effort intervals do not overlap (sequential resident; `overlap_s` reported).
- The robot MOVE is atomic in household time (duration recorded, not advanced).
- A decision at t = T is allowed but has no measured consequence.

`horizon_in_progress` (opt-in `horizon_audit=True`) reports the in-progress action at T and its uncharged elapsed effort. On the G4_v2 scenario set (80 matched scenarios × Never/Immediate/WaitK/OracleRelease/-capable), **0/400 episodes** have an action in progress at T, and the p2-v1 outputs are identical with the flag on (`horizon_audit_g4v2.json`). Proposed, not applied: p2-v1.1 would charge elapsed in-progress effort when scenarios approach T (relevant for WP5).

## 5. Tests
16 hand-computable tests (`tests/test_p3_intervals.py`): GO §6.5 cases 1–11, plus L5, live = replay, default outputs unchanged by ledger/audit, and the pmo versioned mode. Full suite 293/293 at `ad8149c` (+1 L5 test).

## 6. Proposed F1 clarification
`docs/2026-12-03_F1-clarification-proposal_censoring-evidence.md` is PROPOSED (Ruby decision). The approved F1 text is unchanged.

## Mentor Lens
- 2 Provenance — **PASS**: public-only inputs; evidence basis per kind.
- 4 Patch vs mechanism — **PASS**: a separate contract object. The reference is kept frozen, and its defects are documented rather than patched in place.
- 6 Causal validity — **PASS**: no formulation change; the frozen protocol is untouched.
- 1 General case — **CONCERN**: the coverage assumption behind `confirmed` is declared, not measured, for embodied observers. A within-epoch use-and-return is invisible by design.
- 8 One sentence: "an interval now remembers when the object was really parked, and 'we did not see it' is never recorded as 'the resident did not come back'."
