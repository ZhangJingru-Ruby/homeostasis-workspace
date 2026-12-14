# W12 redesigned deck · Gate A · Narrative and selection
2026-12-14 · `ruby-research-slides` v0.3.1 · content contract: Ruby's redesign handoff, pasted in the Work chat on 2026-12-14 (Gates A–E pre-authorised) · original deck kept unchanged · status: **for Ruby's review**

## 1. Audience and what they know
- **Who will be there:** Tom and Yixuan. They know WHERE & WHEN (W07 MEDOC, F1) and the W11 system.
- **What they asked for:** Tom's Slack messages (12-09/10/11) asked for one concrete Type 1 or Type 2 claim, anchored in a paper line.
- **What they haven't seen:** our reading of Lines 1 and 3, and the three candidate ideas, each with **one** claim type and its main risk.

## 2. Narrative (fixed by Ruby)
**Structure:** Part 1 sets the common foundation (Patel & Chernova 2026). Parts 2–4 each follow **Overview → Existing Work → What We Do → Our Claim → Potential Risk**.
**Research program:** Household Homeostasis → human-consequence-aware intervention → information acquisition for better decisions.

| Part | Slides | Beat | Claim |
|---|---|---|---|
| — | 1 | cover | — |
| 1 Basic formulation | 2–3 | Patel's framework; Type 1 vs Type 2 | — |
| 2 Idea 1 | 4–8 | persistent household-state maintenance | **Type 2** (operational problem class: M_h + ΔE_H under hidden activity) ★ |
| 3 Idea 2 | 9–14 | encounter-conditioned human consequences (2 Existing Work slides) | **Type 1** (encounter-grounded cost prediction vs Patel's LLM/scripted users, GAP) ★ |
| 4 Idea 3 | 15–19 | one information-acquisition system (OBSERVE / LOOK / ASK) | **Type 2** (costly multimodal acquisition under partial observability) ★ |
| close | 20 | next week + invite feedback | — |

## 3. Leave with
1. Each idea is one claim: Idea 1 is Type 2, Idea 2 is Type 1, Idea 3 is Type 2. Each is defined against a named piece of existing work.
2. Each idea has a named risk and a discriminating test. The biggest risks:
   - Idea 1: an adapted GAP may close the gap.
   - Idea 2: Patel's scripted user and Kolb et al. 2026 are prior art.
   - Idea 3: decision-aware sensing is prior art.
3. Nothing has been tested. All seconds in W11 were simulated.

## 4. Ask
Close by inviting Tom and Yixuan's feedback. The implicit question: which idea gives the strongest, most testable contribution?

## 5. Budget
- **Slides:** 20 main slides (Ruby's target), 0 build states, 0 backup, about 15–20 minutes.
- **Messages:** 19 (cover excluded). This is within W09's 20-slide range.
- **Words:** at most about 35 visible words per slide, excluding the repeated Part titles.

## 6. Selection summary
- **Essential:** the 19 slide messages.
- **Visible evidence:** paper names and years only, with Tom's Lines 1–3 in bold.
- **Notes:** methods with section receipts; W07/F1/W11 grounding; risks; minimum experiments; falsifiers.
- **Omitted:**
  - From the old deck: slide 8 (now part of Idea 2's What We Do and Claim) and the two-claims slide (replaced by one claim per idea).
  - Liu et al. 2026; Lee et al. 2026 (dropped from visible Existing Work per Ruby's plan; kept in notes).
  - Courteous Anticipation (now only in next week's Line 2).
  - All W11 numbers. The VOI classics (Howard, Krause & Guestrin, Boutilier, Bajcsy) go to the notes only.
- Full table: `…-redesigned-selection.md`.

## 7. Choices made by default (flagged in the QA report)
1. **Part titles:** used verbatim, including "Household Homeo" and "…Human-cost-driven Proactive". Two-line wraps are fixed per Part.
2. **Small provenance tags** next to "What We Do": "(W07 formulation)" on slide 6, "(proposed)" on slides 12 and 17. Without them the heading reads as implemented.
3. **Slide 20:** pink title, declared as a "Framing" session with Part 1. This is the bookend that the previous instruction asked for.
4. **Slide 3:** a muted `# Δ: with robot − without robot` comment and a "Simplified from Patel & Chernova (2026)" label. Ruby's contract requires the no-robot difference to be explained.
