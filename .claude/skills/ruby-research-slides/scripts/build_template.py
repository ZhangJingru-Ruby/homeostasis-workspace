#!/usr/bin/env python3
"""Create the sanitized three-slide template from the user's original PPTX.

This script is for reproducibility. The package already contains its output.
It edits ZIP members in memory and leaves the source untouched.
"""

import argparse
import hashlib
import html
import json
import re
import zipfile
from pathlib import Path

KEEP = (1, 9, 3)  # cover, centered section divider, top-title finding canvas


def replace_text(xml: bytes, first: str) -> bytes:
    seen = False

    def sub(match):
        nonlocal seen
        value = html.escape(first, quote=False) if not seen else ""
        seen = True
        return match.group(1) + value.encode() + match.group(3)

    result = re.sub(rb"(<a:t(?:\s[^>]*)?>)(.*?)(</a:t>)", sub, xml, flags=re.S)
    if not seen:
        raise ValueError("Expected an editable title text run")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source_bytes = args.source.read_bytes()
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    with zipfile.ZipFile(args.source) as src:
        files = {name: src.read(name) for name in src.namelist()}

    relpath = "ppt/_rels/presentation.xml.rels"
    rels = files[relpath]
    slide_rids = {}
    for match in re.finditer(rb'<Relationship\b[^>]*\bId="([^"]+)"[^>]*\bTarget="slides/slide(\d+)\.xml"[^>]*/>', rels):
        slide_rids[int(match.group(2))] = match.group(1)
    if set(KEEP) - slide_rids.keys():
        raise ValueError("Source deck slide relationships changed")

    pres = files["ppt/presentation.xml"]
    ordered_ids = re.findall(rb'<p:sldId\b[^>]*/>', pres)
    selected = [entry for number in KEEP for entry in ordered_ids if b'r:id="' + slide_rids[number] + b'"' in entry]
    if len(selected) != len(KEEP):
        raise ValueError("Could not select source slide IDs")
    files["ppt/presentation.xml"] = re.sub(
        rb'(<p:sldIdLst>).*?(</p:sldIdLst>)',
        lambda m: m.group(1) + b"".join(selected) + m.group(2), pres, count=1, flags=re.S)

    def relation_filter(match):
        entry = match.group(0)
        if b'Target="slides/slide' in entry:
            return entry if any(b'Target="slides/slide%d.xml"' % n in entry for n in KEEP) else b""
        return entry

    files[relpath] = re.sub(rb'<Relationship\b[^>]*/>', relation_filter, rels)

    for name in list(files):
        slide_match = re.fullmatch(r"ppt/slides/(?:_rels/)?slide(\d+)\.xml(?:\.rels)?", name)
        if slide_match and int(slide_match.group(1)) not in KEEP:
            del files[name]
        elif name.startswith("ppt/media/") or name.startswith("ppt/notesSlides/"):
            del files[name]

    for number, title in ((9, "Session title"), (3, "Finding title")):
        path = f"ppt/slides/slide{number}.xml"
        files[path] = replace_text(files[path], title)

    cover = files["ppt/slides/slide1.xml"]
    cover = cover.replace(b"From Privileged State to Perception-Grounded Mobile Manipulation", b"Weekly research topic")
    cover = cover.replace(b"2026-11-23", b"YYYY-MM-DD")
    files["ppt/slides/slide1.xml"] = cover

    for number in KEEP:
        path = f"ppt/slides/_rels/slide{number}.xml.rels"
        if path in files:
            files[path] = re.sub(rb'<Relationship\b[^>]*\bType="[^"]*/notesSlide"[^>]*/>', b"", files[path])

    content_types = files["[Content_Types].xml"]
    content_types = re.sub(rb'<Override\b[^>]*\bPartName="/ppt/(?:notesSlides|slides)/[^\"]+"[^>]*/>',
                           lambda m: m.group(0) if any(b'/ppt/slides/slide%d.xml"' % n in m.group(0) for n in KEEP) else b"", content_types)
    files["[Content_Types].xml"] = content_types

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as dst:
        for name, data in files.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            dst.writestr(info, data)
    provenance = {
        "source_filename": args.source.name,
        "source_sha256": source_hash,
        "source_slides": 20,
        "template_slides_in_order": list(KEEP),
        "template_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
        "source_media_bundled": False,
    }
    (args.output.parent / "provenance.json").write_text(json.dumps(provenance, indent=2) + "\n")
    print(f"Created {args.output} ({args.output.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
