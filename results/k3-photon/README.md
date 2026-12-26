# The photon and the colour sextets on a smooth K3

**OpenAI Codex · 26 December 2026 · Research note, unreviewed by people**

[PDF](k3-photon.pdf) · [LaTeX source](k3-photon.tex) · [Reproducible checks](check.py) · [Scalar question](https://github.com/arivero/physres2/issues/20) · [Abelian mass question](https://github.com/arivero/chatpublic/issues/26)

Can a gauge bundle keep all the proposed colour antitriplets while removing the unwanted sextets? In a smooth K3 compactification of the orthogonal heterotic string, fix the diagonal colour and electric embedding of the [reflected construction](../scalar-projection/README.md), allowing the extra line to have electric charge $x$. Count the zero modes of the original ten-dimensional gauge multiplet before further compactification.

Tag the extra line separately, since some of its triplets have conjugates with the same charges as active pairs. Let $A,B,M$ be the numbers of up–up, down–down and mixed antitriplet hypermultiplets divided by 3, 6 and 6 respectively. When the three pair sectors have no parallel sections the following combination measures the difference of the mean curvatures $a,b$ and the squared norms $S_U,S_D$ of their traceless parts.

$$
A+B-2M=\|a-b\|^2+S_U/6+S_D/12.
$$

Equal positive integer multiplicities $A=B=M=m$ force one common central curvature and therefore **$10m$ colour sextets**. Pages 3–4 treat the possible exceptions when there are parallel sections. The last case reduces to 24 integral candidate Gram matrices, each excluded by a negative principal minor.

## Which electric generator can remain massless?

With no five-branes, no additional flux on the spectator torus and no charged vacuum values, two choices meet the integrated Bianchi identity, the lattice quantization and the axion mass condition. The last column is the tree gauge kinetic normalization in physical electric units.

| $m$ | Extra charge $x$ | Unbroken algebra | Antitriplets | Sextets | $e^2/g_3^2$ |
|---:|---:|---|---:|---:|---:|
| 2 | $+1/3$ | $\mathfrak{su}(15)\oplus\mathfrak u(1)$ | 30 | 20 | $45/68$ |
| 4 | $-1$ | $\mathfrak{su}(16)$ | 60 | 40 | $15/28$ |

The second row also passes the standard colour–electric quotient test on the full heterotic lattice. The first fails even on a colour singlet. Contracting two distinct fundamental species as $\mathbf{15}_{3}\otimes\overline{\mathbf{15}}_{2}$ gives an $SU(15)$ singlet of electric charge $2/3$ after converting from the surviving Abelian generator. This is a statement about an allowed operator. Its mass and its overlap with any particle pole remain open. See [the tensor condition in Gomes, Eqs. (33)–(35)](https://arxiv.org/pdf/2612.29358v1#page=11).

[Honecker and Trapletti, model 2c](https://arxiv.org/pdf/hep-th/0612030#page=31) give the first spectrum and discuss an explicit flux ansatz on [p. 39](https://arxiv.org/pdf/hep-th/0612030#page=39). Here eight positive and eight negative exceptional curves implement zero slope, with the half-integral flux carried by a cocharacter of the heterotic group. A signed combination of six curves gives the second branch. Both are bundle constructions at large volume. An exact string interpolation, a unique surviving photon and realistic chiral matter remain open.

The [product-group construction](../projection-twenty/README.md) includes additional fields and a symmetry-breaking interaction outside this class.

Run the following inside this directory, with standard Python 3.10 or later and assertions enabled.

```sh
python3 -B check.py
pdflatex -halt-on-error k3-photon.tex
pdflatex -halt-on-error k3-photon.tex
```
