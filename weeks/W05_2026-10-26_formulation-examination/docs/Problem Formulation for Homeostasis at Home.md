# Problem Formulation for Homeostasis at Home

A robot lives in a home with one resident for a few days. Each object has a few places where *this* household wants it to rest. This is the household’s **preference**: a hidden set of acceptable resting places. The robot is not told these places. The resident takes objects out and uses them. Sometimes they put an object down for a short while and come back to it, and sometimes they are finished with it and simply leave it. The robot can see when an object is in the resident’s hands. It cannot see whether a book lying on the desk is still part of an unfinished activity. Every 15 minutes the robot either waits or moves one object. It should put away objects that the resident is finished with to the preferred place, but leave alone objects that the resident still means to come back to. 

## 1. Problem Setting

### a. Households.

A household is $h = (\mathcal{O}, \mathcal{L}, \mathcal{R}, \mathcal{Z}, \theta, B, \eta)$, drawn from a distribution $p(\mathcal{H})$:

- $\mathcal{O}$ is a finite set of objects. Each object has a name and a category (e.g. `book_1`, *book*).
- $\mathcal{L}$ is a finite set of fixture placements (e.g. `ON(desk)`, `INSIDE(cupboard)`). $\mathcal{L}(o) \subseteq \mathcal{L}$ are the legal resting placements for $o$.
- $\mathcal{R}$ is the room type (e.g. *kitchen*, *study*, *bedroom*).
- $\mathcal{Z}$ is a set of named **zones**, the places where a person can be within (e.g. *desk area*, *sofa*, *bed*, *kitchen counter, OUTSIDE*).
- $\theta(o) \subseteq \mathcal{L}(o)$, is the set of placements where the household wants $o$ to rest. This is the **preference**. It is the ground truth for “where $o$ belongs when nobody is using it.” It is defined by the resident’s judgement, not by where $o$ is most often seen.
- $B$ is the resident’s **activities**: a stochastic generator of daily activity schedules. It covers which activities happen and when, which objects each activity uses, where the resident puts them down, how often an activity is paused and resumed.
- *(Optional.)* $\eta \in \{\text{tolerant}, \text{sensitive}\}$ is the household’s tolerance for robot activity.

### b. State.

Time is discrete: $t = 0, \dots, T-1$ with $\Delta t = 15$ min. The state is $s_t = (h,\ c_t,\ x_t,\ p_t,\ z_t)$:

|  | Meaning | Changes over time? | Seen by robot? |
| --- | --- | --- | --- |
| $h$ | the household | no | partly |
| $c_t$ | clock and calendar context | yes | yes |
| $x_t$ | where every object is | yes | yes |
| $p_t$ | where the resident is | yes | yes |
| $z_t$ | the resident’s internal state | yes | no |
1. **Object locations** $x_t$**.**
$x_t(o) \in \mathcal{L}(o) \cup \{\texttt{HELD}\}$. $x_t(o) = \ell$ means $o$ is resting at placement $\ell$. $x_t(o) = \texttt{HELD}$ means $o$ is physically in the resident’s hands. Both are observable.
2. **Object status** $\sigma_t(o) \in \{\texttt{HELD}, \texttt{PARKED}, \texttt{RELEASED}\}$:
- `HELD`: in the resident’s hands. **Observable.**
- `PARKED`: resting somewhere, but still occupied by an activity in progress. **Hidden.**
- `RELEASED`: not occupied by any activity. **Hidden.**
1. **Clock and context** $c_t$ $= (d_t, w_t, m_t, \kappa_t)$: day index, weekday, minute of day, and day type $\kappa_t \in \{\text{workday}, \text{weekend}\}$.
2. **Resident location** $p_t$ $= (\text{zone}_t)$, with $\text{zone}_t \in \mathcal{Z}$. 
3. **Resident's internal state** $z_t=(\mathcal K_t,\varepsilon_t)$ captures unfinished activity commitments and the resident's expected object locations. Both are hidden from the robot.
    1. **Unfinished activities. Each activity** $k\in\mathcal K_t$ **is represented by** $k = (\alpha_k,t_k^{\mathrm{start}},s_k,O_k)$**,**  where:
        - $\alpha_k$: activity name (e.g., *reading*).
        - $t_k^{\mathrm{start}}$: activity start time.
        - $s_k\in\{\texttt{ENGAGED},\texttt{PAUSED}\}$: whether the resident is currently engaged in or temporarily away from the activity.
        - $O_k\subseteq\mathcal O$: objects still occupied by the activity.
    2. **Resident location memory** $\varepsilon_t(o)$ denotes where the resident expects to find object $o$. For a `PARKED` object, this is the expected location when resuming its activity. If a robot move is unobserved by the resident, $\varepsilon_t(o)$ does not change even though the physical location $x_t(o)$ does. It may be undefined for an object with no remembered location. 

### c. Robot actions.

$a_t \in \{\texttt{WAIT}\} \cup \{\texttt{MOVE}(o,\ell) : \ell \in \mathcal{L}(o)\}$. A `MOVE` of a `HELD` object, or to a placement outside $\mathcal{L}(o)$, is **invalid**. 

### d. Observations.

At each step the robot receives $y_t = (x_t,\; p_t,\; c_t,\; E_t,\; F_t)$:

- $x_t$:  object placements, including `HELD`.
- $p_t = \text{zone}_t$: which zone the resident is in.
- $c_t$: the clock and calendar context $(d_t, w_t, m_t, \kappa_t)$ defined above.
- $E_t$: timestamped placement-change events in $(t-1, t]$. Each event is (time, object, from, to, actor), where actor ∈ {resident, robot}.
- $F_t$: new feedback (see Appendix A).

**History.** The method sees the whole **history** $H_t = (y_0, a_0, y_1, a_1, \dots, y_t)$. The environment sends only what is new at each step, and the method keeps whatever it wants from the past.

### e. Deployment.

The robot gets the problem spec: objects with names and categories, fixtures with names, zones, $\mathcal{L}(o)$, $\Delta t$, $D$, $D_{\text{obs}}$. For days $1..D_{\text{obs}}$ (the observation phase) the robot’s action is forced to `WAIT`. For days $D_{\text{obs}}+1..D$ (the intervention phase) the robot picks $a_t$. The benchmark defaults are given in Appendix C.

1. **Accesses.** The resident reaches for an object in two situations:
- **Fresh access** $(o, \tau)$: when a new activity starts, the resident searches their remembered location $\varepsilon_\tau(o)$ (if defined) and the object's preferred placements $\theta(o)$. It succeeds if $x_\tau(o)$ is in either location set.
- **Resumption access** $(o, \tau)$: the resident returns to a paused activity and reaches for $o$ at the remembered location $\varepsilon_\tau(o)$. It succeeds if $x_\tau(o) = \varepsilon_\tau(o)$.

Recovery after a failed access and its feedback rule are specified in Appendix C.

1. **Failure modes**

|  | Failure mode | What the robot did wrong | Ground truth that detects it | Metric | Signal the robot can see |
| --- | --- | --- | --- | --- | --- |
| F1 | **Neglect** | left a `RELEASED` object out of $\theta$ | $\sigma_t(o) = \texttt{RELEASED}$, $x_t(o) \notin \theta(o)$ | $M_{\text{mess}}$ | corrections |
| F2 | **Disruption** | moved a `PARKED` object, and the resident came back for it | failed resumption access | $M_{\text{fail}}$ | complaint |
| F3 | **Misplacement** | moved an object to a place outside $\theta$ | $x_t(o) \notin \theta(o)$ afterwards; possibly a failed fresh access | $M_{\text{mess}}$, $M_{\text{fail}}$ | correction, complaint |
| F4 | **Over-intervention** | moves that were unnecessary (object already in $\theta$, moved back and forth) | none needed: every move counts | $M_{\text{move}}$ | none |
| F5 | **Invalid action** | tried to move a `HELD` object or to an illegal placement | action check | diagnostic only | `last_action_valid` |

## 2. Metrics and objective

**Objective.** Using only its observation history $H_t$, the robot must learn where objects belong and decide whether, when, and where to move them. The goal is to achieve high timely-tidying success while minimizing accumulated mess, resident access failures, and intervention effort. We evaluate these competing objectives jointly, without assuming a fixed weighted reward.

1. **Success Rate (SR ↑)**

$$
\mathrm{SR}=\frac{\text{Hits}}{\text{Hits}+\text{Misses}}
$$

The fraction of eligible tidy opportunities successfully completed within the tidy window (more details see Appendix B).
**Unit:** Percentage (%).

1. **Accumulated Mess (** $M_{\mathrm{mess}}$ **↓)**

The total time that `RELEASED` objects remain outside their preferred placements.
Each out-of-place object contributes its duration in hours. For example, two released objects left out of place for 30 minutes contribute one object-hour.
**Unit:** Object-hours.

1. **Access Failures (** $M_{\mathrm{fail}}$ **↓)**

The number of unsuccessful object accesses, including both fresh and resumption accesses, regardless of cause. This measures resident inconvenience; it does **not** imply that every failure was caused by the robot. Robot-induced failures may be reported separately using a matched no-robot comparison.
**Unit:** Count.

1. **Robot Moves (** $M_{\mathrm{move}}$ **↓)**

The total number of valid `MOVE` actions executed by the robot. Measures intervention effort, including both useful and unnecessary moves.
**Unit:** Count.

**Evaluation note.** Success Rate measures whether the robot tidies objects *in time*, while Accumulated Mess measures how long objects remain out of place. Access Failures capture resident inconvenience, and Robot Moves measure the amount of intervention required.

## 3. Baselines

| # | Baseline | Where? | When? | Expected to fail by |
| --- | --- | --- | --- | --- |
| B0 | **No-op** | — | never | F1 (all mess) |
| B1 | **Frequency, immediate** | each object’s most frequent resting placement seen during observation | as soon as an object is not held and not at that placement | F2 (grabs parked objects), some F3 |
| B2 | **Frequency + timeout** | as B1 | after the object is untouched for $k$ min | F1/F2 trade-off set by $k$; still F3 |
| B3 | **Oracle (privileged information** | a placement in $\theta(o)$ | only when $\sigma_t(o) = \texttt{RELEASED}$ | Knows true $\theta$ and $\sigma_t$, removing preference and status uncertainty.  |
- B0 → B1: what learning *where* buys.
- B1 → B2: what a crude notion of *when* buys.
- B2 → B3: the room left for a method that learns *where* and *when* to intervene.

## 4. Assumptions that make the problem solvable

These are requirements on $p(\mathcal{H})$. The benchmark generator must satisfy them.

- **A1 (Preferences leave evidence.)** The resident's natural object-placement behavior provides sufficient evidence to infer household-specific preferences over repeated observations.
- **A2 (Release leaves partial evidence.)** Whether an object is `PARKED` or `RELEASED` is partly predictable from history: time of day, how long the object has been untouched, the resident’s location, and which objects are used together.
- **A3 (Personalization matters.)** For some objects, $\theta_h(o)$ differs from the most common placement for that object category in $p(\mathcal{H})$. Otherwise a fixed household-independent convention would solve the preference part.
- **A4 (Exogenous, stationary resident.)** $B$ and $\theta$ do not change during a deployment and do not react to the robot.

## 5. Why this is hard: a motivating example

The tidy window is $G = 1$ hour. At 21:00 the resident puts `book_1` on the desk (its preferred place is the shelf) and walks out of the room. Here are two evenings:

```
				21:00              22:00                23:00

Evening A book→desk ── leaves the room ──── back at desk, reaches for book

(Tuesday) book PARKED until 23:00

Evening B book→desk ── leaves the room ──┬── goes to bed

(Saturday) book RELEASED at 21:00 → tidy opportunity: must be on the shelf by 22:00
```

Until 22:00 the robot sees exactly the same thing on both evenings: the book untouched on the desk, and the resident in the kitchen. Only the weekday differs.

| Policy | Evening A | Evening B |
| --- | --- | --- |
| Tidy right away (21:15) | ❌ access fails at 23:00 | ✅ hit  |
| Never tidy | ✅ access succeeds  | ❌ miss |
| Timeout: move after 45 min untouched | ❌ access fails | ✅ hit  |
| Timeout: move after 2.5 h untouched | ✅ access succeeds  | ❌ shelved at 23:30, a miss |
| Put it under the bed | ❌ access fails | ❌ miss, and the next reading session’s fresh access fails |
| Use history: “on weekday evenings this resident returns to reading after dinner; on Saturdays they don’t” | ✅  | ✅  |

The problem is therefore interesting exactly when:

- A paused object and a released object look alike when the decision is due.
- Some pauses last longer than the tidy window $G$, so no single timeout gets both rates close to 1.
- learning where an object goes matters as well as when to move it.

## 6. Out of scope (for now)

Continuous geometry, perception noise (including noisy or room-only resident location), multiple residents, preferences that depend on context or change over time, delayed or richer feedback, a resident who reacts to the robot, an `ASK` action and execution failures.

---

## Appendix A. **Feedback**

| Type | Trigger | Probability | Failure mode it signals | What it tells the robot |
| --- | --- | --- | --- | --- |
| CORRECTION | the resident sees a `RELEASED` object outside $\theta(o)$ | $p_{\text{corr}}$, at most once per out-of-place episode of $o$ | F1 (neglect), F3 (misplacement) | *where* $o$ belongs |
| COMPLAINT | an access to $o$ fails | $p_{\text{comp}}$ | F2 (disruption), F3 (a fresh access fails) | it should not have moved $o$, at least not then or not there |
| GOOD_JOB | the resident sees $o$ for the first time after a **useful** robot move of $o$ (§3), and $o$ is still there | $p_{\text{good}}$ | none: it signals a correct move | that move was right: $o$ was finished with, and the place is preferred |

Rules shared by all three:

- Feedback is immediate: it arrives in $F_t$ at the step its trigger happens.
- An out-of-place episode of $o$ starts when $o$ is `RELEASED` outside $\theta(o)$ and ends when it is back in $\theta(o)$ or picked up.

## **Appendix B. Tidy opportunities.**

A tidy opportunity begins when an object is `RELEASED` outside its preferred placements $\theta(o)$. Each opportunity has a tidy window of $G$ hours, starting when the object first becomes eligible for tidying. An opportunity has one of three outcomes:

- **Hit:** The robot returns the object to a preferred placement within $G$.
- **Miss:** The tidy window expires before the robot successfully puts the object away.
- **Censored:** The resident picks up the object before either outcome occurs. Censored opportunities are excluded from the success-rate calculation.

## Appendix C. Access and benchmark conventions

- **Recovery after failed access:** The resident searches for the object at its actual location and picks it up (`HELD`). A `COMPLAINT` is issued with probability $p_{\mathrm{comp}}$ (see Appendix A).
- **Default deployment length:** $D=20$ days, with $D_{\mathrm{obs}}=10$ observation days. These are benchmark settings rather than requirements of the problem itself.
- **Simplified location memory:** For a `PARKED` object, the resident's expected lookup location is $\varepsilon_t(o)$; an unobserved robot move does not update it. The benchmark does not separately model dissatisfaction when the resident knows an object has moved but still wants its previous working position preserved.

## Appendix D. Text-to-code litmus test

Following [Silver (2023)](https://lis.csail.mit.edu/whats-your-problem-an-oft-missing-section-in-ai-papers/), this sketch tests whether the formulation specifies **(1) a class of problems, (2) a method interface, and (3) an evaluation procedure**. 

### D.1. Problem: public interface and hidden household

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Literal, Sequence

Object = str
Place = str
Event = tuple[int, Object, str, str, str]    # time, object, from, to, actor
Feedback = tuple[str, Object, Place | None]  # kind, object, optional place

@dataclass(frozen=True)
class PublicSpec:
    objects: dict[Object, str]                # object -> category
    legal_places: dict[Object, tuple[Place, ...]]
    room: str
    zones: tuple[str, ...]
    days: int
    observation_days: int
    dt_minutes: int
    tidy_window_minutes: int                 # G

@dataclass(frozen=True)
class Observation:
    locations: dict[Object, str]              # placement or "HELD"
    resident_zone: str
    clock: tuple[int, str, int, str]           # day, weekday, minute, day type
    events: tuple[Event, ...]                 # changes since last step
    feedback: tuple[Feedback, ...]           # CORRECTION/COMPLAINT/GOOD_JOB

@dataclass(frozen=True)
class Action:
    kind: Literal["WAIT", "MOVE"]
    object: Object | None = None
    destination: Place | None = None

WAIT = Action("WAIT")

@dataclass(frozen=True)
class Metrics:
    success_rate: float | None                # hits / (hits + misses)
    mess_object_hours: float                  # RELEASED and outside theta
    access_failures: int                      # all failed fresh/resumption accesses
    robot_moves: int                          # executed valid moves

class Problem(ABC):
    @abstractmethod
    def reset(self, seed: int) -> tuple[PublicSpec, Observation]:
        """Sample a household h ~ p(H); return only public spec and y_0."""
        ...

    @abstractmethod
    def step(self, action: Action) -> Observation:
        """Advance one dt, apply a valid action, return the next observation."""
        ...

    @abstractmethod
    def evaluate(self) -> Metrics:
        """Score the intervention phase using private ground truth."""
        ...

# Private to Problem: theta, activity generator B, internal state
# (unfinished activities, location memory), and object status sigma.
# The Method never receives those hidden variables.
```

### D.2. Method: what any proposed solution must implement

```python
class Method(ABC):
    @abstractmethod
    def reset(self, spec: PublicSpec) -> None:
        """Receive known objects, legal placements, timing and G."""
        ...

    @abstractmethod
    def act(self, history: Sequence[Observation | Action]) -> Action:
        """Choose WAIT or a legal MOVE(o, place) from H_t alone."""
        ...

# No prescribed preference learner, activity predictor, or planner.
# The complete observation-phase history is available at first intervention.
```

### D.3. Run: observation, intervention, and evaluation

```python
def run(problem: Problem, method: Method, seed: int) -> Metrics:
    spec, y0 = problem.reset(seed)
    method.reset(spec)

    assert 1440 % spec.dt_minutes == 0
    steps_per_day = 1440 // spec.dt_minutes
    observation_steps = spec.observation_days * steps_per_day
    total_steps = spec.days * steps_per_day

    history: list[Observation | Action] = [y0]
    for t in range(total_steps):
        if t < observation_steps:
            action = WAIT                         # passive observation only
        else:
            action = method.act(tuple(history))   # H_t = (y0, a0, ..., yt)

        y_next = problem.step(action)              # validates MOVE, advances world
        history.extend((action, y_next))

    return problem.evaluate()  # SR, mess, access failures, moves
```