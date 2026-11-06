"""K1 coverage matrix: the 39 K0 configurations through each binding.

Counts three things separately: semantic conversion (SceneBinding.frame),
geometric realisation (KinderScene.realize incl. penetration/footprint checks),
and actual rendering (one overview PNG per configuration, non-constant pixels).
Also re-reads every B3 smoke run with trace.read_run (checksums + re-evaluation).
"""
import json, sys, time
from pathlib import Path
import numpy as np
from PIL import Image
from homeostasis.benchmark.api import HELD
from homeostasis.benchmark.trace import read_run
from homeostasis.integrations.kinder.scene import KinderScene
from homeostasis.integrations.kinder.scene_binding import SceneBinding

cov, out = Path(sys.argv[1]), Path(sys.argv[2]); bindings = sys.argv[3:]
out.mkdir(parents=True, exist_ok=False)
confs = [json.loads(c) for c in json.loads(cov.read_text())["all_configurations"]]
runs = sorted(Path("outputs/benchmark/b3_smoke_001/runs").iterdir())
household = read_run(runs[0]).scenario.household
res = {"k0_coverage": str(cov), "n_configurations": len(confs),
       "n_with_held": sum(HELD in c.values() for c in confs), "bindings": {}}
for bp in bindings:
    b = SceneBinding.from_toml(bp); d = out / b.name; d.mkdir()
    sem = geo = ren = 0; rows = []
    with KinderScene(b, household) as s:
        for i, c in enumerate(confs):
            row = {"i": i, "config": c}
            try:
                f = s.frame(c); sem += 1
                r = s.realize(f); geo += 1
                img = s.render("overview"); Image.fromarray(img).save(d / f"cfg{i:02d}.png")
                ren += int(img.std() > 0)
                row.update(ok=True, slots=r["slots"], held=r["held"])
            except Exception as e:
                row.update(ok=False, error=f"{type(e).__name__}: {e}")
            rows.append(row)
        prov = s.provenance()
    res["bindings"][b.name] = {"binding_sha256": b.sha256, "semantic": sem, "geometric": geo,
                               "rendered": ren, "kinder_commit": prov["kindergarden_commit"],
                               "fixture_check": prov["fixture_check"], "rows": rows}
    print(b.name, f"semantic {sem}/39 geometric {geo}/39 rendered {ren}/39")
t = time.time(); ok = 0
for rd in runs:
    read_run(rd); ok += 1
res["b3_smoke_001_runs_reverified"] = f"{ok}/{len(runs)}"
print("B3 smoke runs re-verified by read_run:", res["b3_smoke_001_runs_reverified"], f"{time.time()-t:.0f}s")
(out / "coverage_k1.json").write_text(json.dumps(res, indent=1))
