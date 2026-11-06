# Homeostasis at Home — Greg meeting | Slides 06–09

**Design freeze candidate: 2026-11-02.** Narrative principle: **One challenge, one benchmark, multiple perspectives and possible solutions.** This is a research-direction presentation, not a historical experiment log and not an LLM leaderboard.

## Four-slide arc

| Slide | Claim / title | Audience should infer | Bridge |
|---|---|---|---|
| 06 | **Tidying Success ≠ Household Benefit** | The testbed measures consequences of interventions, not simply relocations | If consequences matter, how much do WHERE and WHEN each change them? |
| 07 | **Two Questions, Two Different Challenges** | WHERE and WHEN are complementary; current controls identify limitations in the testbed and leave open learnability | Can a general-purpose decision-maker reason from public history? |
| 08 | **A Plausible Action Is Not Necessarily a Good Decision** | The agent probe is a *probe of the problem*, not an agent quality ranking; our one-step labels cannot establish downstream decision value | What conditions must a meaningful household intervention benchmark satisfy? |
| 09 | **One Challenge. One Benchmark. Many Perspectives.** | Meaningful uncertainty + decision-relevant evidence + consequential action are the three scientific requirements guiding next steps | Later: potential directions, related work, methodological challenges, open discussion |

General: recurring book/mug illustration, strong Times New Roman titles / JetBrains Mono labels, original deck color system; do not introduce unrelated-work claims on these slides. One visual question per slide. Avoid charts with incomparable metrics on shared axes. Main talk target ~4 min across four pages. Other details go to backup.

---

## Slide 06 — Tidying Success ≠ Household Benefit

**Purpose:** Establish why this is a decision problem and why the benchmark matters. Preserve WHERE/WHEN framing from Slides 02–05. It follows the KinDER pause → premature MOVE → access failure demonstration.

**Recommended visual structure**
- Upper left, a tiny book/object image or simple native icon already used in prior slides.
- Center: **two contrasted method cards**, not the eight-method/oracle leaderboard.
  - **NoOp** (never intervene): `0.0%` timely SR; `206.3` Mess (object-h/household); `0.00` access failures/household.
  - **Random on put-down** (react immediately to a public event): `50.2%` timely SR; `304.9` Mess; `25.85` access failures/household.
- Main takeaway in dominant font below the cards: **“More successful tidying can still make the household worse.”**
- Optional small bottom right continuation: `Frequency + 60-min wait: 68.8% SR · 105.7 Mess · 6.71 access failures/hh` (only if it does not clutter the page).

**Exact suggested on-slide text**
Title: `Tidying Success ≠ Household Benefit`
Subheading: `A move may fix an object's location while disrupting a resident's activity.`
Two card headers: `NO ACTION` / `REACTIVE TIDYING`
Footer: `Synthetic benchmark · 500 households · fixed-reference timely SR`

**Talk track (~45–55s)**
“After building the interaction loop, we asked a simple question: can our benchmark distinguish *helpful tidying* from *harmful interference*? If the robot never acts, it never disrupts the resident, but leaves many objects out of place. A naive robot that tidies on put-down reaches about fifty percent timely success, yet makes accumulated mess worse and generates many access failures. So the interesting question is not merely whether the robot moved something into a tidy-looking place, but whether that intervention helped the household over time.”

**Scientific boundary:** Mess and SR are different metrics; Random causing greater Mess than NoOp does not prove all reactive actions are bad. Access Failures are simulator outcome measures, not direct empirical annoyance ratings.

**Transition:** “That motivated us to separate two missing pieces in each intervention: WHERE the object should go, and WHEN it should be moved.”

---

## Slide 07 — Two Questions, Two Different Challenges

**Purpose:** Use the method controls to examine both WHERE and WHEN as distinct, complementary sources of uncertainty, while exposing two benchmark-validity issues without presenting a long W postmortem.

**Preferred layout: two symmetric diagnostic panels. Not a dense table.**

Left panel **WHERE | Learning a household's resting preference**
- Fixed timing = 60-min put-down timer.
- `Frequency + Wait60` **68.8%** timely SR → `True WHERE + Wait60` **94.4%** timely SR. Visual: two oversized numbers and horizontal change arrow `+25.6 pp` with small labels.
- One supporting cost at bottom: Mess `105.7 → 8.6` object-h/hh.
- Diagnosis, not a proven solution: **“Current example leaks preference: x₀ = θ.”**

Right panel **WHEN | Is the object still needed?**
- Fixed WHERE = privileged true preferred location.
- `True WHERE + Wait60` **94.4%** timely SR → `True WHERE + privileged RELEASE-aware` **99.9%** timely SR.
- Crucial supporting metric: **Access failures `3.31 → 0.00` /household**, because SR headroom alone hides intervention harm.
- Diagnosis: **“A fixed timer looks strong under the original timing distribution; can public history do better?”**

Bottom very thin evidence strip: `Experiment W (separate version): Wait60 94.1% (R0) → 84.5% / 84.0% (broader synthetic timing R1/R2). Privileged release-aware ≈ 100%; recoverability from public history unproven.` If too crowded, move the numbers into the speaking notes and keep `Temporal robustness is distribution-dependent.`

On-slide headline option: `WHERE and WHEN are both consequential, but not yet equally well tested.`

**Talk track (~65–75s)**
“We initially separated WHERE and WHEN with diagnostic controls. Holding the sixty-minute timing rule fixed, replacing a frequency-based placement estimate with the true household preference changed timely success from about sixty-nine to ninety-four percent, and sharply reduced mess. That tells us location errors matter in our benchmark, but also uncovered an initialization shortcut: the initial object placement equals the hidden preferred placement. Then, holding WHERE correct, a fixed wait was already near ninety-four percent, whereas our privileged release-aware policy was near one hundred. The important part is that the fixed wait still caused over three access failures per household. We investigated the surprisingly strong timer in a separate stress test: broader pause timing made it less reliable. That gives us a clear research challenge: how can both preferences and intervention timing be learned from *legitimate* household history, rather than being leaked or supplied by an oracle?”

**Scientific boundary:** The `+25.6 pp` is a specific frequency-vs-true-WHERE control, not a general upper bound for personalization. The `+5.5 pp` is a specific comparison to a privileged reactive method, **not** total value of timing or what a public learner can achieve. Historical baseline and Experiment W are separate seed/code versions.

**Transition:** “So what if we let a capable general-purpose agent make a decision directly from the legal public history, without providing these privileged labels?”

---

## Slide 08 — A Plausible Action Is Not Necessarily a Good Decision

**Purpose:** Turn Pure Agent into a **measurement probe of the formulation**. Separate validity of a single output, locally plausible placement, and downstream decision quality. Do NOT make this an LLM comparison or failure analysis.

**Visual: clean three-part reading order**
1. **What we tested** narrow top bar: `100 stratified single-decision snapshots · public household history only · WAIT / MOVE(object, place)`.
2. **What we observed** two secondary badges/counters, not a giant leaderboard:
   - `98 / 100 valid responses` (2 API rate-limit errors)
   - `47 / 53 MOVEs` were `RELEASED → actual preferred placement` by private offline classification.
3. **What we cannot conclude** visually dominant main area, a single real *diagnostic* case with multiple candidate actions:
   - case `c9b21353b15` (ID for notes only, not shown on slide). Agent chose `MOVE(book → bookshelf)` because the book had sat on the desk overnight; another `mug → cupboard` intervention was a plausible candidate, privately labelled with a deadline one step away.
   - Publicly displayed callout: `Agent action: MOVE(book → bookshelf)`; beside it: `Alternative: MOVE(mug → cupboard)`; below: `Which choice leads to better future household outcomes? UNKNOWN without counterfactual continuation.`
   - The hidden mug deadline was NOT supplied to the model. If mentioned aloud, explicitly say *researcher-only diagnostic label*, not an agent error.
   - Lower small secondary note: `Some PARKED-object MOVEs may attempt to restore a resident's remembered location; PARKED ≠ proven harm.`

**Core contrast (must be visually obvious)**
`Legal response` → `Plausible local tidy` → `Beneficial sequential intervention?` The first two have some observed evidence, the third has a big `?`.

**On-slide exact conclusion:** `Our current probe can label an action. It cannot yet establish the consequences of choosing it.`

**Talk track (~70–85s)**
“We then used a strong general-purpose model as a pure agent, giving it only legal public household histories. This was deliberately a hundred independent diagnostic decisions, not a full rollout. Ninety-eight responses were valid, and forty-seven of its fifty-three chosen moves targeted released objects at their actual preferred locations. So many local choices look plausible, which is useful. But then we asked: what exactly have we learned about the *problem*? Take one case: the agent tidied a book that had been left on a desk overnight, while a mug was another possible intervention. The model's choice was plausible, but our snapshot labels do not say whether it was better than moving the mug, or waiting. We would have to evaluate the actions under the same future resident intentions and compare downstream mess, access, and timing outcomes. This is the difference between recognizing a reasonable action and making a good long-term decision.”

**Optional backup (not main slide):** 5 diagnostic strata, 56/98 privileged reactive agreement (NOT accuracy), 5 PARKED MOVEs concentrated in robot-disturbed cases, silent-release paired-history caveat, deadline subgroup; these are nuanced and would crowd the introduction.

**Scientific boundary:** 98/100 is validity, not success; 47/53 is a descriptive classification among MOVEs, not household success; `x0=theta` may assist placement; focus-object is sampler metadata, not the optimal action; no forward outcome or actual regret measured; don't call the decision a mistake.

**Transition:** “Taken together, the baselines and agent probe have been more useful for sharpening the *scientific question* than for ranking the methods.”

---

## Slide 09 — One Challenge. One Benchmark. Many Perspectives.

**Purpose:** The synthesis/pivot, not another results slide. Avoid asserting solved novelty. Visually connect to the user's hand-drawn agenda branch leading to *Potential Directions* and *Challenges*.

**Above fold, one challenge:**
`When and where should a household robot intervene under hidden preferences and unfinished resident activities?`

**Middle: three equal scientific requirements, each with 1 line of observed evidence and 1 line open**
1. **Meaningful uncertainty**: Hidden resident commitments exist, but `x0=theta` exposes WHERE in the current example. Need preferences that are hidden but learnable.
2. **Decision-relevant evidence**: Public histories exist, but it remains unproven that they help infer release/resumption enough to improve the decision. We need partial, predictive cues, not oracle labels or pure randomness.
3. **Consequential actions**: The benchmark already measures mess/access harms and occasional order-sensitive choices; whether plausible alternatives diverge enough in long-term outcomes remains to be established. Need paired action-consequence tests.

**Bottom central payoff**
`ONE CHALLENGE` ↔ `ONE BENCHMARK` → `MULTIPLE PERSPECTIVES & POSSIBLE SOLUTIONS`
Small preview under it: `preference learning · temporal beliefs · consequence-aware planning` (candidate approaches, not confirmed contributions).

**Exact short spoken conclusion (~50–60s)**
“These experiments taught us something more useful than which baseline wins. We want one coherent challenge and one benchmark that lets us examine that challenge from different methodological perspectives. To do this convincingly, we think an intervention decision must meet three conditions: there is meaningful uncertainty about the household and resident; the observable history contains some decision-relevant information, without revealing the answer; and acting versus waiting has measurable, consequential effects. We have pieces of this already, but not all three are established equally well. That is why we see the project as a foundation for several possible research directions, rather than a single algorithm we have already chosen.”

**Transition:** “I'd love to connect those opportunities with existing research on personalized rearrangement, proactive assistance, and anticipatory planning, and then discuss where we should focus next.”

**Scientific boundary:** Three conditions are *our proposed benchmark-design criteria*, not a theorem or established novelty. Avoid claiming current testbed already perfectly satisfies all three; related work belongs to later part of deck.

---

## Optional single-slide backup for Experiment W

**Title:** `Why the fixed timer looked so strong`.
At `G=60` and known true WHERE:
- R0 Wait60 `94.1%` timely SR vs privileged `99.9%`.
- R1 / R2 Wait60 `84.5% / 84.0%` vs privileged `99.7% / 99.8%`.
- Silent release >60 minutes from putdown: `25.4% / 71.9% / 69.7%` across R0/R1/R2.
- Wait60 ordinary post-release MISS `0` in all three; loss predominantly `PREEMPTED` when it acts on PARKED objects before release. Different seeds/code from older historical baseline.
- PublicGap75 underperformed. Therefore no publicly achievable gain is established.

Do not put the 31,500 runs, 63 rows, entire waiting sweep, or three deadline plots into the Greg main deck. That belongs in technical backup for Tom/Yixuan or for a specific question.

## Frozen sources and non-negotiable data precautions

1. Historical corrected baseline (500 households, seeds 2000–2499; missing source commit locally): `fig1_overall_oracles(1).png` and existing A3/freeze analysis. Frequency60 68.8% SR, 105.7 Mess, 6.71 access failures; WHERE oracle+Wait60 94.4%, 8.6, 3.31; privileged release-aware 99.9%, 0.1, 0.00. Other two baselines NoOp 0/206.3/0.00 and Random 50.2/304.9/25.85.
2. Pure Agent stratified probe: `A1_PureAgent_meeting_evidence.md`, `case_outcomes_PRIVATE(1).jsonl` and `score(1).json`. 100 independent snapshots; 98 valid, 53 MOVE, 45 WAIT, 2 rate limit. Frozen public histories absent locally.
3. Experiment W corrected v2: `WHEN_SUFFICIENCY_REPORT.md`, `FROZEN_PROTOCOL.md`, `RESULT_TABLES.md`. 3 regimes, 3 G conditions, 7 policies, 500 matched seeds = 31,500 runs on repeated policy scenarios, **not** independent households; W R0 not an exact paired repeat of historical baseline.
4. C2: 79 surviving NoOp traces, evidence for occasional action-order sensitivity, no demonstrated common globally binding capacity bottleneck.

**Final presentation correctness checklist**
- Slide 06: Show multiple metrics rather than ranking methods on SR alone.
- Slide 07: Keep WHERE and WHEN parallel, distinguish privileged references and shortcut.
- Slide 08: Separate `valid`, `plausible`, and `good over time`; don't call the agent wrong based on a sampler focus or PARKED label.
- Slide 09: Make challenge + benchmark + methodological perspectives the center; three conditions as research requirements, not achieved milestones.
- All slides: Minimal copy, speaker notes contain qualifications; 16:9 native editable shapes and graphs; consistent with user template. No unrelated literature until the subsequent Potential Directions section.
