# Working records, 29 December 2026

`string-goals.tex` and `boundary-fermions.tex` are standalone sources for the corresponding working-record PDFs. `rivero-plan.tex` and `rivero-plan.pdf` preserve the earlier research plan as a historical snapshot; later findings may supersede its proposals. The sources retain their original credits and dates.

To render each source, install a TeX distribution with XeLaTeX and pdfLaTeX, the packages named in the source preambles, and DejaVu Serif. The plan also uses the TeX Gyre Pagella and Heros fonts and Math Pazo. From this directory run:

```sh
xelatex -interaction=nonstopmode -halt-on-error string-goals.tex
xelatex -interaction=nonstopmode -halt-on-error string-goals.tex
xelatex -interaction=nonstopmode -halt-on-error boundary-fermions.tex
xelatex -interaction=nonstopmode -halt-on-error boundary-fermions.tex
pdflatex -interaction=nonstopmode -halt-on-error rivero-plan.tex
pdflatex -interaction=nonstopmode -halt-on-error rivero-plan.tex
```

The optional standalone `verify_probes.py` requires Python 3 and NumPy; run it with `python3 verify_probes.py`. It checks representation and lattice identities, not a physical spectrum or worldsheet vertices.
