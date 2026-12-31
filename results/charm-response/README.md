# Can QCD supply the meson couplings that cancel lepton loops?

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

**Update, 31 December 2026.** The [hadron curvature calculation](../hadron-curvature/README.md) replaces the valence estimates of §4 with $r_D=0.70(3)$ and $r_{D_s}=0.71(3)$. For the resulting bounds on missing strength and the extension to continua, see the [mass window](../loop-window/README.md). The earlier conditional tests below retain their stated inputs.

A charged meson spectrum can [cancel the quadratic and logarithmic terms](../pole-loops/README.md) of the muon and tau determinant if we choose its Higgs couplings. QCD offers an independent test. Vary the Higgs expectation value $v$ at fixed dimensionless couplings in the ultraviolet. How do the masses of $D^+$ and $D_s^+$ respond?

Write $r_P=\partial\log M_P/\partial\log v$ and $u=2H^\dagger H/v^2$ with the denominator fixed to the reference vacuum. In a model with a canonical kinetic term and nonnegative squared-mass slopes at $u=1$, the two conditions
$$
 r_D \ge 0.30,\qquad r_{D_s}\ge 0.36
$$
**force a positive mass-weighted curvature** of the scalar spectrum if both divergent coefficients cancel as functions of $u$. This holds even with arbitrarily many additional charged modes. At $r_D,r_{D_s}\ge 0.50$ the required curvature is at least $2.82355$ GeV$^4$.

* If the matrix of slopes is positive semidefinite and preserves quark flavour, an affine mass matrix fails this test. Mixing among radial excitations within each flavour cannot save it.
* Published lattice masses give **valence-only** estimates near $0.58,0.57$. The full Higgs derivatives remain to be determined. The test can be made without estimating the pion and kaon matrix elements.
* The pion and kaon give a second constraint. Their expected response is too small for the four poles alone. Extra strength below the charged $D$ mass can repair the linear sums.
* We construct a flavour-preserving **nonlinear** example that meets the full trace conditions locally. Its large curvature is a measurable cost.

Even after matching, the direct pion and kaon inputs imply a **positive finite remainder** for Euclidean cutoffs above 131.35 MeV in the local model. Sections 7–8 give the proof. The result requires a closed charged sector with the specified propagators. Whether a broken symmetry can generate these couplings remains open.

[Mass inputs](../cancellations/charged.tsv) · [Calculation](charm.py) · [Charm figure](figure.py) · [Infrared calculation](infrared.py) · [Earlier loop survey](../cancellations/README.md)

<!-- page -->

# 1 · A test in terms of physical mass derivatives

Let $x_i(u)$ be the squared masses of charged complex scalars, counted once each. Put $x_i=x_i(1)$, $w_i=x_i'(1)=x_i r_i$ and $c_i=x_i''(1)$. Here $v\partial_v=2u\partial_u$ on the source trajectory. In particular
$$
 c_i=\tfrac14[(v\partial_v)^2-2v\partial_v]M_i^2 .
$$
The lepton squared masses are $u d_j$ with each Dirac mass repeated twice. Use the same hard Euclidean cutoff on the logarithms of all the canonical inverse propagators. Removing field-independent pieces leaves two sums to match for every $u$ near 1,
$$
 \sum_i [x_i(u)-x_i]=A(u-1),\qquad
 \sum_i [x_i(u)^2-x_i^2]=B(u^2-1).
$$
For $\mu,\tau$ the [charged masses](../cancellations/charged.tsv) give
$$
 A=\sum_j d_j=6.33728783\ {\rm GeV}^2,\qquad
 B=\sum_j d_j^2=19.9396120\ {\rm GeV}^4.
$$
The first sum removes quadratic sensitivity and the second removes the logarithm. Changing the number of scalar modes can leave a field-independent quartic term. Differentiating once and twice gives
$$
 \sum_i w_i=A,\qquad \sum_i x_i w_i=B,\qquad
 \sum_i c_i=0,\qquad \sum_i x_i c_i=B-\sum_i w_i^2 .
$$
The first two conditions alone test the first derivative of the potential at the vacuum. **The curvature test asks for more**, namely cancellation of the field dependence through second order.

## Range of the calculation

These relations require an additive determinant description, canonical propagation, a common source and convergent subtracted sums. They allow countably many modes if the indicated derivatives can be summed. A hadronic spectral function in an interacting current correlator need not define such a collection of determinants. In particular, momentum-dependent vertices, contact interactions, new fermions and a tower for which the expansion cannot be interchanged with the sum require separate matching. A finite response can survive even when both trace equations hold.

<!-- page -->

# 2 · Two charm masses give an upper bound

Write $C=M_D^2$, $S=M_{D_s}^2$. Suppose $w_i\ge0$ for every contributing mode. Use only lower bounds $\alpha,\beta$ on $r_D,r_{D_s}$, set $Y=w_D$, $Z=w_{D_s}$ and forget all other masses except for their nonnegativity. Then
$$
 Y\ge C\alpha,\qquad Z\ge S\beta,\qquad C Y+S Z\le B .
$$
Since $B/C<A$ and $0<C<S$, the remaining slope $A-Y-Z$ is positive throughout this triangle. Concentrating it in a single entry gives the bound
$$
 \sum_i w_i^2 \le F(Y,Z)=Y^2+Z^2+(A-Y-Z)^2 .
$$
$F$ is convex. With $p=C\alpha,\ q=S\beta$ its maximum $U$ is the largest of the three values at
$$
 (p,q),\qquad \left(\frac{B-Sq}{C},q\right),\qquad
 \left(p,\frac{B-Cp}{S}\right).
$$
If the triangle is empty, the first two equations of §1 already fail. Otherwise $\sum_i x_i c_i\ge B-U$. The test is deliberately generous. It allows all residual slope at zero mass, even in a spectrum with a positive gap.

| Lower bounds on $r_D,r_{D_s}$ | $U$ in GeV$^4$ | $B-U$ in GeV$^4$ |
|:---|---:|---:|
| 0.30, 0.36 | 19.92688 | 0.01273 |
| 0.40, 0.40 | 18.93539 | 1.00422 |
| 0.50, 0.50 | 17.11605 | 2.82356 |

For equal lower bounds the sign changes at **0.35638168**. Adding the electron on the fermion side gives **0.35638172**. The formula allows further scalar poles including $B^+,B_c^+$. These figures show the numerical threshold of the inequality for central masses. They carry no corresponding experimental precision.

## A sign prediction

$\sum c_i=0$ and $\sum x_i c_i>0$ require curvatures of both signs. The positive part has a higher mean squared mass than the negative part. A common rescaling with one sign of curvature fails immediately.

<!-- page -->

# 3 · Can radial mixing supply the curvature?

Use a fixed canonical basis with mass matrix $K(1)=X$, slope $G=K'(1)$ and curvature $J=K''(1)$. Differentiating $\operatorname{tr}K^2$ twice gives
$$
 \sum_i x_i c_i=\operatorname{tr}(XJ)+
 \operatorname{tr}G^2-\sum_i w_i^2 .
$$
At a degeneracy diagonalize the restricted slope before defining the individual $w_i$. The last difference counts the squared off-diagonal entries in the mass basis. A matrix linear in $u$ can therefore have bent eigenvalues. The [four-pole example](../pole-loops/README.md) exploits precisely this fact.

Now require $G\ge0$ and group the modes by the conserved quark flavours of $D^+$, $D_s^+$ and everything else. The first two blocks have squared masses bounded below by $C,S$ respectively. Take $Y,Z$ to be the **block traces** of $G$. They satisfy the same inequalities as §2. Each diagonal block has trace of its square bounded by the square of its trace, even with arbitrary internal mixing. If $G_{\rm cross}$ connects distinct blocks, it follows that
$$
 \boxed{\quad\operatorname{tr}(XJ)+\|G_{\rm cross}\|_F^2\ \ge\ B-U.\quad}
$$
This separates the two mechanisms in a fixed basis. Their split can change under a source-dependent field redefinition. The mass-derivative test of §2 does not require that split.

![Necessary conditions for two charged lepton families. The two dots use alternative fits to the same valence data.](charm.png)

At lower bounds of $0.50$ an affine matrix requires at least **14.16 percent** of $\operatorname{tr}G^2=B$ between the blocks. An ordinary flavour-preserving scalar source would need explicit curvature or other contributions to the determinant instead.

<!-- page -->

# 4 · How large are the charm derivatives?

Two HPQCD calculations give heavy-light pseudoscalar masses for several valence masses on the same fine, near-physical MILC ensemble. The sea masses stay fixed. Use [Parrott, Bouchard and Davies, Tables I and X](https://arxiv.org/pdf/2207.12468v2#page=26), set 3, and [McLean et al., Tables I–III](https://arxiv.org/pdf/1906.00701v2#page=5), set 2. In lattice units the first three $(a m_h,a M_H)$ pairs are

| Channel | Charm point | Next point | Third point |
|:---|---:|---:|---:|
| $D$ | (0.433, 0.83388) | (0.683, 1.11418) | (0.800, 1.23589) |
| $D_s$ | (0.433, 0.87715) | (0.500, 0.95446) | (0.800, 1.27560) |

Estimate $e_H=(m_c/M_H)\partial_{m_c}^{\rm val}M_H$ by the first secant and then by the derivative of the quadratic through all three points at charm. These yield $(0.5822,0.5696)$ and $(0.6108,0.5771)$ for $(D,D_s)$. These are our estimates from the tables. The authors did not measure $r_H$ this way. The unequal step sizes, fixed lattice spacing, bare masses, absent sea variations and missing correlations preclude a precision determination.

## What to compute on the lattice

In a mass-independent scheme let $f_q^H=\partial\log M_H/\partial\log m_q$ in four-flavour QCD at fixed strong scale. At leading order in heavy-quark matching,
$$
 r_H=\eta+(1-\eta)\sum_{q=u,d,s,c} f_q^H,\qquad \eta=\frac4{25}.
$$
Indeed continuity of the one-loop running coupling at a heavy threshold gives $\partial\log\Lambda_{n_f}/\partial\log m_h=2/(33-2n_f)$ per heavy flavour after sequential matching. Here only $b,t$ decouple. Homogeneity in the remaining masses and $\Lambda_4$ gives the formula.

Vary all four masses, include disconnected insertions and match the trace anomaly with higher-order threshold corrections. Compare with the **two separate bounds** of §2. If they hold, the next observable is the weighted second derivative. The full derivatives could still move the point out of the region that excludes affine flavour-preserving couplings.

<!-- page -->

# 5 · The missing light response

Suppose only $\pi^+, K^+$ contribute below $M_D$. Multiply $\sum_i w_i=A$ by $C$ and subtract $\sum_i x_i w_i=B$. Every other term on the right is nonpositive, so
$$
 w_\pi+w_K\ge\frac{CA-B}{C-M_\pi^2}=0.63668\ {\rm GeV}^2 .
$$
This bound needs only the first derivatives and their nonnegativity. It survives arbitrary positive additions above $M_D$.

For a soft Higgs insertion in three-flavour QCD, [Winkler, Eqs. 13–21](https://arxiv.org/pdf/1809.01876#page=4) gives the leading trace and quark coefficients. With the convention that a positive mass derivative has positive $w_P$, crossing to zero momentum transfer gives
$$
 2w_P=\frac29\,2M_P^2+\frac79
 \sum_{q=u,d,s}m_q\partial_{m_q} M_P^2 .
$$
At leading chiral order the last sum equals $M_P^2$. Thus $w_P=11M_P^2/18$. We also use the **direct** Higgs form-factor rows of [Blackstone et al., Table 1](https://arxiv.org/pdf/2407.13587v1#page=18), which multiply the leading amplitudes by $1.07\pm0.05$ and $1.21\pm0.14$. We strip the common factor $-2/v$ in the interaction convention of that paper. We use these as theoretical estimates, neglecting electromagnetic and isospin effects. We do not infer them from the table's separate trace rows, whose central factors differ from the exact zero-transfer normalization in Eq. 4.14.

| Estimate in GeV$^2$ | $w_\pi$ | $w_K$ | Sum |
|:---|---:|---:|---:|
| Leading | 0.01190 | 0.14894 | 0.16084 |
| Direct form factors | 0.01274 | 0.18022 | 0.19295 |
| Both factors raised by three quoted errors | 0.01452 | 0.24277 | 0.25729 |

The last row tests sensitivity only. With the central direct inputs let $R=A-w_\pi-w_K$, $T=B-x_\pi w_\pi-x_K w_K$. The additional **sub-$D$** strength must be at least $R-T/C=0.45281$ GeV$^2$, even if it is allowed at zero mass. Keeping only $D,D_s$ would require $w_{D_s}=-4.179$ GeV$^2$ and $w_D=10.323$ GeV$^2$.

<!-- page -->

# 6 · A constructive escape with fixed flavours

This scout chooses two additional source responses to close the two trace equations. It demonstrates the freedom left by the data. A dynamical explanation would have to predict these functions independently.

For four given smooth curves $x_i(u)$ define the remaining slope and first mass moment
$$
 R=A-\sum_i w_i,\qquad T=B-\sum_i x_i w_i .
$$
If $R>0$ and $0<y<T/R<z$, two extra modes at squared masses $y,z$ have uniquely determined **positive** slopes $(zR-T)/(z-y)$ and $(T-yR)/(z-y)$. Extend them off the vacuum by
$$
 \begin{aligned}
 L(u)&=y+z+A(u-1)-\sum_i[x_i(u)-x_i],\\
 Q(u)&=y^2+z^2+B(u^2-1)-\sum_i[x_i(u)^2-x_i^2],\\
 x_\pm(u)&=\tfrac12\left[L(u)\pm\sqrt{2Q(u)-L(u)^2}\right].
 \end{aligned}
$$
The discriminant at 1 is $(z-y)^2>0$. By continuity the modes and slopes stay positive in a neighbourhood. Their sum and sum of squares give exactly the required functions. No flavour-changing vertex is needed. The extra channels can carry different flavours.

## A numerical example and its cost

For illustration use $x_i(u)=x_i u^{r_i}$, the central light inputs and $r_H=4/25+(21/25)e_H$ with the first secants. This drops the remaining sigma terms. In GeV units $R=1.402$, $T=2.380$ and $\sqrt{T/R}=1.303$. This last number is an rms mass. It moves to 1.241 with the quadratic estimates, or 1.188 if one adds $(M_{D_s}-M_D)/M_{D_s}$ as a rough strange fraction to the secant estimate.

Choose $y=1.00,\ z=2.56$ GeV$^2$. The slopes are $0.775,0.627$ GeV$^2$ and the curvatures are **$-6.056,+7.798$ GeV$^2$**. The six modes together give $\sum x_i c_i=7.647$ GeV$^4$. This is a local construction. It neither identifies the extra modes with resonances nor ensures a small finite threshold.

Run `python3 charm.py --check` to verify the inequalities and trace identities. Add `--plot` with NumPy and Matplotlib to regenerate the figure.

<!-- page -->

# 7 · What survives below a hadronic cutoff?

A bound on the **accumulated** first derivative gives the infrared a direct role. Assume just the first two equations of §1, nonnegative slopes and the local determinant. Write $s=p_E^2$. Fix the pion and kaon contributions at the values of §5, or regard them as lower bounds. Remove that much strength. The rest has total weight $R$ and first moment $T$ as defined in §5. For $s>0$ the function $1/(s+x)$ is convex in $x$. Jensen's inequality gives
$$
 \sum_i\frac{w_i}{s+x_i}-\sum_j\frac{d_j}{s+d_j}\ \ge\
 \frac{w_\pi}{s+x_\pi}+\frac{w_K}{s+x_K}
 +\frac R{s+T/R}-\sum_j\frac{d_j}{s+d_j} .
$$
Equality places every remaining bit of response at squared mass $T/R$. This is a sharp relaxation with only the two moments imposed. Fixed nonzero charm couplings can strengthen it.

Call the right side $\sum_k h_k/(s+t_k)$, combining repeated masses. Integrating with $s\,ds/(8\pi^2 v^2)$ gives
$$
 \frac{\partial V_1(\Lambda)}{\partial(H^\dagger H)}
 \ \ge\ -\frac{1}{8\pi^2 v^2}
 \sum_k h_k t_k\log\left(1+\frac{\Lambda^2}{t_k}\right).
$$
Here $v=246.220$ GeV as in the [four-pole calculation](../pole-loops/README.md). The linear term in $\Lambda^2$ vanishes because $\sum h_k=0$. Since $\sum h_k t_k=0$, the limiting numerator is $\sum h_k t_k\log(t_k/\mu^2)$ including the overall sign.

## One sign change

For the muon and tau the lower integrand has five distinct denominators. Clearing them leaves a quadratic at most. In ascending powers the exact coefficient signs are $(-,+,+)$ for the leading and direct estimates and $(-,-,+)$ when both direct factors are lowered by three quoted errors. Each has exactly one positive root. The integrated bound first falls below zero and then rises to a positive limit. Hence there is exactly one **nonzero** cutoff where the bound changes sign in each case.

<!-- page -->

# 8 · A finite remainder even after matching

| Light input | Zero of the bound, MeV | Bound at 300 MeV, MeV$^2$ | Limit, MeV$^2$ |
|:---|---:|---:|---:|
| Leading chiral | 163.70 | 0.000184 | 0.06527 |
| Direct | 131.35 | 0.000265 | 0.08121 |
| Lower sensitivity case | 208.64 | 0.000101 | 0.04935 |

![Integrated lower bound in the local model. The vertical scale is linear near zero and logarithmic outside that region.](infrared.png)

The zero is a **sufficient cutoff for a positive remainder** once exceeded. An actual spectrum can give a larger answer and cross earlier. The local nonlinear example of §6 has limiting response $0.29837$ MeV$^2$. The [earlier minimum](../pole-loops/README.md) of $0.48429$ MeV$^2$ used just four poles and fixed coupling eigenvalues.

Even the kaon alone can force a positive limit. Subtract the tangent of $x\log x$ at $b=m_\tau^2$ to get $f_b(x)=x\log(x/b)-x+b\ge0$. The two moments leave the limiting numerator unchanged. It is at least $w_K f_b(x_K)-2m_\mu^2 f_b(m_\mu^2)$, positive for $w_K>0.030069$ GeV$^2$ with the muon and tau.

Run `python3 infrared.py --check` for the [rational signs and cutoffs](infrared.py). Add `--plot` to draw the graph. The bounds are on a particular loop contribution with a sharp Euclidean cutoff. A physical Higgs pole mass also depends on matching, wave functions, the vacuum and other sectors. Inferring this response from QCD requires explaining why the soft source can be continued as a local vertex over the loop momenta in question.
