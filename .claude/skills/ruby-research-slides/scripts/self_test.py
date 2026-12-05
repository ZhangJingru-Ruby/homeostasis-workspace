#!/usr/bin/env python3
"""Regression tests for inspect_pptx.py (v0.3) and audit_deck.py, built by mutating the bundled template.

Stdlib only. Validates the static utility, not PowerPoint rendering or playback.
"""

import base64
import json
import struct
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from inspect_pptx import check  # noqa: E402
import audit_deck  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "assets/ruby-template.pptx"
SECTION, FINDING = "ppt/slides/slide9.xml", "ppt/slides/slide3.xml"
PINK, BLUE = "F49BA1", "A8C4DA"
ONE_PIXEL = base64.b64decode("R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7")
GIF_16x9 = ONE_PIXEL[:6] + struct.pack("<HH", 160, 90) + ONE_PIXEL[10:]
TITLE_RUN_END = b"<a:t>Session title</a:t></a:r>"
TABLE = (b'<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="98" name="Table"/><p:cNvGraphicFramePr/><p:nvPr/>'
         b'</p:nvGraphicFramePr><p:xfrm><a:off x="0" y="0"/><a:ext cx="100" cy="100"/></p:xfrm><a:graphic>'
         b'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl/></a:graphicData>'
         b'</a:graphic></p:graphicFrame>')
LENS_PASS = {k: {"verdict": "PASS", "note": "test"} for k in ("2", "3", "7", "8")}


def pic(cx=9753600, cy=5486400):
    return (b'<p:pic><p:nvPicPr><p:cNvPr id="99" name="Evidence GIF"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>'
            b'<p:blipFill><a:blip r:embed="rIdG"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr>'
            b'<a:xfrm><a:off x="1219200" y="1219200"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="rect">'
            b'<a:avLst/></a:prstGeom></p:spPr></p:pic>' % (cx, cy))


def with_gif(slide, *, cx=9753600, cy=5486400, extra=b""):
    rels = f"ppt/slides/_rels/{slide.rsplit('/', 1)[1]}.rels"
    return ([(slide, b"</p:spTree>", pic(cx, cy) + extra + b"</p:spTree>"),
             (rels, b"</Relationships>", b'<Relationship Id="rIdG" Type="http://schemas.openxmlformats.org/'
              b'officeDocument/2006/relationships/image" Target="../media/evidence.gif"/></Relationships>')],
            {"ppt/media/evidence.gif": GIF_16x9})


def build(target, edits=(), extra=None):
    with zipfile.ZipFile(TEMPLATE) as src, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as dst:
        for name in src.namelist():
            data = src.read(name)
            for member, old, new in edits:
                if name == member:
                    if old not in data:
                        raise AssertionError(f"Mutation target absent in {member}: {old[:40]!r}")
                    data = data.replace(old, new, 1)
            dst.writestr(name, data)
        for name, data in (extra or {}).items():
            dst.writestr(name, data)
    return target


def row(number, role, session=None, color=None, **fields):
    out = {"number": number, "role": role, "message": f"Test slide {number}", "focal_points": 1}
    if session:
        out.update(session=session, session_color=color)
    out.update(fields)
    return out


def evidence_fields(claim="verified"):
    return {"claim_status": claim, "info_source": ["real observation"], "evidence": ["raw/test-source.gif"]}


def valid_rows():
    return [row(1, "cover"), row(2, "science", "A", PINK), row(3, "limitations", "A", PINK)]


def manifest(tmp, rows, name, lens=LENS_PASS):
    data = {"slides": rows}
    if lens is not None:
        data["mentor_lens"] = lens
    path = tmp / f"{name}.json"
    path.write_text(json.dumps(data))
    return path


def errors_of(deck, manifest_path=None, prefix=""):
    report = check(deck, manifest_path)
    return [e for e in report["errors"] if e.startswith(prefix)], report["warnings"]


def expect(items, needle, case):
    assert any(needle in item for item in items), f"{case}: expected {needle!r} in {items}"
    print(f"  ok  {case}")


def expect_none(items, case, needle=""):
    hits = [item for item in items if needle in item]
    assert not hits, f"{case}: unexpected {hits}"
    print(f"  ok  {case}")


def main():
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        print("Package and tokens")
        errors, warnings = errors_of(TEMPLATE)
        expect_none(errors + warnings, "T00 bundled template: no errors or warnings")
        errors, warnings = errors_of(TEMPLATE, manifest(tmp, valid_rows(), "valid"))
        expect_none(errors + warnings, "T00 valid 3-slide manifest: no errors or warnings")
        morph = build(tmp / "morph.pptx", [(SECTION, b'p14:dur="2000"', b'p14:dur="1000"')])
        expect(errors_of(morph)[0], "Morph", "T06 changed Morph duration")
        rows = valid_rows()
        rows[1]["transition_exception"] = "deliberate cut for test"
        errors, warnings = errors_of(morph, manifest(tmp, rows, "exception"))
        expect_none(errors, "T06 declared transition exception is not an error", "Morph")
        expect(warnings, "declared exception", "T06 declared transition exception is reported")
        bg = build(tmp / "bg.pptx", [("ppt/slideMasters/slideMaster1.xml", b'val="EBE8DF"', b'val="FFFFFF"')])
        expect(errors_of(bg)[0], "background", "T03 changed master background")

        print("Fonts")
        plain = TITLE_RUN_END + b'<a:r><a:rPr lang="en-US"/><a:t> body text without explicit font</a:t></a:r>'
        inherit = build(tmp / "inherit.pptx", [(SECTION, TITLE_RUN_END, plain)])
        expect_none(errors_of(inherit)[0], "T02 unformatted run inherits Consolas from theme")
        old_theme = build(tmp / "old-theme.pptx", [(SECTION, TITLE_RUN_END, plain), (
            "ppt/theme/theme1.xml", b'<a:minorFont><a:latin typeface="Consolas"', '<a:minorFont><a:latin typeface="等线"'.encode())])
        expect(errors_of(old_theme)[0], "等线", "T02 run inheriting a non-Consolas theme font")
        arial = TITLE_RUN_END + b'<a:r><a:rPr lang="en-US"><a:latin typeface="Arial"/></a:rPr><a:t> Arial text</a:t></a:r>'
        arial_deck = build(tmp / "arial.pptx", [(SECTION, TITLE_RUN_END, arial)])
        expect(errors_of(arial_deck)[0], "Arial", "T02 explicit Arial run")
        rows = valid_rows()
        rows[1]["font_exception"] = "code identifier shown in a proportional font for test"
        errors, warnings = errors_of(arial_deck, manifest(tmp, rows, "font-exception"))
        expect_none(errors, "T02 declared font exception is not an error", "Arial")
        expect(warnings, "declared exception", "T02 declared font exception is reported")

        print("GIF hero")
        gif_rows = [row(1, "cover"), row(2, "gif", "A", PINK, **evidence_fields()), row(3, "limitations", "A", PINK)]
        gif_manifest = manifest(tmp, gif_rows, "gif")
        edits, extra = with_gif(SECTION)
        expect_none(errors_of(build(tmp / "gif.pptx", edits, extra), gif_manifest)[0], "T05 valid GIF hero", "Slide 2")
        edits, extra = with_gif(SECTION, extra=TABLE)
        expect(errors_of(build(tmp / "gif-table.pptx", edits, extra), gif_manifest, "Slide 2")[0],
               "extra content objects", "T05 GIF hero plus invisible table")
        edits, extra = with_gif(SECTION, cx=5486400, cy=5486400)
        expect(errors_of(build(tmp / "gif-square.pptx", edits, extra), gif_manifest, "Slide 2")[0],
               "aspect ratio", "T05 distorted GIF aspect ratio")
        edits, extra = with_gif(SECTION, cx=2438400, cy=1371600)
        expect(errors_of(build(tmp / "gif-small.pptx", edits, extra), gif_manifest)[1], "covers", "T05 small GIF warning")
        rows = [row(1, "cover"), row(2, "finding", "A", PINK, **evidence_fields()), row(3, "limitations", "A", PINK)]
        edits, extra = with_gif(SECTION)
        expect(errors_of(build(tmp / "gif-role.pptx", edits, extra), manifest(tmp, rows, "gif-role"), "Slide 2")[0],
               "requires role=gif", "T05 GIF on a non-GIF slide")

        print("Session colors")
        rows = [row(1, "cover"), row(2, "science", "A", PINK), row(3, "limitations", "B", BLUE)]
        expect(errors_of(TEMPLATE, manifest(tmp, rows, "color"), "Slide 3")[0], "differs from session color",
               "T03 declared session color differs from rendered title")
        section_orange = build(tmp / "orange.pptx", [(SECTION, b'<a:srgbClr val="F49BA1"/>',
                               b'<a:schemeClr val="accent2"><a:lumMod val="60000"/><a:lumOff val="40000"/></a:schemeClr>')])
        rows = [row(1, "cover"), row(2, "science", "O", "F4B183"), row(3, "limitations", "A", PINK)]
        expect_none(errors_of(section_orange, manifest(tmp, rows, "orange"))[0], "T03 theme-tint orange resolves to F4B183")
        rows = [row(1, "cover"), row(2, "science", "A", PINK, focal_points=4), row(3, "limitations", "B", PINK)]
        errors = errors_of(TEMPLATE, manifest(tmp, rows, "budget"))[0]
        expect(errors, "focal_points", "T04 over-budget focal count")
        expect(errors, "reused by another", "T03 color reused by another major session")
        rows = [row(1, "cover"), row(2, "science", "A", PINK, subsection="a1"), row(3, "limitations", "B", BLUE, subsection="a1")]
        expect(errors_of(TEMPLATE, manifest(tmp, rows, "subsection"))[0], "two sessions", "T03 subsection under two sessions")

        print("Claims and Mentor Lens")
        rows = [row(1, "cover"), row(2, "science", "A", PINK), row(3, "finding", "A", PINK, **evidence_fields("hypothesis"))]
        errors = errors_of(TEMPLATE, manifest(tmp, rows, "claims"))[0]
        expect(errors, "visibly labelled", "T08 unlabelled hypothesis slide")
        expect(errors, "limitations", "T11 missing limitations/next slide")
        labelled = build(tmp / "labelled.pptx", [(FINDING, b"<a:t>Finding title</a:t>", b"<a:t>Hypothesis: finding title</a:t>")])
        expect_none(errors_of(labelled, manifest(tmp, rows, "claims"))[0], "T08 labelled hypothesis slide", "visibly")
        rows = [row(1, "cover"), row(2, "science", "A", PINK),
                row(3, "finding", "A", PINK, claim_status="verified", info_source="simulator truth")]
        expect(errors_of(TEMPLATE, manifest(tmp, rows, "verified"))[0], "without traceable evidence", "T08 verified claim without evidence")
        rows = [row(1, "cover"), row(2, "finding", "A", PINK, claim_status="interpretation", evidence=["x.csv"]),
                row(3, "limitations", "A", PINK)]
        errors = errors_of(TEMPLATE, manifest(tmp, rows, "lens2"))[0]
        expect(errors, "info_source", "T11 evidence slide without Mentor Lens 2 info source")
        expect(errors, "no 'science' slide", "T11 missing science-thread slide")
        lens = dict(LENS_PASS, **{"3": {"verdict": "BLOCKER", "note": "world model from simulator truth"}})
        expect(errors_of(TEMPLATE, manifest(tmp, valid_rows(), "blocker", lens))[0], "BLOCKER", "T11 Mentor Lens BLOCKER")
        expect(errors_of(TEMPLATE, manifest(tmp, valid_rows(), "nolens", None))[0], "mentor_lens", "T11 missing Mentor Lens verdicts")
        rows = valid_rows()
        rows[2]["role"] = "morph"
        expect(errors_of(TEMPLATE, manifest(tmp, rows, "morph-role"))[1], "no object names shared", "T06 Morph pair without shared objects")

        print("Malformed manifests")
        rows = [row(1, "cover"), {"number": 2, "role": "science", "message": 5, "focal_points": 1,
                                   "session": "A", "session_color": None}, "not an object"]
        errors = errors_of(TEMPLATE, manifest(tmp, rows, "malformed"))[0]
        expect(errors, "'message' must be", "M01 non-string message is an error, not a crash")
        expect(errors, "needs session_color", "M01 null session_color is an error, not a crash")
        expect(errors, "not an object", "M01 non-object row is an error, not a crash")
        bad_json = tmp / "bad.json"
        bad_json.write_text("{")
        expect(errors_of(TEMPLATE, bad_json)[0], "Manifest unreadable", "M01 invalid JSON is an error, not a crash")
        print("v0.3 manifest and media rules")
        note = (b'<p:sp><p:nvSpPr><p:cNvPr id="97" name="Annotation"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
                b'<p:spPr><a:xfrm><a:off x="200000" y="6300000"/><a:ext cx="6000000" cy="400000"/></a:xfrm>'
                b'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr><p:txBody><a:bodyPr/><a:p><a:r>'
                b'<a:rPr lang="en-US" sz="1800"><a:latin typeface="Consolas"/></a:rPr><a:t>%s</a:t></a:r></a:p>'
                b'</p:txBody></p:sp>')
        ann_rows = [row(1, "cover"), row(2, "gif", "A", PINK, media_annotation="caption names the replay", **evidence_fields()),
                    row(3, "limitations", "A", PINK)]
        ann_manifest = manifest(tmp, ann_rows, "gif-annotated")
        edits, extra = with_gif(SECTION, extra=note % b"replay - same instant - four cameras")
        deck = build(tmp / "gif-annotated.pptx", edits, extra)
        expect_none(errors_of(deck, ann_manifest, "Slide 2")[0], "V01 declared media_annotation allows a caption")
        expect(errors_of(deck, gif_manifest, "Slide 2")[0], "extra content objects", "V01 undeclared caption still rejected")
        edits, extra = with_gif(SECTION, extra=note % (b"word " * 45))
        expect(errors_of(build(tmp / "gif-wordy.pptx", edits, extra), ann_manifest)[1], "annotation words",
               "V02 long annotation beside a GIF is warned")
        edits, extra = with_gif(SECTION, extra=TABLE)
        expect(errors_of(build(tmp / "gif-ann-table.pptx", edits, extra), ann_manifest, "Slide 2")[0],
               "non-annotation objects", "V03 media_annotation does not admit a table")
        rows = [row(1, "cover"), row(2, "mechanism", "A", PINK), row(3, "limitations", "A", PINK)]
        expect(errors_of(TEMPLATE, manifest(tmp, rows, "mech"))[0], "claim_status", "V04 mechanism slide needs claim_status")
        rows = [row(1, "cover"), row(2, "recap", "A", PINK, visual="map"), row(3, "science", "A", PINK, build_of=5)]
        errors, warnings = errors_of(TEMPLATE, manifest(tmp, rows, "recap"))
        expect_none(errors, "V05 recap role and map visual accepted", "unknown role")
        expect(errors, "build_of", "V05 build_of must point to an earlier slide")
        data = {"slides": [row(1, "cover"), row(2, "science", "A", PINK, beat="x"), row(3, "limitations", "A", PINK, beat="y")],
                "mentor_lens": LENS_PASS, "narrative": {"beats": [{"id": "x"}]}}
        path = tmp / "narr.json"
        path.write_text(json.dumps(data))
        expect(errors_of(TEMPLATE, path)[1], "not in narrative.beats", "V06 slide beat outside the approved narrative")
        data["narrative"] = {"beats": [{"id": "x"}, {"id": "x"}]}
        path.write_text(json.dumps(data))
        expect(errors_of(TEMPLATE, path)[0], "unique string", "V06 duplicate narrative beat ids")

        data = {"slides": [row(1, "cover"), row(2, "finding", "A", PINK, **evidence_fields()), row(3, "finding", "A", PINK,
                                                                                            **evidence_fields())],
                "scope": "sample"}
        path.write_text(json.dumps(data))
        errors, warnings = errors_of(TEMPLATE, path)
        expect_none(errors, "V07 sample scope does not demand science/limitations slides", "Deck:")
        expect(warnings, "sample scope", "V07 sample scope still reports the missing deck rules")

        # embedded video (Ruby 2026-12-05: MP4 when a GIF would drop frames); structure as draw.Deck.add_video
        poster = b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", 160, 90) + b"\x08\x02\0\0\0"
        def video(cx=9753600, cy=5486400, timing=True):
            pic_ = (b'<p:pic><p:nvPicPr><p:cNvPr id="77" name="clip.mp4"><a:hlinkClick r:id="" action="ppaction://media"/>'
                    b'</p:cNvPr><p:cNvPicPr/><p:nvPr><a:videoFile r:link="rIdV"/></p:nvPr></p:nvPicPr><p:blipFill>'
                    b'<a:blip r:embed="rIdP"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm>'
                    b'<a:off x="1219200" y="1219200"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/>'
                    b'</a:prstGeom></p:spPr></p:pic>' % (cx, cy))
            tm = (b'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
                  b'<p:childTnLst><p:video><p:cMediaNode vol="80000"><p:cTn id="2" fill="hold" display="0"><p:stCondLst>'
                  b'<p:cond delay="indefinite"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="77"/></p:tgtEl>'
                  b'</p:cMediaNode></p:video></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>') if timing else b""
            rels = f"ppt/slides/_rels/{SECTION.rsplit('/', 1)[1]}.rels"
            return ([(SECTION, b"</p:spTree>", pic_ + b"</p:spTree>"), (SECTION, b"</p:sld>", tm + b"</p:sld>"),
                     (rels, b"</Relationships>", b'<Relationship Id="rIdV" Type="http://schemas.openxmlformats.org/'
                      b'officeDocument/2006/relationships/video" Target="../media/clip.mp4"/><Relationship Id="rIdP" '
                      b'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
                      b'Target="../media/clip.png"/></Relationships>')],
                    {"ppt/media/clip.mp4": b"\0\0\0\x18ftypmp42", "ppt/media/clip.png": poster})
        vid_rows = [row(1, "cover"), row(2, "gif", "A", PINK, **evidence_fields()), row(3, "limitations", "A", PINK)]
        vid_manifest = manifest(tmp, vid_rows, "video")
        edits, extra = video()
        deck = build(tmp / "video.pptx", edits, extra)
        errors, warnings = errors_of(deck, vid_manifest, "Slide 2")
        expect_none(errors, "V08 embedded video with poster and timing passes as animated evidence (role gif)")
        expect_none(warnings, "V08 video timing node found", "timing")
        expect(errors_of(deck, manifest(tmp, valid_rows(), "video-norole"), "Slide 2")[0], "requires role=gif",
               "V09 embedded video without role=gif rejected")
        edits, extra = video(cy=5000000, timing=False)
        errors, warnings = errors_of(build(tmp / "video-bad.pptx", edits, extra), vid_manifest)
        expect(errors, "aspect ratio distorted", "V10 video aspect checked against the poster frame")
        expect(warnings, "no p:video timing", "V10 video without a timing node warned")

        examples = ROOT / "assets/ruby-examples.pptx"
        report = check(examples)
        marked = [e for e in report["errors"] if "template example" in e]
        assert len(marked) == 4 and len(report["errors"]) == 4 and not report["warnings"], report["errors"]
        print("  ok  X01 examples asset: the 4 approved slides are marked, nothing else is flagged")
        import draw  # noqa: E402
        work = tmp / "adopt"
        with zipfile.ZipFile(examples) as z:
            z.extractall(work)
        deck = draw.Deck.__new__(draw.Deck)
        deck.work = work
        deck.adopt_example("slide10.xml")
        assert b'<p:cSld name="EXAMPLE' not in (work / "ppt/slides/slide10.xml").read_bytes()
        assert b'<p:cSld name="EXAMPLE' in (work / "ppt/slides/slide11.xml").read_bytes()
        print("  ok  X02 adopt_example clears the marker of one slide only")

        print("Presentation audit (audit_deck.py)")
        panel = (b'<p:sp><p:nvSpPr><p:cNvPr id="96" name="Panel"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm>'
                 b'<a:off x="%d" y="1500000"/><a:ext cx="3000000" cy="3000000"/></a:xfrm><a:prstGeom prst="rect">'
                 b'<a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="D6E3EE"/></a:solidFill></p:spPr><p:txBody>'
                 b'<a:bodyPr/><a:p><a:r><a:rPr lang="en-US" sz="1100"/><a:t>%s</a:t></a:r></a:p></p:txBody></p:sp>')
        prose = b"The resident looks where the object was left and then searches the counter before giving up and asking the robot again later"
        offstage = note.replace(b'y="6300000"', b'y="7400000"') % (b"parked staging text " * 5)
        deck = build(tmp / "audit.pptx", [(FINDING, b"</p:spTree>", panel % (300000, prose) + panel % (4000000, prose)
                                           + offstage + b"</p:spTree>")])
        slides, summary = audit_deck.analyse(deck)
        s3 = slides[2]
        assert s3["panels"] == 2 and s3["composition"] == "text-panels", s3
        print("  ok  A01 text-in-box panels detected and classified")
        assert s3["prose_paragraphs"] == 2 and s3["words_small"] == s3["words"] > 0, s3
        print("  ok  A02 prose paragraphs and small text measured")
        assert "staging" not in s3["_text"] and s3["offstage"] >= 1, s3
        print("  ok  A03 off-canvas Morph staging excluded from visible words")
        gif = audit_deck.gif_info(GIF_16x9)
        assert gif["width"] == 160 and gif["frames"] == 1, gif
        print("  ok  A04 GIF header and frames parsed")
        overlay = {"narrative": {"beats": [{"id": "a", "slide_budget": 1}, {"id": "b", "key": True}]},
                   "slide_beats": {"b": [2, 2], "a": [3, 3]}}
        m = audit_deck.apply_overlay({"slides": valid_rows()}, overlay)
        slides, summary = audit_deck.analyse(deck, m)
        narr = summary["narrative"]
        assert narr["out_of_order"] and narr["beats"]["b"]["key"], narr
        print("  ok  A05 beats out of the approved order are reported")
        errs, _ = errors_of(deck, prefix="Slide 3")
        expect(errs, "under 12 pt", "F01 visible native text under 12 pt is an error (Ruby 2026-12-05)")
        twelve = (panel % (300000, b"label set at exactly twelve points")).replace(b'sz="1100"', b'sz="1200"')
        errs, _ = errors_of(build(tmp / "twelve.pptx", [(FINDING, b"</p:spTree>", twelve + b"</p:spTree>")]))
        expect_none(errs, "F02 text at exactly 12 pt passes", "under 12 pt")
        tiny_off = (panel % (300000, b"parked staging text")).replace(b'sz="1100"', b'sz="800"').replace(
            b'y="1500000"', b'y="7400000"')
        errs, _ = errors_of(build(tmp / "offcanvas.pptx", [(FINDING, b"</p:spTree>", tiny_off + b"</p:spTree>")]))
        expect_none(errs, "F03 off-canvas Morph staging text is exempt from the floor", "under 12 pt")
    print("Inspector regression tests passed")


if __name__ == "__main__":
    main()
