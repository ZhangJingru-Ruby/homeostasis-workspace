# Method freeze — W09 detector (DRAFT, effective only on Ruby's OK)
Source: `experiments/P2b/REPORT.md`. Selected by the predeclared rule of spec `sessions/2026-11-17_spec_p2b-detector-bakeoff.md` (`ccb9bf2`, amendment C′ `beb7707`).

| item | frozen value |
|---|---|
| Label for slides and tables | "TiPToP pipeline, detector = Gemini-ER-2-preview (ER-1.6 retired)" |
| Model | `gemini-robotics-er-2-preview`; `model_version` logged per call (preview alias, no dated snapshot) |
| Call | TiPToP `detect_and_translate` semantics: contents [image, prompt], `temperature=None`, `thinking_budget=0` |
| Prompt | TiPToP `detect_and_translate.txt` verbatim, sha256 `e479af1aea6c383d93a40c7ab6c391c0df2de77d7b5a880935690c0a0819789a` |
| Instruction | "put the book on the shelf" |
| Image | RGB resized to 800 px wide, LANCZOS (TiPToP); detection runs on the 64 unique images per `W09-P2-D6r2` scan |
| Parsing | TiPToP `_parse_response`, then label sanitization (spaces → `_`) |
| Segmentation | TiPToP `sam2_segment_objects`, `sam2.1_hiera_large.pt`, local mode, on the original 640×360 RGB |
| Client | `google-genai` 1.70.0 in the TiPToP pixi env; key from `GEMINI_API_KEY` (`~/.secrets/gemini.env`), never logged |
| Budget | hard cap per run via `CostLedger`. Held-out P3 (10 episodes × 64 calls) is expected to cost ~$1.3 and needs Ruby's approval with the P3 spec |

**Not frozen here (P2c):**
- Per-view goal atoms are logged but not used; grounding happens at the map level.
- 3D-level rejection of false positives (cube-size prior, multi-view consistency, robot self-mask), and shelf estimation (D3).
