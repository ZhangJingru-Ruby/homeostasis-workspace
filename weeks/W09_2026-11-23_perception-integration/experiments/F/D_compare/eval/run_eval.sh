#!/usr/bin/env bash
# W09 final Phase D evaluation (frozen). Sequential on purpose: planning latencies must not share the GPU/CPU.
set -u
W=/home/robin/Ruby/homeostasis-workspace/weeks/W09_2026-11-23_perception-integration/experiments
D=$W/F/D_compare/eval
cd /home/robin/Ruby/homeostasis-workspace/code/homeostasis
git rev-parse HEAD > $D/CODE_SHA
for arm in R1 R2; do for s in 10 11 12 13 14 15 16 17 18 19; do
  timeout 900 .venv/bin/python experiments/w09/f_c_run.py --seed $s --arm $arm --cache-root $W/P3/heldout --out $D/native/seed${s}_$arm --also-gdr 2>&1 | tail -1
done; done
for arm in R1 R2; do for s in 10 11 12 13 14 15 16 17 18 19; do
  mkdir -p $D/sym/seed${s}_$arm && cp -r $D/native/seed${s}_$arm/ref $D/sym/seed${s}_$arm/
  timeout 900 .venv/bin/python experiments/w09/f_c_run.py --seed $s --arm $arm --cache-root $W/P3/heldout --out $D/sym/seed${s}_$arm --variant sym --skip-ref 2>&1 | tail -1
done; done
.venv/bin/python experiments/w09/run_episode.py --out $D/kgdr --config $W/F/D_compare/kgdr_eval_configs.json 2>&1 | tail -1
echo EVAL_DONE
