#!/usr/bin/env python3
"""Native, editable drawing primitives and template-editing helpers for Ruby-style slides (v0.3).

Defaults follow references/scientific-visual-grammar.md and design-language.md:
labels are transparent Consolas text (>= 14 pt) placed next to what they name; regions are outlines,
not filled panels; actors (resident, robot, object, camera) are small grouped native shapes so Morph
can move them; the red annotation layer is Ruby's sketched C00000 outline. Nothing here creates a
text-in-box panel; if you need one, ask why first.

Positions and sizes are in inches on the 13.333 x 7.5 in canvas. Every function returns an XML
string for <p:spTree>; give Morph-paired objects the same name on both slides (prefix '!!').

Package helpers (unpack, duplicate, title, media, notes, order, zip) wrap the pinned pptx skill.
"""

import html
import posixpath
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

EMU = 914400
INK, MUTED, RED = "1A1A1A", "6B6B6B", "C00000"
SESSION = {"pink": "F49BA1", "blue": "A8C4DA", "orange": "F4B183", "green": "A9D18E"}
DARK = {"pink": "B5525A", "blue": "3F6E93", "orange": "B8662A", "green": "4E7F35"}  # text-safe partners
_ids = iter(range(200, 100000))


def e(v):
    return int(round(v * EMU))


def esc(s):
    return html.escape(str(s), quote=False)


def _xfrm(x, y, w, h, rot=0, flip=""):
    r = f' rot="{int(rot * 60000)}"' if rot else ""
    return f'<a:xfrm{r}{flip}><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'


def _fill(c):
    return f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>' if c else "<a:noFill/>"


def _ln(c, w=1.0, dash=None, head=None, tail=None, sketch=False):
    if not c:
        return '<a:ln><a:noFill/></a:ln>'
    d = f'<a:prstDash val="{dash}"/>' if dash else ""
    hd = f'<a:headEnd type="{head}" w="med" len="med"/>' if head else ""
    tl = f'<a:tailEnd type="{tail}" w="med" len="med"/>' if tail else ""
    sk = ('<a:extLst><a:ext uri="{C807C97D-BFC1-408E-A445-0C87EB9F89A2}"><ask:lineSketchStyleProps '
          'xmlns:ask="http://schemas.microsoft.com/office/drawing/2018/sketchyshapes" sd="1219033472">'
          '<a:prstGeom prst="roundRect"><a:avLst/></a:prstGeom><ask:type><ask:lineSketchScribble/></ask:type>'
          '</ask:lineSketchStyleProps></a:ext></a:extLst>') if sketch else ""
    return f'<a:ln w="{int(w * 12700)}" cap="rnd">{_fill(c)}{d}<a:round/>{hd}{tl}{sk}</a:ln>'


def _run(text, size, color, bold=False, italic=False):
    b = ' b="1"' if bold else ""
    i = ' i="1"' if italic else ""
    return (f'<a:r><a:rPr lang="en-US" sz="{int(size * 100)}"{b}{i} dirty="0">{_fill(color)}'
            f'<a:latin typeface="Consolas"/><a:cs typeface="Consolas"/></a:rPr><a:t>{esc(text)}</a:t></a:r>')


def text(name, x, y, w, h, lines, size=18, color=INK, bold=False, align="l", anchor="t", italic=False):
    """Transparent text. `lines`: str, list of str, or list of lists of (text, size, color, bold) runs."""
    lines = [lines] if isinstance(lines, str) else lines
    paras = []
    for line in lines:
        runs = [(line, size, color, bold)] if isinstance(line, str) else line
        body = "".join(_run(t, s or size, c or color, b, italic) for t, s, c, b in runs)
        paras.append(f'<a:p><a:pPr algn="{align}"/>{body}</a:p>')
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvSpPr txBox="1"/><p:nvPr/>'
            f'</p:nvSpPr><p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>'
            f'</p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}">'
            f'<a:noAutofit/></a:bodyPr><a:lstStyle/>{"".join(paras)}</p:txBody></p:sp>')


def shape(name, x, y, w, h, geom="rect", fill=None, line=MUTED, lw=1.25, dash=None, rot=0, adj="", sketch=False):
    """A drawn element with no text (region outline, object, body part, marker)."""
    av = f"<a:avLst>{adj}</a:avLst>" if adj else "<a:avLst/>"
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{_xfrm(x, y, w, h, rot)}<a:prstGeom prst="{geom}">{av}</a:prstGeom>{_fill(fill)}'
            f'{_ln(line, lw, dash, sketch=sketch)}</p:spPr></p:sp>')


def line(name, x1, y1, x2, y2, color=MUTED, lw=1.5, dash=None, head=None, tail="triangle"):
    """Straight connector; arrowhead at the end by default."""
    flip = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
    x, y, w, h = min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1)
    return (f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvCxnSpPr/><p:nvPr/>'
            f'</p:nvCxnSpPr><p:spPr>{_xfrm(x, y, w, h, flip=flip)}<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
            f'{_ln(color, lw, dash, head, tail)}</p:spPr></p:cxnSp>')


def curve(name, x1, y1, x2, y2, color=MUTED, lw=1.5, dash=None, tail="triangle"):
    """Curved connector (an arc-like path from (x1, y1) to (x2, y2))."""
    flip = (' flipH="1"' if x2 < x1 else "") + (' flipV="1"' if y2 < y1 else "")
    x, y, w, h = min(x1, x2), min(y1, y2), max(abs(x2 - x1), 0.01), max(abs(y2 - y1), 0.01)
    return (f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvCxnSpPr/><p:nvPr/>'
            f'</p:nvCxnSpPr><p:spPr>{_xfrm(x, y, w, h, flip=flip)}<a:prstGeom prst="curvedConnector3"><a:avLst/>'
            f'</a:prstGeom>{_ln(color, lw, dash, None, tail)}</p:spPr></p:cxnSp>')


def group(name, parts, x, y, w, h):
    """Group already-placed parts (identity child transform) so Morph moves them as one object."""
    return (f'<p:grpSp><p:nvGrpSpPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvGrpSpPr/><p:nvPr/>'
            f'</p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/>'
            f'<a:chOff x="{e(x)}" y="{e(y)}"/><a:chExt cx="{e(w)}" cy="{e(h)}"/></a:xfrm></p:grpSpPr>'
            f'{"".join(parts)}</p:grpSp>')


# ---------------------------------------------------------------- actors and annotations
def person(name, x, y, h=1.1, color="7A7A7A"):
    """Standing resident; (x, y) = top-left of the figure's bounding box; width = 0.42 h."""
    w = 0.42 * h
    head = shape(name + " head", x + w * 0.3, y, w * 0.4, w * 0.4, "ellipse", color, None)
    body = shape(name + " body", x, y + w * 0.45, w, h - w * 0.45, "roundRect", color, None,
                 adj='<a:gd name="adj" fmla="val 45000"/>')
    return group(name, [head, body], x, y, w, h)


def robot(name, x, y, w=0.9, color="9A9A9A"):
    """Mobile manipulator in side view: base, mast, arm; (x, y) = top-left; height = 1.2 w."""
    h = 1.2 * w
    base = shape(name + " base", x, y + h * 0.72, w, h * 0.28, "roundRect", color, None)
    mast = shape(name + " mast", x + w * 0.42, y + h * 0.2, w * 0.16, h * 0.55, "rect", color, None)
    arm = line(name + " arm", x + w * 0.5, y + h * 0.22, x + w * 0.98, y + h * 0.05, color, 5, tail=None)
    return group(name, [base, mast, arm], x, y, w, h)


def cube(name, x, y, s=0.22, fill="E07B39", line_color=None, dash=None):
    """A household object (cube proxy). With fill=None and dash it reads as 'expected, not there'."""
    return shape(name, x, y, s, s, "rect", fill, line_color, 1.5, dash)


def camera(name, x, y, w=0.36, color="4D4D4D", facing="right"):
    body = shape(name + " body", x, y, w * 0.62, w * 0.5, "rect", color, None)
    lx = x + w * 0.62 if facing == "right" else x - w * 0.38
    lens = shape(name + " lens", lx, y + w * 0.05, w * 0.38, w * 0.4, "trapezoid", color, None,
                 rot=90 if facing == "right" else 270)
    gx = min(x, lx)
    return group(name, [body, lens], gx, y, w, w * 0.5)


def highlight(name, x, y, w, h, lw=6):
    """Ruby's red hand-drawn outline (W09 s2, s4, s19-20): the slide's focal pointer."""
    return shape(name, x, y, w, h, "roundRect", None, RED, lw, sketch=True)


def cross(name, x, y, s=0.3, color=RED):
    return shape(name, x, y, s, s, "mathMultiply", color, None)


def big_number(name, x, y, w, number, word="", color=SESSION["orange"], caption=None, align="l"):
    """W09-style finding: 72 pt number + 32 pt word, optional 16 pt caption beneath."""
    runs = [(number, 72, color, True)] + ([("  " + word, 32, color, True)] if word else [])
    lines = [runs] + ([[(caption, 16, MUTED, False)]] if caption else [])
    return text(name, x, y, w, 1.6 if caption else 1.2, lines, align=align)


def pic(name, rid, x, y, w, h, crop=None):
    """Embedded picture; crop = (l, t, r, b) fractions (non-destructive srcRect, editable in PowerPoint)."""
    src = ""
    if crop:
        l, t, r, b = (int(v * 100000) for v in crop)
        src = f'<a:srcRect l="{l}" t="{t}" r="{r}" b="{b}"/>'
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{next(_ids)}" name="{esc(name)}"/><p:cNvPicPr><a:picLocks '
            f'noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/>{src}'
            f'<a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>{_xfrm(x, y, w, h)}<a:prstGeom prst="rect">'
            f'<a:avLst/></a:prstGeom></p:spPr></p:pic>')


# ---------------------------------------------------------------- template-editing helpers
NOTES_CT = "application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


class Deck:
    """Edit an unpacked copy of the bundled template. Structural work first, then content."""

    def __init__(self, template, work, pptx_skill, python):
        self.work, self.pptx, self.py = Path(work), Path(pptx_skill), str(python)
        shutil.rmtree(self.work, ignore_errors=True)
        with zipfile.ZipFile(template) as z:
            z.extractall(self.work)

    def duplicate(self, source="slide3.xml", after=None):
        out = subprocess.run([self.py, str(self.pptx / "scripts/add_slide.py"), str(self.work), source,
                              "--after", after or source], check=True, capture_output=True, text=True).stdout
        return re.search(r"slide\d+\.xml", out).group(0)

    def order(self, parts):
        """Keep only these slide parts, in this order (others are dropped by clean())."""
        pres = self.work / "ppt/presentation.xml"
        rels = (self.work / "ppt/_rels/presentation.xml.rels").read_text()
        rid = {m.group(2): m.group(1) for m in re.finditer(r'Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', rels)}
        rid.update({m.group(1): m.group(2) for m in re.finditer(r'Target="slides/(slide\d+\.xml)"[^>]*Id="(rId\d+)"', rels)})
        xml = pres.read_text()
        items = {m.group(1): m.group(0) for m in re.finditer(r'<p:sldId id="\d+" r:id="(rId\d+)"/>', xml)}
        new = "".join(items[rid[p]] for p in parts)
        xml = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", f"<p:sldIdLst>{new}</p:sldIdLst>", xml, flags=re.S)
        pres.write_text(xml)
        app = self.work / "docProps/app.xml"
        if app.exists():
            app.write_text(re.sub(r"<Slides>\d+</Slides>", f"<Slides>{len(parts)}</Slides>", app.read_text()))
        subprocess.run([self.py, str(self.pptx / "scripts/clean.py"), str(self.work)], check=True, capture_output=True)

    def slide(self, part):
        return self.work / "ppt/slides" / part

    def set_title(self, part, title, color, placeholder="Finding title"):
        p = self.slide(part)
        xml = p.read_text()
        assert placeholder in xml, f"{part}: title placeholder not found"
        xml = xml.replace(f"<a:t>{placeholder}</a:t>", f"<a:t>{esc(title)}</a:t>", 1)
        xml = re.sub(r'(<a:srgbClr val=")[0-9A-F]{6}(")', rf"\g<1>{color}\2", xml, count=1)
        p.write_text(xml)

    def adopt_example(self, part):
        """Clear the EXAMPLE marker of a slide duplicated from assets/ruby-examples.pptx, after its content is replaced."""
        p = self.slide(part)
        p.write_text(re.sub(r'<p:cSld name="EXAMPLE [^"]*">', "<p:cSld>", p.read_text(), count=1))

    def add_shapes(self, part, xml_parts):
        p = self.slide(part)
        p.write_text(p.read_text().replace("</p:spTree>", "".join(xml_parts) + "</p:spTree>", 1))

    def add_media(self, part, src, name, rel_type=None):
        """Copy original media bytes into ppt/media and return the slide relationship id."""
        media = self.work / "ppt/media"
        media.mkdir(exist_ok=True)
        if not (media / name).exists():
            shutil.copyfile(src, media / name)
        elif (media / name).read_bytes() != Path(src).read_bytes():
            raise ValueError(f"ppt/media/{name} already holds different bytes; use a distinct name")
        rels = self.work / f"ppt/slides/_rels/{part}.rels"
        text_ = rels.read_text()
        n = 1 + max([int(i) for i in re.findall(r'Id="rId(\d+)"', text_)] or [0])
        rid = f"rId{n}"
        text_ = text_.replace("</Relationships>", f'<Relationship Id="{rid}" Type="{rel_type or REL + "/image"}" '
                              f'Target="../media/{name}"/></Relationships>')
        rels.write_text(text_)
        ct = self.work / "[Content_Types].xml"
        ext = posixpath.splitext(name)[1][1:].lower()
        c = ct.read_text()
        if f'Extension="{ext}"' not in c:
            mime = {"gif": "image/gif", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg",
                    "mp4": "video/mp4", "m4v": "video/mp4", "mov": "video/quicktime"}[ext]
            c = c.replace("<Default ", f'<Default Extension="{ext}" ContentType="{mime}"/><Default ', 1)
            ct.write_text(c)
        return rid

    def add_video(self, part, src, poster, name, x, y, w, h, poster_name=None):
        """Embed an original MP4 unchanged, with a poster frame (PNG), as a click-to-play picture.

        Structure follows python-pptx 1.0.2 `add_movie` (p:pic + a:videoFile r:link + p14:media r:embed, two
        relationships to one media part, a p:video timing node). Ruby 2026-12-05: use video when a GIF would have to
        drop frames or resolution. PowerPoint playback is NOT verified on prpl-ws-0; set Start = Automatically in
        PowerPoint (Playback tab) if needed and test on the Mac. Returns the shape id."""
        slide = self.slide(part)
        xml_ = slide.read_text()
        if "<p:timing" in xml_:
            raise ValueError(f"{part} already has p:timing; add the video in PowerPoint instead of overwriting it")
        media_rid = self.add_media(part, src, name, "http://schemas.microsoft.com/office/2007/relationships/media")
        video_rid = self.add_media(part, src, name, REL + "/video")
        poster_rid = self.add_media(part, poster, poster_name or posixpath.splitext(name)[0] + "_poster.png")
        sid = next(_ids)
        pic_xml = (f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="{esc(name)}"><a:hlinkClick r:id="" '
                   'action="ppaction://media"/></p:cNvPr><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>'
                   f'<p:nvPr><a:videoFile r:link="{video_rid}"/><p:extLst><p:ext uri="{{DAA4B4D4-6D71-4841-9C94-'
                   '3DE7FCFB9230}"><p14:media xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" '
                   f'r:embed="{media_rid}"/></p:ext></p:extLst></p:nvPr></p:nvPicPr><p:blipFill><a:blip '
                   f'r:embed="{poster_rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>'
                   f'{_xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
        self.add_shapes(part, [pic_xml])
        timing = ('<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
                  '<p:childTnLst><p:video><p:cMediaNode vol="80000"><p:cTn id="2" fill="hold" display="0">'
                  f'<p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sid}"/>'
                  '</p:tgtEl></p:cMediaNode></p:video></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')
        xml_ = slide.read_text()
        tail = xml_.index("</p:cSld>")
        cut = max(xml_.rfind(tag) + len(tag) for tag in ("</p:cSld>", "</p:clrMapOvr>", "</mc:AlternateContent>",
                                                          "</p:transition>") if xml_.rfind(tag) >= tail)
        slide.write_text(xml_[:cut] + timing + xml_[cut:])
        return sid

    def add_notes(self, part, notes_text):
        """Attach speaker notes (plain text; blank line = new paragraph) as a notesSlide part."""
        n = re.search(r"\d+", part).group(0)
        nd = self.work / "ppt/notesSlides"
        (nd / "_rels").mkdir(parents=True, exist_ok=True)
        paras = "".join(f'<a:p><a:r><a:rPr lang="en-US" dirty="0"/><a:t>{esc(t)}</a:t></a:r></a:p>' if t.strip()
                        else '<a:p><a:endParaRPr lang="en-US"/></a:p>' for t in notes_text.strip().split("\n"))
        (nd / f"notesSlide{n}.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<p:notes xmlns:a="http://schemas.openxmlformats.org/'
            'drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:cSld><p:spTree><p:nvGrpSpPr>'
            '<p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/><p:sp><p:nvSpPr>'
            '<p:cNvPr id="2" name="Slide Image Placeholder 1"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" '
            'noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>'
            '<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/><p:cNvSpPr><a:spLocks noGrp="1"/>'
            '</p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/>'
            f'<a:lstStyle/>{paras}</p:txBody></p:sp></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/>'
            '</p:clrMapOvr></p:notes>')
        (nd / f"_rels/notesSlide{n}.xml.rels").write_text(
            f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.'
            f'openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL}/notesMaster" '
            f'Target="../notesMasters/notesMaster1.xml"/><Relationship Id="rId2" Type="{REL}/slide" '
            f'Target="../slides/{part}"/></Relationships>')
        rels = self.work / f"ppt/slides/_rels/{part}.rels"
        t = rels.read_text()
        k = 1 + max(int(i) for i in re.findall(r'Id="rId(\d+)"', t))
        rels.write_text(t.replace("</Relationships>", f'<Relationship Id="rId{k}" Type="{REL}/notesSlide" '
                                  f'Target="../notesSlides/notesSlide{n}.xml"/></Relationships>'))
        ct = self.work / "[Content_Types].xml"
        ct.write_text(ct.read_text().replace("</Types>", f'<Override PartName="/ppt/notesSlides/notesSlide{n}.xml" '
                                             f'ContentType="{NOTES_CT}"/></Types>'))

    def save(self, out):
        out = Path(out)
        out.unlink(missing_ok=True)
        subprocess.run(["zip", "-qXrDy", str(out.resolve()), "."], cwd=self.work, check=True)
        return out
