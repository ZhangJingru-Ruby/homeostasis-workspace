"""deck_lib — native-OOXML slide builder for ruby-research-slides decks (W11 draft v1).

Template editing, not generation from scratch: every content slide is a duplicate (pptx/scripts/add_slide.py) of the
bundled ruby-template parts (slide1 cover, slide9 session divider, slide3 finding canvas). The template's title text
box is reused (text + color replaced); all other content is written as native, editable DrawingML (sp, cxnSp, pic,
a:tbl). Speaker notes are added as notesSlide parts. A conservative preview renderer (PIL + DejaVu Sans Mono, which is
~9 % wider than Consolas) draws the same element model so text overflow and overlap can be inspected on this
workstation; it is NOT a PowerPoint render.
"""
from __future__ import annotations

import copy
import hashlib
import html
import json
import re
import shutil
import subprocess
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

EMU_IN = 914400
SLIDE_W, SLIDE_H = 13.333, 7.5


def emu(v: float) -> int:
    return int(round(v * EMU_IN))


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- palette (design tokens + dark text-safe accents)
BG = "EBE8DF"
PINK, BLUE, ORANGE, GREEN = "F49BA1", "A8C4DA", "F4B183", "A9D18E"
INK, MUTED, LINEC = "1F1F1F", "5A5A5A", "4A4A4A"
HELP, HARM, NEUTRAL = "3E7A34", "A63A3A", "7A7A7A"
BLUE_D, ORANGE_D, GREEN_D, PINK_D = "2F5F86", "9A5418", "3E7A34", "A8434D"
CODE_BG, PRIV_BG, PANEL = "DDD8CB", "D3CFC4", "F4F2EC"

LATIN = ('<a:latin typeface="Consolas" panose="020B0609020204030204" pitchFamily="49" charset="0"/>'
         '<a:ea typeface="Consolas"/>'
         '<a:cs typeface="Consolas" panose="020B0609020204030204" pitchFamily="49" charset="0"/>')


# ---------------------------------------------------------------- text model
@dataclass
class Run:
    text: str
    b: bool = False
    i: bool = False
    color: str | None = None
    sz: float | None = None


@dataclass
class Para:
    runs: list
    sz: float = 16
    color: str = INK
    align: str = "l"
    b: bool = False
    bullet: bool = False
    spc: float = 0.0
    indent: float = 0.0
    lsp: float = 1.0


_TOK = re.compile(r"(\*\*.+?\*\*|\{[0-9A-Fa-f]{6}\*?:.+?\})")


def md(text: str) -> list:
    """Inline markup: **bold**, {RRGGBB:colored}, {RRGGBB*:colored bold}."""
    out = []
    for part in _TOK.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            out.append(Run(part[2:-2], b=True))
        elif part.startswith("{") and re.match(r"\{[0-9A-Fa-f]{6}\*?:", part):
            col, rest = part[1:7], part[8:-1]
            bold = part[7] == "*"
            if bold:
                rest = part[9:-1]
            out.append(Run(rest, b=bold, color=col.upper()))
        else:
            out.append(Run(part))
    return out


def P(text: str = "", **kw) -> Para:
    return Para(md(text) if text else [], **kw)


def paras(items, **kw) -> list:
    out = []
    for it in items:
        if isinstance(it, Para):
            out.append(it)
        else:
            out.append(P(it, **kw))
    return out


# ---------------------------------------------------------------- element model
@dataclass
class Shape:
    name: str
    x: float
    y: float
    w: float
    h: float
    paras: list = field(default_factory=list)
    geom: str = "rect"
    fill: str | None = None
    line: str | None = None
    lw: float = 1.0
    dash: str | None = None
    anchor: str = "ctr"
    ins: tuple = (0.08, 0.04, 0.08, 0.04)
    txbox: bool = False
    autofit: bool = False
    adj: dict | None = None
    is_title: bool = False


@dataclass
class Line:
    name: str
    x1: float
    y1: float
    x2: float
    y2: float
    color: str = LINEC
    lw: float = 1.5
    dash: str | None = None
    head: str | None = None
    tail: str | None = "triangle"


@dataclass
class Pic:
    name: str
    path: str
    x: float
    y: float
    w: float
    h: float


@dataclass
class Table:
    name: str
    x: float
    y: float
    col_w: list
    rows: list               # list of list of cell; cell = str or dict(text, fill, b, color, align, sz)
    row_h: float = 0.4
    sz: float = 12
    header_fill: str = "CFC9BA"
    body_fill: str | None = None
    border: str = "9A958A"


@dataclass
class Slide:
    key: str
    kind: str                # cover | section | content
    title: str = ""
    color: str = PINK
    elements: list = field(default_factory=list)
    notes: str = ""
    cover: dict | None = None

    def add(self, *els):
        self.elements.extend(els)
        return self


# ---------------------------------------------------------------- convenience constructors
def text(name, x, y, w, h, items, sz=16, color=INK, align="l", anchor="t", b=False, **kw):
    pk = {k: kw.pop(k) for k in ("bullet", "spc", "lsp") if k in kw}
    return Shape(name, x, y, w, h, paras(items, sz=sz, color=color, align=align, b=b, **pk), anchor=anchor,
                 txbox=True, **kw)


def box(name, x, y, w, h, items=(), sz=14, color=INK, align="c", fill=PANEL, line=LINEC, lw=1.0, geom="rect",
        anchor="ctr", b=False, dash=None, **kw):
    pk = {k: kw.pop(k) for k in ("bullet", "spc", "lsp") if k in kw}
    return Shape(name, x, y, w, h, paras(items, sz=sz, color=color, align=align, b=b, **pk), geom=geom, fill=fill,
                 line=line, lw=lw, dash=dash, anchor=anchor, **kw)


def code(name, x, y, w, h, src: str, sz=12.5, label=None, color=INK):
    ps = [Para([Run(ln if ln else " ")], sz=sz, color=color, lsp=1.0) for ln in src.rstrip("\n").split("\n")]
    if label:
        ps.insert(0, Para([Run(label, b=True)], sz=sz - 1.5, color=MUTED))
    return Shape(name, x, y, w, h, ps, fill=CODE_BG, line=None, anchor="t", ins=(0.15, 0.1, 0.12, 0.08))


def arrow(name, x1, y1, x2, y2, color=LINEC, lw=1.75, dash=None, both=False):
    return Line(name, x1, y1, x2, y2, color=color, lw=lw, dash=dash, head="triangle" if both else None)


def seg(name, x1, y1, x2, y2, color=LINEC, lw=1.25, dash=None):
    return Line(name, x1, y1, x2, y2, color=color, lw=lw, dash=dash, head=None, tail=None)


def tag(text_, y=6.9, color=MUTED, sz=11):
    return text("Tag", 0.5, y, 12.33, 0.46, [text_], sz=sz, color=color, ins=(0.08, 0.02, 0.08, 0.02))


# ---------------------------------------------------------------- XML emitters
def _fill(c):
    return f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>' if c else "<a:noFill/>"


def _ln(c, lw, dash, head=None, tail=None):
    if not c:
        return "<a:ln><a:noFill/></a:ln>"
    s = f'<a:ln w="{int(lw * 12700)}">{_fill(c)}'
    if dash:
        s += f'<a:prstDash val="{dash}"/>'
    if head:
        s += f'<a:headEnd type="{head}" w="med" len="med"/>'
    if tail:
        s += f'<a:tailEnd type="{tail}" w="med" len="med"/>'
    return s + "</a:ln>"


def run_xml(r: Run, p: Para) -> str:
    sz = int(round((r.sz or p.sz) * 100))
    b = r.b or p.b
    col = r.color or p.color
    a = f'lang="en-US" sz="{sz}" b="{1 if b else 0}"' + (' i="1"' if r.i else "") + ' dirty="0"'
    return f'<a:r><a:rPr {a}>{_fill(col)}{LATIN}</a:rPr><a:t>{esc(r.text)}</a:t></a:r>'


def para_xml(p: Para) -> str:
    algn = {"l": "l", "c": "ctr", "r": "r"}[p.align]
    attrs = f'algn="{algn}"'
    if p.bullet:
        attrs += f' marL="{emu(0.24 + p.indent)}" indent="{-emu(0.24)}"'
    elif p.indent:
        attrs += f' marL="{emu(p.indent)}"'
    pp = f"<a:pPr {attrs}><a:lnSpc><a:spcPct val=\"{int(p.lsp * 100000)}\"/></a:lnSpc>"
    pp += f'<a:spcBef><a:spcPts val="{int(p.spc * 100)}"/></a:spcBef>'
    pp += ('<a:buFont typeface="Consolas"/><a:buChar char="&#8226;"/>' if p.bullet else "<a:buNone/>") + "</a:pPr>"
    runs = "".join(run_xml(r, p) for r in p.runs if r.text)
    end = f'<a:endParaRPr lang="en-US" sz="{int(round(p.sz * 100))}" dirty="0">{LATIN}</a:endParaRPr>'
    return f"<a:p>{pp}{runs}{end}</a:p>"


def body_xml(s: Shape) -> str:
    l, t, r, b = (emu(v) for v in s.ins)
    anchor = {"t": "t", "ctr": "ctr", "b": "b"}[s.anchor]
    fit = "<a:spAutoFit/>" if s.autofit else "<a:noAutofit/>"
    ps = "".join(para_xml(p) for p in s.paras) if s.paras else \
        f'<a:p><a:endParaRPr lang="en-US" dirty="0">{LATIN}</a:endParaRPr></a:p>'
    return (f'<p:txBody><a:bodyPr wrap="square" lIns="{l}" tIns="{t}" rIns="{r}" bIns="{b}" anchor="{anchor}" '
            f'rtlCol="0">{fit}</a:bodyPr><a:lstStyle/>{ps}</p:txBody>')


def sp_xml(s: Shape, sid: int) -> str:
    adj = "".join(f'<a:gd name="{k}" fmla="val {v}"/>' for k, v in (s.adj or {}).items())
    tb = ' txBox="1"' if s.txbox else ""
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{esc(s.name)}"/><p:cNvSpPr{tb}/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{emu(s.x)}" y="{emu(s.y)}"/><a:ext cx="{emu(s.w)}" cy="{emu(s.h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{s.geom}"><a:avLst>{adj}</a:avLst></a:prstGeom>{_fill(s.fill)}'
            f'{_ln(s.line, s.lw, s.dash)}</p:spPr>{body_xml(s)}</p:sp>')


def cxn_xml(l: Line, sid: int) -> str:
    x, y = min(l.x1, l.x2), min(l.y1, l.y2)
    w, h = abs(l.x2 - l.x1), abs(l.y2 - l.y1)
    flip = (' flipH="1"' if l.x2 < l.x1 else "") + (' flipV="1"' if l.y2 < l.y1 else "")
    return (f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{sid}" name="{esc(l.name)}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr>'
            f'<p:spPr><a:xfrm{flip}><a:off x="{emu(x)}" y="{emu(y)}"/><a:ext cx="{emu(w)}" cy="{emu(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="line"><a:avLst/></a:prstGeom>{_ln(l.color, l.lw, l.dash, l.head, l.tail)}</p:spPr>'
            f'</p:cxnSp>')


def pic_xml(p: Pic, sid: int, rid: str) -> str:
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="{esc(p.name)}" descr="{esc(Path(p.path).name)}"/>'
            f'<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr><a:xfrm><a:off x="{emu(p.x)}" y="{emu(p.y)}"/><a:ext cx="{emu(p.w)}" cy="{emu(p.h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def _cell(c, t: Table, header: bool):
    d = c if isinstance(c, dict) else {"text": c}
    sz = d.get("sz", t.sz)
    items = d["text"] if isinstance(d["text"], list) else [d["text"]]
    ps = paras(items, sz=sz, color=d.get("color", INK), align=d.get("align", "l"), b=d.get("b", header))
    fill = d.get("fill", t.header_fill if header else t.body_fill)
    bd = "".join(f'<a:{e} w="9525">{_fill(t.border)}</a:{e}>' for e in ("lnL", "lnR", "lnT", "lnB"))
    return (f'<a:tc><a:txBody><a:bodyPr/><a:lstStyle/>{"".join(para_xml(p) for p in ps)}</a:txBody>'
            f'<a:tcPr marL="{emu(0.07)}" marR="{emu(0.07)}" marT="{emu(0.03)}" marB="{emu(0.03)}" anchor="ctr">'
            f'{bd}{_fill(fill)}</a:tcPr></a:tc>')


def table_xml(t: Table, sid: int) -> str:
    rh = t.row_h if isinstance(t.row_h, list) else [t.row_h] * len(t.rows)
    grid = "".join(f'<a:gridCol w="{emu(w)}"/>' for w in t.col_w)
    trs = "".join(f'<a:tr h="{emu(h)}">' + "".join(_cell(c, t, i == 0) for c in row) + "</a:tr>"
                  for i, (row, h) in enumerate(zip(t.rows, rh)))
    return (f'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="{sid}" name="{esc(t.name)}"/>'
            f'<p:cNvGraphicFramePr><a:graphicFrameLocks noGrp="1"/></p:cNvGraphicFramePr><p:nvPr/></p:nvGraphicFramePr>'
            f'<p:xfrm><a:off x="{emu(t.x)}" y="{emu(t.y)}"/><a:ext cx="{emu(sum(t.col_w))}" cy="{emu(sum(rh))}"/></p:xfrm>'
            f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl>'
            f'<a:tblPr firstRow="1"/><a:tblGrid>{grid}</a:tblGrid>{trs}</a:tbl></a:graphicData></a:graphic>'
            f'</p:graphicFrame>')


# ---------------------------------------------------------------- notes
NOTES_CT = "application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"
NOTES_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/notesSlide"
IMG_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
NS_DECL = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
           'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
           'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')


def notes_paras(txt: str) -> str:
    out = []
    for ln in txt.strip("\n").split("\n"):
        s = ln.rstrip()
        bold = s.startswith("### ")
        if bold:
            s = s[4:]
        s = s.replace("**", "").replace("`", "")
        if not s:
            out.append('<a:p><a:endParaRPr lang="en-US" sz="1200" dirty="0"/></a:p>')
            continue
        b = ' b="1"' if bold else ""
        out.append(f'<a:p><a:r><a:rPr lang="en-US" sz="1200"{b} dirty="0"/><a:t>{esc(s)}</a:t></a:r></a:p>')
    return "".join(out)


def notes_xml(txt: str) -> str:
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<p:notes {NS_DECL}><p:cSld><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
            '<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image Placeholder 1"/><p:cNvSpPr><a:spLocks noGrp="1" '
            'noRot="1" noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/>'
            '</p:sp><p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes Placeholder 2"/><p:cNvSpPr><a:spLocks noGrp="1"/>'
            '</p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/><p:txBody><a:bodyPr/>'
            f'<a:lstStyle/>{notes_paras(txt)}</p:txBody></p:sp></p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>')


def load_notes(md_path: Path) -> dict:
    """notes markdown: sections start with a line '## <key> ...'; body until the next '## '."""
    out, key, buf = {}, None, []
    for ln in md_path.read_text().split("\n"):
        m = re.match(r"^## (\S+)", ln)
        if m:
            if key:
                out[key] = "\n".join(buf).strip("\n")
            key, buf = m.group(1), []
        elif key:
            buf.append(ln)
    if key:
        out[key] = "\n".join(buf).strip("\n")
    return out


# ---------------------------------------------------------------- packaging
def _sp_tree_wrap(xml: str, inner: str) -> str:
    """Keep the slide's nvGrpSpPr/grpSpPr, replace every shape with `inner`."""
    m = re.search(r"(<p:spTree>.*?</p:grpSpPr>)(.*)(</p:spTree>)", xml, re.S)
    return xml[:m.start()] + m.group(1) + inner + m.group(3) + xml[m.end():]


def _template_title(xml: str) -> str:
    m = re.search(r"<p:sp>.*?</p:sp>", xml, re.S)
    return m.group(0)


def _retitle(sp: str, title: str, color: str, name="Title") -> str:
    sp = re.sub(r'name="[^"]*"', f'name="{name}"', sp, count=1)
    sp = re.sub(r'<a:srgbClr val="[0-9A-F]{6}"/>', f'<a:srgbClr val="{color}"/>', sp)
    lines = title.split("\n")
    first = re.search(r"<a:r>.*?</a:r>", sp, re.S).group(0)
    runs = []
    for i, ln in enumerate(lines):
        if i:
            runs.append('<a:br><a:rPr lang="en-US" sz="3600" b="1" dirty="0">' + LATIN + "</a:rPr></a:br>")
        runs.append(re.sub(r"<a:t>.*?</a:t>", f"<a:t>{esc(ln)}</a:t>", first, flags=re.S))
    sp = sp.replace(first, "".join(runs), 1)
    return sp


def build(slides: list, template: Path, out: Path, work: Path, pptx_scripts: Path, py: str, notes: dict) -> dict:
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    with zipfile.ZipFile(template) as z:
        z.extractall(work)
    tpl = {k: (work / f"ppt/slides/{v}").read_text() for k, v in
           (("cover", "slide1.xml"), ("section", "slide9.xml"), ("content", "slide3.xml"))}
    base = {"cover": "slide1.xml", "section": "slide9.xml", "content": "slide3.xml"}
    # ---- structure first: duplicate parts (cover reuses slide1)
    parts = []
    for s in slides:
        if s.kind == "cover":
            parts.append("slide1.xml")
            continue
        r = subprocess.run([py, str(pptx_scripts / "add_slide.py"), str(work), base[s.kind]],
                           capture_output=True, text=True, check=True)
        m = re.findall(r"(slide\d+\.xml)", r.stdout)
        new = [x for x in m if x not in ("slide1.xml", "slide3.xml", "slide9.xml")]
        parts.append(new[-1])
    # ---- order sldIdLst = parts; drop template originals 3 and 9
    pres = (work / "ppt/presentation.xml").read_text()
    prels = (work / "ppt/_rels/presentation.xml.rels").read_text()
    rid_of = {t.split("/")[-1]: rid for rid, t in re.findall(r'Id="(rId\d+)"[^>]*Target="(slides/slide\d+\.xml)"', prels)}
    ids = dict(re.findall(r'<p:sldId id="(\d+)" r:id="(rId\d+)"/>', pres))
    id_of = {rid: i for i, rid in ids.items()}
    new_lst = "".join(f'<p:sldId id="{id_of[rid_of[p]]}" r:id="{rid_of[p]}"/>' for p in parts)
    pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", f"<p:sldIdLst>{new_lst}</p:sldIdLst>", pres, flags=re.S)
    (work / "ppt/presentation.xml").write_text(pres)
    subprocess.run([py, str(pptx_scripts / "clean.py"), str(work)], capture_output=True, text=True, check=True)
    # ---- content
    ct = (work / "[Content_Types].xml").read_text()
    media_dir = work / "ppt/media"
    media_dir.mkdir(exist_ok=True)
    media_map = {}
    for n, (s, part) in enumerate(zip(slides, parts), 1):
        sp_path = work / "ppt/slides" / part
        rels_path = work / "ppt/slides/_rels" / f"{part}.rels"
        xml = sp_path.read_text()
        rels = rels_path.read_text()
        if s.kind == "cover":
            c = s.cover
            xml = xml.replace("<a:t>Weekly research topic</a:t>", f"<a:t>{esc(c['topic'])}</a:t>")
            xml = xml.replace("<a:t>YYYY-MM-DD</a:t>", f"<a:t>{esc(c['date'])}</a:t>")
        else:
            title_sp = _retitle(_template_title(tpl[s.kind]), s.title, s.color)
            inner, sid, extra_rels = [title_sp], 100, []
            for e in s.elements:
                sid += 1
                if isinstance(e, Shape):
                    inner.append(sp_xml(e, sid))
                elif isinstance(e, Line):
                    inner.append(cxn_xml(e, sid))
                elif isinstance(e, Table):
                    inner.append(table_xml(e, sid))
                elif isinstance(e, Pic):
                    src = Path(e.path)
                    if src not in media_map:
                        tgt = f"image{len(media_map) + 1}{src.suffix.lower()}"
                        shutil.copyfile(src, media_dir / tgt)
                        media_map[src] = tgt
                    rid = f"rId{50 + len(extra_rels)}"
                    extra_rels.append(f'<Relationship Id="{rid}" Type="{IMG_REL}" Target="../media/{media_map[src]}"/>')
                    inner.append(pic_xml(e, sid, rid))
            xml = _sp_tree_wrap(xml, "".join(inner))
            rels = rels.replace("</Relationships>", "".join(extra_rels) + "</Relationships>")
        # notes
        nt = notes.get(s.key, "")
        if nt:
            nd = work / "ppt/notesSlides"
            (nd / "_rels").mkdir(parents=True, exist_ok=True)
            npart = f"notesSlide{n}.xml"
            (nd / npart).write_text(notes_xml(nt))
            (nd / "_rels" / f"{npart}.rels").write_text(
                '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Relationships xmlns="http://schemas.'
                'openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.'
                'openxmlformats.org/officeDocument/2006/relationships/notesMaster" Target="../notesMasters/'
                f'notesMaster1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/'
                f'2006/relationships/slide" Target="../slides/{part}"/></Relationships>')
            rels = rels.replace("</Relationships>", f'<Relationship Id="rId90" Type="{NOTES_REL}" '
                                f'Target="../notesSlides/{npart}"/></Relationships>')
            ct = ct.replace("</Types>", f'<Override PartName="/ppt/notesSlides/{npart}" ContentType="{NOTES_CT}"/>'
                                        "</Types>")
        sp_path.write_text(xml)
        rels_path.write_text(rels)
    (work / "[Content_Types].xml").write_text(ct)
    app = work / "docProps/app.xml"
    if app.exists():
        ax = app.read_text()
        ax = re.sub(r"<Slides>\d+</Slides>", f"<Slides>{len(slides)}</Slides>", ax)
        ax = re.sub(r"<Notes>\d+</Notes>", f"<Notes>{sum(1 for s in slides if notes.get(s.key))}</Notes>", ax)
        app.write_text(ax)
    # core title
    core = work / "docProps/core.xml"
    if core.exists():
        cx = core.read_text()
        cx = re.sub(r"<dc:title>.*?</dc:title>", "<dc:title>Homeostasis 11.0 draft v1</dc:title>", cx)
        core.write_text(cx)
    if out.exists():
        out.unlink()
    subprocess.run(["zip", "-qXrDy", str(out.resolve()), "."], cwd=work, check=True)
    return {"parts": parts, "media": {str(k): v for k, v in media_map.items()}}


# ---------------------------------------------------------------- preview renderer (conservative, not PowerPoint)
def render_previews(slides: list, out_dir: Path, dpi: int = 120) -> list:
    from PIL import Image, ImageDraw, ImageFont
    out_dir.mkdir(parents=True, exist_ok=True)
    F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    FB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
    FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    cache = {}

    def font(pt, bold=False, serif=False):
        k = (round(pt, 1), bold, serif)
        if k not in cache:
            cache[k] = ImageFont.truetype(FS if serif else (FB if bold else F), max(6, int(round(pt * dpi / 72))))
        return cache[k]

    def px(v):
        return int(round(v * dpi))

    def hexc(c):
        return "#" + c

    warnings = []

    def wrap(p: Para, width_px):
        """-> list of lines; each line = list of (text, font, color)."""
        lines, cur, cur_w = [], [], 0
        toks = []
        for r in p.runs:
            f = font(r.sz or p.sz, r.b or p.b)
            col = r.color or p.color
            for t in re.split(r"(\s+)", r.text):
                if t:
                    toks.append((t, f, col))
        if not toks:
            return [[]]
        for t, f, col in toks:
            w = f.getlength(t)
            if cur_w + w > width_px and cur and not t.isspace():
                lines.append(cur)
                cur, cur_w = [], 0
                if t.isspace():
                    continue
            while w > width_px and len(t) > 1:          # hard break of a long token
                k = max(1, int(len(t) * width_px / w) - 1)
                lines.append(cur + [(t[:k], f, col)])
                cur, cur_w = [], 0
                t = t[k:]
                w = f.getlength(t)
            cur.append((t, f, col))
            cur_w += w
        lines.append(cur)
        return lines

    def draw_text(d, s: Shape, slide_no):
        l, t, r, b = s.ins
        x0, y0 = px(s.x + l), px(s.y + t)
        wpx, hpx = px(s.w - l - r), px(s.h - t - b)
        blocks, total = [], 0
        for p in s.paras:
            lh = int(round((p.sz * dpi / 72) * 1.2 * p.lsp))
            sp = int(round(p.spc * dpi / 72))
            ind = px(p.indent + (0.24 if p.bullet else 0))
            ls = wrap(p, wpx - ind)
            blocks.append((p, ls, lh, sp, ind))
            total += sp + lh * len(ls)
        if total > hpx + 2 and not s.autofit:
            warnings.append(f"slide {slide_no}: '{s.name}' text needs {total / dpi:.2f} in, box {hpx / dpi:.2f} in")
        if s.autofit and s.is_title and sum(len(bl[1]) for bl in blocks) > 1:
            warnings.append(f"slide {slide_no}: title wraps to {sum(len(bl[1]) for bl in blocks)} lines")
        y = y0 if s.anchor == "t" else (y0 + (hpx - total) // 2 if s.anchor == "ctr" else y0 + hpx - total)
        for p, ls, lh, sp, ind in blocks:
            y += sp
            for i, line in enumerate(ls):
                lw = sum(f.getlength(tx) for tx, f, _ in line)
                if p.align == "c":
                    x = x0 + (wpx - lw) / 2
                elif p.align == "r":
                    x = x0 + wpx - lw
                else:
                    x = x0 + ind
                if p.bullet and i == 0:
                    d.text((x0, y), "•", font=font(p.sz), fill=hexc(p.color))
                for tx, f, col in line:
                    d.text((x, y), tx, font=f, fill=hexc(col))
                    x += f.getlength(tx)
                y += lh

    def dashed(d, a, b, col, w, dash=True):
        if not dash:
            d.line([a, b], fill=col, width=w)
            return
        import math
        L = math.dist(a, b)
        n = max(1, int(L // 10))
        for i in range(0, n, 2):
            p0 = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)
            p1 = (a[0] + (b[0] - a[0]) * min(n, i + 1) / n, a[1] + (b[1] - a[1]) * min(n, i + 1) / n)
            d.line([p0, p1], fill=col, width=w)

    files = []
    for n, s in enumerate(slides, 1):
        im = Image.new("RGB", (px(SLIDE_W), px(SLIDE_H)), hexc(BG))
        d = ImageDraw.Draw(im)
        if s.kind == "cover":
            c = s.cover
            d.text((px(6.67), px(2.9)), "Homeostasis-at-home", font=font(44, serif=True), fill="#000000", anchor="mm")
            d.text((px(6.67), px(3.55)), c["topic"], font=font(28, serif=True), fill="#000000", anchor="mm")
            d.text((px(6.67), px(4.75)), "Jingru Zhang", font=font(18, serif=True), fill="#000000", anchor="mm")
            d.text((px(6.67), px(5.1)), c["date"], font=font(18, serif=True), fill="#000000", anchor="mm")
        else:
            if s.kind == "section":
                ts = Shape("Title", 1.81, 3.4, 9.71, 0.7, [P(s.title, sz=36, b=True, color=s.color, align="c")],
                           autofit=True, is_title=True, anchor="t")
            else:
                ts = Shape("Title", 0.5, 0.48, 12.33, 0.7, [P(t_, sz=36, b=True, color=s.color, align="c")
                                                            for t_ in s.title.split("\n")],
                           autofit=True, is_title=True, anchor="t")
            draw_text(d, ts, n)
            for e in s.elements:
                if isinstance(e, Shape):
                    box_ = [px(e.x), px(e.y), px(e.x + e.w), px(e.y + e.h)]
                    outline = hexc(e.line) if e.line else None
                    fill = hexc(e.fill) if e.fill else None
                    if e.geom == "ellipse":
                        d.ellipse(box_, fill=fill, outline=outline, width=max(1, int(e.lw)))
                    elif e.geom == "roundRect":
                        d.rounded_rectangle(box_, radius=px(0.08), fill=fill, outline=None if e.dash else outline,
                                            width=max(1, int(e.lw * 1.3)))
                    elif e.geom in ("triangle", "rtTriangle"):
                        d.polygon([(box_[0], box_[3]), ((box_[0] + box_[2]) / 2, box_[1]), (box_[2], box_[3])],
                                  fill=fill, outline=outline)
                    elif fill or outline:
                        d.rectangle(box_, fill=fill, outline=None if e.dash else outline,
                                    width=max(1, int(e.lw * 1.3)))
                    if e.dash and outline:
                        x0, y0, x1, y1 = box_
                        for a_, b_ in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)),
                                       ((x0, y1), (x0, y0))):
                            dashed(d, a_, b_, outline, max(1, int(e.lw * 1.3)))
                    if e.paras:
                        draw_text(d, e, n)
                elif isinstance(e, Line):
                    a_, b_ = (px(e.x1), px(e.y1)), (px(e.x2), px(e.y2))
                    dashed(d, a_, b_, hexc(e.color), max(1, int(e.lw * 1.4)), bool(e.dash))
                    import math
                    for end, other, kind in ((b_, a_, e.tail), (a_, b_, e.head)):
                        if kind:
                            ang = math.atan2(end[1] - other[1], end[0] - other[0])
                            L = 11
                            pts = [end, (end[0] - L * math.cos(ang - 0.45), end[1] - L * math.sin(ang - 0.45)),
                                   (end[0] - L * math.cos(ang + 0.45), end[1] - L * math.sin(ang + 0.45))]
                            d.polygon(pts, fill=hexc(e.color))
                elif isinstance(e, Pic):
                    try:
                        g = Image.open(e.path).convert("RGB").resize((px(e.w), px(e.h)))
                        im.paste(g, (px(e.x), px(e.y)))
                    except Exception as exc:          # noqa: BLE001
                        warnings.append(f"slide {n}: preview pic failed {exc}")
                elif isinstance(e, Table):
                    rh = e.row_h if isinstance(e.row_h, list) else [e.row_h] * len(e.rows)
                    y = e.y
                    for i, (row, h) in enumerate(zip(e.rows, rh)):
                        x = e.x
                        for c, w in zip(row, e.col_w):
                            cd = c if isinstance(c, dict) else {"text": c}
                            fill = cd.get("fill", e.header_fill if i == 0 else e.body_fill)
                            items = cd["text"] if isinstance(cd["text"], list) else [cd["text"]]
                            sh = Shape("cell", x, y, w, h, paras(items, sz=cd.get("sz", e.sz),
                                                                 color=cd.get("color", INK),
                                                                 align=cd.get("align", "l"), b=cd.get("b", i == 0)),
                                       fill=fill, line=e.border, ins=(0.07, 0.03, 0.07, 0.03))
                            d.rectangle([px(x), px(y), px(x + w), px(y + h)], fill=hexc(fill) if fill else None,
                                        outline=hexc(e.border))
                            draw_text(d, sh, n)
                            x += w
                        y += h
        d.text((px(13.2), px(7.38)), str(n), font=font(10), fill="#888888", anchor="rm")
        f = out_dir / f"slide_{n:02d}.png"
        im.save(f)
        files.append(f)
    # bounds check
    for n, s in enumerate(slides, 1):
        for e in s.elements:
            if isinstance(e, (Shape, Pic)):
                if e.x < -0.01 or e.y < -0.01 or e.x + e.w > SLIDE_W + 0.01 or e.y + e.h > SLIDE_H + 0.01:
                    warnings.append(f"slide {n}: '{e.name}' outside canvas")
    return files, warnings


def sha256(p) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
