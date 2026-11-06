# Speaker notes — Slides 02–05

Embedded as PowerPoint speaker notes in `20261102 - Homeostasis 6.2 - ZJR.pptx`; this file mirrors them.


## Slide 02 — One Book, Two Questions

One book, two questions.
- A resident has left a book on the desk. No one asks the robot to tidy. Should it act?
- Two separate questions. WHERE: where does this household want the book to rest - desk, bookshelf, somewhere else? That preference is household-specific and hidden.
- WHEN: is the resident done with it, or has reading only paused? That intention is also hidden.
- Knowing one does not answer the other. Together they decide the one thing the robot actually controls: WAIT, or MOVE(book, place).

**Transition: Next, we turn these two questions into a decision problem the robot can actually be evaluated on.**

## Slide 03 — Learning WHERE, Deciding WHEN

Learning WHERE, deciding WHEN.
- We formulate autonomous tidying as a sequential decision problem. There is no tidying request.
- Two things matter but are hidden: the household's resting preferences, theta_h(o), and the resident's unfinished activities and future object needs.
- The method never receives them. They only show up indirectly, through what the robot can observe.
- What the robot does get is the public history: object locations, where the resident is, time and visible interaction events, and its own previous actions.
- At every step the policy maps that history to an action: WAIT, or MOVE an object to a legal place.
- WHEN is a decision under uncertainty - we do not require an explicit 'activity finished' classifier.
- We evaluate outcomes as a vector, with no fixed weighting: timely tidying, accumulated mess, resident access failures, and robot moves.

**Transition: To study this, we need a household that actually runs - so we built one.**

## Slide 04 — From Formulation to an Executable Household

From formulation to an executable household.
- We implemented the formulation as a configurable household-dynamics testbed with a reproducible interaction loop.
- A scenario provider samples a household: hidden preferences, resident intentions, and initial conditions.
- A single canonical household engine turns resident events into state transitions.
- The method only sees the public observation, and returns WAIT or MOVE. That action changes the household state - and therefore what happens later, including whether the resident can find things.
- The key design rule: public history goes to the method; private ground truth - preferences, activity status, resident memory - is used only by the evaluator.
- We moved from a minimal toy world to a configurable multi-object household. The current evaluated example has three objects (book, mug, spatula), five legal placements, one shared physical layout, and 500 reproducible scenarios.

**Transition: Here is what that loop looks like when it goes wrong - replayed in a 3D KinDER scene.**

## Slide 05 — When Tidying Interrupts an Activity

When tidying interrupts an activity.
- This is a real trace from our testbed, replayed in KinDER PrplLab3D (Household 000, intervention phase, day 8).
- The policy is RandomOnPutdown, a simple public reactive baseline. This is not a Pure Agent result.
- (1) 20:45: the resident leaves the book on the bookshelf. Reading is paused, not finished.
- (2) In the same decision step, the robot moves the book to the kitchen counter.
- (3) 23:00: reading resumes. The resident reaches for the bookshelf, where they left it - the book is not there. The evaluator records an access failure.
- Note: the resident remembers 'bookshelf', but the household's preferred place is the desk. Later in the clip (00:30, reading paused again) the robot moves the book to the desk - the right place, but still while the activity is unfinished. Knowing WHERE does not settle WHEN.
- Scope: KinDER gives 3D scene grounding and symbolic trajectory replay with teleported states. We are not claiming physical manipulation or low-level motion execution.

**Transition: So tidying can actively hurt. Next: can tidying actually make the household worse, and by how much? - our baseline experiments.**
