# Scientific visual grammar

Pick the visual by asking what relationship the audience must see: where, when, what changes, who knows what, or how much. A visual earns its place when it shows that relationship faster than a sentence could. Editable PowerPoint shapes are a technical property, not a quality guarantee: a grid of rectangles holding sentences is still a document.

Record the chosen mechanism in the manifest as `visual` (values in parentheses below).

## Choosing

| The audience must see… | Mechanism | Not |
|---|---|---|
| where things are, who goes where, what is reachable or visible | spatial (`spatial`) | boxes named after places |
| how a physical action unfolds (grasp, carry, place, occlude) | physical process (`physical`) | a flowchart of verbs |
| order, duration, gaps, what was observed when | temporal (`temporal`) | a bullet list of events |
| what stays the same and what changes between conditions | aligned comparison (`comparison`) | two unrelated diagrams |
| who knows what; which information reaches the planner | information flow (`flow`) | a generic architecture of equal boxes |
| how much, how different, how uncertain | quantitative (`quantitative`) | a results table on a main slide |
| the logic of a short program whose branch is the point | code (`code`) | code that only proves work was done |
| a mechanism too rich for one state | progressive Morph (`build`) | the same content spread over unrelated slides |
| that it really happened | experimental demonstration (`demo`) | a redrawn cartoon of a result |
| one result that answers the section's question | big number (`number`) | a number buried in a sentence |
| a question or a claim with nothing to draw | statement (`statement`) | a sentence wrapped in boxes and icons |

## Spatial mechanisms (`spatial`)

- **When:** placement, search, reachability, visibility, workspace scope, robot–human proximity.
- **Communicates:** the geometry that causes the outcome. "She looks at the habitual place first" becomes a path that visits the empty habitual spot before reaching the object.
- **Effective:** one schematic of the real layout (top-down or front elevation) with true left-to-right order and rough proportions. Name regions as the household thinks of them ("prep", "resting", "side counter"). Draw objects, the resident and the robot as simple native shapes. Paths are arrows with numbered stops. Colour carries one meaning only, for example habit vs acceptable.
- **Failure modes:** regions as a row of equal labelled boxes with no geometry; invented geometry that contradicts the configuration; legends doing the work labels should do.
- **Source examples:** W04 3 (sim kitchen with timeline); W05 4 and W04 24–25 (grid world with places); W07 10 (scenario strip).
- **PowerPoint:** draw counters as thin rectangles (no-fill outline, or a pale fill for one emphasised region). Objects are small filled squares (the cube proxies). The resident is a circle head over a rounded body; the robot a rounded base with an arm line. Paths are `cxnSp` arrows with round ends. Group each actor so Morph moves it as one object (`!!name`).

## Physical processes (`physical`)

- **When:** manipulation, placement tolerance, sensing geometry, occlusion, collision margins.
- **Communicates:** the state change and the physical quantity that decides success, for example a 5 mm release limit or a camera frustum blocked by the resident.
- **Effective:** a side or top view at a scale where the critical quantity is visible, shown in 2–4 consecutive states (or Morph states) of the same drawing, with the deciding quantity annotated once.
- **Failure modes:** "pick → carry → place" as boxes; a schematic that hides the quantity that matters.
- **Source examples:** W09 10 (side view of the release band, cases 1–5); W09 16–17 (release height against the 5 mm line).
- **PowerPoint:** native shapes for the scene and a thin red line for the limit. Use real frames when a frame shows the state better than a drawing.

## Temporal processes (`temporal`)

- **When:** human activities, interruptions, sampling and observation, WHEN uncertainty, delayed consequences, censoring.
- **Communicates:** order, duration and the gaps where evidence is missing.
- **Effective:** one horizontal time axis with real units. Intervals are bars, events are ticks, observations are marks above or below the axis. Show the same axis for every condition, stacked and aligned in time.
- **Failure modes:** timeline drawn without scale; an icon per event; text describing what the bars should show.
- **Source examples:** W04 22 (21:00–23:00, Evening A vs B); W04 3 and W03 6 (sim screenshot with activity timeline).
- **PowerPoint:** an axis line with tick labels at 14–18 pt, interval rectangles, snapshot markers (small squares) and a red bracket for the missed interval.

## Aligned scientific comparisons (`comparison`)

- **When:** two or more conditions, households, futures or policies.
- **Communicates:** what is held constant, what is varied and which consequence follows.
- **Effective:** the same composition repeated, aligned on a shared axis or grid, with the varied element in the same place in each copy and the outcome in the same place, at the same size. One label states the variable ("future A / future B"), and the consequence is the visual endpoint, often a big number.
- **Failure modes:** two diagrams drawn differently; the difference hidden in prose; more than one thing varying silently.
- **Source examples:** W03 9–10 (same screenshot layout at 0.9 vs 0.3); W09 8 (privileged vs perceived GIF grid); W09 14–15 (planner frames ✅/❌); W04 22 (Evening A/B rows).
- **PowerPoint:** build one copy, group it, duplicate it and change only the variable. For a Morph reveal, show the shared part first and the varied part in the next state.

## Information flow (`flow`)

- **When:** the information boundary: physical world vs robot observations vs belief vs private human state vs planning representation vs evaluation-only data.
- **Communicates:** who can know what, and that hidden quantities never cross the boundary.
- **Effective:** draw the boundary as a line or region, not as one more box. Show each source in its physical place when geometry matters (camera on the wall, wrist camera at the counter). Encode information source consistently with Mentor Lens 2: real observation, estimated belief, declared prior, simulator truth. Mark the forbidden path explicitly (a red ✗ on the arrow).
- **Failure modes:** a universal architecture diagram reused on several slides; every component an equally prominent rectangle; a legend that duplicates the labels.
- **Source examples:** W09 2, 19–20 (system map with highlight); W07 12–13 and W05 5–6 (monospace architecture trees).
- **PowerPoint:** a monospace tree (Consolas text with ↓ and │) is Ruby's lightweight default. When geometry matters, draw the world and attach the sources to it. Use one architecture view per deck and reuse it with a moving highlight instead of redrawing it.

## Quantitative findings (`quantitative`)

- **When:** a number or a comparison of numbers answers the section's question.
- **Choose by question:** paired outcome → two bars or a dumbbell; trade-off → 2-D scatter with labelled quadrants; trend → line; distribution → dot or strip plot; uncertainty → interval marks. Never a table on a main slide unless the table is the comparison (W09 3, 5 are three short rows).
- **Effective:** show only the bars that answer the question. Use direct labels instead of legends, units on the axis, n in the notes, and one highlighted bar in the session or red colour.
- **Failure modes:** every configuration plotted; a table of 6×8 numbers; numbers without units; decimals beyond what the evidence supports.
- **Source examples:** W09 12 (one bar chart, one highlighted value); W09 16–17 (dot-range against a limit); W05 9–10 (four-metric bar panels; dense).
- **PowerPoint:** a native chart when data-bound editing matters; native rectangles computed from receipt numbers when the chart is tiny or custom. Record the numbers' source in the notes.

## Code examples (`code`)

- **When:** a short program's structure is the mechanism, for example a scripted activity whose branch creates the two futures.
- **Effective:** 5–12 lines, Consolas 16–18 pt, the decisive line highlighted with a red outline, and elisions marked with `…`. The notes map each line to the real implementation ([speaker notes](speaker-notes.md)).
- **Failure modes:** a code dump at 12 pt; code shown beside a diagram that says the same thing.

## Progressive visual explanation (`build`)

- **When:** a mechanism has parts that should arrive in order: an object moves, a viewpoint changes, an observation becomes occluded, the planning world diverges from execution, evidence is added to or removed from a timeline.
- **Effective:** duplicate the slide (Morph pairs objects by identity), keep the title and add, move or recolour one thing per state. Stage incoming objects off-canvas. A build state is a reveal step, not a new message (manifest `build_of: <slide number>`).
- **Failure modes:** Morph between unrelated slides (nothing to interpolate); six states that each add a paragraph.
- **Source examples:** W09 6→7, 13–17, 19→20; W04 15–18; W03 16–18.

## Experimental demonstrations (`demo`)

- **When:** establishing that the loop actually ran, how the resident actually reacted, what a camera actually saw.
- **Effective:** genuine sim GIF or frames, large, with at most a one-line caption or 1–3 short annotations pointing at what to watch. Label replays, time compression and evaluator-only overlays.
- **Failure modes:** decorative clips; a clip shown without saying what to look for; overlays that read as robot perception when they are evaluator views.
- **Source examples:** W09 8 (2×3 GIF grid + caption); W03 6–10 (sim screenshot + timeline); W04 3.

## Anti-patterns: text-box-driven design

Reject these in the storyboard and in the sample slides:

- grids of text-heavy panels; paragraphs inside coloured boxes
- generic corporate cards, icons and shadows that carry no meaning
- the same two-column "box left, box right" layout repeated slide after slide
- flowcharts where every concept is an equally prominent rectangle
- labels that repeat the speaker notes; footers with source paths
- small text used to fit more: never under 12 pt (Ruby's floor); labels are normally 14–16 pt
- decoration that does not explain the research

A short statement needs no frame. Leave it on the background with empty space around it (W09 9, 13).
