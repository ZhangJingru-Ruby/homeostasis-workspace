# Minimal reproducible test plan

1. Duplicate `assets/ruby-template.pptx` to a working deck. Replace cover subtitle/date. Make two sessions with distinct accent colors and at least one subsection that inherits its parent color. Create a finding pair with native editable text/shapes and Morph. Add one original, provenance-tracked GIF hero slide, then a separate explanatory slide. Use test labels or clearly marked synthetic demonstration values; do not imply they are experimental findings.
2. Record the storyboard and manifest described in `references/morph-media-qa.md`. Include the source path/hash for the GIF and any actual data.
3. Run `python3 scripts/inspect_pptx.py test-deck.pptx --manifest test-manifest.json --strict`. Run the official PPTX skill's `scripts/office/validate.py test-deck.pptx --original assets/ruby-template.pptx` when available.
4. Render every slide as images or PDF and inspect at full resolution. Check cover composition, fixed background, fonts, session colors, one message, at most three focal points, GIF hero space, editability, overflow, crop, and overlaps. Fix and rerender.
5. Open the deck in Microsoft PowerPoint Slide Show. Observe the Morph pair and GIF loop. Record the PowerPoint version/platform, result, and any failure. A static render is not a substitute.

Acceptance cases: T01 cover; T02 fonts; T03 background and unique session colors; T04 focal/message limits; T05 GIF hero; T06 2-second Morph and continuity; T07 editability; T08 evidence provenance; T09 visual QA; T10 actual PowerPoint playback. Mark any unperformed case **not run**, never passed.

For a quick package smoke test, run the inspector on the bundled template with `--strict`; it must exit zero. Run `python3 scripts/self_test.py`; it must detect a deliberately damaged Morph duration and background. These tests validate the utility, not PowerPoint playback.
