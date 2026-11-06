# Activity Pool v1.5 benchmark

    DATASET_ACTIVITY_POOL_V1 -> canonical execution -> PrplLab3D grounding

Written by `scripts/run_activity_benchmark.py`. `benchmark.json` and
`benchmark.csv` beside this file are the machine-readable record of the
same run; all three are deterministic functions of the pool and seed 0.
The benchmark reads every transition off each record's own
`ActivityTemplate`; it restates no part of the pool.

## Headline

| metric | count | rate |
| --- | --- | --- |
| total records | 12 | |
| canonically executable | 12/12 | 100% |
| canonical deterministic replay | 12/12 | 100% |
| simulator-groundable | 10/12 | 83% |
| successfully grounded | 10/12 | 83% |
| simulator deterministic replay | 10/12 | 83% |

## Composition

| transition | records |
| --- | --- |
| `ON->ON` | 6 |
| `INSIDE->ON` | 3 |
| `ON->INSIDE` | 2 |
| `INSIDE->INSIDE` | 1 |

| source dataset | records |
| --- | --- |
| BEHAVIOR | 2 |
| HD_EPIC | 10 |

7 unique object types: `book`, `bowl`, `chicken_pack`, `chopping_board`, `food_container`, `mug`, `plate`

9 unique fixture types: `bed`, `bookshelf`, `counter`, `cupboard`, `desk`, `dishwasher`, `drawer`, `refrigerator`, `table`

Rendered with the fallback block rather than a type-specific body: `plate`. The placement is exactly as verified either way -- this is a fidelity caveat on the frames, not a coverage gap.

## Per-record results

| id | activity / step | canonical transition | source | canon | sim |
| --- | --- | --- | --- | --- | --- |
| H01 | `season_chicken` / `stage_book_on_counter` | `ON(book, bookshelf) -> ON(book, counter)` | HD_EPIC | PASS | PASS |
| H02 | `plate_and_clean_up` / `move_book_to_table` | `ON(book, counter) -> ON(book, table)` | HD_EPIC | PASS | PASS |
| H03 | `put_away_and_prepare_pizza_dough` / `move_plate_to_table` | `ON(plate, counter) -> ON(plate, table)` | HD_EPIC | PASS | PASS |
| H04 | `clear_table` / `clear_plate_to_counter` | `ON(plate, table) -> ON(plate, counter)` | HD_EPIC | PASS | PASS |
| B01 | `tidy_bedroom` / `move_book_to_table` | `ON(book, bed) -> ON(book, table)` | BEHAVIOR | PASS | n/a |
| B02 | `tidy_living_room` / `return_book_to_desk` | `ON(book, table) -> ON(book, desk)` | BEHAVIOR | PASS | n/a |
| H07 | `prepare_coffee` / `retrieve_mug` | `INSIDE(mug, cupboard) -> ON(mug, counter)` | HD_EPIC | PASS | PASS |
| H08 | `unload_dishwasher` / `store_mug` | `INSIDE(mug, dishwasher) -> INSIDE(mug, cupboard)` | HD_EPIC | PASS | PASS |
| H09 | `reload_dishwasher` / `load_bowl` | `ON(bowl, counter) -> INSIDE(bowl, dishwasher)` | HD_EPIC | PASS | PASS |
| H10 | `retrieve_ingredients` / `retrieve_chicken_pack` | `INSIDE(chicken_pack, refrigerator) -> ON(chicken_pack, counter)` | HD_EPIC | PASS | PASS |
| H11 | `retrieve_cooking_utensils` / `retrieve_chopping_board` | `INSIDE(chopping_board, drawer) -> ON(chopping_board, counter)` | HD_EPIC | PASS | PASS |
| H12 | `clear_and_store_food` / `store_food_container` | `ON(food_container, counter) -> INSIDE(food_container, refrigerator)` | HD_EPIC | PASS | PASS |

### Provenance

| id | evidence | source |
| --- | --- | --- |
| H01 | OBSERVED_TRANSITION | video P04-20240413-142619 |
| H02 | OBSERVED_TRANSITION | video P06-20240510-140459 |
| H03 | OBSERVED_TRANSITION | video P03-20240216-185832 |
| H04 | OBSERVED_TRANSITION | video P03-20240216-205923 |
| B01 | INIT_GOAL_PLACEMENT_FACTS | BDDL bddl3/bddl/activity_definitions/tidying_bedroom/problem0.bddl |
| B02 | INIT_GOAL_PLACEMENT_FACTS | BDDL bddl3/bddl/activity_definitions/tidying_living_room/problem0.bddl |
| H07 | OBSERVED_TRANSITION | video P01-20240202-110250 |
| H08 | OBSERVED_TRANSITION | video P07-20240529-102652 |
| H09 | OBSERVED_TRANSITION | video P07-20240529-102652 |
| H10 | OBSERVED_TRANSITION | video P09-20240621-093545 |
| H11 | OBSERVED_TRANSITION | video P09-20240621-093545 |
| H12 | OBSERVED_TRANSITION | video P01-20240203-161757 |

## Coverage by source dataset

Read with the notes below.

**BEHAVIOR** -- 2 records: 2/2 canonically executable (100%), 0/2 grounded in PrplLab3D (0%).

**HD_EPIC** -- 10 records: 10/10 canonically executable (100%), 10/10 grounded in PrplLab3D (100%).

## Unsupported records

| reason | records |
| --- | --- |
| `MISSING_FIXTURE_ASSET` | 2 |

| id | reason | detail |
| --- | --- | --- |
| B01 | `MISSING_FIXTURE_ASSET` | no ON geometry for source fixture category 'bed' |
| B02 | `MISSING_FIXTURE_ASSET` | no ON geometry for destination fixture category 'desk' |

## How to read these numbers

- These rates describe **this twelve-record pool**, not HD-EPIC or BEHAVIOR. The pool was assembled record by record from tracks and BDDL problems that could be normalized into one canonical placement move; it is not a random sample of either dataset, so nothing here estimates how often a household does any of this.
- `canonical executable` means the template bound, compiled, applied and confirmed its destination in a minimal symbolic world. It says nothing about whether the modelled step is a faithful reading of the source video or problem file; that question lives in each record's provenance.
- `simulator groundable` is a property of the **PrplLab3D scene**, not of the record. A record is ungroundable when the scene has no geometry for a fixture category, which is a missing asset and never a semantic failure.
- Every pool record is deterministic (`DONE`, p=1.0) by configuration, so a 100% replay rate confirms plumbing, not a modelled household statistic.

## Findings

**1. How many dataset-backed activities are canonically executable?** 12 of 12 (100%). Every record binds its roles, compiles one `MoveEvent`, applies it without mutating the input state, confirms the destination placement, and replays identically from the same seed. The canonical layer is not the bottleneck.

**2. How many are currently simulator-groundable?** 10 of 12 have scene geometry (83%), and 10 of those ground and verify successfully (83% of the pool): the object rests on or sits fully within its fixture, intersects nothing, and lands in the same pose on a second grounder.

**3. What are the main remaining blockers?** Missing fixture geometry, and nothing else: no ON geometry for destination fixture category 'desk'; no ON geometry for source fixture category 'bed'. These are BEHAVIOR bedroom/living-room fixtures that the PrplLab3D kitchen scene does not contain. No record failed for a semantic reason, and no supported record failed to ground.

**4. Does `INSIDE` materially improve coverage compared with ON-only C1?** Yes. `INSIDE` carries 6 of the pool's 12 records, and 6 of them ground successfully; the ON-only subset contributes 4 grounded records out of 6. Without `INSIDE`, storage is invisible: retrieving a mug, loading a dishwasher and putting food away all collapse into `ON`, which is the wrong fact about the household. The gain is in *expressible household structure*, not only in the count -- and note that the ungrounded records are ON-only ones, so `INSIDE` cost no coverage either.

**5. What should the next research step be?** The canonical layer is saturated at this size and the scene is the binding constraint, so the next step is not more relations. Two candidates, in order: (a) the world -> `Observation` projector, which is what turns this generative process into something the preference branch can learn from and is still the one undesigned boundary in `docs/activity_world_v0.md`; (b) multi-object and multi-step records, since every V1.5 record is a single one-object move and the one-slot interiors have never been asked to hold two things at once. Neither needs a new relation.
