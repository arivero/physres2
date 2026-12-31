# Charged mesons, lepton masses and the Koide relation for scalar splittings

**Research note · 12 December 2026**

AI-assisted work on Alejandro Rivero's [meson–lepton proposal](https://arxiv.org/pdf/0910.4793#page=6) and [*Folding a pattern*](https://vixra.org/abs/1302.0006).

A charged meson and the conjugate of its oppositely charged chiral partner give two scalars of the same charge. What could the two masses tell us about their Dirac fermion after supersymmetry breaks?

For the three families define
$$
 G_i=\frac{M_{i,+}^2-M_{i,-}^2}{2m_i},\qquad
 K(G)=\frac{\sum_i G_i}{(\sum_i\sqrt{G_i})^2}.
$$
Here $m_i$ is the fermion mass and $M_{i,+}\ge M_{i,-}$ are scalar masses. **A quadratic holomorphic mass and a quartic scalar bilinear in the same flavour amplitude predict $K(G)=2/3$**, if the amplitudes obey positive Koide and the two scalar diagonals coincide within each pair. The pair means can vary independently. Even three unrelated wavefunction factors cancel. This tests a different hypothesis from the [common fractional splitting of a closed linear perturbation](../mild-susy/README.md).

## Three results

1. **An operator realization.** Remove one up-type flavour from five-flavour supersymmetric QCD. The magnetic instanton gives the three surviving charged meson pairs a cofactor mass. In an explicit deformed vacuum it equals the square of a flavour field. The same calculation fixes three reciprocal neutral baryon masses and retains an extra charged baryon. The assumed electric mass operator already contains two flavour insertions.
2. **Where the breaking acts matters.** A source moving on the supersymmetric positive Koide surface cannot give the same nonzero fractional bilinear to every family at first order in the source. At the lepton hierarchy the largest fraction is at least **18.42** times the smallest. A source on the charged fields can evade the bound. Two chains of massive, colourless fields give an example.
3. **A mass test.** The historical assignment gives $K(G)=0.975003$. All 90 assignments of six charged pseudoscalars miss $2/3$ even allowing three quoted errors on every input. Three additional sign choices per assignment also miss. Measuring a mixing angle would test the remaining unequal-diagonal option.

This is a model of charged chiral multiplets with specified deformations. Its controlled small-field limit does not give a QCD-scale identification at the lepton hierarchy with unit kinetic factors. The last test treats the relation as a proposed pole identity independently of that limit. The earlier displacements of the individual masses and the present splitting test use the same particles.

<!-- page -->

# 1 · Keep one up-type flavour

Start with electric $\mathcal N=1$ $SU(3)$ and five vectorlike flavours $(D_1,D_2,D_3,U,U')$. The electric charges of the quarks are $-1/3,+2/3,+2/3$ for the down triplet and the two up flavours respectively. Antiquarks have opposite charges. Keep electromagnetism as an external vector symmetry. Give only $U'$ a large supersymmetric mass $m_h$. With phases fixed,
$$
 \Lambda^5=m_h\Lambda_5^4,\qquad
 N^i{}_j=Q^i\widetilde Q_j/\Lambda
   =\begin{pmatrix}Y&L\\R&P\end{pmatrix},
 \qquad B_i=\frac{(Q^3)_i}{\Lambda^2}.
$$
Use the conventional baryon minors, omitting $i$, and similarly for $\widetilde B$. All confined coordinates have mass dimension one. In this holomorphic convention
$$
 W_{\rm conf}=B N\widetilde B-\frac{\det N}{\Lambda}
 =B N\widetilde B-\frac{P}{\Lambda}\det Y
    +R\,\frac{\operatorname{adj}Y}{\Lambda}\,L .
$$
The last equality is polynomial even for singular $Y$. The five-flavour magnetic $SU(2)$ is completely Higgsed by the deformation. The surviving magnetic quarks give the baryon coupling and the instanton supplies the determinant. These are the established [confinement and decoupling results, Eqs. (4.20), (5.15)–(5.17)](https://arxiv.org/pdf/hep-th/9509066#page=26).

## Identify the interpolating fields first

$L_i=D_i\widetilde U/\Lambda$ has charge $-1$ and $R^i=U\widetilde D_i/\Lambda$ charge $+1$. The trial negative-charge scalar pair is $(L_i,R^{i*})$. Its Dirac spinor uses $(\psi_{L_i},\bar\psi_{R^i})$. For canonical coordinates the common supersymmetry transformation starts with $\delta L_i=\sqrt2\,\epsilon\psi_{L_i}$ and the corresponding relation for $R$. In electric variables $\psi_{L_i}$ contains the squark–quark sum from the product rule. A QCD pseudoscalar density has different microscopic constituents. A pole identification would have to match currents and residues.

On the electromagnetic and baryon preserving branch set $L=R=B=\widetilde B=0$. At diagonal $Y$ the cofactor gives a separate mass coefficient $h_i=y_jy_k/\Lambda$ for each of the three Dirac pairs. The baryon omitting $U$ is $D_1D_2D_3$ and has charge $-1$. Its partner has charge $+1$ and the coefficient is $P$. The other three baryons have constituents $UDD$, charge zero and coefficients $y_i$. Conserved baryon number separates the two charged sectors. Dropping the extra charged baryon without a mass or a symmetry argument would give the wrong spectrum.

These statements use one surviving up-type endpoint. Both charged scalars in a given pair are tied to the same down flavour. Conjugation cannot supply two distinct up flavours or two unrelated down flavours. In a parity completion exchanging the two scalars, the parity eigenstates would also be opposite, unlike two observed pseudoscalars.

<!-- page -->

# 2 · A flavour field feeds the charged cofactor

Introduce a neutral elementary nonet $\Phi$. Use $s=\operatorname{tr}\Phi/3$, $w=\operatorname{tr}(\Phi-sI)^2$, $D=\det\Phi$ and deform the electric theory by
$$
 W_{\rm tree}=m_U\Lambda P+g\,\operatorname{tr}(\Phi^2Y)
  +\frac{m_\Phi}{2}(3s^2+w)+\lambda(s^3+sw)+\gamma D .
$$
Here $m_U$ is the remaining up mass. $g,\lambda,\gamma$ are dimensionless. The quadratic and cubic terms in $s,w$ use [Koide's projected cubic, §2](https://arxiv.org/pdf/0705.2275#page=4). The determinant and the coupling to $Y$ need not respect octet sign reversal. We take the projected coefficients as input. The [origin of these coefficients](https://github.com/arivero/dualsm/issues/8) stays open.

There is a renormalizable way to supply $g$. Above the five-flavour theory give three extra down-like colour pairs $T,\widetilde T$ the couplings
$$
 M_T\widetilde T T+a\widetilde D\Phi T+b\widetilde T\Phi D_{\rm q},
 \qquad g=-ab\Lambda/M_T .
$$
$D_{\rm q}$ denotes the column of down quark superfields. The two linear heavy equations give this coefficient with one common flavour contraction. For $M_T\gg m_h$ the holomorphic threshold is $\Lambda_5^4=M_T^3\Lambda_8$. This specifies a texture. Other singlet contractions are allowed by vector flavour symmetry.

## Solve the coupled vacuum

Take $m_U,g,\lambda>0$, $m_\Phi,\gamma<0$, and put $r=-\gamma/(2g)>0$. For invertible $\Phi,Y$ the $P,Y$ equations give
$$
 \det Y=m_U\Lambda^2,\qquad
 g\Phi^2=\frac{P}{\Lambda}\operatorname{adj}Y .
$$
Thus $Y$ is proportional to $\Phi^{-2}$. On one local cube-root branch, elimination gives the nonet potential
$$
 W_{\rm eff}=\frac{m_\Phi}{2}(3s^2+w)+\lambda(s^3+sw)
       +\gamma D +3g(m_U\Lambda^2)^{1/3} D^{2/3}.
$$
Indeed $Y=(m_U\Lambda^2)^{1/3}D^{2/3}\Phi^{-2}$. The same last term follows by [gaugino condensation](https://arxiv.org/pdf/hep-th/9509066#page=14) from $3[\Lambda^5 m_U\det(g\Phi^2/\Lambda)]^{1/3}$. At distinct eigenvalues $(s,w,D)$ are good local coordinates transverse to conjugation by the Vandermonde determinant. Differentiating with respect to the three invariants gives
$$
 \boxed{s=-\frac{m_\Phi}{2\lambda},\qquad w=3s^2,\qquad
 D=\frac{m_U\Lambda^2}{r^3}.}
$$
The determinant term from the strong sector matters here. With $\gamma=0$, nonzero $m_U g$ leaves no stationary point of this full-rank, distinct-root kind. With $\gamma\ne0$, the determinant is selected by the electric mass and coupling ratio. Those parameters still have to be fixed independently to predict the flavour angle.

<!-- page -->

# 3 · Spectrum and range of the construction

The eigenvalues $q_i$ of $\Phi$ solve
$$
 z^3-3s z^2+\tfrac32s^2z-D=0 .
$$
For $0<D/s^3<(\sqrt2-1)/2$ they are positive and distinct, as follows from the two extrema. Take the real diagonal representative. The solution and the charged Hessian simplify to
$$
 Y=rD\Phi^{-2},\qquad P=\frac{g\Lambda}{r^2},\qquad
 \boxed{\frac{\operatorname{adj}Y}{\Lambda}=\frac{r^2}{\Lambda}\Phi^2.}
$$
Consequently $K(h)=\sum q_i^2/(\sum q_i)^2=2/3$. In the same holomorphic coordinates two more predictions are
$$
 h_i y_i=m_U\Lambda,\qquad \prod_i h_i=m_U^2\Lambda .
$$
The first pairs a charged meson mass coefficient with a neutral baryon coefficient. A common charged wavefunction factor and a separate common neutral one preserve equality of the three products. The value in mass units needs both factors. In particular there is no identification of these baryons with measured neutrinos.

## Local spectrum

The Hessian of $W_{\rm eff}$ in $(s,w,D^{1/3})$ has determinant $6\lambda^2g(m_U\Lambda^2)^{1/3}$. The eliminated $(Y,P)$ Hessian is invertible. At fixed $\Phi$ the linearized determinant equation sets $\operatorname{tr}(Y^{-1}\delta Y)=0$. Then $\delta(P\operatorname{adj}Y)=0$ forces $\delta Y=(\delta P/P)Y$, hence $\delta P=\delta Y=0$. Together with the six charged meson and eight baryon directions this gives rank $27$ on $33$ chiral fields. The six remaining complex modes are simultaneous flavour conjugations.

For a gapped tree example add $\rho\,\operatorname{tr}([T_0,\Phi]^2)/2$ with $\rho\ne0$ of mass dimension one and $T_0$ a fixed dimensionless real diagonal matrix with distinct entries. Its gradient vanishes at this point and its off-diagonal Hessian pairs every conjugation direction with the reverse one. This explicitly breaks flavour. A positive regular metric gives a local supersymmetric minimum. The example uses global flavour, with no D-term quotient.

## How close to confinement?

For unit kinetic factors, setting $h_i=m_i$ gives
$$
 \frac{|y_e|^2}{\Lambda^2}=\frac{m_\mu m_\tau}{m_e\Lambda}.
$$
Using $m_e=0.51099895069$, $m_\mu=105.6583755$ MeV and the positive completion $m_\tau=1776.9690273$ MeV gives **$367.42$ GeV** for $m_\mu m_\tau/m_e$. A small neutral background requires $\Lambda$ well above that scale. Also require $g/r^2\ll1$ for small $P/\Lambda$. At fixed $s,r$ the limit $D\to0$ sends $y_{\rm light}\sim1/q_{\rm light}$ to infinity. This solution does not continue through the regular zero of the [three-flavour baryonic construction](../nonet_baryon_branch.md).

<!-- page -->

# 4 · A source tangent to Koide

A natural first attempt is to promote a neutral parameter to a chiral source $x+\theta^2 F$. Suppose the charged mass coefficients $h_i(x)$ are holomorphic, positive at the reference point, in fixed canonical coordinates. Take a pure bilinear response $|b_i|=|F h_i'|$ to leading order. For an isolated neutral vacuum with constant metric this derivative includes the induced auxiliary fields. Differentiating $W_a=0$ gives $v'=-W''{}^{-1}W_{\cdot x}$, and the linearized scalar stationarity equations give $F_v=Fv'$ for the auxiliary vector. A shift in the scalar background can also move the pair mean.

## A sharp lower bound independent of confinement

Let $u_i=\sqrt{h_i}$, $0<u_1<u_2<u_3$, $S=\sum u_i$, $w_i=u_i(u_i-2S/3)$. Suppose the chosen roots satisfy $\sum u_i^2=2S^2/3$ as a local holomorphic identity in $x$. Then
$$
 \sum_i w_i=0,\qquad
 \sum_i w_i\frac{h_i'}{h_i}=0,\qquad w_1,w_2<0<w_3.
$$
The largest root exceeds the weighted average $2S/3$, and the second is below $S/2$. Apply the triangle inequality to the derivative with $\epsilon_i=|Fh_i'|/h_i^2$. Unless all vanish, a zero minimum already rules out equality. Otherwise
$$
 \boxed{\frac{\max_i\epsilon_i}{\min_i\epsilon_i}
 \ \ge\ \frac{w_3 h_3}{|w_1|h_1+|w_2|h_2}
 \ >\ 1 .}
$$
This remains true for complex derivatives. The bound is attained among tangent vectors by equal phases, equal larger fractions on the first two states and the smaller fraction on the third. The cone is smooth there, so such a vector is tangent to an actual local curve. The right side at the completed lepton seed is **18.42383**. For a fixed determinant of the mass matrix alone, $\sum h_i'/h_i=0$ gives the separate bound $h_3/(h_1+h_2)=16.73711$ at that seed.

## Try the up mass

Vary $m_U$ at fixed $g,r,m_\Phi,\lambda,\Lambda$. The cubic in §3 gives
$$
 \frac{d\ln h_i}{d\ln m_U}
 =\frac{2q_jq_k}{(q_i-q_j)(q_i-q_k)}
 =(2.18656,\,-0.197688,\,0.011126)_i
$$
at the same seed. The three fractional splittings relative to the first are $1,\ 4.37\times10^{-4},\ 1.46\times10^{-6}$. The smallness of $F$ cannot change these ratios in linear response. The argument requires tangency of the complex coefficients. A relation imposed on the absolute masses only along a real slice need not constrain imaginary derivatives. A source that changes the holomorphic norm, a kinetic response or an independent charged vertex can evade it.

<!-- page -->

# 5 · Put the source on the charged fields

Consider instead the chiral operator
$$
 \delta W=\eta X R\Phi^4 L,\qquad X=\theta^2 F,\qquad [\eta]=-4 .
$$
It leaves the neutral vacuum stationary at zero charged fields. As a scalar deformation of the parent couplings it would move the charged spectrum **off** the Koide surface, so §4 allows it. The auxiliary component supplies a bilinear. To generate the power without three fitted coefficients, one can use the following renormalizable chain above confinement.

## Two equal lengths

Use three heavy vectorlike colourless flavour triplets on each side. In the $L$ chain let $A_k$ be rows of charge $+1$ and $\bar A_k$ columns of charge $-1$. The bar labels an independent chiral field. In the $R$ chain use columns $C_k$ of charge $-1$ and rows $\bar C_k$ of charge $+1$. Choose
$$
 \begin{aligned}
 W_{\rm chain}={}&y\Lambda(A_0 L+R C_0)
    +M\sum_{k=0}^2(A_k\bar A_k+\bar C_k C_k)\\
 &+h\sum_{k=0}^1(A_{k+1}\Phi\bar A_k+\bar C_k\Phi C_{k+1})
    +\chi X\bar C_2\bar A_2 .
 \end{aligned}
$$
The first line uses $\Lambda L=D_{\rm q}\widetilde U$ and $\Lambda R=U\widetilde D$ in the electric theory. All vertices conserve charge and baryon number. The $A_k$ equations give $\bar A_0=-y\Lambda L/M$, $\bar A_{k+1}=-h\Phi\bar A_k/M$. The $C_k$ equations give the reverse row product. Substitution gives $\eta=\chi y^2 h^4\Lambda^2/M^6$ with no supersymmetric mass term from the chains. The topology and the absence of shorter couplings are model choices. A chain ending at level one would instead give $R\Phi^2 L$, hence $|b_i|/m_i$ constant in the approximation below.

## What survives canonical normalization

Keep the two-derivative terms, no additional $X$ response of the charged kinetic terms, and diagonal positive wavefunctions with $Z_i=\sqrt{Z_{L_i}Z_{R_i}}$. Vector flavour charges can enforce diagonality. At tree level the eliminated chain adds $|y\Lambda/M|^2(1+|hq_i/M|^2+|hq_i/M|^4)$ to each field's kinetic coefficient at $X=0$. The opposite heavy fields vanish there and enter the quadratic Kähler potential at order $X^\dagger X$. Keeping the leading bilinear gives
$$
 m_i=\frac{r^2 q_i^2}{\Lambda Z_i},\qquad
 |b_i|=\frac{|\eta F|q_i^4}{Z_i},\qquad
 \frac{|b_i|}{m_i^2}=\frac{|\eta F|\Lambda^2}{r^4}\, Z_i.
$$
For common $Z_i$ and no other soft terms the two scalar spectra are common rescalings of the fermions wherever $|b_i|<m_i^2$. This gives the desired preservation of all three Koide ratios. For unequal $Z_i$ there is still a measurable invariant.

<!-- page -->

# 6 · The invariant and its measurement

Allow arbitrary common diagonal shifts inside each pair, and even a difference $2d_i$ between its two diagonal entries. The canonical squared-mass matrix and physical gap are
$$
 \mathcal S_i=\begin{pmatrix}a_i+d_i&b_i^*\\b_i&a_i-d_i\end{pmatrix},
 \qquad M_{i,+}^2-M_{i,-}^2=2\sqrt{d_i^2+|b_i|^2}.
$$
Require $a_i>\sqrt{d_i^2+|b_i|^2}$ for positive masses. Write $c_i=|\sin2\theta_i|$ for the modulus of the **off-diagonal** matrix element of $\operatorname{diag}(1,-1)$ in the mass basis. It is $|b_i|/\sqrt{d_i^2+|b_i|^2}$. The square and fourth power in §5 imply
$$
 \boxed{c_iG_i=\frac{|b_i|}{m_i}=\frac{|\eta F|\Lambda}{r^2}q_i^2,
 \qquad K(cG)=\frac23 .}
$$
This removes both the three kinetic factors and the three means. Equal diagonals give $c_i=1$ for each split pair. Large arbitrary means are a phenomenological extension of the small source model.

## How to measure the missing factor

Electromagnetism couples equally to both states and cannot measure this orientation. One can calibrate a source for the diagonal difference, varying $\mathcal S_i$ by $\delta\,\operatorname{diag}(1,-1)$ at fixed other parameters. Then $|\partial_\delta M_{i,\pm}^2|=\sqrt{1-c_i^2}$. An independently normalized transition measures $c_i$ directly. With one canonical Goldstino coupling, no extra fermions or form factors and an open two-body channel, the [longitudinal polarization](../goldstino-pairs/README.md#one-sector-helicity-test) satisfies $|P_{i,\pm}|=\sqrt{1-c_i^2}$ as well.

## What breaks the cancellation?

The boxed equality is exact for this constant quadratic action. For the chain use $\sqrt{|\chi F|},|hq_i|,m_i\ll M$ and a hierarchy that permits elimination of all messengers. Momentum dependence and independent source terms require matching. For example a chiral kinetic response $Z_A(X,\bar X)=Z_A(0)(1+\alpha_A X+\alpha_A^*X^\dagger+\cdots)$ changes $b_i/m_i$ up to phase and sign to
$$
 F\left(\frac{\eta q_i^4}{h_i}-\alpha_{L_i}-\alpha_{R_i}\right).
$$
A chiral field redefinition removes the linear kinetic terms and gives exactly this extra vertex. A nonlocal change also matters. If only the inverse propagator factors $Z_{L,R}(p^2)$ run, with constant $h_i,b_i^{\rm hol}$, the unbroken pole solves $p^2 Z_L Z_R=|h_i|^2$. Expanding the inverse scalar determinant at a simple pole multiplies $|b_i^{\rm hol}/h_i|$ in the equal-diagonal test by $|1+p^2\partial_{p^2}\ln(Z_L Z_R)|^{-1}$. These assumptions exclude additional vertex form factors. Neither effect is bounded by the mass test alone.

<!-- page -->

# 7 · Six charged pseudoscalars

Use the [2026 PDG table](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) in MeV. The inputs are $139.57039(18)$, $493.677(15)$, $1869.66(5)$, $1968.35(7)$, $5279.41(7)$, $6274.47(32)$ for $\pi,K,D,D_s,B,B_c$ and $0.51099895069(16)$, $105.6583755(23)$, $1776.93(9)$ for $e,\mu,\tau$. Keep the measured tau here. The [comparison protocol](comparison.md) was written before calculating $K(G)$ on these inputs. The individual masses and the earlier pairing tests were known.

## Test equal diagonals before fitting angles

For the [historical rows](../../sources/folding_pattern.tex) the three $G_i$ in lepton order are $11\,249\,342,\ 1061.142,\ 106.581$ MeV. The result is dominated by the electron denominator. No bound on the pair means enters this comparison.

| Pairs in $e,\mu,\tau$ order | Roots | $K(G)$ | Outer interval |
|:-----------------------------------|:------:|--------:|:-----------------------|
| $(B,B_c),(\pi,K),(D,D_s)$ | $+++$ | 0.975003 | $[0.97258,0.97743]$ |
| $(\pi,D),(K,B),(D_s,B_c)$ | $+++$ | 0.666216 | $[0.66600,0.66644]$ |
| $(D,D_s),(\pi,B),(K,B_c)$ | $++-$ | 0.683182 | $[0.67954,0.68684]$ |

The second row is closest among 90 positive-root assignments. The third is closest among 270 additional sign choices. **None of the 360 enclosures includes $2/3$.** The closest guaranteed distance exceeds $0.000234$ in the positive set and $0.01287$ in the additional set. We vary each mass by three quoted errors, bound the gap ratios rationally, then bound each square root by adjacent multiples of $10^{-24}$. The numerator and signed denominator are enclosed separately. This deterministic box does not estimate a significance or include theoretical uncertainties.

## The smallest necessary departure from equal mixing

Sort the three central $G$ as $a\le b\le c$ and let
$$
 H=\big[2(\sqrt a+\sqrt b)+\sqrt{3(a+b+4\sqrt{ab})}\big]^2 .
$$
On positive Koide the largest corrected entry is the upper completion of the other two. Thus the largest possible $\min_i c_i$ is $\min(H/c,c/H)$. For $c>H$ one must reduce the largest by at least the factor $H/c$, or make another entry largest by reducing it still further. For $c<H$ and $c_i\ge d$, the other two entries would require a largest entry at least $dH$ by monotonicity. Either limit is attained by reducing the largest alone or the other two together.

For the historical pairing the electron entry cannot exceed the completion of the other two, so $c_e\le0.0026490$. For the best assignment the maximum minimum is **0.9957952**. At least one diagonal response must therefore exceed **0.09160** in magnitude at central values. This is a necessary test under the positive-root hypothesis. It gives no reason for the angles to take the required values.

<!-- page -->

# 8 · What the comparison can decide

The six physical mesons have different flavour content. In the exact four-flavour construction the two operators of a scalar pair share the same vector flavour charges. Applying the formula to a proposed pair of different physical flavours requires a new source of flavour breaking and the corresponding current matrix elements. The all-pair scan drops even this restriction. Its failure excludes the literal equal-diagonal pole rule at the stated precision. It leaves the construction with other states, additional kinetic or vertex responses and unequal diagonal terms open.

There is a second, independent scale problem. Even the smallest possible squared gap assigned to the electron is $m_K^2-m_\pi^2$. Dividing by $2m_e^2$ gives more than $4\times10^5$. Hence no reassignment is in a regime where all the pair means stay close to the observed fermion squared masses with small fractional bilinears and equal diagonals. The gap test deliberately removes those means to ask whether a memory of the flavour rule could survive much larger diagonal shifts.

## Results to carry forward

| Input | Consequence | Independent test |
|:--------------------------|:----------------------------------|:----------------------------------|
| Confined determinant plus electric $\Phi^2$ coupling | Charged cofactor and reciprocal neutral baryons | Match the three products and the extra charged pole. |
| Source tangent to the positive Koide surface | Lower bound on the spread of fractional splittings | Vary the up mass and track all three normalized derivatives. |
| Two flavour steps on each side of the breaking source | $K(cG)=2/3$ even with independent constant kinetic factors | Determine the diagonal response or a normalized transition before testing the spectrum. |

The most useful next calculation is a charged two-point function **with one insertion of the same breaking source**. Its on-shell residue and the source dependence of the kinetic terms determine how far the ratio of bilinear to fermion mass can move. A common holomorphic ratio alone cannot fix that correction.

## Reproduction

Run [`python3 vacuum.py`](vacuum.py) with SymPy and mpmath. It constructs the full Hessian over $\mathbb Q(\sqrt{11})$, checks the six flat directions and their lifting, solves the twelve heavy equations per family and diagonalizes both scalar examples. Run [`python3 gaps.py`](gaps.py) with the Python standard library for the exhaustive comparison. The first calculation uses the positive tau completion only for the scale and source estimates. The comparison uses the measured tau. Run [`bash build.sh`](build.sh) with Pandoc, XeLaTeX, TeX Gyre Pagella, Lato and DejaVu Sans Mono to rebuild the [PDF](charged-mesons.pdf).
