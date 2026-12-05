#!/usr/bin/env bash
# Install the pinned Anthropic pptx skill and its Python dependencies next to ruby-research-slides.
# Usage: bash .claude/skills/ruby-research-slides/scripts/install_pptx_skill.sh [workspace_root]
# Never overwrites an existing .claude/skills/pptx; remove it yourself to reinstall.
set -euo pipefail

WS="${1:-$(git rev-parse --show-toplevel)}"
COMMIT="c82f95bc9d46711013adb11f692bcd915f559ce0"   # anthropics/skills, 2026-12-04, Apache-2.0 at this commit
REF="$WS/references/anthropic-skills"
DEST="$WS/.claude/skills/pptx"
PACKAGES=(python-pptx==1.0.2 pillow==13.0.0 defusedxml==0.7.1 lxml==6.2.1)

if [ -e "$DEST" ]; then
  echo "$DEST already exists; not overwriting." >&2
  exit 1
fi
if [ ! -d "$REF/.git" ]; then
  git clone -q --filter=blob:none --sparse https://github.com/anthropics/skills.git "$REF"
  git -C "$REF" sparse-checkout set skills/pptx
fi
git -C "$REF" fetch -q origin "$COMMIT" || true
git -C "$REF" checkout -q "$COMMIT"
cp -r "$REF/skills/pptx" "$DEST"

if command -v uv >/dev/null 2>&1; then
  uv venv -q --python 3.12 "$DEST/.venv"
  uv pip install -q --python "$DEST/.venv/bin/python" "${PACKAGES[@]}"
else
  python3 -m venv "$DEST/.venv"
  "$DEST/.venv/bin/pip" install -q "${PACKAGES[@]}"
fi
"$DEST/.venv/bin/python" "$DEST/scripts/office/validate.py" \
  "$WS/.claude/skills/ruby-research-slides/assets/ruby-template.pptx"
echo "Installed pptx skill @ $COMMIT with ${PACKAGES[*]}"
