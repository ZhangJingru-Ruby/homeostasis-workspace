#!/usr/bin/env bash
# End-to-end smoke test of the documented template-editing workflow (static checks only).
# Builds a 6-slide synthetic TEST deck from the template, then runs the official validator,
# the Ruby inspector (--strict) and the placeholder grep. Does not render or play anything.
# Usage: bash .claude/skills/ruby-research-slides/evals/e2e_smoke.sh <empty_work_dir>
set -euo pipefail

WS="$(git -C "$(dirname "$0")" rev-parse --show-toplevel)"
SK="$WS/.claude/skills/ruby-research-slides"
P="$WS/.claude/skills/pptx"
PY="$P/.venv/bin/python"
W="${1:?usage: e2e_smoke.sh <empty_work_dir>}"
mkdir -p "$W"
cd "$W"
[ -z "$(ls -A .)" ] || { echo "$W is not empty" >&2; exit 1; }

"$PY" -c "import sys,zipfile; zipfile.ZipFile(sys.argv[1]).extractall('unpacked')" "$SK/assets/ruby-template.pptx"
for _ in 1 2 3; do "$PY" "$P/scripts/add_slide.py" unpacked/ slide3.xml --after slide3.xml; done

python3 -I - <<'EOF'
from pathlib import Path
s = Path("unpacked/ppt/slides")
def sub(name, old, new):
    p = s / name; x = p.read_text(encoding="utf-8")
    assert x.count(old) == 1, (name, old)
    p.write_text(x.replace(old, new), encoding="utf-8")
sub("slide1.xml", "Weekly research topic", "TEST deck: skill smoke test")
sub("slide1.xml", "YYYY-MM-DD", "2026-12-04")
sub("slide9.xml", ">Session title<", ">TEST session A<")
sub("slide3.xml", ">Finding title<", ">Hypothesis: TEST state 1<")
sub("slide12.xml", ">Finding title<", ">Hypothesis: TEST state 2<")
sub("slide12.xml", '<a:off x="457200" y="442649"/>', '<a:off x="457200" y="3105834"/>')
sub("slide11.xml", ">Finding title<", ">TEST science thread<")
sub("slide10.xml", ">Finding title<", ">TEST limitations, next step<")
EOF
(cd unpacked && zip -qXrDy ../test-deck.pptx .)

cat > test-manifest.json <<'EOF'
{"slides": [
 {"number": 1, "role": "cover", "message": "Skill smoke test", "focal_points": 1},
 {"number": 2, "role": "section", "session": "A", "session_color": "F49BA1", "message": "Session A", "focal_points": 1},
 {"number": 3, "role": "finding", "session": "A", "session_color": "F49BA1", "message": "Synthetic hypothesis label check", "focal_points": 1, "claim_status": "hypothesis", "info_source": "declared prior"},
 {"number": 4, "role": "morph", "session": "A", "session_color": "F49BA1", "message": "Title moves to the center", "focal_points": 1, "claim_status": "hypothesis"},
 {"number": 5, "role": "science", "session": "A", "session_color": "F49BA1", "message": "Science thread placeholder", "focal_points": 1},
 {"number": 6, "role": "limitations", "session": "A", "session_color": "F49BA1", "message": "Limitations placeholder", "focal_points": 1}],
 "mentor_lens": {"2": {"verdict": "NA", "note": "synthetic test deck"}, "3": {"verdict": "NA", "note": "synthetic"},
                 "7": {"verdict": "NA", "note": "synthetic"}, "8": {"verdict": "NA", "note": "synthetic"}}}
EOF

"$PY" "$P/scripts/office/validate.py" test-deck.pptx --original "$SK/assets/ruby-template.pptx"
python3 -I "$SK/scripts/inspect_pptx.py" test-deck.pptx --manifest test-manifest.json --strict > inspect-report.json
if "$PY" "$P/scripts/slide_text.py" test-deck.pptx \
   | grep -iE "\bx{3,}\b|lorem|ipsum|\bTODO|\[insert|Session title|Finding title|Weekly research topic|YYYY-MM-DD"; then
  echo "Leftover placeholder text" >&2; exit 1
fi
echo "E2E static smoke test passed: $W/test-deck.pptx (render and PowerPoint playback not run)"
