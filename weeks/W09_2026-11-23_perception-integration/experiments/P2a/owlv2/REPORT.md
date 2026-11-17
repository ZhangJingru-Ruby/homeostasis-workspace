# P2a-B REPORT · local OWLv2 in TiPToP pixi env · 2026-11-17 · prpl-ws-0
Spec: `../../../sessions/2026-11-17_spec_p2a-blindring-owlv2.md` Part B. Env: `references/tiptop/.pixi/envs/default` (py3.12.13, torch 2.7.1 cu129, RTX 5090). Smoke script: `code/homeostasis/experiments/w09/p2a_owlv2_smoke.py` (uncommitted).

## Env change [verified]
- B1 `python -m pip freeze > env_before.txt` (194 lines). `constraints.txt` = every installed dist pinned `==` (conda `@ file` entries converted via importlib.metadata), except click/idna.
- B2 dry-run: `uv pip install --python $PY --dry-run -c constraints.txt transformers openai` -> only click, idna changed (first attempt's constraints silently skipped `@ file` pins incl. torch/numpy; redone with full pins, same result).
- B3 `uv pip install --python $PY -c constraints.txt transformers openai`; `env_after.txt`, `env_diff.txt`.
- Diff: click 8.3.2->8.5.1; idna 3.11 (conda)->3.20; new: transformers 5.23.0, openai 3.52.0, huggingface_hub 2.4.0, tokenizers 0.23.3, safetensors 0.8.0, hf-xet 1.8.0, httpx2/httpcore2 2.16.2, jiter 0.19.0, regex 2026.11.15, typer 0.29.1, shellingham 1.5.4, annotated-doc 0.0.6, truststore 0.10.5. torch 2.7.1 / numpy 2.4.2 unchanged. pixi.toml/lock untouched (`git status` in tiptop: only untracked dirs). idna is conda-managed, now pip-overridden; `pixi install` may revert it.
- openai: SDK installed only; no API call made.

## Models (B4) [verified] — `huggingface_hub.snapshot_download` (default cache `~/.cache/huggingface/hub`)
| model | revision SHA | model.safetensors | cache dir on disk |
|---|---|---|---|
| owlv2-large-patch14-ensemble | 95e26936e865f87db1742128404b3c035d47d89d | 1.7 GB | 3.3 GB (xet store + dup pytorch_model.bin) |
| owlv2-base-patch16-ensemble | cfd3195ba4ea9592eec887ded089f4c08eff231d | 592 MB | 1.2 GB |
(`du -sh` on the model dir under-reports ~1.6M because the data lives in the xet blob store; du -L on snapshot gives the above.) Download took ~5 min + ~2 min.

## Smoke (B5) [verified as functional only]
Image: left 640x360 half of P1 `seed0_best_cube_and_shelf_views.png`; queries ["a book","a shelf"]; fp32, no NMS/threshold; top-3 = highest sigmoid logit per query. Warm latency = median of 5 after 1 warm-up (model fwd only, preprocessing excluded).
| model | latency (ms) | peak GPU alloc | a book top1 (xyxy, score) | a shelf top1 |
|---|---|---|---|---|
| large | 157 | 2073 MiB | [-0.8,214.8,114.6,287.6] 0.051 | same box 0.014 |
| base | 42 | 808 MiB | [-0.2,214.8,114.4,287.8] 0.162 | [0.2,258.6,94,288.6] 0.015 |
Full top-3 in `smoke.json`; overlay `smoke_overlay.png` (top-1 per query; large panel: shelf box drawn over identical book box).
- [verified] Both models load from cache (HF_HUB_OFFLINE=1), run on sm_120, return boxes. Top box for both models is the cube (lower-left).
- [interpretation] The left-half crop contains only the cube and floor; no shelf is in view, so "a shelf" scores (<=0.015) are consistent with absence. Scores are low in absolute terms (large 0.05 < base 0.16) — single image, no thresholds, no ground-truth comparison: NO claim about detector quality or large-vs-base ranking.
- [missing evidence] Bake-off, shelf positive case, score calibration, fp16 speed, preprocessing/post-processing latency.

## Regression (B6) [verified]
- `p1_tiptop_crosscheck.py --data P1/data --out P2a/owlv2/crosscheck.json`: JSON identical to P1 `crosscheck.json` (semantic diff, sorted keys) incl. +0.015 m z offset, max diff 2.96e-7.
- Import check (the P0 report gives no explicit command; used `import torch, curobo, cutamp; import tiptop.perception.sam2`): OK, torch 2.7.1 cap (12,0), `sam2_segment_objects` present. SAM-2 not re-run on an image; cuRobo/cuTAMP beyond import not retested.

## Deviations
- `snapshot_download` fetched whole repos (incl. duplicate pytorch_model.bin) rather than safetensors only.
- Transformers 5.x API: `Owlv2Processor` has no `post_process_object_detection`; script computes boxes/scores from raw `logits`/`pred_boxes` (cxcywh normalized to the padded square, scaled by max(w,h)).
- constraints.txt first version was incomplete (see above); corrected before install.
