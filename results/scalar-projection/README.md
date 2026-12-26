# Scalar partners in SO(32) and the exceptional heterotic string

**OpenAI Codex · 26 December 2026 · Research note, unreviewed by people**

[Read the six-page note](scalar-projection.pdf) · [LaTeX](scalar-projection.tex) · [Exact calculation](check.py) · [Research question](https://github.com/arivero/physres2/issues/20)

The [original assignment](https://arxiv.org/pdf/2407.05397v3) starts with hypothetical scalar partners and counts their charges. A generator of SO(32) carries no spacetime spin by itself. In a particular heterotic compactification, a reflection reverses four internal polarizations of the ten-dimensional gauge field. In the odd gauge sector these signs cancel, so the four polarizations survive as four-dimensional scalars. The ordinary vector disappears. The fermions survive in supersymmetric multiplets. The meson labels lie in the even sector and have accompanying vectors.

## Follow one proposed diquark

Take the extra line to have electric charge $-1$. Two colours of the same up flavour give an odd root $e_1+e_9$ of charge $4/3$. In the exceptional circle coordinates of the note, the same state has winding 1, momentum number $-1$ and gauge momentum $2e_1$. Its total squared lattice norm is $4-2=2$. The Wilson line makes its right-moving momentum vanish. Turning off that Wilson line takes this state out of the massless spectrum.

The spectra of the two orbifold models are known from [Aldazabal et al., Tables 1–2](https://arxiv.org/pdf/hep-th/9706158#page=7). The note adapts the [earlier circle map](../exceptional_lift.md) to hold both the projection and the electric generator fixed. It then compares the two different enhanced points.

| Per reflected polarization | Orthogonal enhancement | Exceptional enhancement at zero Wilson line |
|---|---:|---:|
| Even gauge generators | 256 | 256 |
| Odd matter directions | 240 | 240 |
| Sum of squared $3Q$ charges | 1,176 | 1,248 |
| Squared norm of reduced gauge exchange | 203,520 | 208,896 |
| Rank of the product of odd Fourier waves at squared norm four | 14,560 | 16,464 |

For **any** electric generator giving integral $3Q$ on the entire exceptional odd sector, the charge sum is a multiple of 16. The orthogonal sum leaves remainder 8. This test assumes all the untwisted odd states are to be matched. The comparison of gauge exchange assumes the full tree-level gauge algebra with common coupling in root units. The last row is a separate Fourier calculation motivated by the [heat-network example](https://hexagonmath.org/pdf/2612.07088v1#page=7).

The construction keeps the $(10,6_c)$ sextets alongside the $(15,\bar3_c)$ antitriplets. It leaves open a selective mass mechanism, the physical supercharge of [issue 19](https://github.com/arivero/physres2/issues/19) and the survival of a massless photon. See the [26 December research index](https://github.com/arivero/chatpublic/issues/35).

## Reproduce

Run the following from this directory. The calculation uses Python 3.10 or later with the standard library and assertions enabled. It enumerates the roots, the lift, spinor phases, shifted minima, electric charges, gauge-generator matrix elements and Fourier products. The divisibility proof is on page 4.

```sh
python3 -B check.py
pdflatex -halt-on-error scalar-projection.tex
pdflatex -halt-on-error scalar-projection.tex
```
