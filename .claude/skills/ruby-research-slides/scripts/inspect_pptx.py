#!/usr/bin/env python3
"""Static Ruby-style PPTX inspector. Does not verify visual quality or playback."""

import argparse
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def check(path: Path, manifest_path=None):
    errors, warnings = [], []
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        bad = z.testzip()
        if bad:
            errors.append(f"Corrupt ZIP member: {bad}")
        for name in names:
            if name.endswith((".xml", ".rels")):
                try:
                    ET.fromstring(z.read(name))
                except ET.ParseError as exc:
                    errors.append(f"Invalid XML in {name}: {exc}")

        pres = ET.fromstring(z.read("ppt/presentation.xml"))
        size = pres.find("p:sldSz", NS)
        if size is None or (size.get("cx"), size.get("cy")) != ("12192000", "6858000"):
            errors.append("Canvas is not the source 16:9 size")
        main_rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
        rid_to_target = {r.get("Id"): r.get("Target") for r in main_rels}
        slide_names = []
        for item in pres.findall("p:sldIdLst/p:sldId", NS):
            rid = item.get("{%s}id" % NS["r"])
            target = rid_to_target.get(rid, "")
            slide_name = posixpath.normpath(posixpath.join("ppt", target))
            if slide_name not in names:
                errors.append(f"Missing slide target for {rid}: {slide_name}")
            else:
                slide_names.append(slide_name)
        if not slide_names:
            errors.append("No slides in presentation order")

        master = z.read("ppt/slideMasters/slideMaster1.xml")
        if b'<a:srgbClr val="EBE8DF"' not in master:
            errors.append("Slide master background is not #EBE8DF")

        slide_data = []
        for number, name in enumerate(slide_names, 1):
            xml = z.read(name)
            root = ET.fromstring(xml)
            bg = root.find("p:cSld/p:bg", NS)
            if bg is not None:
                fills = [e.get("val") for e in bg.findall(".//a:srgbClr", NS)]
                if fills != ["EBE8DF"]:
                    errors.append(f"Slide {number}: background override differs from #EBE8DF")
            text = "".join(t.text or "" for t in root.findall(".//a:t", NS))
            fonts = {e.get("typeface") for e in root.findall(".//a:latin", NS) if e.get("typeface")}
            expected = "Times New Roman" if number == 1 else "Consolas"
            unexpected = sorted(fonts - {expected})
            if unexpected:
                errors.append(f"Slide {number}: unexpected explicit fonts {unexpected}; expected {expected}")
            if expected not in fonts:
                warnings.append(f"Slide {number}: no explicit {expected} font found")
            if b'<p159:morph option="byObject"' not in xml or b'p14:dur="2000"' not in xml:
                errors.append(f"Slide {number}: missing source-style 2-second byObject Morph")
            base = posixpath.basename(name)
            relname = f"ppt/slides/_rels/{base}.rels"
            gif_targets = []
            if relname in names:
                relroot = ET.fromstring(z.read(relname))
                for rel in relroot:
                    target = rel.get("Target", "")
                    if rel.get("TargetMode") != "External":
                        normalized = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
                        if normalized not in names:
                            errors.append(f"Slide {number}: missing relationship target {normalized}")
                        if normalized.lower().endswith(".gif"):
                            gif_targets.append(normalized)
            for target in gif_targets:
                if target in names and not z.read(target).startswith((b"GIF87a", b"GIF89a")):
                    errors.append(f"Slide {number}: invalid GIF bytes in {target}")
            slide_data.append({"number": number, "part": name, "text": text, "fonts": sorted(fonts),
                               "gif_targets": gif_targets, "text_shapes": len(root.findall(".//p:sp", NS)),
                               "pictures": len(root.findall(".//p:pic", NS))})

        if manifest_path:
            manifest = json.loads(Path(manifest_path).read_text())
            rows = manifest.get("slides", [])
            if len(rows) != len(slide_data):
                errors.append("Manifest slide count differs from PPTX")
            sessions = {}
            colors = {}
            for index, row in enumerate(rows):
                number = row.get("number")
                if number != index + 1:
                    errors.append(f"Manifest row {index + 1}: slide number mismatch")
                if not row.get("message", "").strip():
                    errors.append(f"Slide {number}: missing one-message declaration")
                focal = row.get("focal_points")
                if not isinstance(focal, int) or isinstance(focal, bool) or not 0 <= focal <= 3:
                    errors.append(f"Slide {number}: focal_points must be an integer from 0 to 3")
                session = row.get("session")
                color = row.get("session_color", "").lstrip("#").upper()
                if session:
                    if not re.fullmatch(r"[0-9A-F]{6}", color):
                        errors.append(f"Slide {number}: invalid session color")
                    if session in sessions and sessions[session] != color:
                        errors.append(f"Slide {number}: session {session} changed color")
                    if color in colors and colors[color] != session:
                        errors.append(f"Slide {number}: color {color} reused by another major session")
                    sessions[session], colors[color] = color, session
                if index < len(slide_data):
                    slide = slide_data[index]
                    if row.get("role") == "gif":
                        if len(slide["gif_targets"]) != 1:
                            errors.append(f"Slide {number}: GIF hero needs exactly one embedded GIF")
                        if slide["pictures"] != 1 or slide["text_shapes"] > 1:
                            errors.append(f"Slide {number}: GIF hero has extra content objects")
                        if not row.get("evidence"):
                            errors.append(f"Slide {number}: GIF provenance missing")
                    elif slide["gif_targets"]:
                        errors.append(f"Slide {number}: embedded GIF requires role=gif")
                    if row.get("role") in ("finding", "evidence", "comparison") and not row.get("evidence"):
                        warnings.append(f"Slide {number}: no evidence provenance declared")

        return {"file": str(path), "slides": slide_data, "errors": errors, "warnings": warnings,
                "playback_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--strict", action="store_true", help="Exit nonzero on errors")
    args = parser.parse_args()
    try:
        report = check(args.pptx, args.manifest)
    except (OSError, zipfile.BadZipFile, KeyError, ValueError, json.JSONDecodeError) as exc:
        report = {"file": str(args.pptx), "errors": [str(exc)], "warnings": [], "playback_verified": False}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.strict and report["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
