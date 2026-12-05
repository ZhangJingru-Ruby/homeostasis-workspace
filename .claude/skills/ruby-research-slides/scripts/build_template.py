#!/usr/bin/env python3
"""Create the sanitized three-slide template from the user's original PPTX (v0.2).

This script is for reproducibility. The package already contains its output.
It edits ZIP members in memory and leaves the source untouched.

v0.2 changes relative to v0.1 (see references/design-tokens.md):
- theme major/minor Latin fonts are Consolas, so unformatted new text inherits Consolas;
- the invisible emptied table on the finding slide is removed and the finding title box widened;
- the section title uses the same explicit session color as the finding title (#F49BA1);
- empty leftover title runs are removed;
- docProps/thumbnail.jpeg is removed, docProps/app.xml is rewritten for three slides, and the
  source modified timestamp/revision count is removed from docProps/core.xml;
- a leak scan fails the build if text from dropped slides, notes, or old metadata survives.
"""

import argparse
import hashlib
import html
import json
import re
import zipfile
from pathlib import Path

VERSION = "0.2"
KEEP = (1, 9, 3)  # cover, centered section divider, top-title finding canvas
CONSOLAS_PANOSE = b"020B0609020204030204"
SECTION_COLOR_OLD = b'<a:schemeClr val="accent2"><a:lumMod val="60000"/><a:lumOff val="40000"/></a:schemeClr>'
SESSION_PLACEHOLDER = b'<a:srgbClr val="F49BA1"/>'
FINDING_TITLE_OLD = b'<a:off x="2925841" y="442649"/><a:ext cx="6340318" cy="646331"/>'
FINDING_TITLE_NEW = b'<a:off x="457200" y="442649"/><a:ext cx="11277600" cy="646331"/>'
COVER_REPLACEMENTS = ((b"From Privileged State to Perception-Grounded Mobile Manipulation", b"Weekly research topic"),
                      (b"2026-11-23", b"YYYY-MM-DD"))
TEXT_RUN = re.compile(rb"<a:t(?:\s[^>]*)?>(.*?)</a:t>", re.S)
EMPTY_RUN = re.compile(rb"<a:r>(?:(?!</a:r>).)*?<a:t(?:\s[^>]*)?></a:t></a:r>", re.S)
CHANGES = [
    "theme1 major/minor Latin font -> Consolas",
    "finding slide: emptied invisible table removed; title box widened to 12.33 in",
    "section slide: title color accent2 lumMod60/lumOff40 -> explicit F49BA1 (session placeholder)",
    "empty leftover title runs removed",
    "docProps/thumbnail.jpeg removed; docProps/app.xml rewritten for 3 slides",
    "docProps/core.xml: source modified timestamp removed; revision reset to 1",
]


def replace_once(data: bytes, old: bytes, new: bytes, label: str) -> bytes:
    count = data.count(old)
    if count != 1:
        raise ValueError(f"{label}: expected exactly one match, found {count}")
    return data.replace(old, new)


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
    return EMPTY_RUN.sub(b"", result)


def texts(xml: bytes):
    return [html.unescape(t.decode("utf-8")).strip() for t in TEXT_RUN.findall(xml)]


def leak_scan(source: dict, output: dict, kept_slide_parts):
    """Return strings from dropped content that still occur anywhere in the output package."""
    probes = set()
    for name, data in source.items():
        match = re.fullmatch(r"ppt/(?:slides/slide(\d+)|notesSlides/notesSlide\d+)\.xml", name)
        if match and (match.group(1) is None or int(match.group(1)) not in KEEP):
            probes.update(texts(data))
    probes.update(html.unescape(t.decode("utf-8")) for t in re.findall(rb"<vt:lpstr>(.*?)</vt:lpstr>", source["docProps/app.xml"]))
    probes.update(old.decode() for old, _ in COVER_REPLACEMENTS)
    allowed = " ".join(t for part in kept_slide_parts for t in texts(output[part]))
    allowed_tokens = {"PowerPoint Presentation"}
    for data in source.values():
        allowed_tokens.update(v.decode("utf-8", "replace") for v in re.findall(rb'(?:typeface|name)="([^"]+)"', data))
    probes = {p for p in probes if len(p) >= 6 and p not in allowed and p not in allowed_tokens}
    leaks = sorted(p for p in probes
                   if any(p.encode() in data or html.escape(p, quote=False).encode() in data for data in output.values()))
    return len(probes), leaks


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source_bytes = args.source.read_bytes()
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    with zipfile.ZipFile(args.source) as src:
        source = {name: src.read(name) for name in src.namelist()}
    files = dict(source)

    relpath = "ppt/_rels/presentation.xml.rels"
    rels = files[relpath]
    slide_rids = {}
    for match in re.finditer(rb'<Relationship\b[^>]*\bId="([^"]+)"[^>]*\bTarget="slides/slide(\d+)\.xml"[^>]*/>', rels):
        slide_rids[int(match.group(2))] = match.group(1)
    if set(KEEP) - slide_rids.keys():
        raise ValueError("Source deck slide relationships changed")

    pres = files["ppt/presentation.xml"]
    ordered_ids = re.findall(rb'<p:sldId\b[^>]*/>', pres)
    source_slide_count = len(ordered_ids)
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

    # Finding slide: drop the emptied invisible table before blanking text, then widen the title box.
    finding = files["ppt/slides/slide3.xml"]
    if b"<p:timing" in finding:
        raise ValueError("Finding slide has animation timing; removing shapes could leave dangling targets")
    finding, removed = re.subn(rb"<p:graphicFrame>.*?</p:graphicFrame>", b"", finding, flags=re.S)
    if removed != 1 or b"<a:tbl>" in finding:
        raise ValueError(f"Expected one table frame on the finding slide, removed {removed}")
    finding = replace_once(finding, FINDING_TITLE_OLD, FINDING_TITLE_NEW, "finding title geometry")
    files["ppt/slides/slide3.xml"] = replace_text(finding, "Finding title")

    section = replace_once(files["ppt/slides/slide9.xml"], SECTION_COLOR_OLD, SESSION_PLACEHOLDER, "section title color")
    files["ppt/slides/slide9.xml"] = replace_text(section, "Session title")

    cover = files["ppt/slides/slide1.xml"]
    for old, new in COVER_REPLACEMENTS:
        cover = replace_once(cover, old, new, f"cover text {old[:20]!r}")
    files["ppt/slides/slide1.xml"] = cover

    for number in KEEP:
        path = f"ppt/slides/_rels/slide{number}.xml.rels"
        if path in files:
            files[path] = re.sub(rb'<Relationship\b[^>]*\bType="[^"]*/notesSlide"[^>]*/>', b"", files[path])

    content_types = files["[Content_Types].xml"]
    content_types = re.sub(rb'<Override\b[^>]*\bPartName="/ppt/(?:notesSlides|slides)/[^\"]+"[^>]*/>',
                           lambda m: m.group(0) if any(b'/ppt/slides/slide%d.xml"' % n in m.group(0) for n in KEEP) else b"", content_types)
    files["[Content_Types].xml"] = content_types

    # Theme fonts: unformatted text should inherit Consolas, not the source's 等线 theme fonts.
    if b'Target="../theme/theme1.xml"' not in files["ppt/slideMasters/_rels/slideMaster1.xml.rels"]:
        raise ValueError("Slide master no longer uses theme1.xml")
    theme, count = re.subn(rb'(<a:(?:major|minor)Font><a:latin) typeface="[^"]*"(?: panose="[^"]*")?',
                           rb'\1 typeface="Consolas" panose="' + CONSOLAS_PANOSE + b'"', files["ppt/theme/theme1.xml"])
    if count != 2:
        raise ValueError(f"Expected two theme Latin font declarations, changed {count}")
    files["ppt/theme/theme1.xml"] = theme

    # Package metadata: no source thumbnail, no source slide titles or counts.
    files.pop("docProps/thumbnail.jpeg", None)
    files["_rels/.rels"], count = re.subn(rb'<Relationship\b[^>]*/metadata/thumbnail"[^>]*/>', b"", files["_rels/.rels"])
    if count != 1:
        raise ValueError("Expected one thumbnail relationship")
    app = files["docProps/app.xml"]
    for tag in (b"Words", b"Paragraphs", b"HeadingPairs", b"TitlesOfParts"):
        app = re.sub(rb"<%s>.*?</%s>" % (tag, tag), b"", app, flags=re.S)
    for tag, value in ((b"TotalTime", 0), (b"Slides", len(KEEP)), (b"Notes", 0)):
        app, count = re.subn(rb"<%s>\d+</%s>" % (tag, tag), b"<%s>%d</%s>" % (tag, value, tag), app)
        if count != 1:
            raise ValueError(f"docProps/app.xml lacks <{tag.decode()}>")
    files["docProps/app.xml"] = app
    core = files["docProps/core.xml"]
    core, modified = re.subn(rb"<dcterms:modified\b[^>]*>[^<]*</dcterms:modified>", b"", core)
    core, revision = re.subn(rb"<cp:revision>\d+</cp:revision>", b"<cp:revision>1</cp:revision>", core)
    if (modified, revision) != (1, 1):
        raise ValueError("docProps/core.xml lacks modified/revision fields")
    files["docProps/core.xml"] = core

    probe_count, leaks = leak_scan(source, files, [f"ppt/slides/slide{n}.xml" for n in KEEP])
    if leaks:
        raise ValueError(f"Source text leaked into template: {leaks[:5]}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as dst:
        for name, data in files.items():
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            dst.writestr(info, data)
    provenance = {
        "builder_version": VERSION,
        "source_filename": args.source.name,
        "source_sha256": source_hash,
        "source_slides": source_slide_count,
        "template_slides_in_order": list(KEEP),
        "template_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
        "source_media_bundled": False,
        "template_changes": CHANGES,
        "leak_scan": {"probe_strings": probe_count, "leaks": 0},
    }
    (args.output.parent / "provenance.json").write_text(json.dumps(provenance, indent=2, ensure_ascii=False) + "\n")
    print(f"Created {args.output} ({args.output.stat().st_size} bytes); leak scan: {probe_count} probe strings, 0 leaks")


if __name__ == "__main__":
    main()
