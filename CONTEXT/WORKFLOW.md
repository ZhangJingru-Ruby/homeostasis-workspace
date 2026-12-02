# Homeostasis at Home — Unified Research SOP v2.1
Effective: 2026-11-06 (v2.0); v2.1 2026-12-01 adds the Mentor Lens hooks (Ruby-approved W11 D7) | Status: APPROVED WORKFLOW | Owner: Ruby
Applies to: ChatGPT Project research chats + VS Code/Work/Claude Code. This is the **single process reference**; CLAUDE.md stays the short operational entrypoint. No change to scientific formulation or code is authorized by this SOP.

## 1. Principles and source of truth
- **One repository**: `homeostasis-workspace` contains versioned research records; `code/` and `references/` remain separately versioned or excluded. GitHub contains only tracked, committed, pushed files. Do not equate it with a full backup.
- **Two interfaces, not two memories**: ChatGPT and VS Code/Work may both conduct deep research. Neither is intrinsically confined to brainstorming or execution. Work is the *canonical context/index maintainer*.
- **Research is not a task conveyor belt**: exploratory discussions may continue without a spec, implementation, or decision. Science before engineering; preserve competing hypotheses.
- **No promotion of hypotheses**: advisor suggestions, user brainstorming and model proposals remain PROPOSED until Ruby explicitly APPROVES. Approval of an engineering smoke test does not imply approval of a scientific direction.
- **Mentor Lens review**: `CONTEXT/MENTOR_LENS.md` is the canonical set of review principles distilled from advisor meetings (general case, information provenance, reconstruct-and-simulate, patch vs mechanism, minimal sufficient information, causal validity, science relevance, physical explanation). Apply its stage hooks (§4 below) with verdicts PASS / CONCERN / BLOCKER / NOT APPLICABLE; a BLOCKER stops promotion to a verified claim. Reference it, do not copy it.
- **Evidence before interpretation**: distinguish verified / interpretation / hypothesis / missing evidence. Always distinguish source text, secondary summaries, implementation, and experimental validation.
- **Keep context short**: STATE <=40 lines; week README <=15 lines; session checkpoint typically <=60 lines (longer formal analysis in docs/). A summary must link to source files.
- **Data safety**: no secrets, private restricted labels or raw sensitive recordings in public exports; don't push excluded code, paid model requests, deletions, rebases or destructive operations without explicit approval. No force push.

## 2. File ownership
| Location | Purpose | Write owner | Trigger |
|---|---|---|---|
| `CLAUDE.md` | Short entrypoint to research rules and this SOP | Ruby-authorized revision only | SOP changes |
| `CONTEXT/WORKFLOW.md` | Full cross-interface SOP | Ruby-authorized revision only | Workflow review |
| `CONTEXT/MENTOR_LENS.md` | Canonical advisor-derived review lenses and stage hooks | Ruby-authorized revision only (Work maintains dated lesson appendices) | After advisor meetings |
| `CONTEXT/STATE.md` | Short current research state, blockers, latest pointers | Work | `/end` or major approved milestone |
| `CONTEXT/ARCHITECTURE.md` | Long-lived module/data-flow, provenance and mode-status map; code signatures stay in the application repo | Work | Reviewed architecture evidence or approved structural change |
| `CONTEXT/TIMELINE.md` | One line per research week | Work | Week closure |
| `CONTEXT/DECISIONS.md` | Append-only **approved research/architecture decisions**, dated + source | Work | Explicit approval only |
| `weeks/Wnn.../README.md` | Active week index: goal, done, feedback, outcome, links | Work | Meaningful progress / `/end` |
| `weeks/Wnn.../sessions/` | Research checkpoints, execution specs, handoffs | Originating interface; avoid concurrent writes | Checkpoint / approved spec / evidence receipt |
| `weeks/Wnn.../docs/` | Longer formal research synthesis, reports, designs | Producing interface | Artifact ready |
| `weeks/Wnn.../docs/experiment_modes.md` | Current week's mode assumptions, matched comparison and artifact rules | Work / producing interface | Mode planning or review |
| `code/homeostasis/docs/interfaces.md` | Implemented application contracts, data provenance, compatibility and tests; versioned in separate code repo | Code-change author | Relevant interface/code change |
| `weeks/Wnn.../experiments/` | Experiment manifests, small summaries, pointers to heavy outputs | Work / executor | Verified execution |
Do not duplicate the same results in all files: store the evidence once; index by path and commit.

## 3. Session state machine
Statuses: **EXPLORING → PROPOSED → APPROVED → IN_EXECUTION → EVIDENCE_READY → REVIEWED → CLOSED**.
- EXPLORING: hypotheses/questions, no task mandate.
- PROPOSED: alternatives, evidence, objections, recommendation; decision pending.
- APPROVED: Ruby approved a precisely identified decision or bounded task. Quote or link approval.
- IN_EXECUTION: spec and scope fixed; work underway.
- EVIDENCE_READY: code/report/log paths, exact execution status, limitations; no automatic scientific conclusion.
- REVIEWED: scientific interpretation and confounders assessed, next action decided.
- CLOSED: outputs indexed and canonical context updated. A rejected/paused direction may close without execution.
Not every discussion traverses every status. A new hypothesis never automatically becomes APPROVED.

## 4. Daily research cycle: exact SOP
### A. START (either entrypoint)
**VS Code / Work**: inspect `git status --short`; if clean or safely reconciled, `git pull --ff-only`; read `CLAUDE.md`, `STATE.md`, active week README and relevant session. Give <=6 lines: state / critical uncertainty / active work / proposed next step. Do not silently create a new week just because calendar date changed; Wnn is named for the planned meeting and interval, verify it.
**ChatGPT**: user says `[W07][R] topic` or `Continue Homeostasis W07`; fetch `CONTEXT/STATE.md`, current week README, relevant session and *specific* primary evidence via GitHub connector. State missing access or stale branches; do not pretend to have fetched files. Start with science, not a spec.

### B. EXPLORE (either interface)
Open-ended research, literature, formulation, critical review and alternative hypotheses. Ask whether existing work already solves it; test counterexamples. No obligation to issue a task, weekly plan, or commit. Deep-dive chats should be distinguished by `Wnn | R | topic`; one weekly hub `Wnn | HQ | Research` is enough for coordination.

### C. CHECKPOINT (only when something worth preserving changed)
Save one dated session note, `weeks/<active>/sessions/YYYY-MM-DD_research_<topic>.md`, with:
```
# Topic | week | date
Status: EXPLORING / PROPOSED / APPROVED / ...
Question:
Evidence and pointers: [specific repository paths/commits]
Alternatives & confounders:
Conclusion: [clear approved vs proposed distinction]
Open questions / next discriminating test:
Handoff: [none / bounded approved work + link to spec]
```
This is a *distilled reasoning checkpoint*, never an unreviewed transcript dump. ChatGPT can create/update the session on GitHub if permitted; confirm the current file SHA first. Work can checkpoint locally and push. The author does not modify canonical context indexes in this step.

### D. DECISION GATE
For consequential scientific direction, formulation, metric, architecture or implementation scope: offer 2–3 alternatives + strongest counterargument + recommendation + test/stop condition; wait for Ruby's explicit approval. Approved decisions can later be appended to DECISIONS by Work with a source link. Approval to discuss ≠ approval to implement. Independent audit, reading and drafting can proceed without this gate if non-destructive and within budget.
Mentor Lens (before design): the proposal names its structural assumptions, the provenance of every input (observation / belief / prior / truth), the structural stress tests it will face, its scientific relevance and the simpler alternative considered.

### E. SPEC / EXECUTE (only when appropriate)
Use existing `/spec <name>` in VS Code/Work to write `YYYY-MM-DD_spec_<name>.md` specifying input refs, code checkout/branch, allowed edits, prohibited changes, steps, verification, artifacts, acceptance criteria, rollback/stop conditions, and costs. Wait for `go` for code modifications, paid API work or other meaningful actions. Each spec carries an ≤ 8-line Mentor Lens block (assumption ledger, provenance, stress tests, relevance, alternatives). During coding: audit new information paths, check that local fixes do not depend on hidden instance assumptions, keep component boundaries, no scope growth without justification. Subagent use follows the Subagent policy in CLAUDE.md (large files → subagent summary; coding → main thread, never delegated; anything else → Ruby decides). When a subagent is used, delegate **question + evidence collection**, not conclusions as facts. When an agent fails, record the failure and perform bounded fallback or mark blocked.
The old practice of asking ChatGPT for a Claude prompt survives as: **research → approved decision → self-contained spec file**. A free-floating chat prompt is only a temporary draft; the checked-in spec is the executor's source of truth. Work may also author specs directly when Ruby begins there.

### F. EVIDENCE / SCIENTIFIC REVIEW
Executor returns a concise evidence receipt: files/URLs, HEAD SHA, config, seeds, actual commands/tests, quantitative outputs, failed checks, missing data and claims not established. Mark `EVIDENCE_READY` but do not call it scientifically validated. For meaningful changes the receipt ends with Mentor Lens verdicts (PASS / CONCERN / BLOCKER / NA) per relevant lens, a failure-mode coverage table (implemented / detected-only / unsupported) and the leakage, regression and integration tests actually run.
ChatGPT *or* Work then reviews actual results, alternative explanations, leakage, metrics, matched-seed fairness, distribution and limitations; mark `REVIEWED`. If results change a research decision, seek new approval; do not silently overwrite history. Before an experiment freeze: benchmark validity, matched comparisons, negative controls, reproducibility, confounders (lens 6).

### G. END (single canonical writer)
In VS Code/Work, `/end`: review session notes and receipts; rewrite STATE <=40 lines only if meaningfully changed; append approved decisions with source refs; update week README <=15 lines and TIMELINE only when due; `git status` → stage only intended files → commit → push. Confirm commit SHA and remote result. On push rejection: fetch/diff/reconcile, never force.
If no material change, say "no canonical update needed"; do not manufacture work to justify an end commit.
Next session starts from remote, not from either assistant's prior-chat memory.

## 5. Cross-interface synchronization and conflict protocol
- GitHub default branch is shared exchange. **Remote is authoritative only for committed/pushed files**; check branch and SHA before using a result. ChatGPT cannot see local uncommitted files, ignored code, server-only data.
- Before ChatGPT *writes*: user has authorized exact artifact; re-fetch path/SHA; create new session file or conditional update. Never edit STATE, TIMELINE, DECISIONS or week README from ChatGPT. Report link and commit SHA.
- Before Work pulls: `git status --short`; preserve local uncommitted changes safely; do not pull blindly over edits. A direct ChatGPT GitHub commit may make Work's checkout behind. Sync **before** starting new work.
- Parallel allowed: ChatGPT research + Work compute in separate untouched files. Parallel editing of the same file is prohibited. If state diverges, inspect diff and decide, never last-write-wins.
- After Work pushes: ChatGPT fetches current files again; previous in-chat results are not necessarily current.
- On connection/tool outage: preserve local checkpoint with explicit unsynced status; do not report successful handoff. Never make a speculative GitHub path stand in for verified content.

## 6. Weekly cadence and chat organization
- Wnn corresponds to work between meetings n-1 and n. Week creation/renaming follows confirmed meeting cadence; mark assumed dates as assumed.
- Maintain one **weekly hub** chat: `W07 | HQ | Research & priorities`; optional focused chats: `W07 | R | Real user study`, `W07 | V | Benchmark validity`, `W07 | E | KinDER/TAMP`. Keep the count small; chats are *views*, not authoritative memory.
- At meeting time: archive original notes/slack under `meeting/`; distinguish stated feedback from interpretation; update scientific questions; derive a realistic 1-week plan only after evidence review.
- Before meeting: freeze only verified display claims and artifact versions; backup slides can include hypotheses labeled as such. Deck review against the Mentor Lens: claim scope and source provenance per figure, one physical sentence per mechanism, ≥ 1 science-thread slide, explicit limitations and evidence-based next steps.
- After meeting: collect decisions and unresolved alternatives; the next week README and STATE are refreshed by Work.

## 7. ChatGPT Project configuration (copy the concise instructions below into the existing Homeostasis at home Project)
Keep the existing ChatGPT Project; no parallel project is required. Suggested Project instructions:
```
Research home: GitHub ZhangJingru-Ruby/homeostasis-workspace.
For Homeostasis research, read current CONTEXT/STATE.md, active week README, relevant session and primary source via GitHub, as needed; never trust old chat memory over newer verified files.
Follow CONTEXT/WORKFLOW.md. Tag claims verified / interpretation / hypothesis / missing evidence. Think independently; challenge hypotheses, identify confounders and competing research directions before planning implementation.
Use [Wnn][R] exploration, [Wnn][V] review, [Wnn][E] engineering handoff, [Wnn][HQ] coordination. Each new focused chat states its week and research topic. Discuss in Chinese; use English for execution specs.
Never promote brainstorming into a decision or run risky/paid operations without Ruby's approval. Save only meaningful research checkpoints to weeks/<active>/sessions/ after permission. Work alone maintains canonical STATE/DECISIONS/TIMELINE/week README.
```
If GitHub access fails, state precisely which files were unavailable and request a safe alternative. Creating a ChatGPT Project or editing Project instructions must be done in the app UI; repository writes alone do not change those settings.

## 8. One-time acceptance test (not automatic)
**Chat → GitHub**: Chat creates `weeks/W07_2026-11-09_from-tidying-to-helping/sessions/2026-11-06_research_workflow_transition.md`, re-fetches exact path, verifies content and reports commit SHA.
**Work `/start → /end`**: In VS Code, inspect clean git status and pull; verify both this SOP and the session; append a short timestamped ACK + observed commit to the same transition session, *only if no conflict*; update W07 README with one pointer, not scientific claims; commit/push; avoid touching STATE/DECISIONS unless research facts changed.
**GitHub → Chat review**: Chat re-fetches the changed session and W07 README, verifies Work's ACK and remote commit. Only then mark end-to-end sync VERIFIED.
Do not claim the Work side is tested until its actual pushed commit has been observed.

## 9. Definition of success
In a fresh ChatGPT conversation, the assistant can locate the correct week, primary evidence and last approved decision without Ruby re-explaining history. In VS Code, the agent can retrieve a checked-in spec, execute only its approved scope, return auditable evidence, and end with a clean indexed state. Tools are replaceable; research records survive the switch.
