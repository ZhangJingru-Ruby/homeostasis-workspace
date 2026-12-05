#!/usr/bin/env python3
"""Static Ruby-style PPTX inspector (v0.3).

Checks package structure, the source design tokens, and the rules a manifest declares.
It cannot judge scientific truth, focal grouping, legibility, or animation quality, and it
never verifies PowerPoint playback (`playback_verified` is always false).

Approximations (documented in references/morph-media-qa.md): inherited fonts resolve through
shape list styles, master title/body styles, presentation defaults and the theme, but not through
layout placeholder overrides; colors resolve srgbClr/schemeClr/sysClr with lumMod/lumOff only.
"""

import argparse
import colorsys
import json
import posixpath
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

VERSION = "0.3.1"
NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
    "p14": "http://schemas.microsoft.com/office/powerpoint/2010/main",
    "p159": "http://schemas.microsoft.com/office/powerpoint/2015/09/main",
}
CANVAS = ("12192000", "6858000")
SLIDE_AREA = 12192000 * 6858000
BACKGROUND = "EBE8DF"
MORPH_MS = "2000"
COVER_FONT, BODY_FONT = "Times New Roman", "Consolas"
ROLES = {"cover", "recap", "section", "finding", "mechanism", "evidence", "gif", "comparison", "morph", "science",
         "limitations", "next"}
EVIDENCE_ROLES = {"finding", "mechanism", "evidence", "comparison", "gif"}
VISUALS = {"spatial", "physical", "temporal", "comparison", "flow", "quantitative", "code", "build", "demo", "number",
           "statement", "map"}
ANNOTATION_WORDS = 40    # media_annotation: words beside the GIF before a warning (W09 s7/s8 carry 6-24;
                         # Ruby approved Gate C samples carrying up to 40, 2026-12-05)
MIN_TEXT_PT = 12.0       # Ruby 2026-12-05: no visible native text under 12 pt (no approved deck goes below it)
CLAIM_STATUS = {"verified", "interpretation", "hypothesis", "missing evidence"}
INFO_SOURCES = {"real observation", "estimated belief", "declared prior", "simulator truth"}
LENS_KEYS = ("2", "3", "7", "8")
VERDICTS = {"PASS", "CONCERN", "BLOCKER", "NA", "NOT APPLICABLE"}
UNPROVEN_LABEL = re.compile(
    r"\b(hypothes[ie]s|plan|planned|proposed|open question|not yet (?:tested|run|verified)|missing evidence)\b", re.I)
TITLE_MIN_SZ = 2800       # hundredths of a point; title-size text
GIF_MIN_AREA = 0.35       # warn when a GIF hero covers less of the canvas
ASPECT_TOLERANCE = 0.02
COLOR_TOLERANCE = 2       # per 8-bit channel, for rounding in lumMod/lumOff resolution
NOT_CHECKED = [
    "scientific truth of claims and figure provenance against raw data",
    "focal grouping and one-message judgment (manifest values are human-declared)",
    "text fit, overlap, crop and contrast (requires full-resolution render)",
    "Morph interpolation and GIF playback (requires Microsoft PowerPoint Slide Show)",
]


def q(tag):
    prefix, local = tag.split(":")
    return "{%s}%s" % (NS[prefix], local)


def local(elem):
    return elem.tag.rsplit("}", 1)[-1]


def xml(z, name):
    return ET.fromstring(z.read(name))


def part_rels(z, part):
    """rId -> normalized internal target for one package part."""
    relname = posixpath.join(posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels")
    if relname not in z.namelist():
        return {}
    out = {}
    for rel in xml(z, relname):
        if rel.get("TargetMode") != "External":
            out[rel.get("Id")] = posixpath.normpath(posixpath.join(posixpath.dirname(part), rel.get("Target", "")))
    return out


def text_of(elem):
    return "".join(t.text or "" for t in elem.iter(q("a:t")))


class Theme:
    def __init__(self, z, master_part, master_root):
        theme_part = next((t for t in part_rels(z, master_part).values() if "/theme/" in t), None)
        root = xml(z, theme_part)
        self.colors = {}
        for child in root.find("a:themeElements/a:clrScheme", NS):
            value = child[0].get("val") if local(child[0]) == "srgbClr" else child[0].get("lastClr")
            self.colors[local(child)] = (value or "").upper()
        fonts = root.find("a:themeElements/a:fontScheme", NS)
        self.fonts = {"+mj-lt": fonts.find("a:majorFont/a:latin", NS).get("typeface"),
                      "+mn-lt": fonts.find("a:minorFont/a:latin", NS).get("typeface")}
        clr_map = master_root.find("p:clrMap", NS)
        self.clr_map = dict(clr_map.attrib) if clr_map is not None else {}

    def scheme(self, name):
        return self.colors.get(self.clr_map.get(name, name))

    def font(self, typeface):
        return self.fonts.get(typeface, typeface)


def resolve_color(fill, theme):
    """Resolve an a:solidFill to RRGGBB, or None when it uses an unsupported color form."""
    if fill is None or not len(fill):
        return None
    elem = fill[0]
    kind = local(elem)
    base = {"srgbClr": lambda: elem.get("val"), "schemeClr": lambda: theme.scheme(elem.get("val")),
            "sysClr": lambda: elem.get("lastClr")}.get(kind, lambda: None)()
    if not base or not re.fullmatch(r"[0-9A-Fa-f]{6}", base):
        return None
    base = base.upper()
    mods = [(local(m), int(m.get("val", "0"))) for m in elem]
    if not mods:
        return base
    r, g, b = (int(base[i:i + 2], 16) / 255 for i in (0, 2, 4))
    h, lum, s = colorsys.rgb_to_hls(r, g, b)
    for name, value in mods:
        if name == "lumMod":
            lum *= value / 100000
        elif name == "lumOff":
            lum += value / 100000
        elif name != "alpha":
            return None
    lum = min(1.0, max(0.0, lum))
    return "".join(f"{round(c * 255):02X}" for c in colorsys.hls_to_rgb(h, lum, s))


def close_color(a, b):
    return all(abs(int(a[i:i + 2], 16) - int(b[i:i + 2], 16)) <= COLOR_TOLERANCE for i in (0, 2, 4))


def style_latin(style_root, path):
    node = style_root.find(path, NS) if style_root is not None else None
    return node.get("typeface") if node is not None else None


def effective_fonts(root, theme, defaults):
    """Map effective Latin font -> sample text for every non-empty run on a slide."""
    found = {}
    for shape in root.iter():
        if shape.tag == q("p:sp"):
            bodies = [b for b in [shape.find("p:txBody", NS)] if b is not None]
            ph = shape.find("p:nvSpPr/p:nvPr/p:ph", NS)
            if ph is None:
                fallback = defaults["other"]
            else:
                fallback = defaults["title"] if ph.get("type") in ("title", "ctrTitle") else defaults["body"]
        elif shape.tag == q("p:graphicFrame"):
            bodies, fallback = list(shape.iter(q("a:txBody"))), defaults["other"]
        else:
            continue
        for body in bodies:
            list_style = body.find("a:lstStyle", NS)
            for para in body.findall("a:p", NS):
                ppr = para.find("a:pPr", NS)
                level = int(ppr.get("lvl", "0")) + 1 if ppr is not None else 1
                inherited = style_latin(list_style, f"a:lvl{level}pPr/a:defRPr/a:latin") or fallback
                for run in list(para.findall("a:r", NS)) + list(para.findall("a:fld", NS)):
                    text = text_of(run)
                    if not text.strip():
                        continue
                    explicit = style_latin(run, "a:rPr/a:latin")
                    face = theme.font(explicit or inherited or "+mn-lt")
                    found.setdefault(face, text.strip()[:40])
    return found


def morph_status(root):
    for transition in root.iter(q("p:transition")):
        morph = transition.find("p159:morph", NS)
        if morph is not None:
            return morph.get("option"), transition.get("{%s}dur" % NS["p14"])
    return None, None


def top_objects(root):
    out = []
    for child in root.find("p:cSld/p:spTree", NS):
        if local(child) in ("nvGrpSpPr", "grpSpPr", "extLst"):
            continue
        if child.tag == q("mc:AlternateContent"):
            choice = child.find("mc:Choice", NS)
            child = choice[0] if choice is not None and len(choice) else child
        out.append(child)
    return out


def object_kind(elem):
    name = local(elem)
    if name == "sp":
        return "text" if text_of(elem).strip() else "shape"
    if name == "graphicFrame":
        data = elem.find("a:graphic/a:graphicData", NS)
        uri = data.get("uri", "") if data is not None else ""
        return "table" if uri.endswith("/table") else "chart" if uri.endswith("/chart") else "graphicFrame"
    return {"pic": "picture", "grpSp": "group", "cxnSp": "connector", "contentPart": "ink"}.get(name, name)


def shape_names(root):
    return {c.get("name") for c in root.iter(q("p:cNvPr")) if c.get("name")}


def title_shape(root, wanted=None):
    candidates = []
    for sp in root.iter(q("p:sp")):
        cnv = sp.find("p:nvSpPr/p:cNvPr", NS)
        name = cnv.get("name", "") if cnv is not None else ""
        if wanted:
            if name == wanted:
                return sp
            continue
        if not text_of(sp).strip():
            continue
        ph = sp.find("p:nvSpPr/p:nvPr/p:ph", NS)
        sizes = [int(r.get("sz")) for r in sp.iter(q("a:rPr")) if r.get("sz", "").isdigit()]
        off = sp.find("p:spPr/a:xfrm/a:off", NS)
        y = int(off.get("y", "0")) if off is not None else 10 ** 12
        if ph is not None and ph.get("type") in ("title", "ctrTitle"):
            candidates.append((-1, sp))
        elif sizes and max(sizes) >= TITLE_MIN_SZ:
            candidates.append((y, sp))
    return min(candidates, key=lambda c: c[0])[1] if candidates else None


def title_colors(shape, theme):
    colors = set()
    for run in shape.iter(q("a:r")):
        if text_of(run).strip():
            colors.add(resolve_color(run.find("a:rPr/a:solidFill", NS), theme))
    return colors


def gif_pictures(root, rels):
    out = []
    for pic in root.iter(q("p:pic")):
        blip = pic.find("p:blipFill/a:blip", NS)
        target = rels.get(blip.get("{%s}embed" % NS["r"])) if blip is not None else None
        if target and target.lower().endswith(".gif"):
            out.append((pic, target))
    return out



def video_pictures(root, rels):
    """Embedded video: a p:pic whose nvPr carries a:videoFile; its blip is the poster frame (v0.3, Ruby 2026-12-05)."""
    out = []
    for pic in root.iter(q("p:pic")):
        if pic.find("p:nvPicPr/p:nvPr/a:videoFile", NS) is None:
            continue
        blip = pic.find("p:blipFill/a:blip", NS)
        out.append((pic, rels.get(blip.get("{%s}embed" % NS["r"])) if blip is not None else None))
    return out


def media_size(data):
    """(width, height) from a GIF or PNG header; None for other formats."""
    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        return struct.unpack("<HH", data[6:10])
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        return struct.unpack(">II", data[16:24])
    return None

def check_background(elem, theme, label, errors, required=False):
    bg = elem.find("p:cSld/p:bg", NS)
    if bg is None:
        if required:
            errors.append(f"{label}: no background fill; expected solid #{BACKGROUND}")
        return
    color = resolve_color(bg.find("p:bgPr/a:solidFill", NS), theme)
    if color != BACKGROUND:
        errors.append(f"{label}: background is not a solid #{BACKGROUND} fill")


def check_gif_hero(z, number, root, objects, gifs, errors, warnings, annotation=None, title=None):
    top_gifs = [(pic, target) for pic, target in gifs if any(pic is obj for obj in objects)]
    if annotation:
        # v0.3: a declared, justified composition: GIF(s) dominant plus minimal annotation (W09 s7, s8)
        if not top_gifs or len(top_gifs) != len(gifs):
            errors.append(f"Slide {number}: annotated GIF slide needs its GIFs as top-level pictures (found {len(gifs)})")
            return
        gif_ids = {id(pic) for pic, _ in top_gifs}
        kinds = [object_kind(obj) for obj in objects if id(obj) not in gif_ids]
        extra = [k for k in kinds if k not in ("text", "shape", "connector", "group")]
        if extra:
            errors.append(f"Slide {number}: annotated GIF slide has non-annotation objects {extra}")
        words = sum(len(text_of(obj).split()) for obj in objects if id(obj) not in gif_ids and obj is not title)
        if words > ANNOTATION_WORDS:
            warnings.append(f"Slide {number}: {words} annotation words beside the GIF (> {ANNOTATION_WORDS}); "
                            "move detail to the notes")
        total = 0
        for pic, target in top_gifs:
            ext = pic.find("p:spPr/a:xfrm/a:ext", NS)
            if ext is not None:
                total += int(ext.get("cx", "0")) * int(ext.get("cy", "0")) / SLIDE_AREA
            check_gif_geometry(z, number, pic, target, errors, warnings, area_check=False)
        if total < GIF_MIN_AREA:
            warnings.append(f"Slide {number}: GIFs cover {total:.0%} of the canvas; evidence should dominate")
        return
    if len(gifs) != 1 or len(top_gifs) != 1:
        errors.append(f"Slide {number}: GIF hero needs exactly one top-level embedded GIF (found {len(gifs)}); "
                      "declare media_annotation for a justified grid or annotated composition")
        return
    pic, target = top_gifs[0]
    others = [object_kind(obj) for obj in objects if obj is not pic]
    extra = [k for k in others if k != "text"] + (["text"] * (others.count("text") - 1) if others.count("text") > 1 else [])
    if extra:
        errors.append(f"Slide {number}: GIF hero has extra content objects {extra}; allowed: one GIF plus one short title "
                      "(or declare media_annotation)")
    check_gif_geometry(z, number, pic, target, errors, warnings)


def check_gif_geometry(z, number, pic, target, errors, warnings, area_check=True):
    ext = pic.find("p:spPr/a:xfrm/a:ext", NS)
    if ext is None:
        warnings.append(f"Slide {number}: GIF geometry not set on the picture; size/aspect not checked")
        return
    cx, cy = int(ext.get("cx", "0")), int(ext.get("cy", "0"))
    if area_check and cx * cy / SLIDE_AREA < GIF_MIN_AREA:
        warnings.append(f"Slide {number}: GIF covers {cx * cy / SLIDE_AREA:.0%} of the canvas; it should own the content area")
    size = media_size(z.read(target)) if target and target in z.namelist() else None
    if size is None or cy == 0:
        return
    width, height = size
    crop = pic.find("p:blipFill/a:srcRect", NS)
    l, t, r, b = (int(crop.get(k, "0")) if crop is not None else 0 for k in "ltrb")
    if any((l, t, r, b)):
        warnings.append(f"Slide {number}: GIF is cropped (srcRect); confirm no scientifically relevant region is lost")
    visible_w, visible_h = width * (1 - (l + r) / 100000), height * (1 - (t + b) / 100000)
    if visible_w > 0 and visible_h > 0 and abs((cx / cy) / (visible_w / visible_h) - 1) > ASPECT_TOLERANCE:
        errors.append(f"Slide {number}: GIF/video aspect ratio distorted (shown {cx / cy:.3f}, source {visible_w / visible_h:.3f})")


def string_field(row, key, number, errors, required=False):
    value = row.get(key)
    if value is None:
        if required:
            errors.append(f"Slide {number}: missing '{key}'")
        return None
    if not isinstance(value, str) or not value.strip():
        errors.append(f"Slide {number}: '{key}' must be a non-empty string")
        return None
    return value.strip()


def string_list(row, key, number, errors):
    value = row.get(key)
    if value is None:
        return []
    value = [value] if isinstance(value, str) else value
    if not isinstance(value, list) or not all(isinstance(v, str) and v.strip() for v in value):
        errors.append(f"Slide {number}: '{key}' must be a string or a list of non-empty strings")
        return []
    return [v.strip() for v in value]


def check_manifest_rows(rows, errors, warnings):
    """Row-level declarations that do not depend on slide XML. Returns normalized rows."""
    normalized, sessions, colors, subsections = [], {}, {}, {}
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"Manifest row {index}: not an object")
            normalized.append({"number": index})
            continue
        number = row.get("number")
        if number != index:
            errors.append(f"Manifest row {index}: slide number mismatch ({number!r})")
        n = index
        role = string_field(row, "role", n, errors, required=True)
        if role and role not in ROLES:
            errors.append(f"Slide {n}: unknown role '{role}'")
        message = string_field(row, "message", n, errors, required=True)
        if message and (len(message) > 160 or re.search(r"[.!?;]\s+\S", message)):
            warnings.append(f"Slide {n}: message looks like more than one sentence (Mentor Lens 8: one-sentence explanation)")
        focal = row.get("focal_points")
        if not isinstance(focal, int) or isinstance(focal, bool) or not 0 <= focal <= 3:
            errors.append(f"Slide {n}: focal_points must be an integer from 0 to 3")
        session = string_field(row, "session", n, errors)
        subsection = string_field(row, "subsection", n, errors)
        raw_color = string_field(row, "session_color", n, errors)
        color = raw_color.lstrip("#").upper() if raw_color else None
        if session:
            if not color or not re.fullmatch(r"[0-9A-F]{6}", color):
                errors.append(f"Slide {n}: session '{session}' needs session_color as RRGGBB")
                color = None
            elif session in sessions and sessions[session] != color:
                errors.append(f"Slide {n}: session '{session}' changed color")
            elif color in colors and colors[color] != session:
                errors.append(f"Slide {n}: color {color} reused by another major session ('{colors[color]}')")
            else:
                sessions[session], colors[color] = color, session
            if subsection:
                if subsections.setdefault(subsection, session) != session:
                    errors.append(f"Slide {n}: subsection '{subsection}' appears under two sessions")
        else:
            if subsection:
                errors.append(f"Slide {n}: subsection '{subsection}' needs its parent 'session'")
            if raw_color:
                errors.append(f"Slide {n}: session_color given without 'session'")
            if role and role != "cover":
                warnings.append(f"Slide {n}: no session declared; title color not checked")
        visual = string_field(row, "visual", n, errors)
        if visual and visual not in VISUALS:
            warnings.append(f"Slide {n}: visual '{visual}' is not in the visual grammar {sorted(VISUALS)}")
        string_field(row, "beat", n, errors)
        annotation = string_field(row, "media_annotation", n, errors)
        if annotation and role != "gif":
            warnings.append(f"Slide {n}: media_annotation only applies to role 'gif'")
        if "backup" in row and not isinstance(row["backup"], bool):
            errors.append(f"Slide {n}: 'backup' must be true or false")
        build_of = row.get("build_of")
        if build_of is not None and (not isinstance(build_of, int) or isinstance(build_of, bool) or not 0 < build_of < n):
            errors.append(f"Slide {n}: 'build_of' must be the number of an earlier slide")
        exception = string_field(row, "transition_exception", n, errors)
        font_exception = string_field(row, "font_exception", n, errors)
        title_name = string_field(row, "title_shape", n, errors)
        evidence = string_list(row, "evidence", n, errors)
        claim = string_field(row, "claim_status", n, errors)
        sources = string_list(row, "info_source", n, errors)
        if role in EVIDENCE_ROLES:
            if claim not in CLAIM_STATUS:
                errors.append(f"Slide {n}: claim_status must be one of {sorted(CLAIM_STATUS)}")
            if not sources or any(s not in INFO_SOURCES for s in sources):
                errors.append(f"Slide {n}: info_source must list values from {sorted(INFO_SOURCES)} (Mentor Lens 2)")
            if claim == "verified" and not evidence:
                errors.append(f"Slide {n}: verified claim without traceable evidence")
            elif role == "gif" and not evidence:
                errors.append(f"Slide {n}: GIF provenance missing")
            elif not evidence:
                warnings.append(f"Slide {n}: no evidence provenance declared")
        normalized.append({"number": n, "role": role, "session": session, "color": color, "exception": exception,
                           "font_exception": font_exception, "title_shape": title_name, "claim": claim,
                           "annotation": annotation if role == "gif" else None, "beat": row.get("beat")})
    return normalized


def check_deck_manifest(manifest, rows, errors, warnings):
    if manifest.get("scope") == "sample":
        # Gate C sample slides are not a deck: completeness rules become reminders, everything else still applies
        deck_errors = []
        check_deck_completeness(manifest, rows, deck_errors, warnings)
        warnings.extend(f"{e} [sample scope: not enforced]" for e in deck_errors)
        return
    check_deck_completeness(manifest, rows, errors, warnings)


def check_deck_completeness(manifest, rows, errors, warnings):
    roles = [r.get("role") for r in rows]
    if "science" not in roles:
        errors.append("Deck: no 'science' slide (Mentor Lens 7: >= 1 science-thread slide before presentation freeze)")
    if not {"limitations", "next"} & set(roles):
        errors.append("Deck: no 'limitations' or 'next' slide (Mentor Lens 8: limitations and evidence-based next steps)")
    narrative = manifest.get("narrative")
    if narrative is not None:
        beats = narrative.get("beats") if isinstance(narrative, dict) else None
        ids = [b.get("id") for b in beats if isinstance(b, dict)] if isinstance(beats, list) else None
        if not ids or not all(isinstance(i, str) and i for i in ids) or len(set(ids)) != len(ids):
            errors.append("Deck: 'narrative.beats' must be a list of objects with unique string 'id's")
        else:
            for r in rows:
                if r.get("beat") and r["beat"] not in ids:
                    warnings.append(f"Slide {r['number']}: beat '{r['beat']}' is not in narrative.beats")
    lens = manifest.get("mentor_lens")
    if not isinstance(lens, dict):
        errors.append(f"Deck: missing 'mentor_lens' verdicts for lenses {list(LENS_KEYS)} (CONTEXT/MENTOR_LENS.md section D)")
        return
    for key in LENS_KEYS:
        entry = lens.get(key)
        verdict = entry.get("verdict") if isinstance(entry, dict) else None
        if not isinstance(verdict, str) or verdict.upper() not in VERDICTS:
            errors.append(f"Deck: Mentor Lens {key} needs a verdict in {sorted(VERDICTS)}")
        elif verdict.upper() == "BLOCKER":
            errors.append(f"Deck: Mentor Lens {key} is BLOCKER; resolve or scope it out before deck freeze")
        elif verdict.upper() == "CONCERN":
            warnings.append(f"Deck: Mentor Lens {key} CONCERN: {entry.get('note', '')}".rstrip(": "))



def check_text_floor(path, errors, warnings):
    """Visible native text under MIN_TEXT_PT is an error. Sizes and visibility come from audit_deck (the same
    inheritance chain; hidden and off-canvas staging text excluded). Text inside images is judged at visual review."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import audit_deck
        slides, _ = audit_deck.analyse(path)
    except Exception as exc:  # a deck the audit cannot parse: report, do not pass silently
        warnings.append(f"Deck: {MIN_TEXT_PT:g} pt text floor not checked ({type(exc).__name__}: {exc})")
        return
    for s in slides:
        small = [v for v in s["sizes"] if v < MIN_TEXT_PT]
        if small:
            errors.append(f"Slide {s['number']}: {len(small)} visible words under {MIN_TEXT_PT:g} pt "
                          f"(smallest {min(small):g} pt); Ruby's floor is {MIN_TEXT_PT:g} pt")


def check(path, manifest_path=None):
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

        pres = xml(z, "ppt/presentation.xml")
        size = pres.find("p:sldSz", NS)
        if size is None or (size.get("cx"), size.get("cy")) != CANVAS:
            errors.append("Canvas is not the source 16:9 size")
        pres_rels = part_rels(z, "ppt/presentation.xml")
        slide_parts = []
        for item in pres.findall("p:sldIdLst/p:sldId", NS):
            target = pres_rels.get(item.get("{%s}id" % NS["r"]), "")
            if target in names:
                slide_parts.append(target)
            else:
                errors.append(f"Missing slide target: {target or item.get('id')}")
        if not slide_parts:
            errors.append("No slides in presentation order")

        master_part = next((t for t in pres_rels.values() if "/slideMasters/" in t), "ppt/slideMasters/slideMaster1.xml")
        master = xml(z, master_part)
        theme = Theme(z, master_part, master)
        defaults = {"title": style_latin(master, "p:txStyles/p:titleStyle/a:lvl1pPr/a:defRPr/a:latin"),
                    "body": style_latin(master, "p:txStyles/p:bodyStyle/a:lvl1pPr/a:defRPr/a:latin"),
                    "other": style_latin(pres, "p:defaultTextStyle/a:lvl1pPr/a:defRPr/a:latin")}
        check_background(master, theme, "Slide master", errors, required=True)
        for layout in sorted(t for t in part_rels(z, master_part).values() if "/slideLayouts/" in t):
            check_background(xml(z, layout), theme, posixpath.basename(layout), errors)

        manifest, rows = None, []
        if manifest_path:
            try:
                manifest = json.loads(Path(manifest_path).read_text())
            except (OSError, ValueError) as exc:
                errors.append(f"Manifest unreadable: {exc}")
            if manifest is not None and not (isinstance(manifest, dict) and isinstance(manifest.get("slides"), list)):
                errors.append("Manifest must be an object with a 'slides' list")
                manifest = None
            if manifest is not None:
                if len(manifest["slides"]) != len(slide_parts):
                    errors.append("Manifest slide count differs from PPTX")
                rows = check_manifest_rows(manifest["slides"], errors, warnings)
        covers = {r["number"] for r in rows if r.get("role") == "cover"} if manifest is not None else {1}

        slide_data, previous_names = [], set()
        for number, part in enumerate(slide_parts, 1):
            root = xml(z, part)
            row = rows[number - 1] if number <= len(rows) else {}
            check_background(root, theme, f"Slide {number}", errors)
            text = text_of(root)

            fonts = effective_fonts(root, theme, defaults)
            expected = COVER_FONT if number in covers else BODY_FONT
            rels = part_rels(z, part)
            for chart in (t for t in rels.values() if "/charts/" in t and t in names):
                for latin in xml(z, chart).iter(q("a:latin")):
                    fonts.setdefault(theme.font(latin.get("typeface", "")), f"[chart {posixpath.basename(chart)}]")
            for face, sample in sorted(fonts.items()):
                if face != expected:
                    problem = f"Slide {number}: text in {face!r} (e.g. {sample!r}); expected {expected}"
                    if row.get("font_exception"):
                        warnings.append(f"{problem}; declared exception: {row['font_exception']}")
                    else:
                        errors.append(problem)

            option, duration = morph_status(root)
            if (option, duration) != ("byObject", MORPH_MS):
                problem = f"Slide {number}: missing source-style 2-second byObject Morph (found {option}, {duration})"
                if row.get("exception"):
                    warnings.append(f"{problem}; declared exception: {row['exception']}")
                else:
                    errors.append(problem)

            for target in rels.values():
                if target not in names:
                    errors.append(f"Slide {number}: missing relationship target {target}")
            gif_targets = sorted({t for t in rels.values() if t.lower().endswith(".gif")})
            for target in gif_targets:
                if target in names and not z.read(target).startswith((b"GIF87a", b"GIF89a")):
                    errors.append(f"Slide {number}: invalid GIF bytes in {target}")
            csld = root.find("p:cSld", NS)
            if csld is not None and csld.get("name", "").startswith("EXAMPLE "):
                errors.append(f"Slide {number}: still marked as a template example ({csld.get('name')!r}); replace "
                              "every text, number and medium, then clear the marker (draw.Deck.adopt_example)")
            objects = top_objects(root)
            kinds = [object_kind(o) for o in objects]
            gifs = gif_pictures(root, rels)
            videos = video_pictures(root, rels)
            timed = {t.get("spid") for v in root.iter(q("p:video")) for t in v.iter(q("p:spTgt"))}
            for pic, poster in videos:
                spid = pic.find("p:nvPicPr/p:cNvPr", NS).get("id")
                if poster is None:
                    errors.append(f"Slide {number}: embedded video has no poster frame")
                if spid not in timed:
                    warnings.append(f"Slide {number}: embedded video has no p:video timing node; PowerPoint may show "
                                    "it without play controls")

            names_here = shape_names(root)
            shared = sorted(names_here & previous_names)
            previous_names = names_here
            title_color = None

            if row:
                role = row.get("role")
                if role == "gif":
                    check_gif_hero(z, number, root, objects, gifs + videos, errors, warnings, row.get("annotation"),
                                   title_shape(root, row.get("title_shape")))
                elif gifs or gif_targets or videos:
                    errors.append(f"Slide {number}: embedded GIF or video requires role=gif (animated evidence)")
                if role == "morph" and not shared:
                    warnings.append(f"Slide {number}: no object names shared with the previous slide; Morph will not move objects")
                if row.get("claim") in ("hypothesis", "missing evidence") and not UNPROVEN_LABEL.search(text):
                    errors.append(f"Slide {number}: {row['claim']} slide must be visibly labelled "
                                  "(hypothesis / plan / proposed / open question / not yet tested)")
                if row.get("color"):
                    shape = title_shape(root, row.get("title_shape"))
                    if shape is None:
                        errors.append(f"Slide {number}: no title found to check session color (set 'title_shape')")
                    else:
                        resolved = title_colors(shape, theme)
                        title_color = sorted(c or "unresolved" for c in resolved)
                        if None in resolved:
                            errors.append(f"Slide {number}: title color inherited or unsupported; set explicit #{row['color']}")
                        elif not resolved or not all(close_color(c, row["color"]) for c in resolved):
                            errors.append(f"Slide {number}: title color {title_color} differs from session color {row['color']}")

            slide_data.append({"number": number, "part": part, "text": text[:200], "fonts": sorted(fonts),
                               "objects": kinds, "gif_targets": gif_targets,
                               "morph": f"{option}/{duration}" if option else None,
                               "shared_names_with_previous": shared, "title_color": title_color})

        if manifest is not None:
            check_deck_manifest(manifest, rows, errors, warnings)

        if "docProps/app.xml" in names:
            declared = re.search(rb"<Slides>(\d+)</Slides>", z.read("docProps/app.xml"))
            if declared and int(declared.group(1)) != len(slide_parts):
                warnings.append(f"docProps/app.xml declares {int(declared.group(1))} slides; deck has {len(slide_parts)} "
                                "(stale metadata; PowerPoint rewrites it on save)")

    if not any(e.startswith(("Corrupt ZIP", "Invalid XML", "Missing slide", "No slides")) for e in errors):
        check_text_floor(path, errors, warnings)
    return {"inspector_version": VERSION, "file": str(path), "slides": slide_data, "errors": errors,
            "warnings": warnings, "playback_verified": False, "not_checked": NOT_CHECKED}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--strict", action="store_true", help="Exit nonzero on errors")
    args = parser.parse_args()
    try:
        report = check(args.pptx, args.manifest)
    except Exception as exc:  # report, never crash: a crash is not a pass
        report = {"inspector_version": VERSION, "file": str(args.pptx), "slides": [], "warnings": [],
                  "errors": [f"Inspector failure: {type(exc).__name__}: {exc}"], "playback_verified": False}
    print(json.dumps(report, indent=2, ensure_ascii=False))
    if args.strict and report["errors"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
