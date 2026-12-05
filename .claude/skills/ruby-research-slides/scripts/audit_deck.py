#!/usr/bin/env python3
"""Presentation-quality audit for Ruby-style decks (v0.3). Diagnostics only, never a gate.

The structural inspector (inspect_pptx.py) checks what a deck *declares*. This audit measures what
the slides actually *show*: visible words (speaker notes excluded), text blocks and panels, font
sizes, prose paragraphs, media and its area, GIF frame rate and loop length, composition class,
repeated layouts, duplicated content, Morph build states, estimated salient elements, and
deck-level burden and narrative placement. Values are compared with a reference profile computed
from Ruby's approved decks (--calibrate); nothing here is a hard limit.

    python3 -I audit_deck.py deck.pptx [--manifest m.json] [--profile ../references/reference-profile.json]
                             [--json out.json] [--md out.md]
    python3 -I audit_deck.py --calibrate deck1.pptx deck2.pptx ... --out reference-profile.json

Approximations: font sizes resolve run -> shape list style -> layout/master placeholder -> master
text styles / presentation defaults -> 18 pt, scaled by normAutofit; chart text is not counted;
'symbolic' blocks (code, equations, ASCII diagrams) are detected by a character heuristic;
salient-element counts and composition classes are heuristics for a reviewer, not judgments.
"""

import argparse
import json
import posixpath
import re
import statistics
import struct
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inspect_pptx as ip  # noqa: E402  (shared OOXML helpers)

VERSION = "0.3"
NS, q, local = ip.NS, ip.q, ip.local
W, H = 12192000, 6858000
WORD = re.compile(r"[A-Za-z0-9À-ɏ]+(?:['’./\-][A-Za-z0-9]+)*|[一-鿿]")
SYMBOLS = set("=(){}[]<>_:;#|→←↓↑⇒∑∫Δθλ≤≥≠∈∀")
STOP = set("the a an and or of to in on for with is are be by at as from that this it its not no but into than then "
           "when where what which who how why can does do did was were has have had will would our we they their".split())
BACKUP_TITLE = re.compile(r"^\s*(backup|appendix)\b", re.I)
SMALL_PT, PROSE_WORDS, BIG_PT = 12.0, 20, 40.0
METRICS = ("words", "words_small", "text_blocks", "longest_block", "prose_paragraphs", "panels", "boxes", "salient")


# ------------------------------------------------------------------ geometry
def xfrm_of(elem):
    node = elem.find("p:xfrm", NS) if local(elem) == "graphicFrame" else elem.find("*/a:xfrm", NS)
    if node is None:
        return None
    off, ext = node.find("a:off", NS), node.find("a:ext", NS)
    if off is None or ext is None:
        return None
    return [int(off.get("x", 0)), int(off.get("y", 0)), int(ext.get("cx", 0)), int(ext.get("cy", 0))], node


def group_map(grp, outer):
    got = xfrm_of(grp)
    if got is None:
        return outer
    (x, y, w, h), node = got
    ch_off, ch_ext = node.find("a:chOff", NS), node.find("a:chExt", NS)
    if ch_off is None or ch_ext is None or not int(ch_ext.get("cx", 0)) or not int(ch_ext.get("cy", 0)):
        return outer
    cx, cy, cw, chh = (int(ch_off.get("x", 0)), int(ch_off.get("y", 0)), int(ch_ext.get("cx")), int(ch_ext.get("cy")))

    def inner(box):
        bx, by, bw, bh = box
        return outer([x + (bx - cx) * w / cw, y + (by - cy) * h / chh, bw * w / cw, bh * h / chh])
    return inner


def children(container):
    for child in container:
        if child.tag == q("mc:AlternateContent"):
            choice = child.find("mc:Choice", NS)
            yield from (choice if choice is not None else [])
        elif local(child) not in ("nvGrpSpPr", "grpSpPr", "extLst"):
            yield child


def hidden(elem):
    cnv = next(elem.iter(q("p:cNvPr")), None)
    return cnv is not None and cnv.get("hidden") in ("1", "true")


def offstage(box):
    """Entirely outside the canvas: Morph staging, never seen by the audience."""
    return box is not None and area(box) == 0


def walk(container, mapping=lambda b: b, visible_only=True):
    """Yield (element, slide-space box) for every visible leaf shape, descending into groups."""
    for child in children(container):
        if visible_only and hidden(child):
            continue
        if local(child) == "grpSp":
            yield from walk(child, group_map(child, mapping), visible_only)
        else:
            got = xfrm_of(child)
            box = mapping(got[0]) if got else None
            if visible_only and offstage(box):
                continue
            yield child, box


def area(box):
    if not box:
        return 0.0
    x, y, w, h = box
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    return max(0, x1 - x0) * max(0, y1 - y0) / (W * H)


# ------------------------------------------------------------------ text and sizes
def lvl_size(style, level):
    if style is None:
        return None
    node = style.find(f"a:lvl{level}pPr/a:defRPr", NS)
    return int(node.get("sz")) / 100 if node is not None and node.get("sz", "").isdigit() else None


class SizeContext:
    def __init__(self, z, slide_part, master, pres):
        rels = ip.part_rels(z, slide_part)
        layout_part = next((t for t in rels.values() if "/slideLayouts/" in t), None)
        self.layout = ip.xml(z, layout_part) if layout_part and layout_part in z.namelist() else None
        self.master, self.pres = master, pres

    @staticmethod
    def _ph_style(root, ph_type, idx):
        if root is None:
            return None
        for sp in root.iter(q("p:sp")):
            ph = sp.find("p:nvSpPr/p:nvPr/p:ph", NS)
            if ph is None:
                continue
            same_type = (ph.get("type") or "body") == ph_type or (ph_type in ("title", "ctrTitle") and
                                                                  ph.get("type") in ("title", "ctrTitle"))
            if same_type or (idx is not None and ph.get("idx") == idx):
                return sp.find("p:txBody/a:lstStyle", NS)
        return None

    def size(self, shape, body, level):
        found = lvl_size(body.find("a:lstStyle", NS), level)
        if found:
            return found
        ph = shape.find("p:nvSpPr/p:nvPr/p:ph", NS) if local(shape) == "sp" else None
        if ph is not None:
            kind, idx = ph.get("type") or "body", ph.get("idx")
            for root in (self.layout, self.master):
                found = lvl_size(self._ph_style(root, kind, idx), level)
                if found:
                    return found
            style = "titleStyle" if kind in ("title", "ctrTitle") else "bodyStyle"
            found = lvl_size(self.master.find(f"p:txStyles/p:{style}", NS), level)
        else:
            found = (lvl_size(self.pres.find("p:defaultTextStyle", NS), level)
                     or lvl_size(self.master.find("p:txStyles/p:otherStyle", NS), level))
        return found or 18.0


def symbolic(text):
    chars = [c for c in text if not c.isspace()]
    if not chars:
        return False
    lines = [l for l in text.splitlines() if l.strip()]
    indented = sum(1 for l in lines if re.match(r"^\s{2,}\S", l))
    return sum(c in SYMBOLS for c in chars) / len(chars) >= 0.05 or (len(lines) >= 3 and indented / len(lines) >= 0.4)


def text_bodies(elem):
    if local(elem) == "sp":
        body = elem.find("p:txBody", NS)
        return [body] if body is not None else []
    if local(elem) == "graphicFrame":
        return list(elem.iter(q("a:txBody")))
    return []


def block_stats(elem, ctx):
    """Words, per-word sizes, paragraphs for one leaf shape (all its text bodies)."""
    words, sizes, paragraphs = 0, [], []
    block_stats.big_digit = False
    for body in text_bodies(elem):
        scale = 1.0
        fit = body.find("a:bodyPr/a:normAutofit", NS)
        if fit is not None and fit.get("fontScale", "").isdigit():
            scale = int(fit.get("fontScale")) / 100000
        for para in body.findall("a:p", NS):
            ppr = para.find("a:pPr", NS)
            level = int(ppr.get("lvl", "0")) + 1 if ppr is not None else 1
            default = ctx.size(elem, body, level) if local(elem) == "sp" else 18.0
            ptext, pwords = "", 0
            for run in list(para.findall("a:r", NS)) + list(para.findall("a:fld", NS)):
                text = ip.text_of(run)
                rpr = run.find("a:rPr", NS)
                sz = int(rpr.get("sz")) / 100 if rpr is not None and rpr.get("sz", "").isdigit() else default
                n = len(WORD.findall(text))
                if sz * scale >= BIG_PT and re.search(r"\d", text):
                    block_stats.big_digit = True
                pwords += n
                sizes += [sz * scale] * n
                ptext += text
            if ptext.strip():
                paragraphs.append((ptext, pwords))
            words += pwords
    return words, sizes, paragraphs


def is_txbox(sp):
    cnv = sp.find("p:nvSpPr/p:cNvSpPr", NS)
    return cnv is not None and cnv.get("txBox") == "1"


def is_panel(sp):
    """A filled or outlined non-text-box shape (the 'text in a colored box' pattern)."""
    if local(sp) != "sp" or is_txbox(sp):
        return False
    sppr = sp.find("p:spPr", NS)
    if sppr is None:
        return False
    filled = any(sppr.find(f"a:{k}", NS) is not None for k in ("solidFill", "gradFill", "pattFill", "blipFill"))
    if sppr.find("a:noFill", NS) is None and not filled:
        ref = sp.find("p:style/a:fillRef", NS)
        filled = ref is not None and ref.get("idx", "0") != "0"
    line = sppr.find("a:ln", NS)
    outlined = line is not None and line.find("a:noFill", NS) is None and len(line)
    if line is None:
        ref = sp.find("p:style/a:lnRef", NS)
        outlined = ref is not None and ref.get("idx", "0") != "0"
    return bool(filled or outlined)


# ------------------------------------------------------------------ media
def gif_info(data):
    if not data.startswith((b"GIF87a", b"GIF89a")) or len(data) < 13:
        return None
    width, height = struct.unpack("<HH", data[6:10])
    pos, flags = 13, data[10]
    if flags & 0x80:
        pos += 3 * 2 ** ((flags & 7) + 1)
    delays, pending = [], 0
    try:
        while pos < len(data):
            block = data[pos]
            if block == 0x21:
                label, pos = data[pos + 1], pos + 2
                if label == 0xF9:
                    pending = struct.unpack("<H", data[pos + 2:pos + 4])[0]
                while data[pos]:
                    pos += data[pos] + 1
                pos += 1
            elif block == 0x2C:
                delays.append(pending)
                pending, packed, pos = 0, data[pos + 9], pos + 10
                if packed & 0x80:
                    pos += 3 * 2 ** ((packed & 7) + 1)
                pos += 1
                while data[pos]:
                    pos += data[pos] + 1
                pos += 1
            else:
                break
    except IndexError:
        pass
    timed = [d for d in delays if d > 0]
    median = statistics.median(timed) if timed else 0
    return {"width": width, "height": height, "frames": len(delays), "loop_s": round(sum(delays) / 100, 1),
            "fps_median": round(100 / median, 1) if median else None, "zero_delay_frames": len(delays) - len(timed)}


# ------------------------------------------------------------------ per-slide analysis
def slide_title(root):
    shape = ip.title_shape(root)
    return ip.text_of(shape).strip() if shape is not None else "", shape


def content_words(text):
    return {w.lower() for w in WORD.findall(text) if len(w) > 3 and w.lower() not in STOP}


def notes_words(z, part):
    for target in ip.part_rels(z, part).values():
        if "/notesSlides/" in target and target in z.namelist():
            root = ip.xml(z, target)
            total = 0
            for sp in root.iter(q("p:sp")):
                ph = sp.find("p:nvSpPr/p:nvPr/p:ph", NS)
                if ph is not None and ph.get("type") in ("sldImg", "sldNum", "hdr", "ftr", "dt"):
                    continue
                total += len(WORD.findall(ip.text_of(sp)))
            return total
    return 0


def analyse_slide(z, number, part, master, theme, pres, media_cache):
    root = ip.xml(z, part)
    rels = ip.part_rels(z, part)
    ctx = SizeContext(z, part, master, pres)
    title, tshape = slide_title(root)
    tree = root.find("p:cSld/p:spTree", NS)
    s = {"number": number, "title": title[:90], "words": 0, "words_small": 0, "sizes": [], "text_blocks": 0,
         "longest_block": 0, "prose_paragraphs": 0, "symbolic_words": 0, "panels": 0, "boxes": 0, "big_numbers": 0,
         "pictures": 0, "gifs": [], "media_area": 0.0, "charts": 0, "tables": 0, "drawn": 0, "connectors": 0,
         "notes_words": notes_words(z, part), "_media": set(), "_text": ""}
    all_text = []
    s["offstage"] = sum(1 for e, b in walk(tree, visible_only=False) if offstage(b) or hidden(e))
    for elem, box in walk(tree):
        kind = local(elem)
        if kind == "pic":
            s["pictures"] += 1
            s["media_area"] += area(box)
            blip = elem.find("p:blipFill/a:blip", NS)
            target = rels.get(blip.get("{%s}embed" % NS["r"])) if blip is not None else None
            if target:
                s["_media"].add(target)
                if target.lower().endswith(".gif") and target in z.namelist():
                    if target not in media_cache:
                        media_cache[target] = gif_info(z.read(target))
                    info = dict(media_cache[target] or {})
                    info.update(target=posixpath.basename(target), area=round(area(box), 2))
                    s["gifs"].append(info)
            continue
        if kind == "cxnSp":
            s["connectors"] += 1
            continue
        if kind == "graphicFrame":
            uri = elem.find("a:graphic/a:graphicData", NS)
            uri = uri.get("uri", "") if uri is not None else ""
            s["charts"] += uri.endswith("/chart")
            s["tables"] += uri.endswith("/table")
        words, sizes, paragraphs = block_stats(elem, ctx)
        big_digit = block_stats.big_digit
        if kind == "sp" and not words:
            s["drawn"] += 1
            continue
        if elem is tshape or not words:
            continue
        text = "\n".join(p for p, _ in paragraphs)
        all_text.append(text)
        sym = symbolic(text)
        s["words"] += words
        s["sizes"] += sizes
        s["words_small"] += sum(1 for v in sizes if v < SMALL_PT)
        s["text_blocks"] += 1
        s["longest_block"] = max(s["longest_block"], words)
        s["symbolic_words"] += words if sym else 0
        s["prose_paragraphs"] += 0 if sym else sum(1 for _, n in paragraphs if n >= PROSE_WORDS)
        s["panels"] += kind == "sp" and is_panel(elem) and words >= 6
        s["boxes"] += kind == "sp" and is_panel(elem) and words < 6
        if big_digit:
            s["big_numbers"] += 1
    s["media_area"] = round(min(1.0, s["media_area"]), 2)
    s["_text"] = " ".join(all_text)
    s["title_words"] = len(WORD.findall(title))
    s["_title_color"] = sorted(c or "?" for c in ip.title_colors(tshape, theme)) if tshape is not None else []
    s["_layout"] = layout_signature(tree, tshape)
    s["salient"] = salient_count(tree, tshape, ctx)
    s["composition"] = composition(s)
    return s


def layout_signature(tree, tshape):
    sig = []
    for child in children(tree):
        if child is tshape or hidden(child):
            continue
        got = xfrm_of(child)
        if not got or offstage(got[0]):
            continue
        x, y, w, h = got[0]
        kind = {"pic": "M", "graphicFrame": "G", "grpSp": "D", "cxnSp": "L"}.get(local(child), "T")
        if kind == "T" and not ip.text_of(child).strip():
            kind = "S"
        sig.append(f"{kind}{round(x / W * 8)}{round(y / H * 6)}{round(w / W * 8)}{round(h / H * 6)}")
    return sorted(sig)


def salient_count(tree, tshape, ctx):
    """Top-level objects likely to compete for attention (heuristic)."""
    count = 0
    for child in children(tree):
        if child is tshape or hidden(child):
            continue
        if local(child) == "grpSp":
            leaves = list(walk(child, group_map(child, lambda b: b)))
        else:
            box = xfrm_of(child)[0] if xfrm_of(child) else None
            leaves = [] if offstage(box) else [(child, box)]
        if not leaves:
            continue
        words = sum(block_stats(e, ctx)[0] for e, _ in leaves if local(e) in ("sp", "graphicFrame"))
        media = sum(area(b) for e, b in leaves if local(e) == "pic")
        frames = [e for e, _ in leaves if local(e) == "graphicFrame"]
        big = any(max(block_stats(e, ctx)[1] or [0]) >= BIG_PT for e, _ in leaves if local(e) == "sp")
        if media >= 0.04 or frames or words >= 15 or big or (local(child) == "sp" and is_panel(child) and words >= 6):
            count += 1
    return count


def composition(s):
    if s["gifs"] and s["media_area"] >= 0.30:
        return "animation-led"
    if s["media_area"] >= 0.30:
        return "media-led"
    if s["charts"] or s["tables"]:
        return "table/chart"
    if s["big_numbers"]:
        return "big-number"
    if s["panels"] >= 2:
        return "text-panels"
    if s["boxes"] >= 3:
        return "box-diagram"
    if s["drawn"] + s["connectors"] >= 4:
        return "drawn-diagram"
    if s["media_area"] >= 0.10:
        return "figure+text"
    if s["words"] <= 12:
        return "statement"
    if s["symbolic_words"] >= 0.5 * s["words"]:
        return "symbolic-text"
    return "text"


# ------------------------------------------------------------------ deck analysis
def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if a | b else 0.0


def pct(values, p):
    values = sorted(values)
    if not values:
        return 0
    k = (len(values) - 1) * p
    lo = int(k)
    return values[lo] + (values[min(lo + 1, len(values) - 1)] - values[lo]) * (k - lo)


def analyse(path, manifest=None):
    with zipfile.ZipFile(path) as z:
        pres = ip.xml(z, "ppt/presentation.xml")
        prels = ip.part_rels(z, "ppt/presentation.xml")
        parts = [prels.get(i.get("{%s}id" % NS["r"])) for i in pres.findall("p:sldIdLst/p:sldId", NS)]
        master_part = next((t for t in prels.values() if "/slideMasters/" in t), "ppt/slideMasters/slideMaster1.xml")
        master = ip.xml(z, master_part)
        theme = ip.Theme(z, master_part, master)
        cache = {}
        slides = [analyse_slide(z, n, p, master, theme, pres, cache) for n, p in enumerate(parts, 1)]
    rows = (manifest or {}).get("slides") or []
    rows = rows if isinstance(rows, list) and len(rows) == len(slides) else []
    backup = False
    for i, s in enumerate(slides):
        row = rows[i] if rows else {}
        backup = backup or bool(row.get("backup")) or bool(BACKUP_TITLE.match(s["title"]))
        s["backup"] = backup
        s["declared_role"] = row.get("role")
        s["beat"] = row.get("beat")
        prev = slides[i - 1] if i else None
        same_title = prev is not None and s["title"] and s["title"] == prev["title"]
        s["build_state"] = bool(row.get("build_of")) or bool(
            same_title and (jaccard(content_words(s["_text"]), content_words(prev["_text"])) >= 0.5
                            or (s["_media"] & prev["_media"])))
        is_cover = row.get("role") == "cover" if rows else i == 0
        s["kind"] = ("cover" if is_cover else "divider" if (row.get("role") == "section" or
                     (s["words"] <= 8 and not s["pictures"] and not s["charts"] and not s["tables"]
                      and s["drawn"] + s["connectors"] < 3)) else "build" if s["build_state"] else "message")
    for i, s in enumerate(slides):
        s["layout_repeats"], s["content_overlaps"] = [], []
        for j in range(i):
            o = slides[j]
            chained = all(slides[k]["build_state"] for k in range(j + 1, i + 1))
            if chained or s["kind"] in ("cover", "divider") or o["kind"] in ("cover", "divider"):
                continue
            if len(s["_layout"]) >= 2 and jaccard(s["_layout"], o["_layout"]) >= 0.75:
                s["layout_repeats"].append(o["number"])
            a, b = content_words(s["_text"]), content_words(o["_text"])
            if min(len(a), len(b)) >= 12 and jaccard(a, b) >= 0.45:
                s["content_overlaps"].append(o["number"])
        if s["sizes"]:
            s["size_median"] = statistics.median(s["sizes"])
        row = rows[i] if rows else {}
        s["role_concerns"] = role_concerns(s, row)
    return slides, deck_summary(slides, manifest, theme)


def role_concerns(s, row):
    out, role = [], row.get("role")
    visual = s["pictures"] or s["charts"] or s["tables"] or s["big_numbers"] or s["drawn"] + s["connectors"] >= 4
    if role == "section" and s["words"] > 12:
        out.append(f"declared section but shows {s['words']} words besides the title")
    if role == "gif" and not s["gifs"]:
        out.append("declared gif but no GIF found")
    if role in ("finding", "evidence", "comparison", "mechanism") and not visual:
        out.append(f"declared {role} but no picture, chart, table, big number or drawn diagram")
    if role == "comparison" and s["pictures"] + s["charts"] + s["tables"] < 2 and s["panels"] >= 2:
        out.append("comparison built from text panels, not aligned evidence")
    declared = row.get("focal_points")
    if isinstance(declared, int) and s["salient"] > max(3, declared + 1):
        out.append(f"declared {declared} focal points; {s['salient']} salient objects estimated")
    elif not rows_declared(row) and s["salient"] > 3:
        out.append(f"{s['salient']} salient objects estimated")
    return out


def rows_declared(row):
    return isinstance(row.get("focal_points"), int)


def deck_summary(slides, manifest, theme):
    main = [s for s in slides if not s["backup"]]
    msgs = [s for s in main if s["kind"] == "message"]
    words = [s["words"] for s in main]
    comp = {}
    for s in main:
        if s["kind"] in ("message", "build"):
            comp[s["composition"]] = comp.get(s["composition"], 0) + 1
    content = [s for s in main if s["kind"] in ("message", "build")]
    evidence = [s for s in content if s["pictures"] or s["charts"] or s["tables"] or s["big_numbers"]]
    gifs = [g for s in main for g in s["gifs"]]
    sessions = {}
    for s in main:
        key = s["beat"] or (",".join(s["_title_color"]) if s["_title_color"] else "?")
        e = sessions.setdefault(key, {"slides": 0, "messages": 0, "words": 0, "first": s["number"]})
        e["slides"] += 1
        e["messages"] += s["kind"] == "message"
        e["words"] += s["words"]
    summary = {
        "slides": len(slides), "main_slides": len(main), "backup_slides": len(slides) - len(main),
        "dividers": sum(s["kind"] == "divider" for s in main), "build_states": sum(s["kind"] == "build" for s in main),
        "messages": len(msgs), "visible_words_main": sum(words), "title_words_main": sum(s["title_words"] for s in main), "visible_words_backup": sum(s["words"] for s in slides if s["backup"]),
        "words_per_main_slide_median": statistics.median(words) if words else 0,
        "words_per_message": round(sum(words) / len(msgs), 1) if msgs else None,
        "small_text_share": round(sum(s["words_small"] for s in main) / max(1, sum(words)), 2),
        "prose_paragraphs": sum(s["prose_paragraphs"] for s in main), "panels": sum(s["panels"] for s in main),
        "labelled_boxes": sum(s["boxes"] for s in main),
        "evidence_slide_share": round(len(evidence) / max(1, len(content)), 2),
        "composition": dict(sorted(comp.items(), key=lambda kv: -kv[1])),
        "layout_repeat_slides": sum(bool(s["layout_repeats"]) for s in main),
        "content_overlap_slides": sum(bool(s["content_overlaps"]) for s in main),
        "gif_loop_seconds": round(sum(g.get("loop_s") or 0 for g in gifs), 1),
        "gifs": [{k: g.get(k) for k in ("target", "width", "height", "frames", "fps_median", "loop_s", "area")} for g in gifs],
        "notes_words": sum(s["notes_words"] for s in slides),
        "first_evidence_position": round(evidence[0]["number"] / len(main), 2) if evidence and main else None,
        "attention_by_session_or_beat": sessions,
    }
    summary["narrative"] = narrative_check(slides, main, manifest)
    return summary


def narrative_check(slides, main, manifest):
    plan = (manifest or {}).get("narrative")
    if not isinstance(plan, dict):
        return {"status": "no approved narrative in manifest; beat placement not checked"}
    beats = [b for b in plan.get("beats", []) if isinstance(b, dict) and b.get("id")]
    order = [b["id"] for b in beats]
    seen, out = [], {"missing_beats": [], "untagged_main_slides": [], "out_of_order": [], "beats": {}}
    for s in main:
        if not s["beat"]:
            out["untagged_main_slides"].append(s["number"])
            continue
        if s["beat"] not in order:
            out["out_of_order"].append(f"slide {s['number']}: unknown beat '{s['beat']}'")
            continue
        if seen and order.index(s["beat"]) < order.index(seen[-1]):
            out["out_of_order"].append(f"slide {s['number']}: '{s['beat']}' after '{seen[-1]}'")
        if not seen or seen[-1] != s["beat"]:
            seen.append(s["beat"])
    for b in beats:
        mine = [s for s in main if s["beat"] == b["id"]]
        if not mine:
            out["missing_beats"].append(b["id"])
            continue
        entry = {"slides": len(mine), "messages": sum(s["kind"] == "message" for s in mine),
                 "words": sum(s["words"] for s in mine), "first_position": round(mine[0]["number"] / len(main), 2)}
        budget = b.get("slide_budget")
        if isinstance(budget, int) and len(mine) > budget:
            entry["over_budget"] = f"{len(mine)} slides vs budget {budget}"
        if b.get("key"):
            entry["key"] = True
        out["beats"][b["id"]] = entry
    budget = plan.get("main_slide_budget")
    if isinstance(budget, int):
        out["main_slides_vs_budget"] = f"{len(main)} vs {budget}"
    return out


def apply_overlay(manifest, overlay):
    """Attach an approved narrative and per-slide beats to a (possibly pre-v0.3) manifest."""
    manifest = dict(manifest or {})
    rows = [dict(r) for r in manifest.get("slides") or []]
    for beat, (first, last) in (overlay.get("slide_beats") or {}).items():
        for n in range(first, last + 1):
            if 0 < n <= len(rows):
                rows[n - 1]["beat"] = beat
    for n in overlay.get("backup_from", []) or []:
        for r in rows[n - 1:]:
            r["backup"] = True
    manifest["slides"], manifest["narrative"] = rows, overlay.get("narrative")
    return manifest


# ------------------------------------------------------------------ reference profile
def calibrate(paths):
    pooled = {m: [] for m in METRICS}
    decks = {}
    for path in paths:
        slides, summary = analyse(path)
        for s in slides:
            if s["backup"] or s["kind"] == "cover":
                continue
            for m in METRICS:
                # word-family metrics pool only slides with native text: text pasted as an image is invisible to OOXML
                if m == "salient" or s["words"] > 0:
                    pooled[m].append(s[m])
        decks[Path(path).name] = {k: summary[k] for k in (
            "main_slides", "messages", "build_states", "dividers", "visible_words_main", "words_per_main_slide_median",
            "words_per_message", "small_text_share", "prose_paragraphs", "panels", "labelled_boxes", "evidence_slide_share",
            "composition", "gif_loop_seconds")}
        decks[Path(path).name]["image_locked_slides"] = sum(
            1 for s in slides if not s["backup"] and s["kind"] != "cover" and s["media_area"] >= 0.3 and s["words"] <= 5)
    return {"audit_version": VERSION, "decks": decks,
            "note": "word-family per-slide metrics pool non-cover main slides with >= 1 native word; text embedded in "
                    "images is not counted, so image-heavy decks (W01-W07) understate their visible text",
            "slides_pooled": {m: len(v) for m, v in pooled.items()},
            "per_slide": {m: {"p50": pct(v, .5), "p90": round(pct(v, .9), 1), "p95": round(pct(v, .95), 1), "max": max(v)}
                          for m, v in pooled.items()}}


def compare(slides, summary, profile):
    flags = []
    ref = profile.get("per_slide", {})
    for s in slides:
        if s["backup"] or s["kind"] == "cover":
            continue
        for m in METRICS:
            r = ref.get(m)
            if r and s[m] > r["max"]:
                flags.append((s["number"], "beyond reference max", f"{m} {s[m]} > {r['max']}"))
            elif r and s[m] > r["p95"]:
                flags.append((s["number"], "above reference p95", f"{m} {s[m]} > {r['p95']}"))
    decks = profile.get("decks", {})
    deck_flags = []
    for key in ("main_slides", "messages", "visible_words_main", "words_per_message", "panels", "labelled_boxes",
                "prose_paragraphs"):
        values = [d[key] for d in decks.values() if isinstance(d.get(key), (int, float))]
        if values and isinstance(summary.get(key), (int, float)) and summary[key] > max(values):
            deck_flags.append(f"{key} {summary[key]} > every reference deck (max {max(values)})")
    return flags, deck_flags


# ------------------------------------------------------------------ reporting
def public(slides):
    keep = ("number", "title", "kind", "backup", "declared_role", "beat", "composition", "words", "words_small",
            "text_blocks", "longest_block", "prose_paragraphs", "symbolic_words", "panels", "boxes", "big_numbers", "pictures",
            "media_area", "charts", "tables", "drawn", "connectors", "offstage", "salient", "notes_words", "layout_repeats",
            "content_overlaps", "role_concerns", "gifs", "size_median")
    return [{k: s.get(k) for k in keep if k in s} for s in slides]


def markdown(path, slides, summary, flags, deck_flags):
    lines = [f"# Presentation audit (v{VERSION}): {Path(path).name}", "",
             "Diagnostics, not a gate. Reference flags compare against Ruby's approved decks.", "",
             "| deck measure | value |", "|---|---|"]
    for k in ("slides", "main_slides", "backup_slides", "messages", "build_states", "dividers", "visible_words_main", "title_words_main",
              "words_per_main_slide_median", "words_per_message", "small_text_share", "prose_paragraphs", "panels", "labelled_boxes",
              "evidence_slide_share", "first_evidence_position", "layout_repeat_slides", "content_overlap_slides",
              "gif_loop_seconds", "notes_words"):
        lines.append(f"| {k} | {summary.get(k)} |")
    lines += ["", f"Composition (content slides): {summary['composition']}", ""]
    if summary["gifs"]:
        lines += ["GIFs: " + "; ".join(f"{g['target']} {g['width']}x{g['height']} {g['frames']} fr, "
                                       f"{g['fps_median']} fps, loop {g['loop_s']} s, area {g['area']}" for g in summary["gifs"]), ""]
    lines += ["Deck vs reference: " + ("; ".join(deck_flags) if deck_flags else "within reference range"), "",
              f"Narrative: {json.dumps(summary['narrative'], ensure_ascii=False)}", "",
              "| # | kind | composition | words | small | blocks | longest | prose ¶ | panels | media | salient | notes | concerns |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    by_slide = {}
    for n, level, text in flags:
        by_slide.setdefault(n, []).append(f"{text} ({level})")
    for s in slides:
        concerns = list(s["role_concerns"]) + by_slide.get(s["number"], [])
        if s["layout_repeats"]:
            concerns.append(f"layout repeats {s['layout_repeats'][:4]}")
        if s["content_overlaps"]:
            concerns.append(f"content overlaps {s['content_overlaps'][:4]}")
        kind = s["kind"] + (" (backup)" if s["backup"] else "")
        lines.append(f"| {s['number']} | {kind} | {s['composition']} | {s['words']} | {s['words_small']} | "
                     f"{s['text_blocks']} | {s['longest_block']} | {s['prose_paragraphs']} | {s['panels']} | "
                     f"{s['media_area']} | {s['salient']} | {s['notes_words']} | {'; '.join(concerns)} |")
    lines += ["", "Not measured: legibility, focal hierarchy, whether a visual explains the mechanism, narrative quality, "
              "Morph motion, GIF playback. Those need the rendered PNGs, the storyboard review and Ruby."]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pptx", nargs="+", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--profile", type=Path, default=Path(__file__).resolve().parent.parent / "references" / "reference-profile.json")
    parser.add_argument("--calibrate", action="store_true", help="build a reference profile from the given approved decks")
    parser.add_argument("--out", type=Path, help="profile output path (with --calibrate)")
    parser.add_argument("--narrative", type=Path, help="overlay JSON: {narrative: {...}, slide_beats: {beat: [first, last]}}"
                        " to check an existing deck against an approved narrative")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--md", type=Path)
    args = parser.parse_args()
    if args.calibrate:
        profile = calibrate(args.pptx)
        text = json.dumps(profile, indent=1, ensure_ascii=False)
        (args.out.write_text(text + "\n") if args.out else print(text))
        return
    manifest = json.loads(args.manifest.read_text()) if args.manifest else None
    if args.narrative:
        manifest = apply_overlay(manifest, json.loads(args.narrative.read_text()))
    slides, summary = analyse(args.pptx[0], manifest)
    profile = json.loads(args.profile.read_text()) if args.profile and args.profile.exists() else {}
    flags, deck_flags = compare(slides, summary, profile)
    report = {"audit_version": VERSION, "file": str(args.pptx[0]), "profile": str(args.profile) if profile else None,
              "summary": summary, "deck_vs_reference": deck_flags,
              "slide_flags": [{"slide": n, "level": lvl, "detail": d} for n, lvl, d in flags], "slides": public(slides)}
    if args.json:
        args.json.write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
    md = markdown(args.pptx[0], slides, summary, flags, deck_flags)
    if args.md:
        args.md.write_text(md)
    print(md)


if __name__ == "__main__":
    main()
