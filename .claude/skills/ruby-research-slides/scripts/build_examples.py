#!/usr/bin/env python3
"""Build assets/ruby-examples.pptx: the v0.2 template plus Ruby-approved example slides (v0.3, Ruby 2026-12-05).

The base template (assets/ruby-template.pptx) stays byte-identical; tests and draw.Deck default to it. This script
copies the slides of an approved sample deck that was built from that template with draw.Deck (same master, layouts
and theme) into a copy of the template, together with their notes and media, and writes a deterministic package
(fixed ZIP timestamps). Each copied slide gets p:cSld/@name = "EXAMPLE <label>"; inspect_pptx.py rejects any deck that
still carries the marker, so example content cannot ride along unnoticed. draw.Deck.adopt_example() clears it after
the content is replaced.

    python3 -I scripts/build_examples.py assets/ruby-template.pptx \
        "weeks/W11_2026-12-07_closing-the-human-loop/slides/v03_samples/2026-12-05_v03-gateC-samples.pptx" \
        assets/ruby-examples.pptx --labels spatial-comparison flow-on-layout gif-crops-numbers timeline-morph
"""

import argparse
import hashlib
import json
import posixpath
import re
import zipfile
from pathlib import Path

VERSION = "0.3"
MARK = "EXAMPLE"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT_SLIDE = "application/vnd.openxmlformats-officedocument.presentationml.slide+xml"
CT_NOTES = "application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"
MIME = {"gif": "image/gif", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "mp4": "video/mp4"}


def read(path):
    with zipfile.ZipFile(path) as z:
        return {name: z.read(name) for name in z.namelist()}


def rels_path(part):
    d, f = posixpath.split(part)
    return f"{d}/_rels/{f}.rels"


def rel_targets(files, part):
    """{rId: (type, absolute target)} for a part."""
    out = {}
    data = files.get(rels_path(part), b"").decode()
    for m in re.finditer(r"<Relationship\b([^>]*)/>", data):
        attrs = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        out[attrs["Id"]] = (attrs["Type"], posixpath.normpath(posixpath.join(posixpath.dirname(part), attrs["Target"])))
    return out


def slide_order(files):
    pres = files["ppt/presentation.xml"].decode()
    rels = rel_targets(files, "ppt/presentation.xml")
    return [rels[rid][1] for rid in re.findall(r'<p:sldId [^>]*r:id="([^"]+)"', pres)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("template", type=Path)
    ap.add_argument("samples", type=Path, help="approved deck built from the template with draw.Deck")
    ap.add_argument("output", type=Path)
    ap.add_argument("--labels", nargs="+", required=True, help="one short label per sample slide")
    ap.add_argument("--provenance", type=Path, help="JSON file to update with an 'examples' record")
    args = ap.parse_args()

    t, s = read(args.template), read(args.samples)
    order = slide_order(s)
    if len(args.labels) != len(order):
        raise SystemExit(f"{len(order)} sample slides but {len(args.labels)} labels")
    for part in ("ppt/slideMasters/slideMaster1.xml", "ppt/theme/theme1.xml"):
        if t.get(part) != s.get(part):
            raise SystemExit(f"{part} differs: the samples were not built from this template")

    names = list(t)
    pres, prels = t["ppt/presentation.xml"].decode(), t["ppt/_rels/presentation.xml.rels"].decode()
    ct = t["[Content_Types].xml"].decode()
    next_slide = 1 + max(int(n) for n in re.findall(r"ppt/slides/slide(\d+)\.xml$", "\n".join(names), re.M))
    next_id = 1 + max(int(i) for i in re.findall(r'<p:sldId id="(\d+)"', pres))
    next_rid = 1 + max(int(i) for i in re.findall(r'Id="rId(\d+)"', prels))
    added = []

    def put(name, data):
        if name in t and t[name] != data:
            raise SystemExit(f"{name} would be overwritten with different bytes")
        if name not in t:
            names.append(name)
        t[name] = data

    for k, (src, label) in enumerate(zip(order, args.labels)):
        n = next_slide + k
        dst = f"ppt/slides/slide{n}.xml"
        xml = s[src].decode()
        xml, count = re.subn(r'<p:cSld(?: name="[^"]*")?>', f'<p:cSld name="{MARK} {label}">', xml, count=1)
        if count != 1:
            raise SystemExit(f"{src}: no p:cSld element")
        rels = s[rels_path(src)].decode()
        notes_dst = None
        for rid, (kind, target) in rel_targets(s, src).items():
            if kind.endswith("/notesSlide"):
                notes_dst = f"ppt/notesSlides/notesSlide{n}.xml"
                notes = s[target].decode()
                nrels = s[rels_path(target)].decode().replace(f"../slides/{posixpath.basename(src)}",
                                                               f"../slides/slide{n}.xml")
                put(notes_dst, notes.encode())
                put(rels_path(notes_dst), nrels.encode())
                rels = rels.replace(f"../notesSlides/{posixpath.basename(target)}", f"../notesSlides/notesSlide{n}.xml")
            elif target.startswith("ppt/media/"):
                put(target, s[target])
                ext = posixpath.splitext(target)[1][1:].lower()
                if f'Extension="{ext}"' not in ct:
                    ct = ct.replace("<Default ", f'<Default Extension="{ext}" ContentType="{MIME[ext]}"/><Default ', 1)
            elif target not in t:
                raise SystemExit(f"{src}: relationship target {target} missing from the template")
        put(dst, xml.encode())
        put(rels_path(dst), rels.encode())
        ct = ct.replace("</Types>", f'<Override PartName="/{dst}" ContentType="{CT_SLIDE}"/>'
                        + (f'<Override PartName="/{notes_dst}" ContentType="{CT_NOTES}"/>' if notes_dst else "")
                        + "</Types>")
        rid = f"rId{next_rid + k}"
        prels = prels.replace("</Relationships>", f'<Relationship Id="{rid}" Type="{REL}/slide" '
                              f'Target="slides/slide{n}.xml"/></Relationships>')
        pres = pres.replace("</p:sldIdLst>", f'<p:sldId id="{next_id + k}" r:id="{rid}"/></p:sldIdLst>')
        added.append({"part": dst, "label": label, "source_part": src})

    t["ppt/presentation.xml"], t["ppt/_rels/presentation.xml.rels"] = pres.encode(), prels.encode()
    t["[Content_Types].xml"] = ct.encode()
    total = len(re.findall(r"<p:sldId ", pres))
    t["docProps/app.xml"] = re.sub(rb"<Slides>\d+</Slides>", b"<Slides>%d</Slides>" % total, t["docProps/app.xml"])

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w") as dst:
        for name in names:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            dst.writestr(info, t[name])

    record = {"builder": f"build_examples.py {VERSION}", "approved": "Ruby, 2026-12-05 (Gate C review of v0.3 samples)",
              "base_template_sha256": hashlib.sha256(args.template.read_bytes()).hexdigest(),
              "samples_filename": args.samples.name,
              "samples_sha256": hashlib.sha256(args.samples.read_bytes()).hexdigest(),
              "examples_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
              "slides": added, "marker": f'p:cSld/@name starts with "{MARK} "'}
    if args.provenance:
        prov = json.loads(args.provenance.read_text())
        prov["examples"] = record
        args.provenance.write_text(json.dumps(prov, indent=2) + "\n")
    print(json.dumps(record, indent=1))


if __name__ == "__main__":
    main()
