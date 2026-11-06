#!/bin/bash
# usage: render.sh in.pptx outdir
IN="$1"; OUT="$2"; mkdir -p "$OUT"
PDF="$OUT/deck.pdf"; rm -f "$PDF"
osascript <<OSA
with timeout of 600 seconds
tell application "Microsoft PowerPoint"
  open POSIX file "$IN"
  set p to active presentation
  save p in POSIX file "$PDF" as save as PDF
  close p saving no
end tell
end timeout
OSA
gs -q -dNOPAUSE -dBATCH -sDEVICE=png16m -r110 -sOutputFile="$OUT/s%02d.png" "$PDF"
ls "$OUT"
