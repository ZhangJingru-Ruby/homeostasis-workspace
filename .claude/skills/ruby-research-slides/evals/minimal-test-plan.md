# Minimal reproducible test plan (v0.2)

## Workstation (static)

1. `python3 -I scripts/self_test.py` — inspector regression tests built by mutating the template; must print `Inspector regression tests passed`.
2. `python3 -I scripts/inspect_pptx.py assets/ruby-template.pptx --strict` — must report zero errors and zero warnings.
3. `bash evals/e2e_smoke.sh <empty dir>` — builds a 6-slide synthetic TEST deck through the documented workflow (unpack → `add_slide.py` ×3 → text and position edits → zip). It then runs `validate.py --original`, the inspector with a manifest under `--strict`, and the placeholder grep. All must pass. The deck is clearly labelled TEST and contains no experimental claims.
4. `bash scripts/render_deck.sh <dir>/test-deck.pptx <dir>/render` — must produce one PNG per slide and a receipt; inspect every PNG.
5. Template reproducibility: `python3 -I scripts/build_template.py "<W09 source pptx>" <dir>/ruby-template.pptx` must reproduce `assets/ruby-template.pptx` byte-for-byte (compare against `template_sha256` in `assets/provenance.json`), with the leak scan reporting 0 leaks.

## Ruby's Mac (render and playback)

6. Copy the e2e test deck (or the first real deck) to the Mac and follow "Render and playback on Ruby's Mac" in `references/morph-media-qa.md`. Record PowerPoint/macOS versions, the PNG folder, and pass/fail for the Morph pair (slides 3→4) and for a GIF hero slide.

## Acceptance cases

| Case | What | Where checked |
|---|---|---|
| T01 | Cover composition, Times New Roman | inspector (font) + Mac render |
| T02 | Consolas everywhere else, including inherited text; declared font exceptions | `self_test.py` + Mac render |
| T03 | Fixed background; unique session colors; rendered title color = declared; subsections | `self_test.py` |
| T04 | Focal and message limits (declared) | `self_test.py` + human review |
| T05 | GIF hero: one GIF, at most a title, aspect, size | `self_test.py` + Mac playback |
| T06 | 2-second byObject Morph, declared exceptions, continuity candidates | `self_test.py` + Mac Slide Show |
| T07 | Editability (native text/shapes) | human review on the Mac |
| T08 | Evidence provenance; verified needs evidence; unproven claims visibly labelled | `self_test.py` + storyboard review |
| T09 | Visual QA of every slide | `render_deck.sh` on prpl-ws-0 (conservative width) + Mac PNG export (exact typography) |
| T10 | Actual PowerPoint playback | Mac Slide Show |
| T11 | Mentor Lens: science slide, limitations/next slide, Lens 2 info source, verdicts, BLOCKER fails | `self_test.py` |
| T12 | Workflow interoperability with the pinned pptx skill | `e2e_smoke.sh` |

Mark any case not performed as **not run**, never passed. The static tests validate the utilities and the workflow, not PowerPoint rendering or playback.
