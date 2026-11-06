# Homeostasis 6.0 → 6.2 — Implementation & QA summary

## Versions (none overwrite each other; original template untouched, md5 verified)
| File | Contents |
|---|---|
| `Slides02-05_Deliverables/20261102 - Homeostasis 6.0 - Slides02-05.pptx` | Title + new 02–05 |
| `Slides06-09_Deliverables/20261102 - Homeostasis 6.1 - ZJR.pptx` | + new 06–09 |
| `Slides10-13_Deliverables/20261102 - Homeostasis 6.2 - ZJR.pptx` | **Final deck**: + new 10–13 |

## Final slide order (6.2)
1 Title · 2 One Book, Two Questions · 3 Learning WHERE, Deciding WHEN · 4 From Formulation to an Executable Household · 5 When Tidying Interrupts an Activity · 6 Tidying Success ≠ Household Benefit · 7 Two Questions, Two Different Challenges · 8 A Plausible Action Is Not Necessarily a Good Decision · 9 One Challenge. One Benchmark. Many Perspectives. · 10 Three Research Threads, One Household Decision · 11 Two Possible Paths Toward a Solution · 12 Three Experiments That Would Change Our Minds · **13 Where Should We Focus Next? (closing)**

Hidden backup slides after 13 (not shown in slideshow, kept so no original content is lost): 14 original "Discussion", 15 original "What's next?", 16–17 original full-image "Baseline Evaluation" charts.

## Changes vs. the original template
- Original slide 2 (toy world → configurable household) and slide 3 (KinDER GIF) were **superseded** by new 04 and 05 and removed. Their content is carried over: the counts 3 objects / 5 placements / 1 layout / 500 scenarios and the same GIF.
- Original Baseline Evaluation, Discussion, and What's-next slides: kept, but moved after 13 and hidden.
- Title-bar colors follow the template's section colors: green (02–05, Our Idea / Progress), blue (06–09, Baselines), yellow (10–13, Discussion).

## Sources used
- `Slides Material/book on table.png` (slide 2) and `A Tidy Move Can Interrupt an Unfinished Activity.gif` (slide 5; byte-identical to the GIF already in the template).
- Numbers: the template's baseline figures and `Homeostasis_Nov2_Slide_Claims_FROZEN.md`. For Pure Agent, `Agent Result/case_outcomes_PRIVATE.jsonl` recounted: 98 valid, 53 MOVE, 47 RELEASED→θ; case c9b21353b15 = MOVE(book→bookshelf), focus object mug, cell "deadline in 1 step".
- Citations on slide 10: author/venue details come from `Homeostasis_Greg_Slides10-13_Final_Strategy_Brief.md` and are not independently re-verified.

## Typography
- Titles: Times New Roman. Body: **Consolas** (JetBrains Mono not installed; Consolas is the first fallback and ships with PowerPoint). No other fonts are referenced.

## Editability
- All diagrams, numbers, bars, arrows, and labels are native shapes, connectors, or text boxes. The only pictures are the book photo and the GIF.

## QA performed
- Every new slide was rendered through **Microsoft PowerPoint itself** (AppleScript → PDF → Ghostscript PNG), inspected, and iterated (overflow, wrapping, and arrow fixes).
- Slides 02–09 in 6.2 render pixel-identical to their prior renders.
- Package zip integrity check passes, and PowerPoint opens the deck without repair.

## Known limitations
- **GIF playback in slideshow was not verified.** The GIF is embedded with all 21 frames intact, and PowerPoint normally animates GIFs in slideshow. My screen-capture attempt failed because the screen-recording permission is unavailable. Please check slide 5 in slideshow mode once.
- In the slide 5 annotations, stage times (20:45 / 23:00) and places (bookshelf → kitchen counter; preferred = desk) are taken from the GIF's own panels. The GIF's later 00:30 move to the desk is mentioned only in the notes.
- Slide 7's +5.5 pp label is 99.9 − 94.4 computed from the frozen numbers. It is labelled as a diagnostic comparison against a privileged reference.
