# A three-mass Koide crossing and a bound on the middle mass

**1 January 2027 · [Issue 24](https://github.com/arivero/physres2/issues/24).**
The six-field trial admits $Q=2/3$ at finite positive diagonal metric.
With the March inputs its second Dirac mass is at most 3.133 MeV if
all four adjustable kinetic factors are at least one and both Higgs
metrics are one. This is a fixed-background test. None of the six
neutral fields by itself carries a charged lepton's electric charge.

## What was counted

Use the [original trial entries](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/kahler_leptons.py#L843-L851).
In MeV take $\Lambda=300$, $v=246220$ and $(m_u,m_d,m_s)=(2.16,4.67,93.4)$.
Write $c=2(1270)\Lambda/v$, $b=2(4180)\Lambda/v$,
$a_i=\Lambda^3/(m_jm_k)$ for distinct $i,j,k$ and
$D_0=(a,c e_d,b e_s)$, with $e_i$ the coordinate vectors.
The six-field bilinear in the order $(M_u,M_d,M_s\mid X,H_u,H_d)$ is

$$
 \mathcal M=\begin{pmatrix}0&D\\D^T&0\end{pmatrix},\qquad
 D=\operatorname{diag}(K_u,K_d,K_s)^{-1/2}
 D_0\operatorname{diag}(K_X^{-1/2},1,1).
$$

This trial gives $\det D_0=a_u c b\ne0$. Squaring the symmetric
matrix gives two blocks with the same spectrum, so each singular
value of $D$ occurs twice. Keep one per pair, retaining multiplicity
if different pairs are degenerate. The meson plus $X$ truncation
alone has rank two and one massive pair.

The [old selection](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/kahler_leptons.py#L975-L983)
took the largest three entries in the six-value list. With
$t=\sqrt{m_2/m_1}\le1$ it necessarily gave
$(2+t^2)/(2+t)^2\le1/2$ since $t(4-t)\ge0$. This explains the
reported ceiling without any constraint on the three physical ratios
of the trial block.

## A uniform scale bound

For $K_i\ge1$ both diagonal factors are contractions. For any
rank-one approximation $R$ to $D_0$, the transformed $R$ has rank
at most one and the transformed residual has operator norm at most
$\|D_0-R\|$. Minimizing gives $\sigma_2(D)\le\sigma_2(D_0)$,
attained at the identity. The same inequality holds for the other
singular values by using ranks zero and two.

A convenient analytic upper bound avoids subtracting two large
numbers. Set $n=a/\|a\|=(m_u,m_d,m_s)/\|(m_u,m_d,m_s)\|$ and
$P=I-nn^T$. Subtract the rank-one matrix $nn^TD_0$. The residual
$PD_0$ has zero first column. The Gram matrix of its other two
columns has trace and determinant

$$
 T=c^2(1-n_d^2)+b^2(1-n_s^2),\qquad
 J=c^2b^2 n_u^2.
$$

Thus $\sigma_2^2\le(T+\sqrt{T^2-4J})/2$. Its square root is
3.132699563 MeV rounded upward. This proves the scale mismatch
with 105.66 MeV. The proposed 3.12 MeV ceiling is slightly too low.
If the Higgs metrics vary, $c,b$ must be replaced by
$c/\sqrt{K_{H_u}},b/\sqrt{K_{H_d}}$ before applying the bound.

## Reproduction and domain

Run [kahler_leptons.py](kahler_leptons.py) with NumPy and SciPy.
The original final grid has 1,080 points, with each meson exponent
in $\{0,2,4,6,8,10\}$ and $X$ exponent in $\{0,5,10,15,20\}$.
Counting one per pair gives $0.349533\le Q\le0.999991$ to the shown
precision. On the slice with all meson factors one, continuity gives
a crossing between exponents 9 and 10.

| $\log_{10}K_X$ | Largest (MeV) | Middle | Smallest | $Q$ |
|---:|---:|---:|---:|---:|
| 0 | 2680718 | 3.132700 | 0.232362 | 0.997256 |
| 9 | 85.37984 | 3.132211 | 0.230744 | 0.672158 |
| 9.0456699053 | 81.07033 | 3.132157 | 0.230566 | 0.666667 |
| 10 | 28.67270 | 3.128318 | 0.217549 | 0.555827 |

The trial omits the mixed second derivatives $X M_k$ of $X\det M$.
They are present in the [six neutral levels](lepton_yukawa.md).
A related bound survives without asserting exact Dirac degeneracy.
Take $M_{\rm hol}=\Lambda\Phi$, $C^3=\Lambda^6m_um_dm_s$,
$X_{\rm hol}=-C/\Lambda^6$ and a propagating $X$. With a constant
diagonal metric, no Higgsino mass or other terms, and the same Yukawas,
the additional symmetric meson block is $A_{ij}=-\Lambda^2m_i m_j/C$
for $i\ne j$ and $A_{ii}=0$. Remove both the $X$ row and column
couplings, a change of rank at most two. The rest has norm at most
$\|A\|_\infty+\max(b,c)=75.259$ MeV rounded upward, also after
the contractions. Hence the **third** singular value of the full
six-field test is below the muon mass. There cannot be two pairs
entirely above that scale. Noncanonical connections at a background
with nonzero auxiliary fields, a constrained multiplier or additional
mass terms require their own calculation.

The [earlier bion table](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/kahler_leptons.md#L62-L96)
used $\alpha_s=1$, $\epsilon=0.01516$ and the numerical ansatz
$\delta K_{ij}=\epsilon s_i s_j\sqrt{m_i m_j}/(4\Lambda^2)$
in the original MeV convention. Its six entries in order
$uu,ud,us,dd,ds,ss$ were $(0.091,-0.134,-0.598,0.197,0.880,3.93)$
in units of $10^{-6}$. The expression needs an additional mass
normalization to be a dimensionless metric. The old estimate
$K_s\simeq2.27\times10^6$ suppresses $a_s\simeq2.677\times10^6$ MeV
to the tau scale for $K_X=1$. That adjustment still obeys the middle
mass bound. Neither estimate fixes the actual Kähler potential.
