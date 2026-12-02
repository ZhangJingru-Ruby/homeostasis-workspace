# Multi-object semantics audit | E0 Phase 0, task 2 | 2026-12-01 (EST) | read-only; design only
Scope: `homeostasis @ w11-g1-frozen (d6c65dd)` `experiments/w11/g1/household/` (all paths below are relative to it). **S-Two-Object is NOT implemented under the E0 spec.** This audit is the precondition for a separate spec.

## 1. Single-active-object assumptions found [verified by reading code]
| # | Where | Assumption | Consequence with 2 active objects |
|---|---|---|---|
| 1 | `resident/behavior.py:39` `self.obj = rcfg["active_object"]` | one scripted object per episode | a second activity cannot exist |
| 2 | `resident/behavior.py:46–50` `phase`, `search_done`, `committed`, `released_at` are scalars | one commitment, one phase machine | per-object commitment and release cannot be represented |
| 3 | `resident/behavior.py:56–76` `_search_list` / `_search_intent` use `self.obj`; `search_done` (l.47) is one list | one search context | interleaved searches would share inspected lists |
| 4 | `evaluator.py:31–36` `o = self.beh.obj`; `released_off_theta` only for `o` | Mess analogue for the active object only | Mess of the second object is invisible |
| 5 | `evaluator.py:70–102` `consequences()` = first resident interaction with *the moved object* after the MOVE tick | one MOVE ↔ one later interaction, no intervening MOVE | consequences of MOVE 1 vs MOVE 2 on the same object, or a cross-object effect (resident searching for A because B moved), are misattributed |
| 6 | `policy.py:39,54` `c[0]` = first candidate in sorted id order | one candidate at a time | prioritisation is implicit in id order (lexical bias) |
| 7 | `resident/executor.py:17,67` one `holding` slot | the resident holds ≤ 1 object | acceptable as a declared constraint; must be stated |
| 8 | `resident/memory.py` keyed by object | per-object memory already present | OK |
| 9 | `evaluator.py:45–58` summary purposes are not keyed by object or activity | counts pooled | per-object and per-activity accounting is impossible |
| 10 | `configs/g1_v1.toml [resident] active_object = "cube1"` | config shape | the schema needs an `activities = [...]` list |

## 2. Required semantics before any S-Two-Object implementation (design)
1. **Per-object commitments.**
   - Each activity k has an id (`<obj>#<n>`, e.g. `cube1#2`), a claim set of objects, and per-claim status ENGAGED / PAUSED (A4 `ActivityState`, M:190).
   - Commitment is per (activity, object). PARKED = claimed by an unfinished activity (A4 M:256).
2. **Activity ids everywhere.** Every resident event carries `activity_id`. Every release carries `release_id = <intention or activity>:<obj>`. Every opportunity carries its `release_id`.
3. **Object-specific release and access events.** `put_release`, `put_keep`, `end_in_place` and `access(kind FRESH | RESUME | REACCESS)` are per object, matching A4. A silent release of A never changes B.
4. **Attribution of resident consequences to robot interventions.**
   - Use the A4 last-actor rule per object (E:126–139) plus an explicit causal link.
   - A resident consequence (access failure, search inspection, retrieval, relocation) on object o is attributed to the most recent robot MOVE of o that changed x(o) after the resident's last own placement of o and before the consequence. Otherwise it is resident-caused.
   - Cross-object effects (searching for A while B was moved) are logged as `cross_object` and never silently attributed.
   - Every attributed row stores (move_id, object, release_id / activity_id).
5. **Policy prioritisation** is explicit (a declared rule, or the policy's own choice) and never the id order.
6. **Evaluator.** Object-keyed counters and a per-activity ledger (A4 COUNTERS per object, E:55–76). Household effort components are keyed by (activity, object).
7. **Tests needed:** two objects with distinct commitments; silent release of one only; MOVE of A while B is parked (B's consequence must not be attributed to the MOVE of A); two MOVEs of the same object before a resident interaction; resident holding constraint.

## 3. What E0 does instead (inside its scope)
E0 uses **one active object per activity** and **at most 2 sequential activities** on the same object (H2/H3). The E0 evaluator is already object-keyed and activity-keyed (items 1–4, 6, restricted to sequential activities), so S-Two-Object can reuse it. Items 5 and 7 need the separate spec.
