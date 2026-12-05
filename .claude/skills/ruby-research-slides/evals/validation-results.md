# v0.2 validation record

Date: 2026-12-04 (prpl-ws-0, local EST). Template SHA-256 `a66c3b38a611e55fd58a3f970ba6657b1ce0d1574ac38af0c4f6c439d3a7c605`; pptx skill `anthropics/skills@c82f95bc9d46711013adb11f692bcd915f559ce0`.

| Check | Result |
|---|---|
| Source provenance | Passed: W09 source SHA-256 matches `provenance.json`; 20 slides, 20/20 byObject 2 s Morph, 3 GIFs; 19 notes slides, all empty (1–2 characters) |
| Template rebuild | Passed: `build_template.py` output is byte-identical across two runs and equals the bundled asset; leak scan 68 probe strings, 0 leaks (the v0.1 package leaked the source cover title in `docProps/app.xml`, the cover in `docProps/thumbnail.jpeg`, and the source modified date in `docProps/core.xml`) |
| Template inspector `--strict` | Passed: 0 errors, 0 warnings |
| Official validator on template | Passed (`validate.py`, pinned pptx skill) |
| Inspector regression tests | Passed: 34 cases (`self_test.py`), including the three v0.1 false passes: inherited non-Consolas font, GIF hero with an extra table, title color differing from declared session color |
| Example manifest in the QA guide | Passed row and deck rules (only the intended Lens 8 CONCERN warning) |
| E2E workflow smoke test | Passed (`e2e_smoke.sh`): 6-slide TEST deck via `add_slide.py`; `validate.py --original` passed; inspector `--strict` 0 errors, 1 expected warning (hypothesis slide without evidence file); no placeholder text |
| pptx skill install script | Passed in a throwaway workspace (clone at pinned commit, venv, validator on template); refuses to overwrite an existing install |
| Claude Code discovery | Passed: harness lists `ruby-research-slides` (v0.2 description) and `pptx` |
| Render host prpl-ws-0 | Passed. Final setup: apt `libreoffice-impress` 4:24.2.7-0ubuntu0.24.04.7 (`/usr/bin/soffice`, LibreOffice 24.2.7.2), installed by Ruby. An interim user-space TDF 26.8.3.1 install was removed at Ruby's request. `install_render_host.sh` (no-root alternative): GPG signature good from key `C2839ECA…F434A1EFAFEEAEA3` (fetched from keyserver.ubuntu.com; not cross-checked on a TDF page, which was unreachable). It reproduced the install in a throwaway prefix, rejected a truncated tarball, and refuses to overwrite |
| Visual render of template and test deck | Passed (approximate typography). With 26.8.3: 3 + 6 slides rendered and all PNGs inspected (background, cover composition, title colors and positions, Morph-pair title move, no overflow or overlap). With apt 24.2.7: test deck re-rendered; pixel diff vs 26.8.3 is 0.01–0.41% per slide, confined to text areas, with identical layout on inspection. Embedded fonts in both: DejaVu Sans Mono Bold (for Consolas; 0.602 em vs ~0.550 em) and Liberation Serif (for Times New Roman). Pink titles are visibly pale, consistent with the 1.71:1 contrast |
| Microsoft PowerPoint Morph/GIF playback | Not run |
| Session palette vs PowerPoint swatches | Not run: orange `F4B183` and green `A9D18E` are computed, not observed |

Morph and GIF playback were not verified in Microsoft PowerPoint.

v0.1 (2026-12-05 Asia/Shanghai): static checks and a LibreOffice render of the 3-slide template passed in another environment. The v0.2 review found that the v0.1 inspector false-passed three rules and the package retained source metadata; see the rows above.
