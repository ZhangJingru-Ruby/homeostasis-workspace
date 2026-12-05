#!/usr/bin/env python3
"""Smoke-test the inspector against the template and two damaged copies."""

import tempfile
import json
import zipfile
from pathlib import Path

from inspect_pptx import check

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "assets/ruby-template.pptx"


def mutate(source, target, member, old, new):
    with zipfile.ZipFile(source) as src, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as dst:
        for name in src.namelist():
            data = src.read(name)
            if name == member:
                if old not in data:
                    raise AssertionError(f"Mutation target absent in {member}")
                data = data.replace(old, new, 1)
            dst.writestr(name, data)


def main():
    baseline = check(TEMPLATE)
    assert not baseline["errors"], baseline["errors"]
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        morph = temp / "bad-morph.pptx"
        mutate(TEMPLATE, morph, "ppt/slides/slide9.xml", b'p14:dur="2000"', b'p14:dur="1000"')
        assert any("Morph" in e for e in check(morph)["errors"])
        bg = temp / "bad-bg.pptx"
        mutate(TEMPLATE, bg, "ppt/slideMasters/slideMaster1.xml", b'val="EBE8DF"', b'val="FFFFFF"')
        assert any("background" in e for e in check(bg)["errors"])
        manifest = temp / "bad-manifest.json"
        manifest.write_text(json.dumps({"slides": [
            {"number": 1, "role": "cover", "message": "Topic", "focal_points": 1},
            {"number": 2, "role": "section", "session": "A", "session_color": "F49BA1", "message": "A", "focal_points": 4},
            {"number": 3, "role": "finding", "session": "B", "session_color": "F49BA1", "message": "B", "focal_points": 1},
        ]}))
        issues = check(TEMPLATE, manifest)["errors"]
        assert any("focal_points" in e for e in issues)
        assert any("reused by another" in e for e in issues)
    print("Inspector smoke tests passed: baseline, Morph damage, background damage, manifest rules")


if __name__ == "__main__":
    main()
