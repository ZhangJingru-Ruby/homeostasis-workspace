# Notion source: "From Tidying to Helping" (Ruby, W07 write-up for Tom & Yixuan)
Provenance: https://app.notion.com/p/40a9edb557c88095bb5fdca44b353064 (public page, block version 1218), retrieved 2026-12-03 via Notion's public loadPageChunk API and converted to Markdown by Work (72 blocks, 0 missing). Content matches `weeks/W07_2026-11-09_from-tidying-to-helping/docs/2026-11-06_MEDOC.md` §1–5 and the 2026-11-09 slides. Equations are kept verbatim (LaTeX). This is the **design of record for Human Effort (ΔE_H) and Preference Burden (M_h)**; the canonical *evaluator* remains A4 (`weeks/W06_*/docs/A4_...Oct31.md`) until Ruby approves a replacement.

---
From Tidying to Helping
### Grounding Homeostasis in Human Consequences, Personal Preferences, and Robot Action
## 1. Motivation: from correct placements to helpful interventions
Correct placement does not guarantee helpful behavior. Previous Homeostasis settings might have the following drawbacks: 
1. the assumption that an object has one objectively best resting place
1. the interpretability of four tidiness-focused outcomes as user benefit, and
1. the small apparent effect of cheap pick-and-place tasks. 
We might lack the consideration of remembered locations, multimodal arrangements, future reach/search costs, and a compelling behavioral demonstration. 
Our shift is in the meaning of a good intervention under the premise of the WHEN/WHERE question. A household robot should be evaluated on
1. its impact on subsequent human activities and
1. how well it maintains that resident's acceptable arrangement.
  | HUMAN EFFORT (consequence) | PREFERENCE BURDEN (personalization) |
  | Did the intervention change what the human had to find, retrieve, move, or redo? | Did the environment remain in a configuration acceptable to this resident over time? |
  | Event-based, measured in human action time | State-over-time, measured in preference violation exposure |
## 2. Two human-centered outcomes
### A. Human effort: observed downstream work
Let $\pi$ be the robot's intervention policy and $\omega$ a matched exogenous human-task scenario. Sum nonoverlapping intervals of actual human searching, retrieving, manual clearing, and recovery actions:
$$ C_H(\pi;\omega)=\sum_k
\left(t_k^{\mathrm{find}}+t_k^{\mathrm{retrieve}}+
t_k^{\mathrm{clear}}+t_k^{\mathrm{recover}}\right).
\tag{1}
With a no-robot/no-intervention reference $\pi_0$, define equ 2. to measure the amount of human time saved.
$$ \Delta E_H(\pi)=
\mathbb E_\omega[C_H(\pi_0;\omega)-C_H(\pi;\omega)]
\tag{2}
### B. Preference: personalized arrangement burden
Define a household-specific arrangement disutility:
$$ D_h(X_t,c_t)\in[0,1],\\
D_h(X_t,c_t)=0\ \text{if the arrangement is acceptable}.
\tag{3}
Here $X_t$ is the joint object arrangement, $c_t$ is the relevant human-activity context, and $h$ indexes a household. The proposed time-averaged burden is
$$ M_h(\pi)=
\mathbb E_\omega\!\left[\frac1T
\int_0^T D_h(X_t^\pi,c_t)\,dt\right]
\tag{4}
This captures personal expectations even when no future retrieval is observed. 
Simple instantiation, compatible with multiple acceptable placements:
$$ D_h(X_t,c_t)=\frac{1}{|\mathcal O|}
\sum_{o\in\mathcal O}g_t(o)\,
\mathbf 1\!\left[\ell_t(o)\notin\Theta_h(o,c_t)\right].
\tag{5}
- $g_t(o)$ identifies whether a resting-arrangement expectation applies at that instant.
- $\Theta_h(o,c_t)$ may include several acceptable places, such as context-dependent. Setting $\Theta_h(o,c_t)=\theta_h(o)$ recovers the existing stationary acceptable-place set (subject to existing benchmark event semantics).
### C. Relationship and intervention choice
Report the two objectives directly:
$$ (\Delta E_H\uparrow,\quad M_h\downarrow)
\tag{6}
A move's joint meaning can be shown as a conceptual counterfactual benefit vector under matched future windows and specified continuation policies:
$$ \mathbf B_t(o,\ell\mid H_t)=
\mathbb E\!\left[
\begin{pmatrix}
C_H^{\mathrm{WAIT}}-C_H^{\mathrm{MOVE}(o,\ell)}\\
\mathcal M^{\mathrm{WAIT}}-\mathcal M^{\mathrm{MOVE}(o,\ell)}
\end{pmatrix}\Bigm|H_t\right].
\tag{7}
Here $\mathcal M$ is the realized preference burden over the same comparison horizon. $H_t$ contains legal public history.
  WHEN: Is acting now preferable to waiting, given uncertainty about resumed activity and possible new observations?
  WHERE: If acting, which physically feasible location is acceptable and useful to this resident?
  JOINT: The same move can be helpful after an activity ends and harmful during a pause; a convenient destination can still be personally undesirable.
Robot diagnostics (separate): task success, perception/pose errors, failed grasps, number of moves, interruption duration, and safety/proximity incidents. Human outcomes must be measured in the executed scene, not the intended TAMP plan.
## 3. The illustrative user case: interrupted cooking
Object: one box-like spice container. 
Places: counter (active preparation zone), nearby rack (accessible storage), cabinet (closed storage). 
Real task condition: a later kitchen task may require an explicitly specified portion of the limited preparation counter to be cleared.
  | Hidden at decision time | Robot can observe | Events | Time |
  | Household preference, future task needs | Pose, hand–object interactions, object location if camera-visible | Resident retrieves spice and cooks | 18:00 |
  | Paused vs finished intention | Put-down, human trajectory, history | Resident puts spice on counter, steps away | 18:05 |
  | Private release/intention label | Public camera frames/history $H_t$ | Robot decides WAIT / MOVE→rack / MOVE→cabinet | 18:06 |
  | This future was not revealed at 18:06 | Actual return, search/retrieval episodes | Resident returns and uses spice again | A: 18:10 |
  | This alternative future was not revealed at 18:06 | Actual manual clearance if necessary | Resident starts a task requiring clear counter space | B: 18:20 |
A and B are alternative future branches. If public histories are identical, no legal policy can distinguish them perfectly; public-history learnability is a separate empirical question.
  | Robot action | Future A: resumed use | Future B: counter must be cleared |
  | WAIT | Usually avoids unnecessary retrieval | May force human to move the spice |
  | MOVE → rack | May add retrieval | May save a human clearing action |
  | MOVE → cabinet | May add more retrieval/search | Frees space but may violate the resident's preferred location |
Personalization probe: Household A accepts the rack as resting placement; household B prefers the cabinet. Same physical effort can coincide with different $M_h$. 
TOO EARLY (resident retrieves unnecessarily); TOO LATE (resident clears manually); WRONG PLACE (space is cleared, preference burden increases). 
## 4. Engineering: a human must be in the observation loop
```
  PRIVATE HUMAN CONTROLLER         OBSERVABLE SHARED 3D WORLD
  goals / routines / preferences -> embodied human + objects + robot
              |                                 |
              |                                 v
              |                          wrist/base cameras
              |                                 |
              |                           scene estimator
              |                                 |
              |                             history H_t
              |                                 |
              |                      Homeostasis WAIT / MOVE(o,l)
              |                                 |
              |                       KinDER / SESAME TAMP
              |                                 |
              +-- human reacts <-------- executed world state
              |
  PRIVATE EVALUATOR: human work events, actual preferences,
  private intention, robot safety / execution logs
```
Human embodiment stages: H0 = visible human actor and verifiable movement/interaction traces; H1 = human actor actually retrieves, clears, uses, searches for, or corrects objects after robot interventions; H2 = richer shared-space collision, timing, contact and safety. H0-only screenshots do not validate human consequences.
Current E0-A evidence [static audit, not runtime]: The inspected KinDER/Shelf3D and PrplLab3D bilevel TAMP configurations exist; the external SESAME planner is fully observed/deterministic and consumes simulator-privileged object-centric state. The audited code contains no camera-to-planning pathway or household-resident preference model. Existing placement skills sample geometric offsets rather than learning a resident-specific semantic destination. The engineering gap is therefore meaningful; we have not executed a 3D rollout in this audit.
Alignment with Yixuan: (1) get a genuine simple Shelf3D/PrplLab3D TAMP execution receipt; (2) add visible human interactions and a strict public/private interface; (3) obtain camera-derived scene estimates, potentially through base rotation by \(\pi\) and TiPToP, then compare to privileged-state planning; (4) consider replacing the TAMP solver only if measured evidence shows a solver bottleneck. A successful pick/place does not prove Homeostasis has learned WHEN/WHERE.
## 5. Validation gates and discussion questions
1. Consequence validity: When paired human tasks are held fixed, do robot actions measurably change real resident action episodes? Are neutral and harmful cases included?
1. Preference validity: Can accepted arrangements be specified without a unique canonical shelf? Does the proposed burden measure agree with independent resident choices/corrections?
1. Information validity: Can public human behavior ever distinguish paused from finished activities and identify household-specific arrangements? No hidden ground-truth leakage.
1. Embodied validity: Can a visible actor and partial-view perception drive decisions and TAMP execution, including timing/failure effects?
For Tom & Yixuan: Is the two-outcome lens useful for a compelling future user study? What is the minimum physically consequential human behavior to render/simulate first? Should SESAME remain the goal-conditioned physical executor while Homeostasis carries the hidden-preference uncertainty?