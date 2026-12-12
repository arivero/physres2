#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p checks
sed -e 's/(curvature.png)/(curvature.pdf)/' -e 's/^<!-- page -->$/\\newpage/' README.md | pandoc --from=markdown+tex_math_single_backslash --pdf-engine=xelatex -H layout.tex -V papersize=a4 -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm' -V colorlinks=true -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt -V mainfont='TeX Gyre Pagella' -V sansfont='Lato' -V monofont='DejaVu Sans Mono' -V 'monofontoptions:Scale=0.86' -M 'pagetitle=Which soft breakings preserve Koide?' --verbose -o review.pdf >checks/build.log 2>&1 || { tail -35 checks/build.log; exit 1; }
pdftotext -layout review.pdf checks/render.txt
python3 - <<'PY'
from pathlib import Path
for i,p in enumerate(Path('checks/render.txt').read_text().rstrip().split('\f')):
    print(i+1, len(p), ' '.join(p.split()[6:16]))
PY
grep -E 'Overfull|Missing character|^!' checks/build.log | sort -u | head -15 || true
