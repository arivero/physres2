#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -f "$out/build.log"; rmdir "$out"' EXIT
base='https://github.com/arivero/physres2/blob/main'
sed -e 's/^<!-- page -->$/\\newpage/' \
    -e "s|](\.\./\.\./sources/|]($base/sources/|g;s|](\\.\\./|]($base/results/|g" \
    -e "s#](\\([a-z0-9_-]*\\.\\(py\\|tsv\\|md\\|pdf\\)\\))#]($base/results/junction-confinement/\\1)#g" README.md |
    pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex \
    -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' \
    -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt \
    -V mainfont='TeX Gyre Pagella' -V sansfont='Lato' -V monofont='DejaVu Sans Mono' \
    -V 'monofontoptions:Scale=0.86' --verbose -o junction-confinement.pdf >"$out/build.log" 2>&1 ||
    { tail -35 "$out/build.log"; exit 1; }
grep -E 'Overfull|Missing character|WARNING|^!' "$out/build.log" | sort -u | head -15 || true
