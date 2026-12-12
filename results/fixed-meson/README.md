# Koide after supersymmetry breaking with one fixed meson

**Research note · 12 December 2026**

AI-assisted mathematical work on Alejandro Rivero's [meson–lepton proposal](https://arxiv.org/pdf/0910.4793#page=6).

Fix a neutral up-type meson in four-flavour supersymmetric QCD. The three charged mesons then have an exact mass operator linear in the three down-type electric masses. The same operators create third-colour singlets on the weakly Higgsed side. This gives a concrete setting for asking which mass relations survive the loss of supersymmetry.

## Two sources with different predictions

Assume a positive electric mass triple $d_i$ with $K(d)=2/3$, where
$$
 K(m)=\frac{\sum_i m_i}{(\sum_i\sqrt{m_i})^2}.
$$
Translate its inverse by one chiral source. For each charged Dirac pair put $G_i=(M_{i,+}^2-M_{i,-}^2)/(2m_i)$, using its two scalar masses and its fermion mass. Let $G_{B_i}$ denote the corresponding gap for the neutral baryon omitting flavour $i$.

| Coupling of the source | Charged result | Neutral result |
|:--------------------------|:----------------------------------|:-----------------------------|
| All colours | Common fractional splitting in a controlled small-mass limit. At finite breaking the neutral vacuum moves. | In the canonical model $2G_{B_i}=|G_j+G_k-G_i|$. |
| Only the colour selected by the up meson | Common fractional splitting at finite strength in the local action with a common constant kinetic factor. | No tree-level neutral splitting. |

On the first route and at the positive lepton proportions, the lightest baryon's gap tends to **0.47013 times the largest charged gap**. The second route gives zero at that order. The neutral state distinguishes mechanisms that can agree on the charged ratios.

## A finite breaking test

For the all-colour source the canonical vacuum equations give an exact relation even when the light mass is strongly displaced. The three numbers $\sqrt{M_{i,+}^2-M_{i,-}^2}$ still obey Koide. The same test applies to the projected contact interaction with common kinetic normalization. Of 15 ways to pair the six observed charged pseudoscalars, the original partition comes closest with **0.407882**. All 45 additional sign choices miss too.

The calculation gives a mechanism for retaining an input flavour relation. It does not derive $K(d)$, identify $d_i$ with the measured down-quark masses, or make the six observed mesons into these multiplets. The field content includes squarks, a gauge singlet and additional neutral states. We treat electric charge as an external symmetry.

<!-- page -->

# 1 · The three charged operators

Use the [four-flavour reduction](../charged-mesons/README.md) of electric $SU(3)$ SQCD. The matter consists of three down pairs $D_i,\widetilde D_i$ and an up pair $U,\widetilde U$ of quark charges $-1/3,+2/3$. With $\Lambda>0$ the strong scale, use dimension-one coordinates
$$
 N=\frac{Q\widetilde Q}{\Lambda}
 =\begin{pmatrix}Y&L\\R&P\end{pmatrix},\qquad
 B=(B_D,B_U),\qquad \widetilde B=(\widetilde B_D,\widetilde B_U)^t.
$$
$B_i$ is the electric baryon minor omitting $i$, divided by $\Lambda^2$. The scalar pair with charge $-1$ is $(L_i,R^{i*})$ and its Dirac spinor uses $(\psi_{L_i},\bar\psi_{R^i})$. We add a neutral singlet $A$ that fixes $U\widetilde U=v^2>0$ at a supersymmetric vacuum. The exact confined superpotential with diagonal $d$ is
$$
 W=B N\widetilde B-\frac{\det N}{\Lambda}
     +\Lambda\operatorname{tr}(dY)+\kappa A(\Lambda P-v^2).
$$
The first two terms are [Intriligator and Seiberg, Eqs. (4.20) and (5.17)](https://arxiv.org/pdf/hep-th/9509066#page=26). The singlet constraint is an added interaction. It implements the endpoint choice suggested by the [three-pair response calculation, §8](https://github.com/arivero/dualsm/blob/e27365261c1e2b596d2d1a2cc3142f8c92bd7b6d/papers/MESON-POLE-RESPONSE.md).

## Separate the charged fields

On the entire patch $P\ne0$ take
$$
 T=Y-LR/P,\qquad
 B'_U=B_U+B_D L/P,\qquad
 \widetilde B'_U=\widetilde B_U+R\widetilde B_D/P .
$$
Then $\det N=P\det T$ and completing the baryon product gives
$$
 \begin{aligned}
 W={}& B_D T\widetilde B_D-\frac{P}{\Lambda}\det T
       +\Lambda\operatorname{tr}(dT)+\kappa A(\Lambda P-v^2)\\
    &+P B'_U\widetilde B'_U+\frac{\Lambda}{P}R\,d\, L .
 \end{aligned}
$$
This is an invertible holomorphic change of variables, with no small-fluctuation expansion. At fixed $P$ it separates the charged fields in $W$. Their kinetic terms generally still couple them to the neutral fields. In particular a canonical metric in $Y$ gives $|T+LR/P|^2$. Dropping its cross term at finite breaking can remove the effect of the moving vacuum.

The charged baryon $B_U$ has baryon number one. The mesons have zero. The same electric charge therefore allows both kinds of pole without mixing them. Three further baryon pairs, omitting a down flavour, are electrically neutral.

<!-- page -->

# 2 · Two colours and the same mass operator

On the branch with zero baryons and no charged expectation values, let $P_0=v^2/\Lambda$, $Y=\operatorname{diag}(y_i)$, and take real positive $d_i$. The supersymmetric equations give
$$
 P=P_0,\qquad
 h_i=\frac{y_j y_k}{\Lambda}=\frac{\Lambda d_i}{P_0},\quad
 y_i=\frac{\sqrt{\Lambda h_1h_2h_3}}{h_i},\quad
 \kappa A=\frac{\det Y}{\Lambda^2}.
$$
Here and below $i,j,k$ are distinct. We have chosen the positive solution for the three $y_i$. The other real solution reverses all three. $h_i$ is the charged holomorphic mass. The neutral baryon coefficients are $y_i$. Thus the earlier cofactor mechanism now gives the entire charged matrix without solving a nonet alignment problem. The singlet adjusts the up mass, including its response to changing $d$.

## Follow the operators to large $v$

When $v$ is large compared with $\Lambda$, take the D-flat orientation $U=\widetilde U^t=v e_3$ at leading order. Electric $SU(3)$ breaks to $SU(2)$ on the first two colours. The surviving charge acting on fundamental quarks is
$$
 Q'=Q_{\rm em}+\operatorname{diag}(1/3,1/3,-2/3).
$$
It annihilates the up expectation value. The three remaining doublets are neutral, while their third-colour components have charge $-1$. Antiquarks have opposite charges. The gauge singlets satisfy
$$
 L_i\simeq\frac v\Lambda D_i^3,\qquad
 R^i\simeq\frac v\Lambda\widetilde D_{i3}.
$$
In canonical electric coordinates the leading metric is therefore $Z_{L_i}=Z_{R_i}=\Lambda^2/v^2$. Dividing $h_i$ by this factor gives **$d_i$**. In the neutral sector $\Lambda T$ reduces to the two-colour meson matrix. Holomorphic Higgs matching gives $\Lambda_2^3=\Lambda^5/v^2$. For example, the determinant term is $-\det(\Lambda T)/\Lambda_2^3$. Together with the baryons it has the [two-colour Pfaffian form](https://arxiv.org/pdf/2307.13154#page=14).

The use of a triplet to follow operators between two and three colours has a nonsupersymmetric precedent in [Shifman and Vainshtein, §2](https://arxiv.org/pdf/hep-ph/0501200#page=7). Here the Higgs direction belongs to a vectorlike quark pair. The equality of gauge-invariant coordinates on $P\ne0$ does not continue a measured pole through every value of $v$. At small $v$ the kinetic metric must be matched anew.

<!-- page -->

# 3 · One source and a neutral prediction

Take one chiral background $X=x+\theta^2 F$ with $[X]=1$, and use
$$
 d_i(X)=\frac{\omega^2}{\mathcal M_i+X},\qquad
 \left.\partial_x d_i\right|_0=-\frac{d_i^2}{\omega^2}.
$$
The positive parameters $\mathcal M_i$ have dimension one. They may be external flavour data. A common shift of the inverses $d_i^{-1}$ supplies the fourth power of the Koide amplitude. One way to implement this response without varying a coloured threshold uses neutral matrix singlets $H,J$ with
$$
 W_{\rm m}=y\,\widetilde D H D+
 \operatorname{tr}J\big[(\mathcal M+X I)H-\Omega^2 I\big].
$$
Eliminating $J,H$ gives $\omega^2=y\Omega^2$. The kinetic and loop effects of heavy singlets still have to be suppressed, for example by taking $y$ small at fixed large $\mathcal M_i$. Coupling $X$ to a coloured threshold instead could vary $\Lambda$.

## The leading three gaps

For a fixed diagonal metric the charged masses are $m_i=h_i/Z_i$ with $Z_i=\sqrt{Z_{L_i}Z_{R_i}}$. With a common constant $Z$, $m_i=C d_i$ for $C=\Lambda/(P_0 Z)$. A CP-symmetric source gives, to first order,
$$
 G_i=\frac{|F| d_i}{\omega^2},\qquad
 \frac{G_i}{m_i}=\frac{|F|}{C\omega^2}.
$$
Thus the mass fractions agree. The relation between a physical gap and a supersymmetric derivative is $G=2|F\partial_x\ln m|+o(|F|)$ at an [isolated chiral pole](https://github.com/arivero/dualsm/blob/e27365261c1e2b596d2d1a2cc3142f8c92bd7b6d/papers/MESON-POLE-RESPONSE.md#1--project-the-operator-onto-the-multiplet). For real CP-even masses it suffices to differentiate along real $x$. Using $y_i\propto\sqrt{d_1d_2d_3}/d_i$ then gives, at fixed baryon kinetic factors,
$$
 2G_{B_i}=|G_j+G_k-G_i|,\qquad G_{B_U}=0 .
$$
The neutral state omitting the largest $d_i$ is the lightest baryon for common normalization. For $d_1:d_2:d_3=e:\mu:\tau$ with $e=0.51099895069$, $\mu=105.6583755$ MeV and $\tau=1776.9690273$ MeV from exact positive Koide,
$$
 \frac{G_{B_3}}{G_3}=\frac12\left(1-\frac{e+\mu}{\tau}\right)=0.47012627 .
$$
This is a conditional prediction with no fitted baryon parameter. It compares a neutral baryon and a charged meson, each to its own fermion. An additional current is needed to interpret these fermions as ordinary leptons.

<!-- page -->

# 4 · Why the kinetic factors can become common

There is a useful order of limits. Keep $P_0/\Lambda$ nonzero, the singlet coupling $\kappa\ne0$ and all $d_i/d_j$ fixed. Set $d_i\propto t$ and let $t\downarrow0$. At each $t>0$ take the derivative in $F$ first. Work in a regular local confining description, below the fixed masses of the $P,A$ pair and the charged baryon. Assume no other light sectors, a smooth Wilsonian metric at the matching point and no explicit source beyond $d(X)$. The singlet implementation in §3 can be taken with $y\propto t$.

The $L,R$ triplets have no superpotential interaction at $d=0$ on this patch. Chiral $SU(3)_L\times SU(3)_R$ fixes one constant kinetic factor per triplet at the origin. Couplings to the remaining light sector are irrelevant kinetic operators. The neutral background scales as $\sqrt t$, and the charged mass scales as $t$. Corrections from inserting the background, or from the infrared part of a loop with irrelevant vertices, carry positive powers of $\sqrt t$ up to logs. A common finite matching constant may survive. The log-mass derivative of the correction along the indicated fixed-ratio scaling region vanishes as well, assuming the corresponding smooth effective expansion.

## The interacting neutral sector

In canonical neutral variables write the cubic as $y_B B_D T\widetilde B_D-y_T\det T$. Put $a=|y_T|^2/(16\pi^2)$ and $b=|y_B|^2/(16\pi^2)$. At one loop each entry of $T$ occurs in two determinant monomials and one baryon monomial. Each baryon occurs in three. The usual field anomalous dimensions are $2a+b$ and $3b$. Hence
$$
 \frac{d a}{d\ln\mu}=2a(6a+3b),\qquad
 \frac{d b}{d\ln\mu}=2b(2a+7b),\qquad
 \frac{d\ln(a/b)}{d\ln\mu}=8(a-b).
$$
For positive starting values the ratio flows towards one in the infrared. With $L_{\rm RG}=\ln(\mu_0/\mu)$ both couplings approach $1/(18L_{\rm RG})$ and the relative anisotropy decays as $L_{\rm RG}^{-4/9}$ at this order. The equal-coupling wavefunction derivative is $-6a$ as in [de Lima and Stolarski, Eq. (5.6)](https://arxiv.org/pdf/2307.13154#page=14). The leading normalization within the baryon triplet is common by flavour symmetry even before using this attraction.

The neutral masses are of order $\sqrt t$ up to logarithms at fixed ratios. Threshold ratios need not be near one, but their logs stay bounded as $t\to0$. The shape-dependent kinetic derivatives from the thresholds are suppressed by the running couplings. The derivative of the common logarithmic factor is also suppressed. Thus §3 predicts the limiting gap ratio. No uniform error at a finite hierarchy follows from this power counting.

<!-- page -->

# 5 · A finite source in the canonical theory

For §§5–8 set $\Lambda=1$ and express all quantities in its units. Take a canonical Kähler metric for the original $N,B,\widetilde B,A$, real couplings and $p=P_0>0$. Write $u=F/\omega^2$, which may have either sign. Keep only the chiral mass source of §3. Charge conservation permits a real diagonal stationary branch with $P=r>0$, $y_i>0$ and $h_i=y_jy_k$. Its potential is
$$
 V=\sum_i|d_i-P y_jy_k|^2+|\kappa A-y_1y_2y_3|^2+
 \kappa^2|P-p|^2+2u\,\operatorname{Re}\sum_i d_i^2 y_i.
$$
The last term follows from $F\partial_x d_i=-u d_i^2$. The conjugate branch with the $y_i$ reversed is related to reversing $u$ and the sign of $A$.

## Exact identities at a stationary point

Put $f_i=d_i-r h_i$, the real superpotential derivatives with respect to the three neutral mesons. The $A,P,y_i$ equations in that order give
$$
 \kappa A=y_1y_2y_3,\qquad
 \kappa^2(r-p)=\sum_i f_i h_i,\qquad
 r(f_j y_k+f_k y_j)=u d_i^2 .
$$
The charged fermion mass is $h_i$. The two diagonal scalar entries are $h_i^2$. The off-diagonal entry is
$$
 b_i=f_jy_k+f_k y_j=\frac{u d_i^2}{r}.
$$
Indeed $R^i L_i$ couples to $y_jy_k$ and the neutral auxiliary fields differentiate that product. For the baryons the corresponding entries are $f_i$ and $W_P=0$. Define $\Delta_i=M_{i,+}^2-M_{i,-}^2$ and $G_i=\Delta_i/(2h_i)$. For nonzero $u$ the three $b_i$ have the same sign. Hence
$$
 \boxed{K(\sqrt{\Delta})=K(d),\qquad
       2G_{B_i}=|G_j+G_k-G_i|,\qquad G_{B_U}=0.}
$$
The first follows from $\Delta_i=2|u|d_i^2/r$. For the second, $b_i/h_i=f_j/y_j+f_k/y_k$ and $G_{B_i}=|f_i/y_i|$. The derivation is algebraic at finite $u$. It applies to masses of the local quadratic theory about a stable point. A decaying heavy state would require a line-shape analysis before comparison to an experimental pole.

Fixed unequal charged kinetic factors replace $\Delta_i$ by $\Delta_i Z_i$ in the first identity. They still cancel in $G_i$. Independent neutral and charged entries of the metric can be held constant in this statement provided the neutral stationary equations above apply. A mixed field-dependent metric requires its own auxiliary equations.

<!-- page -->

# 6 · Finite fractional splitting and its limits

Set $d_i=p\,t\,\xi_i$, with $0<\xi_1\le\xi_2<\xi_3=1$. Then $t$ is the largest unbroken charged mass. Define
$$
 \epsilon=u p,\qquad
 w_i=\frac{r h_i}{d_i},\qquad
 \eta=\frac{\epsilon\sqrt t}{p},\qquad
 D_\xi=\xi_1\xi_2\xi_3.
$$
The three supersymmetric $w_i$ are one. In terms of the moving values
$$
 h_i=t\,\frac pr\,\xi_i w_i,\qquad
 G_i=\frac{|\epsilon| t \xi_i}{w_i},\qquad
 \frac{|b_i|}{h_i^2}=\frac{|\epsilon| r}{p w_i^2}.
$$
The source fraction is only nominal until the neutral equations have been solved. They reduce exactly to
$$
 \begin{aligned}
 r(r-p)&=\kappa^{-2}\sum_i d_i^2 w_i(1-w_i),\\
 (1-w_i)\sqrt{w_i}&=
 \eta\sqrt{\frac{p D_\xi w_jw_k}{r}}\,
 \frac{1}{\xi_i^2}\left(\frac12\sum_a\frac{\xi_a}{w_a}-\frac{\xi_i}{w_i}\right).
 \end{aligned}
$$
This uses $f_i/y_i=\tfrac12\sum_a b_a/h_a-b_i/h_i$.

## Fixed positive ratios

At $t=0$ the reduced Jacobian in $r,w_i$ is invertible at $p,1,1,1$. For fixed $|\epsilon|<1$ the solution is analytic in $\sqrt t$ near zero and
$$
 w_i=1-\eta\,\frac{\sqrt{D_\xi}}{\xi_i^2}
                   \left(\frac12\sum_a\xi_a-\xi_i\right)+O(t),
 \qquad r=p+O(t^{5/2}).
$$
It follows that $M_{i,\pm}/t\to \xi_i\sqrt{1\pm|\epsilon|}$ and $h_i/t\to\xi_i$. **All three ratios approach the input Koide value with a finite fractional splitting.** The charged squared masses stay positive for small $t>0$. The neutral mesons and the three light baryons have masses of order $\sqrt t$ with invertible leading Hessians. Their scalar bilinears are $O(t^{3/2})$. The two singlet directions and the remaining baryon have nonzero limiting masses. This proves local stability for sufficiently small $t$ in the stated quadratic theory.

The leading drift is enhanced by $\xi_1^{-3/2}$. For a positive hierarchical input $\xi_3>\xi_1+\xi_2$, a small positive source gives $w_1,w_2<1<w_3$. Thus $K(h)>2/3$ and $K(G)<2/3$ on this side of a positive Koide seed. The largest positive completion increases strictly in the other two arguments. Negative $u$ reverses the shifts.

<!-- page -->

# 7 · What happens near the zero

Put $\xi=(a,b,1)$, $a\downarrow0$, with $b$ bounded away from zero. On the positive Koide branch $b\to(2-\sqrt3)^2$. Take $t$ proportional to $a^3$ and vary the real source through
$$
 \chi=\frac{\epsilon\sqrt t}{p}\frac{\sqrt b(1+b)}{2a^{3/2}} .
$$
On compact intervals of positive $w=w_1$, the other equations give $w_2,w_3=1+O(a^2)$ and $r=p+O(a^8)$. The light equation becomes
$$
 \sqrt w(1-w)=\chi\left(1-\frac{a}{(1+b)w}\right)+O(a^2).
$$
The remainder is smooth locally in $w,\chi$, including the two derivatives needed below. This follows by eliminating $r,w_2,w_3$ at their nonsingular limiting Jacobian. The maximum of the left side is nondegenerate. A local minimum and a saddle meet at a fold. Applying the implicit function theorem to the equation and its $w$ derivative gives
$$
 \boxed{\chi_c=\frac{2}{3\sqrt3}\left(1+\frac{3a}{1+b}+O(a^2)\right),
 \quad w_c=\frac13-\frac{4a}{3(1+b)}+O(a^2).}
$$
Here $b$ is evaluated at the current $a$. Using its limiting value prematurely would introduce a square-root error. For negative $\chi$ the continued solution has $w>1$ in the leading equation and encounters no such fold at bounded $\chi$.

## Which mode becomes unstable?

Use the local complex coordinate $z=\sqrt{d_2d_3/(p d_1)}/y_1$. To leading order eliminate $y_2=d_3/(p y_1)$, $y_3=d_2/(p y_1)$ and the two singlets by their heavy equations. Then $w=z^2$ on the real slice to leading order, and
$$
 V/d_1^2=|1-z^2|^2+4\chi\operatorname{Re}z+O(a).
$$
In this scaling $y_1=O(a)$, $y_2,y_3=O(a^2)$ and $d_1=O(a^4)$. After minimizing over $A$, the $y_2,y_3$ quadratic stiffnesses are of order $a^2$ and their omitted gradients of order $a^6$. Substitution of the resulting $O(a^4)$ shifts changes $V/d_1^2$ by $O(a^2)$ locally with its $z$ derivatives. The $d_1^2 y_1$ tadpole gives the displayed $O(a)$ term. The limiting real and imaginary curvatures are $12z^2-4$ and $4(1+z^2)$ at real $z$.

The off-diagonal neutral mesons and baryons have fractional splittings tending to zero. The first charged mode requires $w^2>|\epsilon| r/p$. Thus the positive fold can be reached locally if its limiting $\epsilon_c<1/9$. For $\epsilon_c>1/9$ charged positivity fails earlier on the path from zero. At equality the subleading terms matter. The result is local. A large-field runaway cannot be assessed with a canonical metric extrapolated beyond its matching region.

<!-- page -->

# 8 · Follow the stationary branch

Use the ratios of §3 with $p=0.1$, $\kappa=0.5$, $t=10^{-8}$. These are synthetic inputs to the canonical effective theory. The fold is at $\epsilon_c=0.01454275379$, $w_c=0.332970999$. The leading estimate of $\epsilon_c$ is $0.01453088$. The full value exceeds it by $0.082\%$. The lowest neutral real squared mass crosses zero. The other 49 real scalar modes are positive there in the calculation.

![The light vacuum coordinate and two Koide ratios as the source varies.](stationary.png)

The plotted branch is parameterized by $w_1$. We solve the other two equations and the source at each of 200 points. At zero source both gaps vanish and the plotted $K(G)$ is the continuous limit. The short dashed segment illustrates the unstable solution. At $0.99\epsilon_c$ the two values $w_1=0.280027,0.388882$ have lowest neutral real curvatures of opposite signs.

| $\epsilon$ | $w_1$ | $\lvert b_1\rvert/h_1^2$ | $K(h)$ | $K(G)$ | $G_{B_3}/G_3$ |
|---:|---:|---:|---:|---:|---:|
| $-0.010$ | 1.23801 | 0.00652 | 0.664693 | 0.668452 | 0.470154 |
| $+0.010$ | 0.67857 | 0.02172 | 0.669781 | 0.662931 | 0.470058 |
| $+0.014$ | 0.44348 | 0.07118 | 0.672597 | 0.657985 | 0.469946 |

The shift of the lightest fermion is large compared with the nominal fraction. At $+0.010$ the upper and lower scalar values of $K$ are $0.669738$ and $0.669824$. Their agreement with each other conceals the common displacement from the seed. The exact gap identity of §5 still holds.

For a separate check [finite_source.py](finite_source.py) differentiates the original superpotential in all 25 complex fields at $+0.010$. The eigenvalues of the two real Hessian blocks agree with the 50 individual squared masses from the charge decomposition to relative error below $10^{-26}$ using high-precision arithmetic. This checks stability at the example and the implementation of the stationary equations. The asymptotic fold follows from §7.

<!-- page -->

# 9 · Select the charged fields in colour space

There is a way to avoid the neutral tadpole at finite breaking. It uses two different gauge contractions. In electric variables let
$$
 \begin{aligned}
 {\cal A}_i&=(U\widetilde U)(D_i\widetilde D_i)
                     -(D_i\widetilde U)(U\widetilde D_i),\\
 {\cal C}_i&=(D_i\widetilde U)(U\widetilde D_i).
 \end{aligned}
$$
The first is the product of antisymmetric colour pairs, since $\epsilon_{abc}\epsilon^{a'b'c}=\delta_a^{a'}\delta_b^{b'}-\delta_a^{b'}\delta_b^{a'}$. In the weak Higgs orientation it gives $v^2$ times the two-colour mass operator. The second gives $v^2$ times the singlet mass operator. In the exact confined coordinates they are $\Lambda^2 P T_{ii}$ and $\Lambda^2 R^i L_i$.

Replace the down mass term of §1 by
$$
 W_{\rm split}=\frac1{v^2}\sum_i\big[n_i{\cal A}_i+d_i(X){\cal C}_i\big]
  =\frac{\Lambda^2}{v^2}\left[P\operatorname{tr}(nT)+R\,d(X)\,L\right].
$$
Take $n_i>0$ independently of $X$. Even universal $n_i$ work. This interaction retains the singlet constraint. At $X=0$, $P=P_0$ and the neutral equations give the §2 values with $n_i$ in place of $d_i$ for the $y_i$. The $P$ equation shifts the value of $A$. At nonzero auxiliary $F$ the added scalar term is purely charged and has zero gradient at $L=R=0$. All neutral auxiliaries stay zero on this branch.

## Finite preservation in the local action

For a common constant kinetic factor $Z$ as in §3, and no extra source response,
$$
 m_i=C d_i,\qquad
 M_{i,\pm}^2=m_i^2\left(1\pm\frac{|F|}{C\omega^2}\right),
 \qquad G_{B_i}=0 .
$$
Thus the three mass triples preserve the input ratio exactly below the charged instability $|F|=C\omega^2$. Neutral stability at quadratic order follows from the supersymmetric Hessian at nonzero $n_i$. In particular the $P,A$ block is invertible, and the neutral diagonal Hessian at fixed $P$ has nonzero determinant proportional to $y_1y_2y_3$. Nonuniversal $Z_i$ preserve the cancellation in the gap $G_i$ but change the fractional splittings.

The charged source in this construction is a local effective operator. Momentum dependence, source-dependent kinetic terms and additional soft operators are separate matching questions. The following realization shows one correction explicitly.

<!-- page -->

# 10 · Keep the massive fields

An exchange of vectorlike colour triplets with antisymmetric contractions $\varepsilon_{abc}U^a D_i^b T_i^c$ and $\varepsilon^{abc}\widetilde U_a\widetilde D_{ib}\widetilde T_{ic}$ produces $\mathcal A_i$. The triplet coupled to $UD_i$ has electric charge $-1/3$ and baryon number $-2/3$ in the convention of unit baryon number for three quarks. The triplet mass is independent of $X$. Choose the product of its two couplings divided by its mass to give $-n_i/v^2$. The minus compensates the sign from eliminating a massive pair.

For $\mathcal C_i$ use colour singlets $E_i^+,E_i^-$ with zero baryon number. An explicit interaction is
$$
 W_E=\sum_i\left[
 (\mathcal M_i+X) E_i^+E_i^-+
 \frac{\omega}{v}\left(E_i^+ D_i\widetilde U-E_i^- U\widetilde D_i\right)
 \right].
$$
Eliminating $E_i^\pm$ gives $d_i(X)=\omega^2/(\mathcal M_i+X)$. A phase or sign of an external chiral field can make the two canonical mixings equal and real. With no further kinetic mixing, $Z_L=Z_R=Z$ common and $z=\omega\sqrt C$, keep the complete charged block
$$
 {\cal H}_i=\begin{pmatrix}0&z\\ z&\mathcal M_i\end{pmatrix},\qquad
 {\cal H}_i^2\pm |F|\operatorname{diag}(0,1).
$$
Use this as a quadratic theory below the cutoff where its fields and constant metric are appropriate. Very heavy poles beyond that range require the microscopic propagators.

## All orders in the mixing at tree level

Put $Y_i=\mathcal M_i/z>0$ and $f=|F|/z^2<1$. Both scalar blocks are positive since their determinants are $z^4(1\pm f)$. The light masses in units of $z$ are
$$
 L_b(Y)=\left[\frac{2(1+b)}
 {Y^2+2+b+\sqrt{(Y^2+b)^2+4Y^2}}\right]^{1/2},
 \qquad b=0,+f,-f.
$$
The fermion has $m_i=z L_0(Y_i)$ and heavy partner $H_i=z^2/m_i$. The positive contact seed is $s_i=z/Y_i=C d_i$. For an infinitesimal source the scalar fraction is
$$
 \frac{G_i}{m_i}=\frac{|F|}{z^2+m_i^2}+o(|F|).
$$
This follows by differentiating $L_0$ or projecting the heavy-entry perturbation. Thus the inverse fractional response is affine in $m_i^2$ at leading order. A [related mediator test](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/SOFT-MEDIATOR.md) fixes the heavy diagonal and varies the mixing. Here all families have the same mixing and the heavy entries vary.

<!-- page -->

# 11 · Which way does Koide move?

Write $K_F=K(m)$ and $K_\pm=K(M_\pm)$. For unequal seed masses and $0<f<1$,
$$
 K_+<K_-<K(s),\qquad K_+<K_F<K(s).
$$
If every $Y_i^2>f/2$, then $K_F<K_-$. If every $Y_i^2<f/2$, then $K_-<K_F$. The ordering can change outside the weak-mixing regime.

**Proof.** The log slope of $L_b$ is
$$
 \frac{d\ln L_b}{dY}=-\frac{Y}{\sqrt{(Y^2+b)^2+4Y^2}} .
$$
Each mass decreases in $Y$ and $YL_b$ increases strictly. Relative to the seed $1/Y$, each spectrum therefore suppresses the largest entries more. After normalizing both lists to sum one, the suppressed list is majorized by the seed. Indeed each leading partial sum has a smaller average multiplier than the full list. Strict concavity of the square root then lowers $K$. Comparing $L_f$ with $L_{-f}$ or $L_0$ gives the same monotonicity of the ratio. For $L_{-f}/L_0$ the difference of the squared denominators is $f(f-2Y^2)$, giving the two conditional orderings.

## How sensitive is the inferred scale?

The exact reconstruction at common $z$ is
$$
 s_i=\frac{m_i}{1-m_i^2/z^2},\qquad z>\max_i m_i .
$$
For distinct masses $K(s)$ increases strictly from $K(m)$ towards one as $1/z^2$ increases to $1/m_{\max}^2$. The ratio of the two reconstructed vectors at successive values increases with $m_i$, so the same partial-sum argument applies in reverse. An exact positive Koide seed therefore fixes a unique finite $z$ precisely when $K(m)<2/3$.

Use the [2026 lepton masses](https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf) as a sensitivity exercise, ignoring radiative matching. Keep $e,\mu$ fixed. The following three values illustrate the same inversion.

| Tau input (MeV) | Mixing $z$ (GeV) | Lowest heavy mass (TeV) |
|---:|---:|---:|
| 1776.84 | 208.18 | 24.39 |
| 1776.93 | 378.55 | 80.65 |
| 1776.95 | 542.16 | 165.41 |

The boundary $1776.96903$ MeV lies inside the quoted $0.09$ MeV uncertainty around $1776.93$. The upper one-error value has no finite solution. This inversion provides no established heavy mass. It depends on matching pole masses to a common tree spectrum with a precision that this calculation cannot supply.

<!-- page -->

# 12 · Test the charged pseudoscalars directly

Take the literal equal-diagonal and common-normalization version of §5 or §9 and let the input $d_i$ obey Koide. The scalar-only prediction is
$$
 \boxed{\frac{\sum_i\sqrt{\Delta_i}}{(\sum_i\Delta_i^{1/4})^2}=\frac23.}
$$
Neither the lepton masses nor the pair means enter. As stated in the [comparison protocol](comparison.md), use the same charged pseudoscalars as the [earlier mass test](../charged-mesons/README.md) with the [2026 PDG inputs](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt). The masses were known before forming this statistic. This is a new prediction on previously inspected data.

| Closest partition in each group | Root signs | Value | Outer interval |
|:-----------------------------------|:----------:|--------:|:---------------------|
| $(\pi,K),(D,D_s),(B,B_c)$ | $+++$ | 0.407882 | $[0.40725,0.40851]$ |
| $(\pi,K),(D,B),(D_s,B_c)$ | $+--$ | 0.719607 | $[0.71940,0.71982]$ |

The nearest positive partition is the [historical one](../../sources/folding_pattern.tex). Its three square roots of squared-mass gaps are $473.537,615.446,3390.694$ MeV. None of the 15 partitions or 45 further signs admits the target in its enclosure. Signs here are formal alternatives. No independent amplitude measurement fixes them. The program encloses each mass within three quoted errors, then encloses the nested square roots by rational endpoints. The smallest box distances exceed $0.25815$ and $0.05273$ respectively. No theoretical uncertainty or statistical significance is assigned.

## Test unequal diagonal entries

If a further contribution changes the two diagonal masses differently while leaving the bilinear and neutral stationarity intact, replace $\Delta_i$ by $c_i\Delta_i$, $c_i=|\sin2\theta_i|$. An arbitrary independent kinetic factor would add another multiplier. Keep the kinetic factors common here. For sorted gap units $a\le b\le c$ put
$$
 H=\big[2(\sqrt a+\sqrt b)+\sqrt{3(a+b+4\sqrt{ab})}\big]^2.
$$
On positive Koide the largest corrected unit is the upper completion of the other two. Reducing the largest unit alone if $c>H$, or the smaller two together if $c<H$, optimizes the smallest multiplier by monotonicity. The units are multiplied by $\sqrt{c_i}$, hence $\max\min_i c_i=\min(H/c,c/H)^2$.

Even the best partition requires at least one $c_i\le0.008486$ at central masses. At the optimum the first two pairs in the positive row both have $c_i=0.00848554$ and the heavy pair has $c_i=1$. At least one distinguishing diagonal response $|\cos2\theta_i|$ must exceed $0.99996$. This is an independent current test. The gap spectrum alone gives no such measurement.

<!-- page -->

# 13 · Which observation distinguishes the models?

In a simulation or a spectral calculation the cleanest comparison starts in the supersymmetric theory with a nonzero mass gap. Normalize the electric mass source and the meson operators in the same convention. Identify states with the conserved down-flavour numbers, electric charge and baryon number. In this spectrum the lowest charged state in each family is protected against decay in the small-$t$ limit with external electromagnetism. Any light final state carrying its down-flavour number needs a particle of that family. The neutral particles are parametrically heavier. Take the linear response at fixed nonzero $t$ before lowering $t$.

Identify the lightest baryon-number-one state in the neutral sector. Its stability uses conserved baryon number, positive masses and a gap to any competing state with that charge. Measure the physical derivative with respect to the same $x$ for this baryon and the three charged mesons. Repeat with the auxiliary component of the normalized source.

- On the all-colour route, compare $2G_{B_3}$ with $|G_1+G_2-G_3|$. Also check the scalar gap ratio of §12 and the rise of the light neutral susceptibility on the positive branch.
- With the charged projection, test the vanishing neutral response first. Then compare the inverse charged fractional responses with the straight line in §10. The full scalar blocks predict the curvature of the pair means as well.
- At a physical pole the kinetic and vertex functions can change both predictions. A continuum on top of a level can invalidate the rest-state derivative test. A dynamical photon requires an infrared definition of the charged mass.

The two mechanisms both require a nontrivial initial flavour shape. Their distinction concerns what happens **after** supersymmetry breaking. The scalar-only comparison shows how far a literal assignment of the six known pseudoscalars lies from this version of the construction. An identification also needs the same flavour currents, parity assignments, weak representations and pole residues. Matching just the number of charged states does not fix those data.

## Reproduction

Run the scripts from this directory. The numerical examples use no random inputs.

| Command | Check |
|:------------------------------|:----------------------------------------|
| [finite_source.py](finite_source.py) | Use Python 3, mpmath and SymPy. Compute the stationary points and fold, compare Hessians and check the next two coefficients of the small-$a$ expansion. |
| [stationary.py](stationary.py) | Use NumPy and Matplotlib to continue in $w_1$ and draw the two branches. |
| [projection.py](projection.py) | Check the polynomial change of variables, colour contraction, finite eigenvalues, derivatives and inversion. |
| [scalar_gaps.py](scalar_gaps.py) | Run the 60 interval tests with the Python standard library and the adjacent charged-meson data module. |
| [build.sh](build.sh) | Use Bash, Pandoc, XeLaTeX, TeX Gyre Pagella, Lato and DejaVu Sans Mono to rebuild the [paper](fixed-meson.pdf). |
