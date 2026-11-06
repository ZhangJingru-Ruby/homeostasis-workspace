import sys, zipfile, hashlib
from pptx import Presentation
from lxml import etree
f=sys.argv[1]; z=zipfile.ZipFile(f); print("zip test:", z.testzip())
for n in z.namelist():
    if n.endswith('.xml') or n.endswith('.rels'): etree.fromstring(z.read(n))
print("all XML parts parse")
media=[n for n in z.namelist() if n.startswith('ppt/media/')]
for n in media: print(n, hashlib.md5(z.read(n)).hexdigest(), len(z.read(n)))
p=Presentation(f); print("slides:", len(p.slides))
for i,s in enumerate(p.slides,1):
    t=s.shapes.title
    sp=t._element.spPr
    fills=[c.tag.split('}')[1] for c in sp if 'Fill' in c.tag]
    eff=sp.find('{http://schemas.openxmlformats.org/drawingml/2006/main}effectLst')
    fonts=set()
    for sh in s.shapes:
        if sh.has_text_frame:
            for par in sh.text_frame.paragraphs:
                for r in par.runs:
                    if r.text.strip(): fonts.add(r.font.name)
    pics=[sh.name for sh in s.shapes if sh.shape_type==13]
    print(i, repr(t.text_frame.text.replace('\v',' / ')), "title fill:",fills, "effects:", None if eff is None else len(eff), "fonts:",sorted(f_ for f_ in fonts if f_), "pics:",pics, "notes chars:", len(s.notes_slide.notes_text_frame.text))
