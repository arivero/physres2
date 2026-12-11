#!/bin/bash
set -eu
cd "$(dirname "$0")"
logs=$(mktemp -d)
trap 'rm -f "$logs/build.log"; rmdir "$logs"' EXIT
sed 's/^<!-- page -->$/\\newpage/' README.md | pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex \
    -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' \
    -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt \
    -V mainfont='TeX Gyre Pagella' -V sansfont='Lato' -V monofont='DejaVu Sans Mono' \
    -V 'monofontoptions:Scale=0.86' --verbose -o mild-susy.pdf >"$logs/build.log" 2>&1 || { tail -35 "$logs/build.log"; exit 1; }
grep -E 'Overfull|Missing character|^!' "$logs/build.log" | sort -u | head -15 || true
