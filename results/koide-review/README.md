# Which soft breakings preserve Koide?

**Astra 6.3 · AI-assisted mathematical review · 12 December 2026**

The concavity argument in *Conectar SU2 con SU3*, p. 16, gives a conditional prediction for the scalar partners. In this review the signed exception leads to an independent test. A nontrivial change of shape can retain Koide through second order only at $\det Y/s^3=-3/4$ under the paired trace assumptions of §3a.

Write $m_i=Q_i^2$ with real, possibly signed amplitudes. Define
$$
 K_\sigma(m)=\frac{\sum_i m_i}{(\sum_i \sigma_i\sqrt{m_i})^2},\qquad
 Q_i=\sigma_i\sqrt{m_i},\qquad K_\sigma=\frac23 .
$$
Here $Q_i$ has dimensions of square root of mass. Interpreting it as a constituent charge requires a common conversion scale and an operator that measures its sign.

## What survives after the multiplets split

Take one Dirac fermion and two complex scalars per family at a common matching scale. Write $d_i=m_i^2$ and $s_{\pm i}=m_{\pm,i}^2$. An aligned holomorphic scalar bilinear gives $s_{\pm i}=d_i\pm |b_i|$. The trace condition is $s_{+i}+s_{-i}=2d_i$.

| Koide rule for all three triplets | Consequence under the family trace |
|:-----------------------------------|:----------------------------------------------------|
| Positive roots, masses $m$ | All relative splittings are equal. With separated pairs the block trace also excludes interfamily mixing under the assumptions of §1. |
| Negative light root, masses $m$ | Unequal fractional splittings can be exact even with a diagonal bilinear. The example in §2 works for arbitrarily small breaking. |
| Positive roots, inverse masses $f_\pi^2/m$ | Equal fractions follow for paired eigenvalue traces. A mixed bilinear can evade the rule when only the original family blocks obey it (§3). |
| Only a total trace is fixed | Two independently shaped Koide triplets can always be rescaled to meet that single constraint. |

The [usual tree-level supertrace sum rule](https://arxiv.org/pdf/hep-ph/9709356#page=74) counts all the relevant states under its own assumptions. It supplies no separate identity for each family of a proposed composite spectrum.

## A check against the motivating example

Take the rounded lepton masses $(0.511,105.66,1777)$ and the hypothetical restored-flavour meson levels $(0,139.5,1870)$ MeV of [Rivero, §IV](https://arxiv.org/pdf/0910.4793#page=6). Pairing one such scalar per family in that order fixes the other masses through the trace,
$$
 \sqrt{2m_i^2-m_{S,i}^2}=(0.72266,\ 53.552,\ 1678.856)\ {\rm MeV}.
$$
Their positive-root $K$ is **0.717675**, compared with $0.666667$ and $0.662983$ for the inputs. The fractional squared-mass offsets of the chosen scalars are $(-1,\ 0.7431,\ 0.1074)$. A small change on a hadronic scale can be a large breaking for the light family. These are historical trial levels. The first family uses the lighter branch.

**Reading guide.** Sections 1–3a test the spectra. Sections 4–5 test the SQCD vacuum. Section 6 constructs a common breaking field. Sections 7–8 test the proposed mediator and the hadron interpretation. This review develops four earlier AI-assisted working notes. The separate [classification](https://github.com/arivero/physres2/blob/aa30e3065b73cd5b2c26e030123e1e409973f6a5/results/mild-susy/README.md) also treats finite matrix paths and the eight folds.

<!-- page -->

# 1 \(\quad\) Positive roots force a common fraction

The concavity argument is in *Conectar*, pp. 16–17. The matrix extension below allows arbitrary Hermitian scalar mixing. Throughout this section the three fermion masses are positive and distinct, ordered by family.

## Why the trace matters

Put $x=\sqrt{m_1/m_2}$ and $y=\sqrt{m_3/m_2}$. Solving the positive-root Koide equation for its largest member gives
$$
 y(x)=2(1+x)+\sqrt{3(1+4x+x^2)},\quad
 X=x^4=d_1/d_2,\quad H(X)=y(x)^4=d_3/d_2 .
$$
Both $y/x$ and $y'$ decrease strictly for $x>0$. Indeed $y-xy'>0$ and $y''=-3\sqrt3/(1+4x+x^2)^{3/2}$. Thus $H'=(y/x)^3y'$ decreases strictly. The family trace puts the fermion point on the chord between the scalar points, with weights $s_{\pm 2}/(2d_2)$. Strict concavity permits equality only when both endpoints have the same $X$. Hence
$$
 \boxed{s_{\pm i}=(1\pm\epsilon)d_i,\qquad
 0\le\epsilon<1,\qquad |b_i|=\epsilon m_i^2=\epsilon Q_i^4}
$$
where the last equality for $|b_i|$ assumes a pure bilinear. Conversely every such splitting works. The argument needs no small parameter for the paired eigenvalue statement. If $d_1=0$, positivity and the trace force both first entries to vanish. The two remaining masses have ratio $(2+\sqrt3)^2$ in each triplet.

## Can mixing hide a different splitting?

Let $\mathcal S$ be the full six-dimensional scalar squared-mass matrix, in the fermion mass basis with two states per family. Assume each diagonal family block has trace $2d_i$. Call the splitting *mild* here when the two scalar spectra have separated pairs, $\max_\pm s_{\pm i}<\min_\pm s_{\pm,i+1}$. Assume each Koide triplet uses one state per pair. This is a sufficient spectral condition for tracking the families.

Define $P(a,b)=bH(a/b)$ and $w=(P_a,P_b,-1)$ at $(d_1,d_2)$. This homogeneous, symmetric function is strictly concave in the ratio. Its tangent gives $w\cdot s\ge0$ on every ordered Koide ray, with equality only on the fermion ray. Symmetry and strict concavity give $w_1>w_2>0>w_3$. With $T=\operatorname{diag}(w_i I_2)$,
$$
 0=\operatorname{tr}(T\mathcal S)\ \ge\ w\cdot s_+ + w\cdot s_-\ \ge\ 0 .
$$
The first inequality pairs descending weights with ascending eigenvalues to minimize the trace. In an eigenbasis change the squared overlaps form a doubly stochastic matrix, so this is the usual rearrangement inequality. Strict gaps between the pairs make equality possible only if the family subspaces are invariant. Both spectra then lie on the same ray. Within each family any traceless Hermitian perturbation of eigenvalues $\pm\epsilon d_i$ works. Its orientation remains free.

## A weaker meaning of memory

For a small fractional variation $\delta_i$ in squared masses and fixed root signs, let $S=\sum Q_i$. On the cone,
$$
 \delta K_\sigma=\frac{1}{2S^2}\sum_i Q_i(Q_i-2S/3)\,\delta_i .
$$
One linear equation leaves scale and one change of shape. Opposite tangent changes protect both branches to first order. Exact equality is stronger. This test assumes nonzero masses. At a zero use the one-sided amplitude slope in §4.

Without a family trace, any two nearby ordered Koide spectra can be realized by diagonal family blocks. Choose the common squared-mass shift $(s_{+i}+s_{-i})/2-d_i$ and a traceless part with eigenvalues $\pm(s_{+i}-s_{-i})/2$. This gives the full freedom at the level of those blocks. A microscopic soft Lagrangian can impose further restrictions.

A universal additive increase $d_i\mapsto d_i+\tau$ lowers positive-root $K$ strictly for unequal masses. At each step the fractional shifts are proportional to $1/(d_i+\tau)$, decreasing with the amplitude. Their weighted covariance with the amplitudes is negative. See §7 for the derivative.

<!-- page -->

# 2 \(\quad\) A signed meson branch evades the rule

The negative sign on the pion in the notes multiplies a square root. A spectrum alone cannot establish that sign. Suppose an independent amplitude fixes $(-,+,+)$ for all three triplets. The following construction uses a diagonal bilinear only. No interfamily mixing or extra soft mass is needed.

## Where the chord argument changes

Set $u=|Q_1|/Q_2$, $X=u^4$, and use the larger solution
$$
 h(u)=2(1-u)+\sqrt{3(1-4u+u^2)},\qquad J(X)=h(X^{1/4})^4 .
$$
For $0<u<2-\sqrt3$, this gives a real ordered Koide branch. The sign of $J''$ is the sign of
$$
 3h'(uh'-h)+u h h'' .
$$
It is positive at $u=0.256$ and negative at $0.258$. A zero is at $u_*=0.257141363002$, where $h=1.82137883819$. Thus shapes on opposite sides can average back onto the curve.

![Height above the tangent on the two branches.](curvature.png)

Each panel subtracts the tangent at $X=u_*^4$ from the squared-mass ratio of the heavy to the middle member. The scales differ. The signed curve crosses its tangent there.

## An exact diagonal example

Write $v(u)=(u^4,1,h(u)^4)$, with entries in units of a common squared mass. For a small positive $e$ define
$$
 s_\pm=(1\pm e)v(c\pm e/80),\qquad d=(s_++s_-)/2 .
$$
The middle entry of $d$ is one. Choose $c$ by the single equation $d_3-J(d_1)=0$. For $e=0.01$ the residuals at $0.256$ and $0.258$ are $+8.654\,10^{-6}$ and $-8.228\,10^{-6}$. The intermediate value theorem gives an exact root. Numerically,
$$
 c=0.25714062464214,\qquad
 \frac{s_+-s_-}{s_++s_-}=(0.01194423,\ 0.01000000,\ 0.00517521)
$$
component by component. All entries of $s_+$ exceed their partners. Set $|b_i|=(s_{+i}-s_{-i})/2$. Each triplet has $K_{-++}=2/3$.

The residual at fixed $c$ starts with $\tfrac12 J''(c^4)(4c^3 e/80)^2$. Its opposite signs persist for sufficiently small $e$. On this bracket $1+4h'/(80h)>0$, so the branch ordering persists too. The construction varies the fermion shape slightly with $e$. It shows why a general signed theorem fails, without asserting an exact family of splittings for every fixed fermion triple.

<!-- page -->

# 3 \(\quad\) Inverse Koide responds differently to mixing

The [inverse down-quark proposal](https://arxiv.org/pdf/2606.10060#page=2) motivates a separate question. Suppose that **each** of the three spectra obeys positive-root Koide after replacing every physical mass $m$ by $f_\pi^2/m$. This is an extra hypothesis about the scalars. Keep the trace condition on the physical squared masses $d_i$. Taking an inverse does not commute with averaging.

## The paired eigenvalue result

The dominant inverse mass now comes from $d_1$. With the function $P$ of §1, the condition reads
$$
 d_1=G(d_2,d_3),\qquad G(a,b)=1/P(1/a,1/b).
$$
This homogeneous function is strictly concave in the ratio as well. To see it, put $p(t)=\log P(e^t,1)$. The expression for $y$ in §1 builds $P$ from positive monomials by sums and positive powers. In logarithmic coordinates these operations preserve convexity of the logarithm by the log-sum-exp identity. Thus $p''\ge0$. Monotonicity in both inputs and homogeneity give $0<p'<1$. Direct differentiation yields
$$
 \frac{a^2 G_{aa}(a,1)}{G(a,1)}=(p')^2-p'-p''<0,\qquad t=-\log a .
$$
Paired traces therefore force a common fraction again. For different scalar shapes averaged in physical squared masses, the inverse fermion $K$ lies **above** $2/3$. The direct one in §1 lies **below** it. This assumes the same ordering and grouping as in the trace argument.

## A pure bilinear that mixes two families

The inverse tangent weights are now $(-1,G_a,G_b)$ with the negative weight on the *smallest* eigenvalue. The rearrangement proof in §1 no longer applies. Here is an explicit realization.

Use $v(u)=(y(u)^{-4},1,u^{-4})$ and $a_\pm=(1\pm e)v(1/2\mp e/10)$. Each vector is a physical squared-mass spectrum satisfying inverse Koide. Let
$$
 S_+=\operatorname{diag} a_+,\quad S_-=R_{12}(\theta)\operatorname{diag}a_-R_{12}^T,\quad
 D=\tfrac12(S_++S_-),\quad B=\tfrac12(S_+-S_-).
$$
In a basis diagonalizing $D$, take the fermion mass matrix $\sqrt D$ and the real scalar bilinear $B$ rotated by the same basis change. The two diagonal blocks of the six-dimensional scalar matrix are $D$ and the off-diagonal blocks are $B$. Even and odd combinations have squared-mass matrices $D\pm B$. The original family traces are exact.

At $e=0.005$, the inverse Koide residual for the eigenvalues of $D$ changes from $+1.223\,10^{-7}$ at zero angle to $-1.895\,10^{-3}$ at $0.01$ rad. At $\theta=7.9687671\,10^{-5}$ rad the three inverse ratios equal $2/3$ to the precision quoted. The norm $\|D^{-1/2}BD^{-1/2}\|_2$ is $0.00900$. The observed pair asymmetries are **0.644%, 0.500%, 0.900%**. The mixed eigenvalues have lost the paired trace. The entrywise block trace survives.

Every formula here cancels the common scale $f_\pi^2$. The [DualSM scale calculation](https://github.com/arivero/dualsm/blob/b04eaaf08218445a8281355b1d070eb40fbf63fb/papers/INVERSE-KOIDE-SCALE.md) also distinguishes the shapes of the lepton and inverse down-quark triples. No identification of those two measured spectra is needed.

<!-- page -->

# 3a \(\quad\) A determinant test for mild breaking

This connects the splitting problem to the SQCD branch. Normalize the signed Koide amplitudes by their mean, $x_i=Q_i/\bar Q$. For the direct rule take $Q_i=\sigma_i\sqrt{m_i}$. For the inverse rule take $Q_i=\sigma_i f_\pi/\sqrt{m_i}$. In units absorbing the common scale, the **physical squared masses** are $d_i=x_i^n$ with $n=4$ and $n=-4$ respectively. Exclude zero entries in this calculation.

Write $x_i=1+\sqrt2\cos(\theta+2\pi i/3)$ and put $\Pi=x_1x_2x_3$. Then
$$
 \sum x_i=3,\quad\sum x_i^2=6,\quad
 \Pi=-\tfrac12+\tfrac1{\sqrt2}\cos3\theta,\quad
 \sum 1/x_i=\frac{3}{2\Pi}.
$$
Every perturbation preserving Koide through first order is a combination of scale and angle. For an exact paired trace let the scalar spectra in squared masses be
$$
 s_\pm=d\pm b(t),\qquad b(t)=t(A d+B d')+O(t^2),
$$
where a prime denotes the angular derivative. The splitting is diagonal in the family basis. Here $A$ is a common rescaling and $B$ measures the change of shape. Let $K_\pm$ denote the appropriate Koide ratio evaluated on each scalar triplet, with signs kept fixed. Then
$$
 \boxed{ \frac{K_++K_-}{2}-\frac23=
 \frac{t^2 B^2}{3}\left(n+\frac{n-1}{\Pi}\right)+O(t^3) . }
$$

## Derivation

As a function of $d$, the gradient at the normalized point is $g_i=2(x_i-2)/(9n x_i^{n-1})$. Homogeneity kills the scale terms of the Hessian on the tangent plane. The second derivative along $d'$ is $-g\cdot d''$ because $K(d(\theta))$ is constant. Since $(x_i')^2=1+2x_i-x_i^2$ and $x_i''=1-x_i$,
$$
 d_i''=n x_i^{n-2}\big[(n-1)+(2n-1)x_i-nx_i^2\big].
$$
The four sums above give $-g\cdot d''=2[n+(n-1)/\Pi]/3$. The unknown opposite second-order shifts cancel in the pair average. Independently, the projective curvature vanishes at exactly the same nonzero points,
$$
 \det[d,d',d'']=-3\sqrt3\, n^2\Pi^{n-2}(n-1+n\Pi).
$$

## The exceptional point

For a genuine angular split, $B\ne0$, keeping **both** ratios through second order requires $\Pi=-(n-1)/n$. Direct Koide gives **$-3/4$**. With the nonet amplitudes of §4 this means $\det Y=-3s^3/4$, so $z=-3s^3/(4\Lambda)$. The normalized roots solve $x^3-3x^2+3x/2+3/4=0$. They give the upper signed branch of §2. For a straight tangent split, $K_\pm-2/3$ starts at cubic order there. Indeed $d''$ is tangent at the exception, so the third directional derivative along $d'$ is $-2(n-1)\Pi'/(3\Pi^2)\ne0$.

Inverse Koide would need **$-5/4$**, below the real minimum $-1/2-1/\sqrt2$. The mixed construction of §3 evades precisely the paired spectral trace. The exceptional determinant is a prospective test of a mechanism. Neither SQCD nor the meson catalogue has selected it.

**A check on interpretation.** The exceptional shape predicts $(m_1/m_2,m_3/m_2)=(0.06612,3.3174)$ on the direct signed branch. The candidate $(-\pi^0,D_s^+,\eta_c)$ is near the *smaller* solution for the heavy amplitude at its measured $m_1/m_2$. Transferring the exception to that triple would select the wrong branch.

<!-- page -->


# 4 \(\quad\) What the supersymmetric branch fixes

*Nota matemática SQCD* and *Hilo* share their mathematical text through p. 33. The extra classification appears in *Nota*, pp. 34–40. The coefficient of the baryon mass changes the supersymmetric vacuum. The multiplets remain degenerate along this family.

## The part that checks out

Use [Seiberg's constraint, Eq. (4.1)](https://arxiv.org/pdf/hep-th/9402044#page=8) for $N_f=N_c=3$, dimension-one normalized composites and the baryonic patch $p=b\tilde b\ne0$. Let $Y=sI+H$, $\operatorname{tr}H=0$, $w=\operatorname{tr}H^2$, and $z=p+\Lambda^2=\det Y/\Lambda$. With the [parity-even nonet ansatz](https://arxiv.org/pdf/0705.2275#page=5),
$$
 W=W_0+f(z),\qquad W_0=\tfrac m2(3s^2+w)+\lambda(s^3+sw).
$$
For distinct eigenvalues $q_i$, the Jacobian of $(s,w,z)$ is $2\prod_{i<j}(q_j-q_i)/(3\Lambda)$. The F equations set $s=s_0=-m/(2\lambda)$, $w=3s_0^2$, $f'(z)=0$. An isolated root, regular positive metric and global vector flavour and baryon symmetries give six complex conjugation directions and one baryonic modulus. At a simple critical point the transverse Hessian has determinant $-\lambda^2 f''$ and three massive chiral multiplets. A pure cubic at zero leaves one further massless fluctuation at quadratic order with a quartic potential. The reduced vacuum dimension stays seven.

At $z=0$, $q=s_0(0,(3-\sqrt3)/2,(3+\sqrt3)/2)$. The light eigenvalue is $2\Lambda z/(3s_0^2)+O(z^2)$. To interpret $m_i=k q_i^2$ take a Hermitian representative, real roots and a universal physical mass operator. The intrinsic mesino masses have a different definition. In particular $Q_i=\sqrt{k}\,q_i$ for the direct law. With $x=q_0/q_-$ and $y=q_+/q_-$, exact memory requires
$$
 y=2+\sqrt3+(2+2\sqrt3)x+O(x^2).
$$
Lifting a zero by adding a positive channel of order $x^2$ to the mass matrix while the heavy ratios change only at that order fails this test. [DualSM, rank-two response](https://github.com/arivero/dualsm/blob/b04eaaf08218445a8281355b1d070eb40fbf63fb/papers/COMPOSITE-FLAVOUR-MATCHING.md#L24-L49).

## What the classification assumes

For $\sigma=s-s_0$ and $\omega=w-3s_0^2$, the fixed-trace family of invariant holomorphic potentials has the local form
$$
 W=f_0(z)+t z+\sigma^2 A+\sigma\omega B+\omega^2 C .
$$
This assumes $t$ enters **only** through $tz$ and stationary points sweep a varying $z$ with fixed $s,w$. Taylor expansion excludes linear terms transverse to the curve. Allowing a moving scale, general $t$ dependence, additional fields or a nonsupersymmetric potential changes the classification. A term $\sigma(f_0'(z)+t)$, for example, preserves the same stationary family while lying outside that fixed ansatz.

For $f_0\sim a z^{n+1}/(n+1)$, $m_0\sim|t|^{2/n}$. With a nonsingular transverse two-field block, the remaining transverse fermion scale goes as $|t|^{(n-1)/n}$. The cubic gives two real branches on one side and linear $m_0$. Its one essential unfolding parameter assumes changes of coordinates that can move the marked zero. A $z^2$ term changes the physical spectrum there. Neither the microscopic cubic nor the exclusion of lower powers follows from the quantum constraint.

The scale condition in the spectral argument matters. The general even cubic $W_0=A(s)+(b+cs)w$ needs $A'(s_0)+3cs_0^2=0$ at $s_0=-b/c$. Flavour symmetry leaves those coefficients free. Even a universal electric source $3t s$ added to the specific $W_0$ above shifts $w$ by $-3t/\lambda$.

<!-- page -->

# 5 \(\quad\) Soft terms that keep the moving vacuum

Here is a local classification for an explicit family of genuine soft breakings. Use a real diagonal representative, real parameters, a fixed nonzero $s_0$, and the nonet of §4. Assume global flavour and baryon symmetries. Take
$$
 U=\tau\operatorname{tr}Y^\dagger Y+
 \beta\operatorname{Re}\operatorname{tr}Y^2+
 \alpha\operatorname{Re}(s^3+sw).
$$
These are respectively a universal mass, a holomorphic bilinear and a trilinear aligned with the cubic of $W_0$. The coefficients $\tau,\beta$ have dimension two and $\alpha$ dimension one. They act on the flavour field $Y$. The spectator bilinear $b_i$ of §1 acts on different fields.

## Exact preservation and local stability

On $w=3s^2$ the gradient of $U/2$ in real eigenvalues is $(\tau+\beta+\alpha s)q$. Hence the original real F-flat family stays stationary precisely when
$$
 \boxed{\tau+\beta+\alpha s_0=0.}
$$
Under that condition there is an identity on the full complex matrix space,
$$
 U=\frac{\tau}{2}\|Y-Y^\dagger\|_F^2+
             \frac{\alpha}{\lambda}\operatorname{Re} W_0 .
$$
For $\tau>0$ and sufficiently small $|\alpha|$ the real representatives are local minima, including the cubic seed. In regular local coordinates positivity of the inverse metric bounds $V_F$ below by a positive constant times $|\sigma|^2+|\omega|^2+|f'(z)|^2$ after fixed unit rescalings. This follows from $(W_s,W_w)=\lambda(\omega+3\sigma^2,\sigma)$. Meanwhile $W_0-W_{0*}=\lambda(\sigma\omega+\sigma^3)$ is bounded in modulus by a constant times $|\sigma|^2+|\omega|^2$. The remaining norm is nonnegative. This proves local stability with possible flat directions for **any regular positive metric**. Two choices are $\beta=-\tau,\alpha=0$ and $\beta=0,\alpha=-\tau/s_0$. The first works for every $\tau>0$.

## Could a different scale rescue the universal mass alone?

For the [product metric in physres2](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/results/nonet_baryon_branch.md), set $A=m+2\lambda s$, $a=\nabla_q z$, $u=f'(z)$, and $L=\Lambda$. The real F gradient is $Aq+\lambda(w-3s^2)\mathbf1/3+ua$. Differentiate the full potential **before** imposing $w=3s^2$. In the independent basis $(\mathbf1,q,a)$, the coefficient of $\mathbf1$ in $\nabla V/2$ becomes
$$
 u\left[2\lambda(z-s^3/L)+u(9s^3/2-Lz)/L^2\right].
$$
The bracket stays nonzero near the seed. Thus $u=0$. The remaining coefficients require
$$
 A(m+4\lambda s)+\tau+\beta+\alpha s=0,\qquad 3Az f''(z)=0 .
$$
At a lifted simple critical point $z\ne0$, one must have $A=0$, so the boxed relation is necessary even if a shift of scale is allowed. At $z=0$ the second equation drops out. A universal mass alone can then move the stationary scale. For $m<0$, $\lambda>0$ the nearby root is $s=(-3m+\sqrt{m^2-8\tau})/(8\lambda)$. Section 8 checks its stability.

**Limits.** The alignment criterion concerns only these three real soft terms. Independent singlet and octet soft masses, electric scalar tadpoles, baryon terms, complex vacua and additional D terms require their own stationarity equations. A positive potential selecting one real component of a chiral adjoint has a [Dirac-gaugino precedent](https://arxiv.org/pdf/hep-ph/0206096#page=5). Implementing it for this nonet would require specifying the gauge sector and its phase.

<!-- page -->

# 6 \(\quad\) A single field can do both jobs

The following construction is an existence proof in a rigid effective theory. It keeps the real vacuum of §5, breaks supersymmetry spontaneously and gives exact tree-level scalar splittings. It introduces vectorlike spectator pairs. Identifying them with observed composites would be a further result.

## Couplings

Use the nonet patch of §4. Add a neutral chiral field $X$ and spectator row and column fields $\ell,r$ in conjugate representations with canonical kinetic terms. Let $\mathsf M(Y)=kY^2$, $k>0$, and take
$$
 \begin{aligned}
 W_{\rm full}&=W_0+f(z)+F X+\ell[\mathsf M+cX\mathsf M^2]r,\\
 K_{\rm full}&=K_{\rm patch}+\|\ell\|^2+\|r\|^2+|X|^2
 -\frac{|X|^4}{4L_X^2}
 -\frac{\eta |X|^2}{2L_K^2}\|Y-Y^\dagger\|_F^2 .
 \end{aligned}
$$
Here $F\ne0$ has dimension two, $[k]=-1$, $[c]=-2$, $\eta>0$. Use the local positive-metric region and $0<\epsilon=|Fc|<1$. At $X=\ell=r=0$ on a Hermitian F-flat nonet representative, $W_X=F$ is the only nonzero derivative. The vacuum energy is $|F|^2$. The $X$ fermion is the Goldstino. The scalar $X$ has mass squared $|F|^2/L_X^2$. To quadratic order the last Kähler coupling produces precisely the $\beta=-\tau$ option of §5 with $\tau=\eta |F|^2/L_K^2$.

In the eigenbasis of $Y$ the spectator fermions have masses $m_i=k q_i^2$. The auxiliary field gives $b_i=\bar F c\,m_i^2$, so both scalar triplets inherit the chosen Koide relation exactly at tree level,
$$
 m_{\pm,i}^2=(1\pm |Fc|)m_i^2 .
$$
The signed prescription, when used, must be inherited separately from the real $q_i$.

## Stability even with a zero spectator mass

Positivity of the metric gives $V\ge |W_X|^2/K_{X\bar X}+\|W_\ell\|^2+\|W_r\|^2$ by Cauchy–Schwarz and the separate canonical spectator blocks. Here $0<K_{X\bar X}\le1$. Use $|\ell\mathsf M^2 r|\le\|\ell\mathsf M\|\|\mathsf M r\|$ and set $a=|cX|\|\mathsf M\|_2<1$. It follows that
$$
 V\ge |F|^2+\big[(1-a)^2-\epsilon\big]
           (\|\ell\mathsf M\|^2+\|\mathsf M r\|^2).
$$
The bracket is positive nearby. This bound allows zero modes and proves local stability even at rank two. The vacuum still has flat directions. No loop stability is assumed.

## The physical price

On the invertible patch $\partial_X[\mathsf M+cX\mathsf M^2]^{-1}|_0=-cI$. A common translation of **inverse masses** is sufficient for the required bilinear. Its phase alignment is extra input because the spectrum only measures the magnitude. It is the central new coupling assumed here. At rank two its polynomial form stays regular. This gives a precise matching target for compositeness. It fixes neither the initial Koide norm nor the inverse down-sector scale. Family-dependent kinetic terms and independent $X^\dagger X\ell^\dagger\ell$ couplings could spoil it.

<!-- page -->

# 7 \(\quad\) The two mediators at finite mixing

*Conectar*, p. 17, offers a reason why the inverse-mass translation might arise. For real couplings take $M>0$, $P=M'\ne0$, and a spurion with auxiliary component $F$. The aligned, canonically normalized matrix and its zero-momentum Schur complement are
$$
 A(X)=\begin{pmatrix}0&x&0\\x&M&rx\\0&rx&P+X\end{pmatrix},
 \qquad
 \frac1{d(X)}=-\frac M{x^2}+\frac{r^2}{P+X}.
$$
Thus $F d'(0)=Fr^2d(0)^2/P^2$ exactly. The notes explicitly use weak mixing and first order in $F$ to pass to physical masses. Those qualifications are essential.

## A test on the full mass matrices

Let the isolated light eigenvalue of $A(0)$ be $-m$ with $m>0$ near $x=0$. A corresponding eigenvector is proportional to $(1,-m/x,rm/(P+m))$. It gives
$$
 x^2=\frac{m(M+m)(P+m)}{P+(1+r^2)m}.
$$
The two real scalar blocks are $A(0)^2\pm|F|E_{33}$ after a phase choice. The derivative of the light squared mass with respect to the signed perturbation is the normalized third-component weight. For $E=(s_+-s_-)/(s_++s_-)$,
$$
 \lim_{|F|\to0}\frac{E}{|F|}
 =\frac{r^2}{(P+m)^2(1+m^2/x^2)+r^2m^2}.
$$
For $P>0$ the denominator increases strictly with $m$. It equals $(P+m)^2[1+m/(M+m)]+r^2m^2[1+(P+m)/(M+m)]$. Thus the heavier families split by smaller fractions. For positive roots this predicts $K_{S+}<K_F<K_{S-}$ at sufficiently small nonzero breaking for distinct light masses and $r\ne0$. Indeed the first variation of $K$ under fractional squared-mass shifts is the covariance of $Q_i$ with those shifts using weights $Q_i/\sum Q_j$, divided by $2\sum Q_j$. This sign test works even off the exact cone.

At order $F^2$ both light eigenvalues are pushed down by mixing with heavier states for $rx\ne0$. The light pair alone then loses the exact trace. With $x\ne0$ positivity of both full blocks is equivalent to $|F|(1+r^2)<P^2$, since $(A^{-2})_{33}=(1+r^2)/P^2$.

## Two corrections that cannot both vanish

For $t=x^2/M^2$ and $r\ne0$, the coefficients of $t$ in $m/(x^2/M)$ and in $\lim_{|F|\to0} E P^2/(|F|r^2)$ are
$$
 c_m=r^2M/P-1,\qquad c_b=-1-2M/P,\qquad
 c_m+\tfrac12r^2 c_b=-1-\tfrac12 r^2 .
$$
In this real symmetric texture, choosing equal masses and $r=1$ cancels the leading fermion error. The splitting still has $c_b=-3$. Choosing $P=-2M$ cancels the leading splitting error and leaves a fermion error.

Use $x_1/x_2=0.07$, $x_3/x_2=y(0.07)$, $x_3/M=0.2$, $r=1$ and $|F|r^2/P^2=0.001$. Full diagonalization gives the following dimensionless tree-level values.

| $P/M$ | $K_F$ | $K_{S+}$ | $K_{S-}$ | $1000 E_i$ in family order |
|------:|------:|---------:|---------:|:----------------------------|
| $1$ | 0.6665191 | 0.6665138 | 0.6665244 | 0.99997, 0.99290, 0.88794 |
| $-2$ | 0.6613112 | 0.6613113 | 0.6613111 | 1.00000, 1.00001, 1.00271 |

Close agreement **between** the scalar and fermion ratios can coexist with a common error in the original Koide prediction.

<!-- page -->

# 8 \(\quad\) What remains to test

## The stability correction in the longer SQCD export

*Nota*, pp. 20–24, finds a stationary rank-two scale from $A(m+4\lambda s)+\tau=0$ for a universal soft mass. Its later pp. 41–43 correctly qualify the cubic case. For $f=\gamma z^3$, vary real $z$ at fixed $s,w=3s^2$. The product metric of [physres2](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/results/nonet_baryon_branch.md) gives
$$
 \Delta V=18A\gamma z^3+9\gamma^2 z^4 D,\qquad D=\|a\|^2,\quad a=\nabla_q z.
$$
The export instead induces a metric from both canonical baryons. With $R=|b|^2+|\tilde b|^2$ the potential along real diagonal variations gets an extra $-(a\cdot\nabla W)^2/(R+D)$. Since $a\cdot q=3z$, the leading change is $-9A^2 z^2/(R_0+D_0)$. Both give a saddle. A quadratic stabilizer has a transverse gap for sufficiently small breaking. The aligned soft terms in §5 also work at the cubic seed.

The induced metric permits a further check away from the zero. In the first coefficient of §5 replace $u$ by $v=u-\rho$ with $\rho=(3Az+uD)/(R+D)$. Then $v=0$ forces $u=3Az/R$. At fixed $b$, $\tilde b=(z-\Lambda^2)/b$. The radial equation is unchanged, and the last coefficient is $3Az f''+u^2p/|b|^2$. For a fixed quadratic stabilizer near the seed the second term cannot cancel the first at small nonzero $Az$. For a pure cubic plus linear source, factoring $3Az^2$ leaves $6\gamma+3Ap/(R^2|b|^2)$, nonzero locally at sufficiently small breaking. This checks the same obstruction in the second metric.

## Colour, mesons and an independent observable

*Conectar*, pp. 7–11, and *El cero de Koide*, pp. 1–3, get the two orientations right. For an adjoint $aT_3+bT_8$ the heavy-vector **squared-mass increments** give the same normalized pair $1\pm\sqrt3/2$ at $a/b=1,3$. Only the former has the signed norm. The third vector distinguishes them by $M_{12}^2/\bar\Delta=1,3$. The [two-to-three-colour interpolation](https://arxiv.org/pdf/hep-ph/0501200#page=7) motivates following operators. No calculation here identifies these increments with pole masses of three scalar partners.

The 15 input masses on p. 9 reproduce 105 pairs and 1,820 signed triples. The closest triple is $(-\pi^0,D_s^+,\eta_c)$ with $K=0.6663821$. Its signs and species were searched. The [Dashen boundary](https://arxiv.org/pdf/hep-lat/0312018#page=5) gives a genuine neutral critical mode in a different regime. The quark ratio fixing Koide is an input. [PionGap's NLO result](https://github.com/arivero/piongap/blob/4e263c4ca287f87aaa18ba13c88de16b6fd4c384/models/su3_nf3_4d_chiral/dashen_boundary.md) tests extra poles after retuning that input.

**First priority.** Specify the operators for both scalar partners before looking at masses. In a composite calculation vary one SUSY-breaking source and measure both normalized pole shifts. Test the separate trace and then compare $(s_{+i}-s_{-i})/(s_{+i}+s_{-i})$ across families. A common response supports §6. The drift in §7 tests finite mediator mixing under its assumptions. The [manuscript's additive $f_\pi^2$](https://github.com/arivero/physres2/blob/0aba33ebe5ef5236d71206c0219c6845abd0add0/sbootstrap_v4d.tex#L3165-L3179) alone violates the trace and reduces positive $K$ by making the ratios more equal. Signs require independent phase-sensitive observables.

## Sources and checks

The four working notes were *Conectar SU2 con SU3*, *Nota matemática SQCD*, *Hilo · Nota matemática SQCD* and *El cero de Koide en teorías gauge y en mesones*. Page numbers refer to the copies supplied for the review. The underlying conversation exports are excluded. Here “mild” means that different families’ scalar pairs stay separated (§1). The [subsequent classification](../mild-susy/README.md) instead bounds absolute displacements on a QCD scale.

**Reproduction.** Run `python3 verify.py` with SymPy and mpmath. Run `python3 shapes.py` with NumPy and Matplotlib for the figure and `bash build.sh` with Pandoc and XeLaTeX for the PDF. The inputs are from the supplied notes and the historical example.
