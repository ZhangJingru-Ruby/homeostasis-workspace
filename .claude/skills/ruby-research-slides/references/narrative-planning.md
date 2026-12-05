# Narrative planning and content selection (Gate A)

A deck is not a record of everything the researcher knows or did. The advisors have a fixed attention budget, so plan the story for the whole deck before planning any slide.

## 1. Answer eight questions first

Write the answers into `<stem>-narrative.md` before any storyboard row:

1. **Audience.** Who will be in the room (e.g., Tom and Yixuan: advisor and mentor, robotics TAMP experts, familiar with the project since W01)?
2. **What they already know.** Last meeting's deck and feedback, and the canonical formulation (`CONTEXT/STATE.md`).
3. **What they do not know yet.** What changed since the last meeting: new results, failures, decisions taken without them.
4. **What they should understand when the meeting ends.** At most three things, each one sentence.
5. **The most important scientific findings.** Rank them. A finding that changes the research direction outranks the engineering that produced it.
6. **What you want from them.** Decisions, feedback or approval, each phrased as a question they can answer in the meeting.
7. **Duration and context.** Speaking time before the discussion, and who else is presenting. Ask Ruby when unknown; the weekly meeting has no recorded default.
8. **Continuity.** Which visual from the last deck (map, kitchen, timeline) the opening and closing can reuse ([design language](design-language.md) principles 1 and 12).

When Ruby provides an agreed narrative, it is authoritative. Use her beats, order and emphasis. A generic structure must never replace it, and any proposed deviation is stated as a question at Gate A.

## 2. Narrative patterns (choose, do not impose)

| Pattern | Beats | Fits |
|---|---|---|
| Weekly progress | where we left off → what we built or investigated → what we found → what it means → where next | most weekly meetings (W09) |
| Question-led | open question → concrete example → why it is hard → evidence → decision needed | formulation weeks (W04, W07) |
| Decision-led | decision needed → options → evidence for each → recommendation | when the meeting must choose (W05 11) |
| Surprise-led | expected result → what happened → mechanism → consequence | a negative or unexpected result |

The beats of an agreed narrative become the manifest's `narrative.beats`. A beat is one bullet of the agreed narrative; acts are sections (numbered titles). Each beat gets one sentence and an attention budget, and the key findings are flagged.

## 3. Sort the material into five bins

A detailed content brief is a knowledge source, not a checklist. Put every item into exactly one bin. Write the full table into `<stem>-selection.md` (an appendix Ruby may skim), and put only its summary in `<stem>-narrative.md` (section 6):

| Bin | Goes to | Test |
|---|---|---|
| Essential main narrative | a main-deck message | Without it, the story or the requested decision fails |
| Supporting visible evidence | inside an essential message's slide (number, frame, plot) | It makes an essential message believable at a glance |
| Speaker notes | notes of the slide it supports | Needed to explain or defend the slide, not to see it |
| Backup | a backup slide after the main deck | A likely question needs a table or figure to answer |
| Omitted | nowhere (list it) | Nobody needs it in this meeting: implementation history, intermediate versions, tooling |

The omitted list is mandatory. It shows that leaving material out was a decision. Typical omissions: version histories, fixed bugs that do not change conclusions, every configuration of a sweep, file and function names, receipts. Keep a bug only if it changes a claim or is itself a finding.

## 4. Budget the presentation

1. **Message budget.** Count the substantive messages, meaning distinct things the audience should learn. W09 carried 14 messages on 20 slides; W07 13 on 14; W03 18 on 22. Derive the budget from the meeting time: about 1–2 minutes per message, and Ruby decides the time. Ruby's stated rule for progress decks (2026-12-04) is W09 density: about 20–25 slides and at most about 35 visible words per slide. Native schematic slides may carry 30–40 words of labels (2026-12-05).
2. **Slide count follows from messages.** Main slides = messages + Morph build states + cover + rare dividers; backup is counted separately. A slide that reuses an earlier drawing to say something new is a message slide, and Morph continuity is welcome there. A build state adds a step to the same message; a build that adds a second result is a message. Build states are cheap: they reveal one mechanism in steps. Repeated explanations, extra dividers and topics outside the narrative are not cheap.
3. **Section balance.** Give each beat an attention share that matches its rank. Supporting mechanisms ("what we built") must not take more space than the findings they support. In rejected W11 v1, the "built" beats took 20 of 46 main slides, and the key observation finding first appeared at 70 % of the deck.
4. **Placement.** Key findings appear within the first half to two thirds of the main deck, and the decisions requested come before the end of the speaking time. If Ruby's agreed narrative places a key finding later, the narrative wins (precedence 1): follow it and flag the placement at Gate A.
5. **Justify excess.** If the plan exceeds the reference range (W09: 20 slides, about 14 messages, about 300 native words), state why in one line per extra message. More slides are never an achievement in themselves.

There is no fixed slide limit. A 25-slide deck of sparse visual states can be right, and a 15-slide deck of paragraphs is wrong.

## 5. Omit before splitting

When a proposed slide carries too much, resolve it in this order and record which step was used:

1. Remove what does not support the slide's message.
2. Move explanation into the speaker notes.
3. Consolidate related content into one coherent visual (one kitchen drawing, not three boxes).
4. Move secondary technical evidence to backup.
5. Reveal progressively with Morph build states, if seeing it in steps helps understanding.
6. Add a slide only when a genuinely different communication objective remains.

## 6. Gate A deliverable (Ruby reviews before any storyboard)

`<stem>-narrative.md`, at most about one page:

- audience and what they know (2–3 lines)
- the narrative: beats in order, one sentence each, key findings marked
- the three things the audience should leave with
- questions for the advisors
- budget: messages, expected slides, speaking minutes; a justification if outside the reference range
- selection summary: the essential messages and the omitted list (the full bin table is in `<stem>-selection.md`)
- open choices for Ruby

The narrative block in the manifest (`narrative.beats`, `main_slide_budget`) mirrors this file. `audit_deck.py` checks slides against it later.
