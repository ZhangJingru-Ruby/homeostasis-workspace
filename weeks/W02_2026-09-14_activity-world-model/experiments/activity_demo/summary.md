# Activity-driven household demo -- seed 1

    ActivitySequence -> WorldState trajectory -> PrplLab3D grounding -> GIF

Written by `scripts/run_activity_demo.py`. `trajectory.json` beside this
file is the canonical machine-readable record of the same run; this is its
human-readable view. Both are deterministic functions of the seed.

## Entities

| id | semantic type | kind |
| --- | --- | --- |
| `shelf_01` | bookshelf | fixture |
| `table_01` | table | fixture |
| `counter_01` | counter | fixture |
| `book_01` | book | movable_object |
| `mug_01` | mug | movable_object |

## Initial world state

- `book_01 ON shelf_01`
- `mug_01 ON counter_01`

## Activity sequence

Performed in this order over the world the previous activity left.

| # | template | bindings | sampled outcome | p |
| --- | --- | --- | --- | --- |
| 1 | `read_book` | book=`book_01`, source=`shelf_01`, reading_surface=`table_01` | `LEAVE` | 0.70 |
| 2 | `coffee_break` | mug=`mug_01`, storage=`counter_01`, seat=`table_01` | `LEAVE` | 0.40 |
| 3 | `clear_table` | book=`book_01`, mug=`mug_01`, table=`table_01`, bookshelf=`shelf_01`, counter=`counter_01` | `DONE` | 1.00 |

The sampled outcome is one branch of a declared distribution, drawn from
the sequence's single seeded stream:

| template | outcome space |
| --- | --- |
| `read_book` | `LEAVE` p=0.70, `RETURN` p=0.30 |
| `coffee_break` | `RETURN` p=0.60, `LEAVE` p=0.40 |
| `clear_table` | `DONE` p=1.00 |

## Symbolic event trajectory

One row per `MoveEvent`, in order, with the world state it produced.
State 0 is the initial world.

| event | activity | move | world state after |
| --- | --- | --- | --- |
| -- | (initial) | -- | `book_01 ON shelf_01`, `mug_01 ON counter_01` |
| 0 | `read_book` | `book_01 ON table_01` | `book_01 ON table_01`, `mug_01 ON counter_01` |
| 1 | `coffee_break` | `mug_01 ON table_01` | `book_01 ON table_01`, `mug_01 ON table_01` |
| 2 | `clear_table` | `mug_01 ON counter_01` | `book_01 ON table_01`, `mug_01 ON counter_01` |
| 3 | `clear_table` | `book_01 ON shelf_01` | `book_01 ON shelf_01`, `mug_01 ON counter_01` |

## Final world state

- `book_01 ON shelf_01`
- `mug_01 ON counter_01`

## GIF storyboard

90 ms per frame. Moves are drawn as glides and holds as repeated
frames; neither is a state the world has.

| phase | shows | frames | seconds |
| --- | --- | --- | --- |
| INITIAL HOME STATE | Everything in its place | 30 | 2.7 |
| HUMAN ACTIVITY | Read book; Coffee break | 76 | 6.8 |
| RESIDUAL HOUSEHOLD STATE | Book and mug left out on the table | 34 | 3.1 |
| RESTORATION ACTIVITY | Clear table | 60 | 5.4 |
| RESTORED HOME STATE | Everything back in its place | 36 | 3.2 |
| **total** | | **236** | **21.2** |

## Supported semantics

- Persistent entity identity: an `EntityId` names one thing for the whole run.
- Two entity kinds: `MOVABLE_OBJECT` and `FIXTURE`.
- One placement relation, `ON`, and exactly one primary placement per movable.
- `WorldState` is purely symbolic -- entities plus `subject ON anchor` facts. No coordinates, regions, colours or simulator handles are world semantics.
- `MoveEvent` is instantaneous, and `WorldState + MoveEvent -> WorldState` is a pure transition that validates every world invariant.
- Activities are templates over semantic roles, with placement preconditions, an ordered deterministic process, and explicit stochastic outcome branches whose probabilities sum to one.
- The outcome branch is the residue: an activity may leave its object out or put it back, and that is the only place randomness enters.
- One seeded RNG stream per `ActivitySequence`, one draw per activity, so a run replays exactly from its seed.
- Ordering is load-bearing: each activity's preconditions are checked against the world the previous one left, so `clear_table` can only run on a mess.
- Grounding is one-way: `WorldState` -> PrplLab3D poses -> pixels, with no simulator readback. The GIF's glides and arcs are drawing conventions and are not states.

## Limitations and non-goals

- **No perception, no decision, no learning.** Nothing in this bundle observes the world, infers a preference, or plans an action. The residue here is generated ground truth, not something a model recognised.
- **No robot.** `clear_table` is a household activity performed by the household. It is not a robot policy, and not a preference-driven execution.
- No bridge to the preference branch: the world -> `Observation` projector is deferred, and `world`/`activities` are import-isolated from `simulation` and `evaluation` in both directions.
- No agent entity, no `HELD_BY`, no grasping; the lifted arc in the GIF is a drawing convention so a viewer can see which object moved.
- One relation only. `INSIDE` (containers) and non-move events (open/close, on/off) are named extension points, not implemented.
- No physics, liquids, deformables, cooking or consumption: a coffee break moves a mug and nothing else.
- Fixed roles rather than variadic ones -- `clear_table` clears one book and one mug; "everything on the table" is a V1 question.
- Three hand-written templates whose probabilities are demo defaults, not measured household statistics.
- Local backend assets: a textured book, a PyBullet mug mesh and open shelving. Mug collision uses a convex envelope; no liquid or grasp realism is claimed.
- No clock: a sequence is an ordered list of things that happened, with no days, times or contexts.
