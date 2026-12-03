#!/bin/bash
# Render diagrams of assets/diagrams/ to 2x PNGs (Medium does not take SVG).
# Usage: bash _diagram_src/export_png.sh <output-folder> <name> [<name> ...]   (needs Google Chrome)
set -e
OUTDIR="$1"; shift
SRC="$(cd "$(dirname "$0")/../assets/diagrams" && pwd)"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir -p "$OUTDIR"; OUTDIR="$(cd "$OUTDIR" && pwd)"
for n in "$@"; do
  f="$SRC/$n.svg"
  read w h < <(grep -o 'viewBox="0 0 [0-9]* [0-9]*"' "$f" | awk '{gsub(/"/,"",$4); print $3, $4}')
  html="$OUTDIR/.$n.html"
  printf '<!DOCTYPE html><html><body style="margin:0"><img src="file://%s" width="%s" height="%s" style="display:block"></body></html>' "$f" "$w" "$h" > "$html"
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=$w,$h --screenshot="$OUTDIR/$n.png" "file://$html" >/dev/null 2>&1
  rm -f "$html"
done
ls -1 "$OUTDIR"
