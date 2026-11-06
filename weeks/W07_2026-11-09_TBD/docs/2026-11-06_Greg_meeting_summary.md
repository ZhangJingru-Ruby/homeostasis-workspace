# Greg Stein meeting — summary and implications for the new direction

**Source:** `weeks/W06_2026-11-02_collaboration-presentation/meeting/2026-11-02_meeting.txt` (1h05m). No name labels in the transcript; mapping inferred from content ("Ridwan is a student of mine", "This is Jingru"): **S1 = Greg, S2 = Ruby, S3 = Tom, S4 = Ridwan.** Timestamps are the transcript's own.

## 1. Who said what

**Greg** — dominated after 32:00.

- "distilling that down to like a single interpretable metric" (32:25). Precedent: 12 sequential tasks, "just cost" (33:xx) — yet "really struggled with... convincing a reviewer" (34:14).
- Book/nightstand: "I'm not sure that I disagree with ChatGPT on this" (35:45); wants "scenarios where the user is lazy and doing bad things and then your system is not lazy."
- "there is no single resting place for an object" — only "the cost of then doing that thing is less expensive" (38:19); common places persist because "we... won't know where they are" (38:43). Book: "my nightstand, but when the weather is nice... on the balcony" — "neither... are particularly wrong" (39:38–40:06).
- Knolling — architects "put all their tools in nice neat rows... to limit reach" (43:03); mise en place — "chopping all your vegetables before a busy shift starts" (43:07); "many communities have developed best practices about how to do exactly the thing you're trying to discover emergently" (43:57). His WIP system (44:32–48:13): preemptive water glasses, hand-washing vs. dishwasher.
- Pick-and-place is "really cheap"; "we were getting maybe 4 or 5%... improvement" (49:24); "viewers get upset" at 5% (50:44) — hence "object state and environment state."
- "you shouldn't think about households. You should think about like hospitals or restaurants" (56:14); cited an early female PhD whose work fed modern kitchen layouts (56:43). His gain: "15 and 25%... a very artificial metric as developed from an alien mind" (59:28).
- "this fits very well into the Phase 2 of our project" (01:02:47). "What do we think is the clearest succinct metric for success?" (01:02:57); "the philosophical questions... is the thing I still don't have a good answer to" (01:03:41).

**Ridwan**

- He and Sam are "thinking about a certain scenario that you actually described here" — mug vs. book (28:40).
- "how do you define intervention?... is it like preparing the home environment when it's idle" (28:40); "I'm confused like why it should know that when it's pretty good" (30:47).
- "preliminary results showed that being myopic is good" (01:01:10); wants "a combination of like both... the observation using the real agent and also the cost formulation" (01:02:11); narrow user stories, "rank our robots behavior according to them" (01:03:46).

**Tom**

- "where we're going to see massive gains is not in just time... but user satisfaction" (51:31); "is now the time where we should be thinking about doing something with real users?" (51:51), while "nervous about... scope creep" (52:xx).
- Stepping stones: web experiment with real users, no robot (54:46); or object traces in real homes, no robot (55:24) — answering "you only show a 5% gain and like a kind of made up metric" (59:13).
- "is there something from Jingru's presentation maybe that we can anchor on as like the primary thread" (01:00:01).

**Ruby** (presentation 09:54–28:01)

- Preferred place is not common-sense placement; "we should define the preferred place just on that nightstand" (36:51).
- Own idea: organization as flow — "you should waste no efforts to reach it"; scissors-in-drawer → robot observes reaching → relocates within reach (42:01–42:29).

## 2. Critiques / doubts raised

1. **Metric:** four metrics, no headline number (32:25).
2. **Premise:** "correct placement" is contestable — the remembered place may be right (35:45).
3. **Persuasion:** criticism lands on "your way of convincing a reviewer," not on machinery (34:14).
4. **No compelling scenario** — metrics "don't capture like an intuitive, compelling scenario" (35:45).
5. **No video, and none obvious** — "I still don't have in my mind what a video of the working thing is gonna look like" (40:15).
6. **Effect size:** ~4–5% for placement-only behavior (49:24–50:44).
7. **Definitions:** "intervention" under-specified — stop a task vs. prepare while idle (28:40).
8. **Unexplained** why GPT does well on *when* (30:47). **User studies** a trap unless done fully (52:59–53:29).

## 3. Concrete suggestions

**(a) Metric / evaluation** — one interpretable metric, rest as proxies (32:25); cumulative cost is "unassailable" (52:59); gains may show in satisfaction, not time (51:31); rank against elicited preferences (01:03:46).

**(b) Preference model** — cost/likelihood-based, not "user likes red books" (37:36–38:19); destinations multimodal (39:38); common places solve search and multi-agent coordination (38:43); reach/flow-based placement (42:01, 43:03); learn from observed reaching (42:29); move to object/environment *state* (50:44).

**(c) Scenarios / demos / video** — design the video *before* experiments (40:15); knolling and mise en place as vocabulary (43:03–43:57); demos: preemptive water glasses, hand-washing a few glasses instead of loading the dishwasher (46:06–50:44); multi-human task streams (45:00).

**(d) Data sources** — hospitals, restaurants, industrial rather than homes (56:14); food-service contacts and kitchen-design literature via Beth Phillips (56:43); construction scheduling as analogue (58:13); real-home object traces (Tom 55:24).

**(e) User studies** — all-or-nothing (52:59); half-measures just tell respondents "what the answer should be" (53:29); web experiment as intermediate (54:46); narrow scoped stories work as a ranking metric (01:03:46).

**(f) Logistics** — fits "Phase 2" (01:02:47); Beth Phillips as contact; Sam is interruption-focused with a myopic-beats-anticipatory prelim result (01:00:45, 01:01:10); Ridwan as integration partner (01:02:11). No commitments made.

## 4. Implications for the new direction

*(Realistic robot system; human-effort metric — retrievals, relocations, searches, walking — plus interruption cost; kitchen counter ↔ shelf/pantry.)*

**Supports it**

- Greg's stated blocker is *the metric*; a human-effort metric answers it directly. [stated: 01:02:57]
- A single scalar cost is his model of unassailable evaluation; human effort is such a cost. [stated: 33:xx, 52:59] That effort is the *right* cost is [interpretation].
- "No single resting place, only the cost of the next use" restates the effort objective; counter↔pantry with several valid destinations is multimodal, not ground-truth. [stated: 38:19, 39:38; equivalence interpretation]
- Kitchens are Greg's own example, and kitchen put-away is the household task closest to professional practice — most likely to have real data. [stated: 43:07, 56:14, 56:43; mapping interpretation]
- The laziness framing maps onto effort: the robot absorbs reach/search cost the user would pay. [stated: 35:45; mapping interpretation]

**Challenges it**

- **Effect size is not fixed by changing metrics.** Seconds saved per put-away may still be ~5%. Greg escaped via long-lived state; counter↔shelf has little. [stated: 49:24, 50:44; application interpretation]
- **No canonical correct place will be granted** — scoring against a designer-chosen target draws the nightstand objection; effort must come from revealed behavior. [stated: 35:45, 38:19]
- **The video problem is unsolved for Greg too** — diagnosis, no answer; the new direction inherits it. [stated: 40:15–41:56]
- **Overlap with Phase 2 / Ridwan + Sam**, which already covers preemption and object busyness. [stated: 01:02:47, 01:01:10]
- **A small-N study validating the effort metric reads as a half-measure**; prefer an instrumented objective measure. [stated: 52:59–53:29; recommendation interpretation]

**Open questions it must answer**

- Which single headline number — effort per day, minutes per event, effort per task? [stated: 01:02:57]
- Where does preference come from — observation, asking, or prior? [stated: 37:36–38:19; gap interpretation]
- How is interruption cost operationalized (time, self-report, re-work)? [interpretation]
- Does effort minimization destroy the coordination role of common places? [stated: 38:43]
- Is one counter↔pantry mapping multimodal enough, or does it read as one canonical place? [stated: 39:38; application interpretation]

## 5. Unresolved / ambiguous

- **No speaker labels**; S1–S4 mapping inferred — high confidence, not certain. **Whether the "when" problem survives** went unanswered.
- **Transcription errors:** "Nolan" (43:03) = knolling, described correctly right after; "Obama is getting at" (01:03:41) = Ridwan; "massive games" (51:31) = gains; "clauded/clotted up" (44:32, 47:11) = messy. **"Croc Thor scenarios"** (45:00) garbled, likely a benchmark name — do not cite.
- **Name variants:** Ridwan as Rebwan, Riwan, Redwan, Ruben, Riguan, maybe "Darren" (01:05:18); "Fred" (01:05:27) likely Greg.
- **Beth Phillips' affiliation** (56:43) — "postdoc with George Kanadaris and is now Professor Mason" garbled; unverified. **The unnamed early female PhD** — "I can't remember her name... I'll find her"; second-hand, not citable.
- **"15 and 25% improvements"** (59:28) — metric, baseline, task set unspecified. **"Phase 2"** — scope and deliverables never stated. **Sam's role** — only "my other PhD student".
- **Tom's anchoring question** (01:00:01) was never answered; closed with "we will continue the discussion" (01:05:09). No decision on real users vs. simulation, the metric, or collaboration.
