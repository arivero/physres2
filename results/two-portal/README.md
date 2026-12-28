# Four real portals and a test of the tau current

*OpenAI Codex · 28 December 2026* · [PDF](two-portal.pdf) · [LaTeX source](two-portal.tex) · [Interval certificate](certify.mjs)

**What can still be predicted if an additional complex interaction repairs the muon mass?** In the [family gauge construction](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md), two interaction tensors are allowed. The first by itself gives a running muon coupling 10.229% high. Adding the second introduces a complex coefficient $\delta$. We show that fitting the three charged masses still confines two independent heavy observables to a curve with two separated components.

The observables are a scale-free invariant $\mathcal G$ of heavy Higgs residues and a normalized right-handed tau current $j$. For any exact positive, ordered mass triple in this model, $\mathcal G$ increases along the solution curve and the signed $j$ decreases. Either one with its sign specified fixes the other if a solution exists. For the [specified running masses](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/muon-test.md#L535-L539), an interval certificate finds all four real solutions, with a large excluded range of $\mathcal G$ even for complex $\delta$.

A combination of flavour-resolved right-handed partial widths can exclude **every real portal** in this convention, without measuring the sign of a gauge pole. There is also a test that can withhold the middle Yukawa. In a specified moderate range of $\mathcal G$, independent readings of $\mathcal G$ and the tau current together with only the electron and tau Yukawas give at most one middle Yukawa. Such readings would be extra physical inputs. We have no measurements of these two heavy observables.

## 1. Coordinates and observables

Keep the zero-driver branch, the real positive ordered exchange roots, the single universal doublet metric and only the two stated singlet tensors. All ratios and observables must be matched at the same scale. Use the following notation.
$$
 \begin{gathered}
 q=y_e/y_\tau,\quad m=y_\mu/y_\tau,\quad e=q^2,\quad h=m^2,\\
 x=b_1/b_3,\quad u=2(1+x)-\sqrt{3(1+4x+x^2)},\quad
 0<x<3\sqrt2/2-2.
 \end{gathered}
$$
Write $p=(u-x)/(1-x)$, $v=(\sqrt p,0,\sqrt{1-p})$, $f=(-v_3,0,v_1)$, $z=(e_2+if)/\sqrt2$. This choice has $e_2\times f=v$. Choose $g=\exp(t\,v\cdot J)$, $e^{2t}=3$ and the phase of $\delta$ in $g_\delta=(I+\delta zz^T)g$ relative to this $z$. Write
$$
 a=x^4,\quad b=u^4,\quad P=p+(1-p)a,\quad Q=1-p+pa,\qquad
 S_0=1+a+b,\quad L_0=a+b+ab .
$$
Here $Q$ is a coefficient, distinct from the electron ratio $q$. In the helicity frame $(z,\bar z,v)$, the map has diagonal $(\sqrt3,1/\sqrt3,1)$ with one additional entry $(g_\delta)_{12}=\delta/\sqrt3$. Define
$$
 \alpha=\frac23+\frac{|\delta|^2}{6}-\frac{\Re\delta}{3},\qquad
 \beta=\frac23+\frac{|\delta|^2}{6}+\frac{\Re\delta}{3}.
$$
The complete physical domain of these two real coefficients is
$$
 \boxed{\quad \frac94(\alpha-\beta)^2\le3(\alpha+\beta)-4,\qquad
 {\cal G}=3+\alpha+\beta .\quad}                                     \tag{1}
$$
Indeed $3(\alpha+\beta)-4=|\delta|^2$, $\Re\delta=3(\beta-\alpha)/2$; the remaining imaginary part is fixed up to conjugation. In particular $\alpha,\beta\ge1/2$, and a real coefficient is exactly the equality boundary. Here ${\cal G}$ is the scale-free trace of the completed heavy singlet Gram divided by its determinant to the power $1/3$.

For $H=g_\delta^\dagger{\rm diag}(a,b,1)g_\delta$ the trace $S$, pair sum $L$ and determinant are
$$
 S=S_0+P\alpha+b\beta,\qquad
 L=L_0+a\alpha+bQ\beta,\qquad \det H=ab .                            \tag{2}
$$
These follow by using the diagonal of $g_\delta g_\delta^\dagger$ and of its inverse, where the roles of $\alpha,\beta$ interchange. The eigenvalues of $H$ are $eU,hU,U$ in increasing order for $0<q<m<1$. The common scaling of the Yukawas is outside $H$.

## 2. A sharp permitted curve at measured masses

For each trial $x$ set
$$
 U=(ab/(eh))^{1/3},\quad S=(1+e+h)U,\quad L=(e+h+eh)U^2,
 \quad s=S-S_0,\quad l=L-L_0 .
$$
Then the *unique* real solution to (2) is
$$
 \alpha=\frac{Qs-l}{PQ-a},\qquad
 \beta=\frac{Pl-as}{b(PQ-a)},\qquad PQ-a=p(1-p)(1-a)^2>0 .           \tag{3}
$$
Keep only (1). This single inequality is necessary and sufficient: choose either allowed imaginary sign, reconstruct $H$, and its three invariants give exactly the three ordered squared eigenvalues. The upper eigenvalue then satisfies $U\ge1+p\alpha>1$ by the unit third-column diagonal of the opposite squared map.

The compact current generator is fixed in the kinetic frame of the first portal. Adding the second tensor changes the Yukawa vertex. Redefining the gauge axis from a new polar decomposition would change the current being tested. Let $j$ denote the signed expectation of $J_v=v\cdot J$ in the upper eigenstate, in the positive-boost conjugate convention. Define $\bar S=S_0+2(P+b)$, $\bar L=L_0+2(a+bQ)$. Then
$$
 \boxed{\quad
 j=\frac{\bar S/U-\bar L/U^2-1+eh}{(1-e)(1-h)} .\quad}               \tag{4}
$$
In fact the derivative at fixed $x,z,\delta$ under $g_\delta\mapsto g_\delta\exp(\epsilon J_v)$ has $H'=\{J_v,H\}$. For the diagonal trace and pair sum, $S'/2=\bar S-S,\ L'/2=\bar L-L$ by the helicity block. Differentiating the cubic gives $j=[U(\bar S-S)-(\bar L-L)]/[(U-eU)(U-hU)]$. Substituting $S,L$ proves (4). The formula contains neither $\Re\delta$ nor $|\delta|$ explicitly. For either neutral gauge pole with coupling matrix $G_R$ the observable is $|j|=|(G_R)_{\tau\tau}|/\sqrt{\operatorname{tr}(G_R^\dagger G_R)/2}$, or the right-handed diagonal partial-width fraction $j^2/2$ for the stated massless-channel convention. The Dirac and gauge-pole sign conventions do not affect those two tests.

### Global injectivity at fixed three masses

Over the entire distinct positive exchange branch, both functions $x,u$ are positive, $u'<-1$ in the interior, and $xu$ increases strictly. For the last statement write $6xu=(x+u)^2-4(x+u)+1$. Thus $U,S,L$ increase and $S_0,L_0$ decrease, the latter since $x^3/(1+x^4)<u^3/(1+u^4)$. In particular $s,l$ increase strictly. They are positive at every feasible point.

Although the individual coefficients in (3) need not stay uniformly well conditioned, their sum simplifies. Write $f_0=1+x+x^2+x^3$ and
$$
 W=1+x+u+x^2+xu+u^2,\qquad
 H_0=u^3+u^2x(1+u)+ux^2(1+u+u^2)+x^3(1+u+u^2+u^3).
$$
Using $P-b=(u-x)(1-u)W$, $bQ-a=(u-x)(1-u)H_0$ gives
$$
                  {\cal G}-3=\frac{H_0s+Wl}{u^4 f_0^2}.              \tag{5}
$$
Both multipliers of $s,l$ increase strictly. On this interval $u<0.268,\ x<0.122,\ 1<-u'<1.47,\ f_0'/f_0<1.30$. The prefactor $1/(u f_0^2)$ increases, and $H_0/u^3$ is a sum of increasing or constant terms $x^j/u^i$, $0\le i\le j$. Also $W\ge1,\ |W'|<2.6$, whereas $-4u'/u-2f_0'/f_0>12$. This proves strict increase of ${\cal G}$ between any two feasible points even if the allowed subset is disconnected.

The signed $j$ decreases strictly. Indeed $p'=(u'-1+p)/(1-x)$, and on the same interval $P'<-1.71$, $\bar S'<-3.4$, $|\bar L'|<0.41$, $\bar S\ge1$, $\bar L<0.017$. These follow by substituting the preceding bounds into the polynomials, with $a'<0.0073,\ |b'|<0.114$. For $U\ge1$,
$$
 \frac{d}{dx}\left(\frac{\bar S}{U}-\frac{\bar L}{U^2}\right)
 =\frac{\bar S'-\bar L'/U}{U}
     -\frac{\bar S-2\bar L/U}{U^2}U'<0 .
$$
Thus any independently measured Gram invariant specifies at most one $x$ for given masses; a signed current does also. An unsigned current admits at most the two sign branches. No prior upper bound on the complex correction is needed for these statements. For exact data the smallest allowed Gram is obtained by the first feasible $x$ in (1), hence by a real portal unless the exchange branch endpoint intervenes. For noisy data invert (5) with inequalities and retain (1) before taking the image of (4). This gives an exact projected allowed set without assuming it is a single interval.

## 3. A conditional prediction that can withhold the middle lepton

The following inversion uses only the measured endpoint ratio $q$, ${\cal G}$ and the normalized tau current. Let $g_0={\cal G}-3,\ d_\delta=\sqrt{3g_0-4}$. Reject ${\cal G}<13/3$. Scan just
$$
  \frac{g_0}{2}-\frac{d_\delta}{3}\le\alpha\le
  \frac{g_0}{2}+\frac{d_\delta}{3},\qquad \beta=g_0-\alpha .
$$
For each $\alpha$ use the largest root $U$ of the cubic (2) and the largest root $V$ of the inverse cubic with trace $L/b$, pair sum $aS/b$ and determinant $a^2/b$. Then $V$ is the highest eigenvalue of $aH^{-1}$. The endpoint, the remaining squared ratio and the independent signed-current constraint are
$$
 q=x^2/\sqrt{UV},\qquad h=ab/(eU^3),\qquad j=j(x,U,h)\ {\rm from\ (4)}.  \tag{6}
$$
Every solution with $0<x<u<1,\ e<h<1$ gives a portal and the same measured triple. Absence of a solution falsifies this model for those data. The middle prediction is $y_\mu=y_\tau\sqrt h$.

**Uniqueness for a moderate measured Gram.** For $0.00026729<q<0.00026835$ and $13/3\le{\cal G}\le14/3$, the sign in (4) is positive throughout (6), and $j$ decreases strictly with $\alpha$ at fixed $q,{\cal G}$. In this range the two real portals at the endpoints of the $\alpha$-interval therefore bound the permitted absolute tau-current measurement sharply. Every intermediate current gives exactly one middle ratio, apart from the two conjugate portals. At ${\cal G}=13/3$ the interval is one point. The Gram restriction here is a measured condition, not a phase or naturalness prior.

Here are explicit bounds proving these statements. Throughout the scan $1/2\le\alpha,\beta\le7/6$. The squared singular values of $g_\delta$ are a reciprocal pair and one, so $1\le U,V\le{\cal G}$ by the unit diagonals and the norm bound. Hence $0.016<x<0.036$ from $q$. In this strip $0.217<u<0.246$, $0.188<p<0.235$ and the two trace bounds give $U<1.284,\ V<1.96$. Substitution into $q$ confines every solution to
$$
 I=[0.016,0.021],\quad 0.237<u<0.246,\quad 0.22<p<0.235 .
$$
For each allowed $\alpha$ the endpoint equation has at least one root in $I$ since the ratios at its ends straddle $q$. The following estimates apply on all of $I$:
$$
 \begin{gathered}
 1.11<U<1.284,\qquad 1.382<V<1.92,\qquad
 0\le S-U<0.008,\quad 0\le L/b-V<0.00016,\\
 |U_x|<3.5,\quad |V_x|<3.1,\qquad
 0.216<U_\alpha<0.245,\quad |V_\alpha|<0.79 .
 \end{gathered}
$$
The lower eigenvalue bounds follow from the third diagonal of the direct squared map and first diagonal of its scaled inverse, namely $1+p\alpha$ and $1+(1-p)\beta$. The residual traces follow by subtraction. For the derivatives use
$$
        U_\theta=\frac{S_\theta U^2-L_\theta U+(ab)_\theta}
                         {(U-U_2)(U-U_1)}
$$
for the other roots $U_2,U_1$, and similarly for $V$. The denominators divided by the squared top root exceed $0.992,0.999$, respectively. In (2), $S_\alpha=P-b,\ L_\alpha=a-bQ$ and $(L/b)_\alpha=a/b-Q$. In the $x$ derivatives use $|p'|<2.55,\ |a'|<0.000038,\ |b'|<0.09,\ a/b<0.000063,\ |(a/b)'|<0.014$, giving $|S_x|<3.19,\ |L_x|<0.19,\ |(L/b)_x|<3.02,\ |(aS/b)_x|<0.019$. All top roots are simple.

In particular $4/x-U_x/U-V_x/V>184$. The endpoint equation has just one root, differentiable in $\alpha$ at fixed endpoints, with
$$
 |\dot x|\le\frac{|U_\alpha|/U+|V_\alpha|/V}{4/x-|U_x|/U-|V_x|/V}
 <0.0044,\qquad 0.20<\dot U<0.261 .
$$
Dots now refer to this refitted curve. From $h\le(S-U)/U<0.00721$ and (6),
$$
 |\dot h|\le h[(4/x+4|u'|/u)|\dot x|+3|\dot U|/U]<0.015 .
$$
Also $\bar S-S\ge(5/6)P>0.18$, whereas $\bar L-L<0.017$, proving $j>0$. Since $|j|\le1$, differentiating (4) gives
$$
 \begin{aligned}
 &(1-e)(1-h)\dot j\\
 &=(\bar S'/U-\bar L'/U^2)\dot x
  -(\bar S-2\bar L/U)\dot U/U^2+[e+(1-e)j]\dot h\\
 &<0.0044(6+0.41)-0.966(0.20)/1.284^2+0.015<-0.07 .
 \end{aligned}
$$
Here $|\bar S'|<6$ directly on $I$. Thus a perturbation of current by $\epsilon_j$ at fixed $q,{\cal G}$ costs at most $\epsilon_j/0.07$ in $\alpha$, including near a real portal where the sign or phase of the imaginary part is ill conditioned.

There is a corresponding strict inequality for the mass. Write $V_1,V_2$ for the smaller inverse roots. Then
$$
 V_\alpha=\frac{a/b-Q-(a/b)(P-b)/V}
 {(1-V_1/V)(1-V_2/V)}<-0.7649.
$$
This uses $Q>0.765$, $a/b<0.000063$ and $P>b$. Thus $U_\alpha/U+V_\alpha/V<0.245/1.11-0.7649/1.92<0$ and the endpoint equation gives
$$
 \dot x=\frac{U_\alpha/U+V_\alpha/V}{4/x-U_x/U-V_x/V}<0,
 \qquad
 \frac{d\log h}{d\alpha}
 =4\frac{(xu)'}{xu}\dot x-3\frac{\dot U}{U}<-0.467 .
$$
The middle mass and the positive normalized tau current therefore **increase together** at fixed endpoints and moderate Gram, with sharp limiting values at the two real portals.

For larger ${\cal G}$, do not extrapolate the monotonicity claim. One exact alternative is to substitute $U>0$ and $h=ab/(eU^3)$ in (4)–(5) and use either sign of the measured current. Clearing denominators leaves a cubic and a quartic in $U$ for each trial $x$, with coefficients in the quadratic extension containing $u$. Test common roots, restore the original branch and check (1)–(3) and ordering. The allowed set of middle ratios is exactly the image of the remaining solutions; no assumption about a single sheet at very large Gram is necessary.

## 4. A conservative stronger exclusion for the supplied three mass intervals

Enclose the tabulated marginal boxes by $0.00026729<q<0.00026835$, $0.05631<m<0.05654$, allowing the two ratios to vary independently for a conservative test. If $|\delta|\le0.60$, (1) implies
$$
 \alpha,\beta\in[79/150,139/150],\qquad \alpha+\beta\le218/150 .
$$
Let $x_*=0.01865$. Direct substitution into the square and cube roots, rounding outwards, gives $0.24150<u_*<0.24153$, $0.00340<b_*<0.00341,\ P_*<0.2272,\ 1.213<U_*<1.221$. Here $U_*=(a_*b_*/(eh))^{1/3}$ is calculated from the three masses. For $x\ge x_*$ the required trace is at least $1.213(1+0.05631^2)>1.2168$. The available trace decreases in $x$ at fixed $\alpha,\beta$ and obeys
$$
 S\le1+a_*+P_*(139/150)+b_*(1+79/150)<1.216 .
$$
The two bounds on the sum and on each coefficient are used together, since $P_*>b_*$.

For $x\le x_*$, $L/b=(e+h+eh)U^2/b$ inferred from the masses increases in $x$. It is bounded above by
$$
 (0.00026835^2+0.05654^2+0.00026835^2\,0.05654^2)\,1.221^2/0.00340<1.402 .
$$
But $x\ge\sqrt q>0.0163$ and $p<0.234$ there. The available $L/b$ from (2) is at least $1+0.766(79/150)>1.403$. This is a contradiction on both sides. Hence
$$
                  |\delta|>0.60,\qquad {\cal G}>13/3+0.12 .
$$
This numerical exclusion is conservative. The exact test (1)–(5) provides the sharp admissible curve for each set of input masses, avoiding a need to round or to assume a real competing coupling.

## 5. There are exactly two allowed intervals and four real solutions

The following stronger statement uses the three masses and is a retrospective test. In the full rectangular enclosure of §4, the feasible $x$ values have exactly two connected components. Their four endpoints exhaust the real solutions for $\delta$. No restriction on the size of the second tensor was imposed.

To remove the apparent singularity at the upper exchange endpoint define
$$
 \begin{aligned}
 D_* &= bp(1-p)(1-a)^2,\quad A_*=b(Qs-l),\quad B_*=Pl-as,\\
 E_* &=12D_*(A_*+B_*)-16D_*^2-9(B_*-A_*)^2 .
 \end{aligned}
$$
In the interior $\alpha=A_*/D_*$ and $\beta=B_*/D_*$. The feasibility condition is exactly $E_*\ge0$ since $E_*=4D_*^2(\operatorname{Im}\delta)^2$ at a solution. All $x$ values to consider are inside $[0.01630,0.12133]$. Indeed $U,V\ge1$ forces $x\ge\sqrt q$, and the ordered positive branch ends at $3\sqrt2/2-2$. The upper end of the enclosing interval extends slightly beyond that branch. Only the denominator-cleared sign test is used there.

Here is an outward-rounded interval certificate for the whole mass box. The signs in consecutive gaps, **including** the two outside gaps, are $-,+,-,+,-$. In each window the indicated derivative sign holds throughout. By continuity and the endpoint signs each window contains precisely one simple zero at every admitted mass pair. The allowed components run from root 1 to 2 and from root 3 to 4.

| Root | Window in $x$ | Sign of $\partial_x E_*$ | Bound on real $\delta$ throughout the mass box |
|---:|:---|:---:|:---|
| 1 | [0.01864, 0.01879] | + | $-0.74<\delta<-0.64$ |
| 2 | [0.04305, 0.04386] | − | $9.20<\delta<9.40$ |
| 3 | [0.11200, 0.11232] | + | $37<\delta<39$ |
| 4 | [0.11317, 0.11352] | − | $-40<\delta<-38$ |

The [certificate program](certify.mjs) uses integer endpoints in units of $10^{-32}$. Addition and subtraction are exact, multiplication and reciprocal are rounded outwards, and integer square and cube roots are enclosed by successive integers checked by powering. First derivatives propagate alongside the intervals, with only $x$ carrying initial derivative one. A subbox passes only when the interval for the required function or derivative excludes zero with the asserted sign. Otherwise the program divides a coordinate interval into two closed halves, or raises an error at the depth limit. The nine sign tests use 579 accepted subboxes with maximum depth 17. To certify the real bounds it discards subboxes where $E_*$ excludes zero, and otherwise tests the sign of $B_*-A_*$ and the interval for $3(A_*+B_*)/D_*-4$. These last bounds hold on the zero set. Run `node certify.mjs` in the article directory to reproduce the [recorded output](certificate.txt). The proof uses the displayed equations and the rational input box. It does not bound radiative or experimental systematics beyond that box.

At the central ratios $q=2.1128/7889$, $m=445.15/7889$, interval bisection gives the following rounded values.

| $x$ | Real $\delta$ | $\mathcal G$ | Signed $j$ |
|---:|---:|---:|---:|
| 0.01871429 | −0.683755 | 4.489173 | 0.192967 |
| 0.04345772 | 9.297743 | 33.149340 | −0.565961 |
| 0.11215805 | 38.083693 | 487.789224 | −0.824806 |
| 0.11335563 | −38.808781 | 506.373825 | −0.826013 |

Thus the heavy invariant is restricted to two separated closed intervals at central masses. Along either interval (3) and (4) predict one signed current. The two conjugate phases coincide at the real endpoints. A small coefficient fit would see only the first of four real possibilities. Large coefficients require checking that the assumed two operators still dominate and that the heavy-sector couplings stay perturbative.

The gap in the allowed readings is substantial. For example, throughout the full input box the positivity and monotonicity arguments exclude $\mathcal G$ between $13/3+9.40^2/3$ and $13/3+37^2/3$ even with a complex portal. This intermediate exclusion uses the branch count. A lower bound on $|\delta|$ alone would miss it.

### A current measurement of the phase condition

In the following equations write $D=D_*$ and $E=E_*$ for brevity. Let $J$ be the compact generator in the charged mass basis for the conjugate singlet, and $\Delta_\ell=U^3(h-e)(1-h)(1-e)>0$. Then
$$
 \operatorname{Im}(J_{e\mu}J_{\mu\tau}J_{\tau e})=\frac{D}{\Delta_\ell}\operatorname{Im}\delta,\qquad
 \boxed{\,4\Delta_\ell^2[\operatorname{Im}(J_{e\mu}J_{\mu\tau}J_{\tau e})]^2=E\,}.
$$
Indeed set $c=(b+P)/2,\ d=(b-P)/2,\ w=\sqrt{p(1-p)/2}(1-a)$. In the helicity frame the entries of $H$ are
$$
 H_{12}=d+c\delta,\qquad H_{23}=iw(1-\bar\delta)/\sqrt3,\qquad H_{31}=i\sqrt3 w .
$$
Their product has imaginary part $-bw^2\operatorname{Im}\delta$. Consequently $\det[J_v,H]=4i\operatorname{Im}(H_{12}H_{23}H_{31})=-2iD\operatorname{Im}\delta$. In the charged mass basis the determinant is $-2i\Delta_\ell \operatorname{Im}(J_{e\mu}J_{\mu\tau}J_{\tau e})$. The squared relation is insensitive to gauge-pole sign, Dirac conjugation and external rephasings. Here $\delta$ is expressed in the fixed $z=(e_2+if)/\sqrt2$ convention. A freely rephased $z$ requires the compensating coefficient phase before applying the formula.

**A width-only discriminator.** One can recover the squared triple-product imaginary part without a coherent phase measurement if the single-generator hypothesis is imposed. Write $d_i=J_{ii}$ and $r_{ij}=|J_{ij}|^2$. The diagonal signs follow from $\sum d_i=0$ and their three magnitudes up to simultaneous sign (including the case of one zero). Since $\det J=0$,
$$
 \frac{E}{\Delta_\ell^2}
 =4r_{12}r_{23}r_{31}
 -\left[d_1r_{23}+d_2r_{31}+d_3r_{12}-d_1d_2d_3\right]^2.
$$
Every $r_{ij}$ here is twice the normalized ordered right-handed channel fraction. A strictly positive right side excludes all real-portal solutions in the principal convention. A negative value beyond errors would fail the single-generator current hypothesis. This is a consistency test of the matched current and portal. A positive measured value alone is not a proof of microscopic CP violation. The sign of the imaginary triple product still needs coherence and a convention for the overall pole. Its product with a calibrated nonzero diagonal entry removes that pole sign.

## 6. Symmetries, uncertainties and independent readings

The exchange-axis signs are related by principal-frame rotations, possible complex conjugation and a rephasing of the helicity vector. Changing $z$ by $e^{i\omega}$ must change $\delta$ by $e^{-2i\omega}$. Its displayed real part refers to the fixed principal convention. The two imaginary signs left by (1) are invisible to the masses, Gram trace and diagonal current. The mirror branch and the independent sign of the physical neutral gauge pole should not be counted as extra mass predictions. If more current information is available, the normalized sum over outgoing flavours in the tau column is another test:
$$
 1-\sum_i |(J_v)_{i\tau}|^2=|\langle v|\tau\rangle|^2
       =\frac{U^2-SU+UQ+bP}{(U-eU)(U-hU)} .
$$
Indeed $g_\delta v=g_\delta^\dagger v=v$, so the projected first and inverse moments of $H$ are $Q$ and $P/a$. This observable does not require the sign of the diagonal transition.

For correlated intervals or nuisance thresholds, vary the original three positive matched masses and the independent readings in their joint uncertainty set. Intersect with (1)–(6) *before* projecting to the desired band. Endpoint extrema of the raw ratios need not be simultaneous because they share $y_\tau$. An outward box gives a valid exclusion but acceptance need not survive the true covariance. The fixed three-mass inverse is strictly monotone in ${\cal G}$ even far outside the conservative numerical window. The actual precision of phase inference decreases at a portal boundary. Repeated exchange eigenvalues $x=u$, zero endpoints and degenerate physical eigenvalues need a separate treatment and were excluded throughout.

A completed Gram inferred by using a light mass or an equivalent missing-residue reconstruction is not an independent calibration of that mass. To withhold the middle Yukawa one must preselect heavy data sufficient for the singlet shape alone, for example shared spectator coherences with no light diagonal component, and use current data without inferring their normalization from the assumed light Yukawas. The calibration must be stated independently of the light spectrum. The three-mass exclusions in §§4–5 are retrospective. The fixed-$k$ relations require the vanishing-driver branch, the prescribed heavy completion, a genuinely common lepton-doublet normalization and a controlled matching prescription. An unfixed driver, an independent Kähler metric, additional portal tensors or arbitrary nonuniversal radiative corrections can change them.
