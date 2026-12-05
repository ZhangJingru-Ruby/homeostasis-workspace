# Minimal reproducible test plan (v0.3)

## Workstation (static, structural)

1. `python3 -I scripts/self_test.py` → `Inspector regression tests passed`. That is 60 checks: the 34 from v0.2, V01–V10 manifest/media/video rules, X01–X02 example markers, A01–A05 audit and F01–F03 for the 12 pt floor.
2. `python3 -I scripts/inspect_pptx.py assets/ruby-template.pptx --strict` → 0 errors, 0 warnings.
3. `bash evals/e2e_smoke.sh <empty dir>`: the 6-slide synthetic TEST deck passes `validate.py --original`, inspector `--strict` and the placeholder grep (v0.2 manifest still valid).
4. Template reproducibility: `python3 -I scripts/build_template.py "<W09 source pptx>" <dir>/t.pptx` equals `assets/ruby-template.pptx` byte for byte (`template_sha256` in `assets/provenance.json`), leak scan 0.
5. `bash scripts/render_deck.sh <deck> <dir>` → one PNG per slide plus a receipt; inspect every PNG.
6. **Examples reproducibility.** Rebuild with `python3 -I scripts/build_examples.py assets/ruby-template.pptx "<approved samples pptx>" <dir>/e.pptx --labels spatial-comparison flow-on-layout gif-crops-numbers timeline-morph`. The output must equal `assets/ruby-examples.pptx` byte for byte (`examples.examples_sha256` in `assets/provenance.json`). The inspector must report only the 4 `EXAMPLE` markers.

## Real decks (presentation quality)

7. **A. Calibration.** `python3 -I scripts/audit_deck.py --calibrate weeks/W0{1,2,3,4,5,7,9}_*/slides/*Homeostasis*.pptx --out references/reference-profile.json`. Re-run after Ruby approves a new deck, and record which decks are in the profile.
8. **B. Negative example.** Audit W11 draft v1 with its manifest and `evals/real-decks/w11-draft-v1-overlay.json`. The known failures in `evals/real-decks/README.md` must still be flagged: length, text burden, panels and boxes, evidence share, beat placement, GIF cadence.
9. **C. Long brief.** Apply Gates A and B to a substantial content brief. Check that selection (an omitted list exists), beat order and budget, the visual mechanism per row, and build states are all present. A run by an independent agent is preferred; it needs Ruby's approval.
10. **D. Samples.** Build 2–3 Gate C slides from real content, then render them, audit them, compose a sheet against W09, and get Ruby's verdict.

## Ruby's Mac

11. Render and Slide Show per `references/morph-media-qa.md`: fonts, sketched red outline, Morph pairs, a full GIF loop. Record pass or fail.
12. **Video.** Open `weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/2026-12-05_v03-video-embed-test.pptx` and check: no repair prompt; in Slide Show, clicking the video plays it at full rate; setting Playback → Start: Automatically works. Record pass or fail.

Mark anything not performed as **not run**, never passed. Passing structural tests and diagnostics never shows that a deck communicates well.
