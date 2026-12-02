# A5 SHAs | 2026-12-01/02 (EST), prpl-ws-0

| repo | branch | SHA | note |
|---|---|---|---|
| code/homeostasis | `w11-a5` (from tag `w11-g1-frozen` = `d6c65dd`) | `f116b5d` | Stage 1: frame conditions (a5_v1 [frames]) + renderer + G1 labeller, committed before the official render |
| code/homeostasis | `w11-a5` | `c98f1bd` | Stage 2: detector + calibration; **a5_v1 params frozen** before the test split (test opened 2026-12-02T04:36:02Z, params commit 04:35:59Z, `eval/opened.json`) |
| upstream deps | — | unchanged (`homeostasis_s2 d30fa12`, `kindergarden 3f57bb6`, `kinder-baselines 0c13d8b`, `tiptop d8f5afd`) | not edited |

Bulk frames: `data/` (gitignored, 1920 npz, 315 MB); sha256 per file in `data_manifest_sha256.json` (tracked).
