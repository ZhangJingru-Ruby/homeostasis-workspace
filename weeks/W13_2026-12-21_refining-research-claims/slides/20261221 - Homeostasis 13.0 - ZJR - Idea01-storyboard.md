# W13 · Idea 01 module · Gate B · Storyboard (4 logical / 7 physical slides)

## Recurring grammar (from W12 redesign, adapted)
- **Title:** spec title, one line, 36 pt bold, session pastel **blue** A8C4DA. The template title box is widened symmetrically, as in W12. Slides 1 and 4 share the title (bookend).
- **Module heading** `!!module heading`: centred, y 1.25 in, 22 pt bold dark blue 3F6E93, with a muted 16 pt tag where needed.
- **Text:** on the background; no panels, cards or icons; Consolas throughout.
- **Equations:** native text runs with sub/superscript baselines, which stay editable. Braces are native preset shapes.
- **Morph:** byObject 2 s on every slide (template). Slide 2's states pair objects by `!!` names.
- **Book schematic** (Ruby-approved for this module): a front elevation of one room with bookshelf | dining table | sideboard.
  - Furniture geometry is identical in every panel and state. The sideboard is drawn next to the table, so it is cheaper; the shelf is far away, so it is costlier.
  - The book is the object proxy (orange E07B39, the approved kitchen-strip object colour). A dashed orange outline is where the book was.
  - A dashed blue slot is the household-preferred resting place (θ).
  - Dashed plates on the table are the later table setting.
  - The red sketched outline is the focal pointer, and appears only in the control states.

## Slides
| # | Beat | Objective | Dominant visual (mechanism) | Visible content (labels only) | Evidence (notes) | Link |
|---|---|---|---|---|---|---|
| 1 | existing | Both prior lines optimise task outcomes | two aligned columns, one equation each (`comparison`) | Proactive Assistance · Patel & Chernova, 2026 · V_goal(ξ)=Σ v(g_t,s_t,h_t) · Help humans achieve valuable goals ‖ Anticipatory Planning · Dhakal et al., 2023–2026 · C_ant(s)=Σ P(τ)V*_τ(s) · Reduce expected future task costs ‖ **What if the environment itself is something the human values?** | Patel Eq. 2, 5–6, §III-A3; Dhakal Eq. 3–4; AntTAMP §3.2 | opens the module; question → example |
| 2a | example | One book, three policies, three decisions | 3 matched room panels (`spatial` + `comparison`) | Given: Reading done · no later book use · table set later · shelf preferred ‖ GAP-style / Task-cost preparation / Homeostasis ‖ Leave it (until a relevant goal) · → Sideboard (if worthwhile) · → Bookshelf (if state benefit justifies cost) ‖ **A desirable state need not correspond to an upcoming task.** | checkpoint example; illustrative | question → concrete case |
| 2b | build of 2a | Cancel the future task | same panels; the plates vanish; the task-cost book returns to the table; red outline on Homeostasis | Control 1: **no table setting** ‖ Leave it (no relevant goal) · Leave it (no future task) · → Bookshelf ‖ **No upcoming task: maintenance can still matter.** | checkpoint controls | — |
| 2c | build of 2a | Change the household only | the preferred slot moves from the shelf to the sideboard in every panel; the Homeostasis book follows | Control 2: **sideboard preferred** (another household, same task and search costs) ‖ unchanged · unchanged · → Sideboard ‖ **Same task and search costs: WHERE changes.** | checkpoint controls | — |
| 2d | build of 2a | Unfinished activity | reading paused; the preferred slot fades (q = 0); task-driven panels veiled; the Homeostasis book stays | Control 3: **reading paused** ‖ Wait (reading not finished) ‖ **Unfinished reading: WHEN changes; WAIT may be appropriate.** | checkpoint controls | WHERE/WHEN → formulation |
| 3 | what | Keep the task objective; add state value as a pair | equation stack with a pair brace and WHEN/WHERE underbraces (`build`-free `statement` of the maths) | Goal achievement · E[ΔV_goal − ΔC] · Patel & Chernova, 2026 ‖ State maintenance · E[ΔV_state] ‖ compared as a pair, not summed ‖ V_state(ξ;θ) = −(1/T)∫₀ᵀ D_θ(s_t,z_t)dt ‖ D_θ = (1/\|O\|)Σ_o q_t(o)·1[ℓ_t(o)∉Θ_θ(o)] ‖ WHEN: When are these arrangements desirable? ‖ WHERE: Which arrangements are desirable? | checkpoint formulation; Patel §II-A | WHEN/WHERE of slide 2 → symbols |
| 4 | claim | The Type 2 claim, as a hypothesis | label column + statement (`statement`) | Type 2 · Problem variation + proposed improved approach ‖ Problem variation / Limitation / Proposed approach rows ‖ **Learn what the human wants to do, and what the human wants their home to be like.** | spec slide 4 | bookend title with slide 1 |

Build states 2b–2d are **controls of one example** (spec: "extra physical slides allowed only for these reveals"). Each is relative to the base 2a, not cumulative.
