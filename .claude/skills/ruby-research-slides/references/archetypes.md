# Slide roles, visuals and storyboard rows

A slide has a **role** (what it does in the narrative) and a **visual** (how it shows it; see the [scientific visual grammar](scientific-visual-grammar.md)). Choose the simplest combination that carries the message. These are not templates every slide must fill.

## Roles (`role` in the manifest)

| Role | Purpose | Typical visual | Ruby source |
|---|---|---|---|
| `cover` | project, one-line topic, name, date (source composition, Times New Roman) | — | W09 1 |
| `recap` | where we left off: last deck's map with the active part marked | `map` | W09 2 |
| `section` | rare divider, ideally a question; prefer numbered titles instead | `statement` | W09 9 (the only one in W09) |
| `finding` | one result that answers the section's question | `number`, `quantitative`, `comparison` | W09 3, 11, 12 |
| `mechanism` | how something works physically, behaviourally or informationally | `spatial`, `physical`, `temporal`, `flow`, `code` | W09 10, W04 22 |
| `evidence` | real figure or frames establishing what happened | `demo`, `quantitative` | W09 5, 6 |
| `gif` | genuine animation as the dominant object (annotation only if declared) | `demo`, `comparison` | W09 8 |
| `comparison` | aligned conditions: what is constant, what varies, what follows | `comparison` | W09 14–15, W03 9–10 |
| `morph` | a build state of the previous slide (also set `build_of`) | `build` | W09 13–17 |
| `science` | the Homeostasis question this week's work lets us ask (Mentor Lens 7) | `statement` | W03 20 |
| `limitations` | what the evidence does not show (Lens 4, 8) | `statement`, `comparison` | — |
| `next` | where to go: decisions, options with risks, next steps (Lens 8) | `map`, `comparison` | W05 11, W09 19–20 |

Every full deck needs at least one `science` slide and at least one `limitations` or `next` slide. A Gate C sample deck declares `"scope": "sample"` and is exempt.

`finding`, `mechanism`, `evidence`, `gif` and `comparison` slides declare `claim_status` (`verified`, `interpretation`, `hypothesis`, `missing evidence`). They also declare `info_source`, using the Mentor Lens 2 categories: `real observation`, `estimated belief`, `declared prior`, `simulator truth`. A `verified` claim needs a traceable `evidence` path. A hypothesis carries a visible label (Hypothesis / Plan / Proposed / Open question / Not yet tested).

## Focal points

A slide has one dominant visual. Labels, captions and the title support it and are not separate focal points. A big number answering the slide's question is the second focal point, and the red sketched outline marks at most one thing. Declare `focal_points` (0–3) honestly. `audit_deck.py` estimates salient objects independently and reports any disagreement.

## Storyboard row (Gate B)

```
| # | beat | objective (one sentence) | dominant visual (mechanism) | visible content (labels, numbers only) | evidence | link prev → next |
```

- Build states get their own row with `build of #n` and only the change.
- Backup rows come after the main deck and are marked `backup`.
- Keep technical explanation out of the storyboard; it belongs in the notes at Gate D.
- The storyboard is read for whether the visual concept and the progression are apparent. A list of claims is not a storyboard.

## Layout families

Observed in W09, with geometry, in [design language](design-language.md#layout-families-observed-in-w09-positions-in-inches-on-the-1333--75-canvas):

- full-area evidence + caption
- figure left + annotations right
- evidence grid + small table
- big-number pairs
- map + highlight
- stacked plot build

The Gate C samples add aligned kitchen strips (spatial comparison), the two-world strip (information flow on the physical layout) and the time axis with snapshots (temporal). Use a family because the content needs it, never as a default grid.
