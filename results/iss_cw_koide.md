# Unequal flavour sources in the rank-one ISS model

**1 January 2027 · [Issue 28](https://github.com/arivero/physres2/issues/28).**
In the canonical weak-field calculation the three diagonal pseudo-modulus
masses track hierarchical quark inputs. A common shift of all sources
is absent. The limit of equal masses has quotient $1/3$.

## Source and spectrum

For $N_c=3$, $N_f=4$, the magnetic rank parameter is $N=1$.
There are baryon fields $q,\tilde q$ and a meson matrix $\Phi$, with
no magnetic gauge bosons. Take canonical dimension-one coordinates near
the origin and real $h>0$. Use

$$
 W=h(q\Phi\tilde q-\sum_i\mu_i^2\Phi_{ii})
      +\kappa\det\Phi/\Lambda,\qquad h\mu_i^2=m_i\Lambda .
$$

This defines the matching convention. See [ISS (5.8)–(5.9)](https://arxiv.org/pdf/hep-th/0602239#page=17).
The determinant is important at the [supersymmetric endpoint](iss_lifetime.md).
For the following leading local loop calculation drop operators suppressed
by the cutoff. Take $\mu_0/\Lambda\ll1$ with fixed positive mass ratios,
perturbative $h$ and a nonsingular metric.

A rank-one product minimizes the squared Frobenius residual by cancelling
the largest source, labelled 0. At $\Phi=0$, $q_0=\tilde q_0=\mu_0$,
the unfilled sources are $|F_i|=h\mu_i^2$. The vacuum energy is
$\sum_{i\ne0}|F_i|^2$. The Goldstino is the diagonal meson-fermion
combination weighted by these $F_i$, divided by their Euclidean norm.
The $\Phi_{00}$ field pairs with the symmetric baryon fluctuation at
$\sqrt2 h\mu_0$. The antisymmetric baryon direction contains a
Goldstone phase and a real tree-flat coordinate.

Let $X$ be the unfilled three-by-three block, $r_i=\mu_i^2/\mu_0^2$
and $M=h\mu_0$. The fields responsible for the loop couple as

$$
 W_{\rm link}/h=\rho_i X_{ij}\tilde\rho_j
       +\mu_0(\rho_i Z_i+\tilde\rho_i\tilde Z_i)-\sum_i\mu_i^2 X_{ii}.
$$

Repeated indices on products are summed. At $X=0$, per flavour the
four Weyl fields have mass $M$. The real scalar squared masses in units
of $M^2$ are $1+r_i,1-r_i,1,1$, each twice. Thus the quadratic
supertrace vanishes. The equal-source limit has a zero mode, with no
negative eigenvalue. Choosing a lighter direction to condense would
give $r_i>1$ and a negative curvature.

## All nine curvatures

Put $k=p_E^2/M^2$, $L=1+k$ and vary only $x=X_{ij}/\mu_0$.
In either real scalar block the two diagonal propagator entries for
$\rho_i,\tilde\rho_j$ equal $L/(L^2-r_i^2)$ and $L/(L^2-r_j^2)$
at zero background. The fermionic entries are $1/L$.
Eliminating the link fields by a Schur complement adds
$|x|^2(1-1/L)$ on those two diagonal slots. The factor $-1/L$
is the effect of the linear mixing with the links. Each real block
has weight $1/2$ in the log determinant. Expanding the subtracted
trace with radial measure $M^4 k\,dk/(16\pi^2)$ gives

$$
 m_{ij}^2 = \frac{h^4\mu_0^2}{16\pi^2}\,[I(r_i)+I(r_j)],\quad
 I(r)=\int_0^\infty\frac{k^2r^2\,dk}{L^2(L^2-r^2)}
     =r^2\int_0^1\frac{(1-u)^2}{1-r^2u^2}\,du .
$$

Here $u=1/L$. At quadratic order the row and column insertions are
$XX^\dagger$ and $X^\dagger X$. The unperturbed propagators on each
of these subspaces are diagonal, so the trace gives the displayed
entrywise result, including for the three neutral diagonal entries.
The renormalizable model has no holomorphic $X^2$ term at this order.
For $0<r<1$, $I=(r+1/r)\operatorname{atanh}r+\log(1-r^2)-1$.
Its continuous limits are $I(0)=0$ and $I(1)=\log4-1$.

For $q_0=\mu_0e^s,\tilde q_0=\mu_0e^{-s}$ with real $s$, the denominator
in the logarithm becomes $(k+e^{2s})(k+e^{-2s})=L^2+4ks^2+\cdots$.
The real canonical fluctuation is $2\mu_0 s$. Its squared mass is
$2h^4\mu_0^2\sum_i I(r_i)/(16\pi^2)$. The baryon phase remains flat.

## A quotient inequality

The series $I(r)=r^2/3+r^4/30+\cdots$ has positive coefficients.
The diagonal scalar masses are proportional to $\sqrt{I(r_i)}$.
Relative to the input roots $\sqrt{r_i}$ their roots therefore acquire
weights proportional to $[I(r_i)/r_i^2]^{1/4}$, strictly increasing in
$r_i$. Sort the inputs in decreasing order. Every initial segment
has at least the overall weighted mean of the multipliers, so its
share of the sum can only grow after reweighting. The normalized new
roots majorize the old ones. Strict convexity of the sum of squares
then gives $Q_{\rm loop}>Q_{\rm input}$ for unequal positive masses.
This statement concerns three **diagonal scalar masses**. It does
not apply to signed triples, squared masses or the Goldstino.

## Numerical check and limits

With $h=\sqrt3$, $\Lambda=300$ and $(m_u,m_d,m_s,m_c)=(2.16,4.67,93.4,1270)$
in MeV, the formal condensate is along charm. The remaining auxiliary
magnitudes are 648, 1401 and 28020 MeV². The predicted leading-order
matrix of scalar masses in MeV, extrapolating the formula, is

| | u | d | s |
|---|---:|---:|---:|
| u | 0.155488 | 0.261905 | 4.756743 |
| d | 0.261905 | 0.336172 | 4.761410 |
| s | 4.756743 | 4.761410 | 6.725254 |

The real baryon mode gives 6.73545 MeV. The input and diagonal-loop
quotients are 0.56704280 and 0.56707422. The absolute numbers use
$\mu_0=469.01$ MeV, above the cutoff. A controlled comparison of
the **ratios** is obtained by scaling all quark masses by a common
factor tending to zero. At fixed $h$ the displayed loop masses then
scale with its square root. Corrections from the Kähler potential,
higher operators and running have to be bounded in any finite model.

The [reproducer](iss_kahler_oneloop.py) compares independent quadrature
with the exact kernel and with the eigenvalue supertraces for all
nine entries and the baryon direction. The [March derivation](https://github.com/arivero/physres2/blob/d5e7ab0961dbd90fe513a094c49b87f4fb596831/results/iss_cw_koide.md)
subtracted a mass from a squared mass. Its 27 MeV near-degeneracy,
choice of condensate and inferred loss of the hierarchy are withdrawn.
