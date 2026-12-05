#!/usr/bin/env bash
# Make a Linux x86-64 machine a deck render host without root: the official TDF LibreOffice build,
# signature-verified, extracted to ~/.local/opt, with soffice linked into ~/.local/bin.
# Prefer `sudo apt install libreoffice-impress` where sudo is available (prpl-ws-0 uses apt 24.2.7);
# this script is the no-root alternative (e.g. lab servers).
# Usage: bash install_render_host.sh [local_tarball local_tarball.asc]   (local copies skip the download)
# Env overrides: PREFIX (install dir), BIN (symlink dir). Never overwrites an existing install.
set -euo pipefail

VERSION="26.8.3"
FPR="C2839ECAD9408FBE9531C3E9F434A1EFAFEEAEA3"   # LibreOffice Build Team (CODE SIGNING KEY)
PREFIX="${PREFIX:-$HOME/.local/opt/libreoffice-$VERSION}"
BIN="${BIN:-$HOME/.local/bin}"
URL="https://download.documentfoundation.org/libreoffice/stable/$VERSION/deb/x86_64/LibreOffice_${VERSION}_Linux_x86-64_deb.tar.gz"

for tool in curl gpg tar dpkg-deb pdftoppm pdffonts; do
  command -v "$tool" >/dev/null || { echo "missing $tool (pdftoppm/pdffonts: poppler-utils)" >&2; exit 1; }
done
[ -e "$PREFIX" ] && { echo "$PREFIX exists; not overwriting" >&2; exit 1; }
[ -e "$BIN/soffice" ] && { echo "$BIN/soffice exists; not overwriting" >&2; exit 1; }

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
if [ $# -ge 2 ]; then
  cp "$1" "$WORK/lo.tar.gz"
  cp "$2" "$WORK/lo.tar.gz.asc"
else
  curl -fsSL -o "$WORK/lo.tar.gz" "$URL"
  curl -fsSL -o "$WORK/lo.tar.gz.asc" "$URL.asc"
fi

export GNUPGHOME="$WORK/gnupg"
mkdir -m 700 "$GNUPGHOME"
gpg -q --keyserver hkps://keyserver.ubuntu.com --recv-keys "$FPR"
if ! gpg --status-fd 1 --verify "$WORK/lo.tar.gz.asc" "$WORK/lo.tar.gz" 2>/dev/null | grep -qE "^\[GNUPG:\] VALIDSIG .*$FPR"; then
  echo "Signature verification against $FPR failed" >&2
  exit 1
fi
echo "sha256 $(sha256sum "$WORK/lo.tar.gz" | cut -d' ' -f1)  signature OK ($FPR)"

tar -xzf "$WORK/lo.tar.gz" -C "$WORK"
mkdir -p "$PREFIX" "$BIN"
for deb in "$WORK"/LibreOffice_*_deb/DEBS/*.deb; do
  dpkg-deb -x "$deb" "$PREFIX"
done
PROGRAM="$(ls -d "$PREFIX"/opt/libreoffice*/program)"
ln -s "$PROGRAM/soffice" "$BIN/soffice"
"$BIN/soffice" --version
case ":$PATH:" in *":$BIN:"*) ;; *) echo "Add $BIN to PATH so soffice.py can find soffice" >&2 ;; esac
