# 2026-12-14 · W12 intake: W11 meeting feedback + Tom's Slack redirect
**Goal:** `/start`; read the W11 meeting transcript (2026-12-07) and Tom's Slack (12-09/10/11); rewrite STATE; write the W12 README.
**Method:** Sonnet subagents read both sources (CLAUDE.md transcript/chat policy). Key Slack quotes were verified by grep against `meetings/Tom_Suggestion_in_Slack.md`. Transcript speakers are inferred (1 = Ruby, 2 = Tom, 3 = Yixuan) [interpretation].
**Discussed (facts from the sources):**
- W11 meeting, Tom: object-search framing ("a theory of the object search that the human is running in their minds"; papers promised); limit scope; commit to science or engineering; the hypothesis must be falsifiable and "genuinely unclear"; nudged toward engineering.
- W11 meeting, Yixuan: sim-only engineering "not that exciting"; while remote, find a falsifiable hypothesis; "active perception plus object search"; one realistic sim scenario.
- W11 meeting, Ruby: proposed narrowing scope; committed to "dig deeper into simulation" (Tom: "sounds good"). The 3-6B decisions and the learner study / dep-v1 were not discussed.
- Slack 12-09: "shift into science mode" because a systems contribution is "very difficult" remotely. Pick one paper line (L1 Patel & Chernova, L2 Stein anticipatory planning, L3 when-to-act 2026) and make a type (1) or type (2) claim. Seed claims: (a) variable recovery cost, (b) user search cost, (c) human as the other agent, plus book-vs-mug and the no-interruption constraint. "Don't try to pursue all of these."
- Slack 12-10: the direction is "engineering science", not "science". Slack 12-11 (group post): "start in the real world"; a real multi-day put-away dataset would be "extremely valuable".
- Critical notes [hypothesis, papers not read]: (1) novelty risk vs 2609.28910 (closed-loop reacting simulated human + user effort); (2) circularity of (a)/(b) under an authored resident model; (3) W11 assets map onto the seeds (+15.8 s future A vs B; missing-object reaction), all unreviewed.
**Decided:** nothing by Ruby; no DECISIONS entry. [interpretation] The 12-09 Slack supersedes the 12-07 "deeper sim" commitment; recorded as PROPOSED pending Ruby.
**Produced:** `CONTEXT/STATE.md` (rewritten) · `weeks/W12_…/README.md` (new) · this note · `CONTEXT/TIMELINE.md` (W11 line + new W12 line) · W11 README Feedback line.
**Mentor Lens:** NA. No implementation or evidence change; failure-mode coverage NA.
**Caveats:** transcript object/sequence counts are garbled ("3–5", "5–7"), as are some names. The Slack file holds only Tom's messages; Ruby's 12-10 questions and any reply are not in the repo.
**Open / next:**
1. Confirm the W12 meeting (Mon 2026-12-14 ~22:30 CST, ASSUMED) and what Tom expects.
2. Reading plan: who reads; delegation needs Ruby's OK. Then reading cards + a delta table (seed × baseline paper × their assumption × our variation × falsifiable H × testable with W11 assets? × circularity risk).
3. Ruby picks ONE claim → reply to Tom (optionally contact Patel / Greg) → `/spec` the minimum informative experiment.
