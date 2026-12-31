# Sourced by each build.sh from the note directory. Keep both the article
# and research note styles, with a single Markdown source for each PDF.
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
directory=${PWD##*/}
output=$directory
if [[ $directory == koide-review ]]; then output=review; fi
title=$(sed -n '1s/^# //p' README.md)
base=https://github.com/arivero/physres2/blob/main

{
    printf '\\def\\NoteAuthor{%s}\n' "$author"
    printf '\\def\\NoteTitle{%s}\n' "$title"
    printf '\\def\\NoteHeading{%s}\n' "$heading"
    if [[ -n ${footer:-} ]]; then
        printf '\\def\\NoteFooter{%s}\n' "$footer"
        printf '\\def\\NoteSpacing{%s}\n' "${spacing:-0pt}"
    elif [[ ${narrow_tables:-} == yes ]]; then
        echo '\def\NarrowTables{}'
    fi
    cat ../layout.tex
} > "$work/header.tex"

options=(--standalone --pdf-engine=xelatex -H "$work/header.tex" -V papersize=a4 -V colorlinks=true)
if [[ -n ${footer:-} ]]; then
    options+=(--from=markdown+tex_math_single_backslash
        -V 'geometry:top=25mm,bottom=24mm,left=22mm,right=22mm'
        -V urlcolor=sea -V linkcolor=sea -V fontsize=10pt
        -V mainfont='TeX Gyre Pagella' -V sansfont='Lato' -V monofont='DejaVu Sans Mono'
        -V 'monofontoptions:Scale=0.86')
    # Preserve local figures but make links usable from the downloaded PDF.
    sed -E -e 's/^<!-- page -->$/\\newpage/' \
        -e "s|\\]\\(\\.\\./\\.\\./|]($base/|g;s|\\]\\(\\.\\./|]($base/results/|g" \
        -e "s#\\]\\(([a-zA-Z0-9_-]+\\.(py|sh|tsv|md|pdf|cpp))\\)#]($base/results/$directory/\\1)#g" \
        -e 's/\(curvature\.png\)/(curvature.pdf)/' README.md > "$work/note.md"
else
    options+=(--from=markdown -V geometry:margin="$margin" -V linkcolor=blue -V urlcolor=blue -V fontsize=11pt)
    # The article byline is followed by web-only download links.
    sed '3s/ · \[PDF\].*$//' README.md > "$work/note.md"
fi

case "$*" in
    --tex) pandoc "${options[@]}" -t latex "$work/note.md"; exit ;;
    '') ;;
    *) echo 'Usage: bash build.sh [--tex]' >&2; exit 2 ;;
esac
pandoc "${options[@]}" --verbose "$work/note.md" -o "$work/note.pdf" > "$work/build.log" 2>&1 ||
    { tail -35 "$work/build.log" >&2; exit 1; }
mv "$work/note.pdf" "$output.pdf"
grep -E 'Overfull|Missing character|WARNING|^!' "$work/build.log" | sort -u | head -15 || true
if [[ $directory == koide-review ]]; then
    mkdir -p checks
    cp "$work/build.log" checks/build.log
    pdftotext -layout "$output.pdf" checks/render.txt
    awk -v RS='\f' 'NF {print NR, length, $7,$8,$9,$10,$11,$12,$13,$14,$15,$16}' checks/render.txt
fi
