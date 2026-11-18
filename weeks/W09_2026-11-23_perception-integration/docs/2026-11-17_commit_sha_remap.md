# Commit SHA remap — 2026-11-17 author fix

Commits made on prpl-ws-0 on 2026-11-17 were authored under the workstation's global identity (Robin) by mistake. They were rewritten to ZhangJingru-Ruby with git filter-branch (author/committer only; trees, messages and dates unchanged — verified with `git diff` = empty). Frozen artifacts (metrics.json, REPORTs) still cite the **old** SHAs; use this table to resolve them.

## code/homeostasis (branch w09-perception)
| old | new | subject |
|---|---|---|
| 4b4746f | 61ab384 | W09 P0-b/c: idealized RGB-D adapter, render check, privileged baseline |
| 9f42ada | 94c7281 | W09 P1: single-episode active scan, RGB-D fusion, TiPToP H5 export, Rerun viz |
| 19dd01e | 876aed0 | W09 P1: map-progress GIF/MP4 visualization (self-mask from stored proprioception) |
| 03725dc | 2d6905d | W09 P2a: scan protocol W09-P2-D6r2 (blind-ring fix) + OWLv2 smoke script |
| 51f341a | 0c2e99a | W09 P2b: pluggable detectors (OpenAI / OWLv2) + bake-off capture, runner, metrics |
| c4939f0 | 3cfd107 | W09 P2b C': Gemini-ER-2-preview arm (TiPToP call semantics + cost ledger), 4-arm evaluation |
| 2b0d8cb | dc3bd8a | W09 P2c: perceived scene from scan (detections -> 3D objects, goal, cube fit, shelf model ICP) |

## workspace (branch main)
| old | new | subject |
|---|---|---|
| a180e32 | 46db349 | New workstation now |
| abf9f86 | 430b667 | P0+P1 |
| b9d211b | 6bdb58a | session 2026-11-17: W09 plan, P0+P1 perception integration |
| f71de53 | ab7b86e | docs: subagent policy — large files to subagent, coding in main thread, else ask ZJR |
| 9fb8158 | 4d40c51 | W09 P2a: blind-ring scan fix (W09-P2-D6r2 = c_mid3_k16) + OWLv2 install |
| ccb9bf2 | 55b7fba | W09 P2b: pre-registration — detector bake-off spec (approved), gates, synonyms, price table |
| c23af41 | 6bca589 | W09 P2b: detector bake-off results — no arm passes all gates (STOP, Ruby decides) |
| beb7707 | 0b031e0 | W09 P2b amendment C': Gemini-ER-2-preview arm pre-registration (ER-1.6 retired, 404) |
| 8fcc19a | e7c4e66 | W09 P2b C': Gemini-ER-2 passes all gates (recall 0.98, FP 1.8%, $0.52); draft detector freeze |
| f17a85d | 2a669ce | W09: freeze detector = Gemini-ER-2-preview (Ruby OK); STATE/DECISIONS/README |
| 50f785b | 8dcbaac | W09 P2c: pre-registration — fusion spec approved; D3 = known-fixture shelf model (decision) |
| 241093a | d326805 | W09 P2c: perceived scene passes all dev targets (cube 2 mm, shelf 4 mm, 0 phantoms, grounding 11/11); draft P2c freeze |
| f07d41d | c5cfc93 | W09: freeze P2c perceived-scene method (Ruby OK); STATE/DECISIONS/README |
| 5fc0504 | 889e022 | W09 P3: pre-registration — closed-loop spec approved (fresh held-out detection, R0/R1/R2 arms) |
