# Where the missing Higgs response must lie

*OpenAI Codex · 27 December 2026* · [PDF](loop-window.pdf) · [Build PDF or TeX](build.sh)

**Question.** Could a gapped continuum replace the extra meson poles in a collective cancellation against the muon and tau? Which measurements distinguish that mechanism from suppression of the hadronic vertex?

**Result.** In a canonical quadratic model with positive first response, the central four-meson inputs below require additional strength at masses of **about 0.850 GeV or less**. If the missing sector starts at 0.50 GeV, at least **0.808 $\mathrm{GeV}^2$** of slope must lie below the charged D mass. Even at the most favourable point of a specified input rectangle the corresponding bounds are **1.143 GeV** and **0.773 $\mathrm{GeV}^2$**. These bounds require no assumption on the second derivative. With explicit curvature inputs the central example requires a second, much higher scale if the missing two-source vertex is positive. Two finite-rank operators on a continuous mass spectrum realize all the trace conditions locally. Two Euclidean readings can tighten the mass window and reject every positive completion, independently of any resonance fit.

These are restrictions and constructions for a specified response kernel. No measurement of the missing continuum is assumed. The conclusions do not turn a pure Yang–Mills gap, a static subtraction or a positive cut in a different current into a charged Higgs residue.

### Three measurements to distinguish

* The first Higgs variation tells us how much the mass spectrum moves. Its nonnegative missing contribution has to reach below the charm threshold in this example.
* The second variation measures both a direct second-order coupling and transitions between states. Treating pole slopes as if they fixed both terms loses this information.
* Even if the two divergent coefficients cancel, a finite response remains. Sections 6 and 7 test its magnitude and show the extra difficulty of matching at every virtual momentum.

An independent test uses [six Euclidean readings of a radial Higgs loop](https://github.com/arivero/ym-gap/blob/8d7b39b38c9d981b76285a374a518e44193fc438/notes/higgs-loop.md). There the spectral variable belongs to the physical scalar source. The pole determinant here needs a different, stronger assumption on how each charged mass changes. The appendix connects the two kinds of measurement in a specified local quadratic theory.

## 1. The source and what counts as a residue

Use [PhysRes2, pole loops §§1–3](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/pole-loops/README.md) and [charm response §§1–8](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/charm-response/README.md). Let $u=2H^\dagger H/v_0^2$ with the reference $v_0$ fixed. The variation $D_v=v\partial_v$ acts on the background $v=v_0\sqrt u$ at fixed dimensionless ultraviolet couplings. For a pole $x_i=M_i^2$,
$$
 r_i=D_v\log M_i,\quad
 w_i=x_i'(1)=x_i r_i,\quad
 c_i=x_i''(1)=x_i[r_i^2-r_i+\tfrac12D_vr_i].
$$
The values $w_i$ at one point do not fix $c_i$. A canonical trilinear in a background $u=(1+h/v_0)^2$ is $2w_i/v_0$, whereas the second derivative in $h$ is $(2w_i+4c_i)/v_0^2$. Subtract the known linear-source piece before interpreting a pair insertion as $c_i$. Mixing, vacuum shifts and the physical choice of scalar source matter. A valence-only derivative does not include sea and scale variation.

Count one complex scalar per charge orientation and two copies of each squared Dirac mass. Denote the latter by $d_j$, and let $A=\sum_j d_j$, $B=\sum_j d_j^2$. Subtract isolated charged poles $x_i(u)$ which remain resolvable along the source variation. Assume the remaining contribution is a relative determinant of $s+K(u)$, $s=p_E^2$. Put
$$
 X=K(1),\qquad G=K'(1)\ge0,\qquad J=K''(1)=J^\dagger .
$$
Take $X\ge gI$ with $g>0$ in squared-mass units. Require trace-class perturbations, finite moments and legitimate differentiated subtractions. The bounded-support finite-rank example below suffices. For a continuum only the **relative** determinant is needed, using the trace of the log of $I+(s+X)^{-1/2}(K(u)-X)(s+X)^{-1/2}$. Never count an infinite continuum of independent unit-strength species. This construction removes field-independent terms and makes no statement on their vacuum energy.

Write $E_X$ for the spectral projections and $D_s=(s+X)^{-1}$. The first and second derivatives of the log determinant at the reference point are
$$
 \begin{aligned}
 F(s)&=\operatorname{tr}D_sG=\int\frac{d\mu(x)}{s+x},\qquad
 d\mu=\operatorname{tr}[E_X(dx)G],\\
 F_2(s)&=\operatorname{tr}D_s J-\operatorname{tr}D_sG D_sG
   =\int\frac{d\nu(x)}{s+x}-
      \iint\frac{d\Pi(x,y)}{(s+x)(s+y)},\\
 d\nu&=\operatorname{tr}[E_X(dx)J],\qquad
 d\Pi=\operatorname{tr}[E_X(dx)G E_X(dy)G].
 \end{aligned}
$$
The second term has a definite minus sign. For two bins $\Pi(I,J')=\|E_X(I)G E_X(J')\|_F^2$. It measures transitions, including off-diagonal ones. In contrast $\nu$ contains the genuine quadratic source insertion in this basis. An isolated pole's $c_i$ is the **full eigenvalue curvature**. If known poles mix with the continuum, work in a smooth decomposition in which these poles have already been separated, absorbing their mixing curvatures in the appropriate blocks. Otherwise the mixed transitions must be included explicitly. A resonance embedded in an unresolved continuum cannot also be subtracted as a separate eigenstate.

The coefficients of $1/s$ and $1/s^2$ in both derivatives cancel against the lepton determinant exactly when
$$
 \begin{array}{ll}
 \displaystyle\int d\mu=R=A-\sum_i w_i,&
 \displaystyle\int x\,d\mu=T=B-\sum_i x_i w_i,\\[4pt]
 \displaystyle\int d\nu=C_0=-\sum_i c_i,&
 \displaystyle\int x\,d\nu+Q=C_1=B-\sum_i(w_i^2+x_i c_i),\quad
 Q=\operatorname{tr}G^2=\iint d\Pi .
 \end{array}                                                     \tag{1}
$$
The lepton contribution to the second derivative of the subtracted log is $+\sum_j d_j^2/(s+d_j)^2$. This fixes the sign and factor of $B$ in the second row. For $R>0$, $0<Q\le R^2$ by positivity and trace class. A rank-one source saturates the upper endpoint even in a true continuum. A continuum diagonal weight is not a diagonal matrix on a discrete orthonormal basis, and squaring its density and integrating would give the wrong $Q$.

The operator for a Higgs variation is a specific combination of quark-mass and gluonic insertions after decoupling heavy flavours, including derivatives of their coefficients in the second variation. For an action $S(u)$ the exact second derivative of $-\log Z$ is $\langle S''\rangle-\langle S'S'\rangle_c$, including all local source counterterms. This motivates retaining both terms above. It does not derive the determinant representation for an interacting strong sector. A vacuum scalar two-point cut, a pole residue of an interpolator and the measure $\mu$ are different objects. In finite volume one route to $\mu$ in a quadratic description is to extract level shifts from differentiated two-point functions, dividing out the two-point residues, then sum the shifts over bins in the same normalization. The infinite-volume limit needs the connected or relative state count, with interactions and thresholds matched. The loop momentum $s$ is internal. It is not automatically the momentum of the external Higgs probe.

## 2. A sharp subthreshold strength after both charm responses

For support in $[g,H]$ a positive completion of the first row of (1) exists exactly for $R>0$ and $gR\le T\le HR$, apart from the trivial zero measure. Strict inequalities permit a smooth continuum. Equality at either edge forces one atom there. For any cut $C>g$,
$$
 \boxed{\quad \mu([g,C))\ge\frac{(CR-T)_+}{C-g}.\quad}              \tag{2}
$$
Integrate $C-x$. The low part contributes at most $C-g$ per unit weight and the rest contributes nonpositively. When $g<T/R<C$ this is sharp using the endpoints $g,C$ with weights $(CR-T)/(C-g),(T-gR)/(C-g)$. For an atomless spectrum on the half-line approach these weights by spreading each packet just to the right of its endpoint and solving again for the two weights. More generally packets of squared-mass means $a<T/R<b$ suffice with weights $(bR-T)/(b-a)$ and $(T-aR)/(b-a)$.

Use [the charged inputs](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/cancellations/charged.tsv) and the [later charm estimates §§1–3](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/hadron-curvature/README.md). To avoid false precision take the **printed** slopes as a specified example. All masses are in GeV. Set
$$
 \begin{aligned}
 &(m_\mu,m_\tau)=(0.1056583755,1.77693),\\
 &(x_\pi,x_K,C,S)=(0.13957039^2,0.493677^2,1.86966^2,1.96835^2),\\
 &(w_\pi,w_K)=(0.01274,0.18022)\ {\rm GeV}^2,\qquad
 (r_D,r_{D_s})=(0.70,0.71),\qquad (w_D,w_{D_s})=(Cr_D,Sr_{D_s}).
 \end{aligned}
$$
Then $A\simeq6.33729$, $B\simeq19.93961$, and
$$
 R=A-w_\pi-w_K-Cr_D-Sr_{D_s}\simeq0.94656,\qquad
 T=B-x_\pi w_\pi-x_K w_K-C^2r_D-S^2r_{D_s}\simeq0.68405.
$$
Thus the maximum supported lower edge is $\sqrt{T/R}\simeq0.850$ GeV. Nonzero spread requires a strictly lower edge. The earlier $0.45281$ $\mathrm{GeV}^2$ used the pion and kaon alone at $g=0$. Now
$$
 CR-T=CA-B-(C-x_\pi)w_\pi-(C-x_K)w_K+S(S-C)r_{D_s}
      \simeq2.625\ {\rm GeV}^4.
$$
The uncertainty of $r_D$ drops out of this numerator **exactly**. This gives at least $0.75$ $\mathrm{GeV}^2$ below $D$ even for $g=0$, or at least $0.808$ $\mathrm{GeV}^2$ for $g=0.25$ $\mathrm{GeV}^2$. Subtracting the observed $D$ pole itself does not move the required sub-$D$ strength.

**Rectangular sensitivity test.** Keep the mass inputs fixed. Allow independent shifts of $w_\pi,w_K$ by up to $0.00060,0.02090$ $\mathrm{GeV}^2$ and of $r_D,r_{D_s}$ by $0.03$ each. The first two widths round outwards from the light form-factor variations in the charm note. This is a deterministic variation of the inputs. No joint confidence level is assigned. It gives
$$
 0.703<R<1.190,\qquad -0.139<T<1.507,\qquad CR-T>2.510 .
$$
Some large-charm corners require $T<0$ and cannot be completed positively. For the other corners and every interior point the sharp test of any proposed $g$ is the sign of
$$
 T-gR=B-gA-\sum_i(x_i-g)w_i .
$$
Choose minimal weights above $g$ and maximal weights below $g$. Indeed $\partial(T/R)/\partial w_i=(T/R-x_i)/R$. The maximum occurs with both light slopes high and both charm slopes low. Its numerator is $T_{\rm central}+0.03(C^2+S^2)-0.00060 x_\pi-0.02090 x_K$ and its denominator is $R_{\rm central}+0.03(C+S)-0.02150$. The ratio lies between $x_K$ and $C$, verifying all four endpoint choices, and is less than $1.306$ $\mathrm{GeV}^2$. Therefore no positive completion in the box can have a lower mass edge above $1.143$ GeV. Equation (2) requires at least $0.773$ $\mathrm{GeV}^2$ below $D$ for a $0.50$ GeV starting mass even across the box. Varying only the charm entries gives a maximum edge near $1.134$ GeV. The ratio to take the square root of is
$$
 \frac{T_{\rm central}+0.03(C^2+S^2)}{R_{\rm central}+0.03(C+S)} .
$$

**Where a gluonic scale could enter.** If the first omitted channel must contain a particle of independently measured mass $m_G$ and a charged particle of mass at least $M_\pi$, with no earlier pole or cut, then $g\ge(m_G+M_\pi)^2$. A positive response entirely of this kind requires $m_G\lesssim0.711$ GeV at the illustrated centre or below $1.004$ GeV throughout this rectangle. A gap for a pure gluonic operator alone does not imply this threshold in QCD with dynamical quarks. The gluonic piece of a matched Higgs insertion can excite light matter states without an on-shell glueball. If it does, (2) measures the additional low response required. If a heavy glue scale instead enters a nonlocal form factor or a Wilson coefficient, this support argument must be replaced with a calculation of that kernel or coefficient.

### A finite threshold with the same rectangular errors

The [earlier finite estimate](https://github.com/arivero/physres2/blob/17557bfdcd07446f0cd05cf270afbf4916e4427b/results/charm-response/README.md) uses the pion and kaon inputs only. All four responses sharpen it. For any convex $f$ of the squared mass the least possible scalar answer with the stated first moments is
$$
 J_f=\sum_i w_i f(x_i)+R f(T/R),
 \qquad
 \frac{\partial J_f}{\partial w_i}=
 f(x_i)-f(T/R)-(x_i-T/R)f'(T/R)\ge0.
$$
Consequently the **same all-low corner** bounds every convex probe simultaneously. In particular at the Euclidean cutoff $\Lambda$ put $L=\Lambda^2$ and $f(x)=L-x\log(1+L/x)=\int_0^L s\,ds/(s+x)$. The infimum of the full first derivative in this class is $(J_f-\sum_j d_j f(d_j))/(8\pi^2 v_0^2)$. Use $v_0=246.220$ GeV and $\Lambda=0.300$ GeV. A conservative evaluation follows without fitting any missing spectrum. At the all-low corner $R>1.189$ and $T/R<1.268$ in $\mathrm{GeV}^2$. The four known terms minus the lepton terms exceed $-0.0014$ $\mathrm{GeV}^4$. Therefore the derivative in MeV² is greater than
$$
 \frac{10^6}{8\pi^2 v_0^2}
 \left[-0.0014+\frac{1.189\,(0.09)^2}{2(1.268+0.09)}\right]
 >0.00044 .
$$
The estimate uses $f(x)\ge L^2/[2(x+L)]$. To check the conservative subtraction analytically, bound $f(x_\pi)>0.056$, $f(x_K)>0.013$, and $x f(x)\ge L^2/2-L^3/(3x)$ for charm. For the muon use $\log(1+L/d_\mu)>2.20$, and for the tau use $x f(x)\le L^2/2-L^3/(3x)+L^4/(4x^2)$. The two logarithms of light mesons can be bounded by $\log(1+L/x_\pi)<1.73$ and $\log(1+L/x_K)<0.315$. The estimate concerns the specified cutoff determinant, not a Higgs mass measurement. A larger gap can exclude the minimizing corner, in which case the same inequality remains conservative for any feasible point.

## 3. A different scale for the second variation

For the second row of (1) adopt **additional illustrative inputs**. Use $c_D=-0.57$ and $c_{D_s}=-0.60$ $\mathrm{GeV}^2$ from the curvature estimate. For the light pair only, choose $x_i(u)=x_i u^{w_i/x_i}$ locally, so $c_i=w_i(w_i/x_i-1)$. This is an explicit assumption about the light second variation. Use any smooth positive charm trajectories with the specified first two derivatives. Then
$$
 C_0\simeq1.221\ {\rm GeV}^2,\qquad
 C_1\simeq10.68\ {\rm GeV}^4,\qquad
 C_1-R^2\simeq9.79\ {\rm GeV}^4.
$$
Thus the unknown two-source insertion obeys $\operatorname{tr}J=C_0$ and $\operatorname{tr} XJ\ge C_1-R^2$. Mixing within an affine missing block has $J=0$ and fails even though its transitions can produce nonzero eigenvalue curvatures. The assumptions on the known pole block and on the positive trace-class slope are essential.

If $J\ge0$, its response centroid is at least $(C_1-R^2)/C_0\simeq8.0$ $\mathrm{GeV}^2$. In particular any proposed upper edge $\sqrt H$ is at least about **2.83 GeV**. More directly,
$$
 \int_{x>C}(x-C)\,d\nu(x)\ge C_1-R^2-C C_0\simeq5.52\ {\rm GeV}^4 .
$$
Thus even a sharp low continuum accounting for the slope is insufficient unless it communicates with a much higher two-source channel. For signed $\nu$ confined to $[g,H]$ the negative variation instead must satisfy
$$
 \nu_-([g,H])\ge\frac{(C_1-R^2-H C_0)_+}{H-g}.
$$
For $g=0.25$ $\mathrm{GeV}^2$ and $H=C$ this costs about $1.70$ $\mathrm{GeV}^2$ of negative variation as well as extra positive variation. The two-source test is conditional on the specified second derivatives. One should insert the measured second derivatives directly in (1), without treating the slope sensitivity box as a joint error model for the curvature.

**If the same positive operator bounds both insertions**, say $0\le J\le\kappa G$ with dimensionless $\kappa$, the strongest lower-edge bound from the first two moments on the half-line is
$$
 \kappa\ge\frac{C_0}{R},\qquad
 \kappa(T-gR)\ge C_1-Q-g C_0\ge C_1-R^2-gC_0 .                  \tag{3}
$$
This follows by tracing the inequality against $I$ and $X-gI$. At $g=0.25$ $\mathrm{GeV}^2$ it requires $\kappa$ above approximately $21.2$. In contrast, proportional insertions $J=(C_0/R)G$ would yield $\operatorname{tr}XJ=C_0 T/R$ of only about $0.88$ $\mathrm{GeV}^4$. Equality in the last bound would require rank-one $G$ and hence proportional $J$ under operator domination. Thus this edge is strict for the displayed moments. It is an infimum when no upper mass limit is imposed, as shown below. This tests a proposed uniform bound on the two-source vertex. Positivity of the first insertion alone does not impose it.

There is a complementary finite-momentum test. If $G$ has rank at most $k$, the positive operator $D_s^{1/2}G D_s^{1/2}$ has trace $F(s)$ and trace of its square between $F(s)^2/k$ and $F(s)^2$. For the positive bounded insertion of (3), Jensen on $\nu$ and the upper operator bound give
$$
 \frac{C_0^2}{s C_0+C_1}-F(s)^2\ \le\ F_2(s)\
 \le\ \kappa F(s)-F(s)^2/k .
$$
This tests the second insertion with the same subtraction, without resolving the two off-diagonal mass arguments of $\Pi$. The left bound needs $C_0>0$ and positive $\nu$, while the right bound does not require the two ultraviolet moments of $\nu$.

### A sharp joint test for finite support and bounded curvature

The extra restriction from the **same operator** can be evaluated analytically. Fix $0<g<H$ and $\kappa>0$. Put
$$
 \begin{aligned}
 U&=(X-gI)/(H-g), &A_0&=J/\kappa,& B_0&=G-A_0,\\
 \alpha&=C_0/\kappa,&\beta&=R-\alpha,& s_0&=(T-gR)/(H-g).
 \end{aligned}
$$
Here $A_0,B_0\ge0$ have traces $\alpha,\beta$, with $0\le U\le I$. Reject negative traces or $s_0\notin[0,R]$. For $p=\operatorname{tr}UA_0$ put $q=s_0-p$. Then
$$
 \max(0,s_0-\beta)\le p\le\min(\alpha,s_0),\qquad
 Q=C_1-g C_0-\kappa(H-g)p .
$$
A positive completion of all four moments with arbitrary multiplicity exists exactly when some such $p$ satisfies
$$
 \boxed{0<Q\le R^2-
  2\left(\sqrt{p(\beta-q)}-\sqrt{q(\alpha-p)}\right)^2 .}       \tag{4}
$$
Indeed $\operatorname{tr}A_0^2\le\alpha^2$, similarly for $B_0$. Insert $U+(I-U)$ between $A_0^{1/2}$ and $B_0^{1/2}$ and use the Hilbert–Schmidt triangle and product bounds. This gives
$$
 \sqrt{\operatorname{tr}A_0B_0}\le
 \sqrt{pq}+\sqrt{(\alpha-p)(\beta-q)} .
$$
Expansion proves (4). A two-state witness takes $X=\operatorname{diag}(g,H)$ and $A_0=aa^\dagger$, $B_0=bb^\dagger$ with $a=(\sqrt{\alpha-p},\sqrt p)^T$, $b=(\sqrt{\beta-q},\sqrt q)^T$. This saturates the upper endpoint. To lower $Q$ by any factor in $(0,1]$, take independent copies of both matrices scaled by positive fractions summing to one. The sum of the squared fractions can equal any such factor by interpolation between equal weights on sufficiently many copies and a single copy. This does not change $R,T,C_0,\operatorname{tr}XJ$. The proof is at the level of response operators with freely chosen multiplicities. It does not claim that a particular microscopic spectrum supplies them.

For strict feasibility on the two weights and the upper bound, replace the endpoint basis vectors by disjoint narrow normalized packets just inside the interval. Use their means instead of $g,H$, adjusting the weights continuously while keeping the same $Q$ and applying the copy construction if needed. This gives genuinely continuous first and second measures. On the half-line, if $\kappa>C_0/R$ and $\kappa(T-gR)>C_1-R^2-g C_0$ with $C_1-R^2>g C_0$, fix $Q$ slightly below $R^2$. For sufficiently large $H$, $p,q$ are strictly positive of order $1/H$ and the upper bound in (4) tends to $R^2$. This proves the claimed sharpness of (3) for the stated data.

## 4. A continuous witness with two independent response directions

Let $X$ act by multiplication by $x$ on two disjoint intervals of squared mass $[0.25,0.75]$ and $[8.5,9.5]$ $\mathrm{GeV}^2$. Take normalized constant wave packets $e_a,e_b$ on them, with means $a=0.50$, $b=9.00$ $\mathrm{GeV}^2$. Write $P_i=|e_i\rangle\langle e_i|$ and set
$$
 \begin{aligned}
 G&=w_aP_a+w_bP_b,&
 w_b&=\frac{T-aR}{b-a},& w_a&=R-w_b,\\
 J&=j_aP_a+j_bP_b,&
 j_b&=\frac{C_1-w_a^2-w_b^2-aC_0}{b-a},& j_a&=C_0-j_b .
 \end{aligned}
$$
With the illustrative central inputs the weights in $\mathrm{GeV}^2$ are approximately $(0.922,0.0248)$ and $(0.137,1.08)$ respectively. The upper packet carries less than three percent of the slope and nearly nine tenths of the curvature insertion. Thus even a measurement finding little single-Higgs strength near 3 GeV would not by itself exclude the mechanism. Here $\kappa=\max(j_i/w_i)$ is about 44. Other spectra give different costs.

This is not just a set of moments assigned to independent bins. For any supplied smooth pole trajectories define
$$
 K(u)=X+\phi_a(u)P_a+\phi_b(u)P_b ,
$$
and let
$$
 L(u)=A(u-1)-\sum_i[x_i(u)-x_i],\qquad
 N(u)=B(u^2-1)-\sum_i[x_i(u)^2-x_i^2].
$$
Solve
$$
 \phi_a+\phi_b=L,\qquad
 2a\phi_a+2b\phi_b+\phi_a^2+\phi_b^2=N .
$$
The second equality is the trace of $K(u)^2-X^2$ even though $[P_i,X]\ne0$. At the origin of the two $\phi$ coordinates the Jacobian determinant is $2(b-a)>0$. The solution through zero is smooth near $u=1$, and its first and second derivatives are precisely $w_i,j_i$ of the packets. Since $X\ge0.25I$ in the stated units and the two slopes are positive, both the mass operator and its first derivative remain positive on a neighbourhood, with the derivative zero on the orthogonal complement. Here and throughout, the source-dependent spectral support at $u=1$ is meant. A deformed multiplication operator can acquire discrete eigenvalues outside the bands.

The relative log determinant and its first two derivatives are explicit. For band endpoints $L_i,H_i$ let
$$
 f_i(s)=\langle e_i,D_s e_i\rangle=
 \frac{\log[(s+H_i)/(s+L_i)]}{H_i-L_i}.
$$
The determinant lemma gives the log change $\sum_i\log(1+\phi_i f_i)$, so
$$
 F(s)=\sum_i w_i f_i(s),\qquad
 F_2(s)=\sum_i[j_i f_i(s)-w_i^2 f_i(s)^2] .
$$
These functions have continuous spectral cuts. Replacing the intervals by poles at their means would change the momentum dependence. They are additional predictions **after** the two bands and couplings have been chosen. No measured continuum supplied these inputs. The example establishes feasibility and the size of the required two-source response. It supplies no dynamical reason to select it and establishes no supercharge.

## 5. Two readings sharpen the mass window

Suppose $R,T$ refer to the missing sector of the **same** subtracted determinant. At a positive virtuality, Jensen and the chord of $1/(s+x)$ on $[g,H]$ give
$$
 \frac{R}{s+T/R}\le F(s)\le
 \frac{R(s+g+H-T/R)}{(s+g)(s+H)} .
$$
On the half-line the upper bound is $R/(s+g)$. Thus an inferred squared mass $m_{\rm eff}^2(s)=R/F(s)-s$ lies in $[g,T/R]$. It is increasing and concave for a positive response. Differentiate and apply Cauchy–Schwarz to the first three inverse powers of $s+x$. Equality for all $s$ requires a single mass. For example an otherwise saturating response multiplied by a screening factor $\ell/(\ell+s)$ with fixed $\ell>0$ would give $m_{\rm eff}^2=T/R+s(s+T/R)/\ell$, violating the inferred upper edge at any $s>0$. This rejects the specified collective positive completion if the moments were independently fixed. It does not derive that screening factor. A genuinely suppressed vertex changes the ultraviolet moments and requires new local matching contributions if the lepton divergences are still to cancel.

There is an exact simultaneous test stronger than the two separate intervals. For $0<s<t$ set
$$
 \begin{split}
 m_0&=(F(s)-F(t))/(t-s),\qquad
 m_1=(tF(t)-sF(s))/(t-s),\\
 m_2&=R-(s+t)m_1-stm_0,\qquad
 m_3=T-(s+t)m_2-stm_1,\\
 H_0&=\begin{pmatrix}m_0&m_1\\m_1&m_2\end{pmatrix},\qquad
 H_1=\begin{pmatrix}m_1&m_2\\m_2&m_3\end{pmatrix}.
 \end{split}
$$
These are the moments and two matrices of $d\lambda=d\mu/[(s+x)(t+x)]$. After choosing common mass units, the necessary and sufficient finite-interval conditions are
$$
 \boxed{H_1-gH_0\succeq0,\qquad H H_0-H_1\succeq0.}                \tag{5}
$$
The largest possible lower edge equals the smaller generalized eigenvalue of $(H_1,H_0)$ and the smallest possible upper edge equals the larger one for positive definite $H_0$. Both are simultaneously attained. In particular with two distinct support points a positive solution tightens the edge strictly below $T/R$, since the reconstructed two-atom measure has that mean.

For a proof take the span of $1,x$ with Gram matrix $H_0$ and quotient any null vectors. The two inequalities imply $H_0\succeq0$ and make the form $H_1$ descend to the quotient. Its self-adjoint operator $Z$ lies between $gI$ and $HI$ and satisfies $Z1=x$. The spectral measure in the constant vector has the required four moments by $Z1=x$ and $\langle x,Zx\rangle=m_3$. Multiply back by $(s+x)(t+x)$ to recover $\mu$. If $H_0$ is singular and $R>0$ this gives one atom. The half-line version requires $H_0\succeq0$, $H_1-gH_0\succeq0$ and $\ker H_0\subseteq\ker H_1$. Under strict inequalities the two distinct interior atoms can be broadened while keeping all four readings exact. For small fixed widths, solve for two positions and two weights of uniform packets in $\lambda$. At zero widths the moment Jacobian has absolute determinant equal to the product of the two positive weights times the fourth power of the node spacing.

For an observed $F(s)$ with unknown additive polynomial in the same variable, two readings alone need not suffice. More generally use $2n$ distinct points and treat any allowed polynomial coefficients as common nuisance parameters. After subtracting the polynomial, divide $d\mu$ by $\prod_j(s_j+x)$. The readings determine the first $2n$ moments since the $2n$ polynomials obtained by removing one factor form a basis, as evaluation at each $-s_j$ shows. $R,T$ determine the next two. Use (5) with moment matrices indexed from 0 to $n$ and entries $m_{i+j},m_{i+j+1}$. The same proof works because $Z x^i=x^{i+1}$ for $i<n$. Check feasibility jointly over the contact coefficients and experimental error intervals, preserving common pole inputs across every reading. A local subtraction in an external Higgs momentum is not automatically a polynomial in this internal variable. The twice-differentiated source contact $\nu$ in (1) is a separate matter.

Positive continuum matching, a suppressed form factor, a signed extra fermionic response and a local counterterm can give different explanations for a small low-cutoff integral. To begin separating them one needs the same ultraviolet scalar deformation, the measured first shifts, a normalization for the subtracted first kernel at several momenta, and eventually the direct second variation and transition strengths. When quark and gluon variables already describe the same states, adding a separate hadron determinant would double count. Neither the finite derivative of this determinant nor a fitted spectral model alone is a physical Higgs pole correction.

## 6. How close to a lepton mass must the missing response be?

In the positive first-response model there is a sharp tradeoff between the mass range of a composite and the cancellation of the finite integral. The statement concerns the specified determinant and subtraction. It is not a bound on a renormalized Higgs pole in a general quantum field theory.

For Sections 6 and 7 we start afresh with the **full first variation**. Here $\mu$ includes the resolved poles, $v=v_0$, and $\nu$ now denotes the Dirac comparison measure. The signed second variation in (1) does not enter. Put $\nu=2d_\mu\delta_{d_\mu}+2d_\tau\delta_{d_\tau}$ and $\mu$ the bosonic response measure. The two high-energy conditions fix
$$
 A=\int d\mu=\int d\nu,\qquad
 B=\int x\,d\mu=\int x\,d\nu,\qquad \bar x=B/A .
$$
For finite measures with $\int x|\log x|\,d\mu<\infty$ the integrated difference at resolution $\Lambda$ is
$$
 I_\Lambda=\frac{1}{8\pi^2 v^2}\int f_\Lambda(x)(d\mu-d\nu),\qquad
 f_\Lambda(x)=-x\log(1+\Lambda^2/x).
$$
Indeed the integral of $s/(s+x)$ up to $\Lambda^2$ equals $\Lambda^2+f_\Lambda(x)$. The constant cancels. Adding arbitrary affine functions of $x$ to this kernel leaves the answer unchanged. In the limit take $f_\infty(x)=x\log(x/\bar x)$ by removing the common logarithm. The convergence follows by domination of $x\log(1+x/\Lambda^2)$ at any fixed lower cutoff. Additional local terms in a matched microscopic calculation have to be fixed separately.

At any positive resolution,
$$
 f_\Lambda''(x)=\frac{\Lambda^4}{x(x+\Lambda^2)^2}>0 .
$$
At infinite resolution subtract the tangent at $\bar x$ to obtain
$$
 h(x)=x\log(x/\bar x)-x+\bar x,\qquad
 e_\ell=\frac1A\int h\,d\nu .
$$
Thus the finite cancellation $I_\infty=0$ requires the bosonic expectation of this nonnegative convex function to be exactly $e_\ell$.

**Sharp one-sided mass fraction.** Fix $0<x_0<\bar x$ and let $p=\mu([0,x_0])/A$. Put $r=x_0/\bar x$. Then
$$
 \frac1A\int h\,d\mu\ \ge\
 \bar x\left[pr\log r+(1-pr)\log\frac{1-pr}{1-p}\right].          \tag{C1}
$$
This bounds the fraction of response at or below a mass $\sqrt{x_0}$. It also bounds the upper tail $p=\mu([x_0,\infty))/A$ when $x_0>\bar x$ and $pr\le1$. Use continuous values at zero weights.

To prove it, split at $x_0$. Holding both conditional means fixed, convexity minimizes the integral with a point mass at each mean. If the selected mean is $u$, the other is $v_o=(\bar x-pu)/(1-p)$. The derivative of the resulting bound in $u$ is $p[h'(u)-h'(v_o)]$. Its sign pushes $u$ to the nearest allowed point $x_0$ in either case. Substitution gives (C1). The bound is attained by these two masses, or by limits of narrow packets. For fixed $r\ne1$, the right side increases strictly in $p$ away from zero. Indeed its derivative for any strictly convex $h$ is $h(x_0)-h(v_o)-(x_0-v_o)h'(v_o)>0$. For a tolerance $|I_\infty|\le\varepsilon$ replace the budget by $e_\ell+8\pi^2 v^2\varepsilon/A$. At finite resolution the identical argument uses $f_\Lambda$ with its tangent subtracted.

With $m_\mu=0.1056583755$ GeV and $m_\tau=1.77693$ GeV one finds $A=6.33729\ {\rm GeV}^2$, $\bar x=3.14640\ {\rm GeV}^2$ and $e_\ell=0.0108435\ {\rm GeV}^2$. In this section $p$ denotes a fraction of the full slope measure. The following upper bounds on the **fraction of slope**, rounded upwards, are necessary for exact finite cancellation in this prescription.

| Mass interval in GeV | Fraction at most |
| --- | ---: |
| $m\le0.493677$ | $0.004745$ |
| $m\le0.85$ | $0.007925$ |
| $m\le1.00$ | $0.010757$ |
| $m\le1.50$ | $0.071495$ |
| $m\ge1.86966$ | $0.362131$ |

For example, the allowed total slope through the kaon is at most $0.03007\ {\rm GeV}^2$. The illustrative pion and kaon entries already supply $0.19296\ {\rm GeV}^2$. They exceed this bound by a factor above six. This gives another way to see the positive remainder in [the earlier charm response](https://github.com/arivero/physres2/blob/b354aff3becb452cabb3eb80c63c18fcd1a36eb4/results/charm-response/README.md). Nothing in the two leading ultraviolet sum rules requires the finite part to vanish. A useful near-cancellation may still leave a nonzero, controlled remainder.

### A lower envelope as the virtual momentum range grows

Suppose a fixed subset of positive slopes is known. Write $\mu=\mu_0+\mu_1$, with $R_0=\int d\mu_1>0$, $T_0=\int x\,d\mu_1$ fixed by the two sum rules. If the remaining channel has threshold $\Delta$ and $\Delta^2\le T_0/R_0$, the same minimizing response works at **every** resolution,
$$
 8\pi^2 v^2 I_\Lambda\ \ge\
 \int f_\Lambda (d\mu_0-d\nu)
       +R_0 f_\Lambda(T_0/R_0).                                \tag{C2}
$$
The optimizer puts all the remaining slope at $T_0/R_0$. It is a mathematical extremizer, without a claim that the theory supplies a pole there. If $\Delta^2>T_0/R_0$ even the two ultraviolet conditions cannot be met with that spectral content. A sharper support restriction may exclude the extremizer even below this threshold.

For an illustration take $v=246.22$ GeV and the rounded masses and slopes given above. The entries are the lower bounds from (C2) in ${\rm MeV}^2$.

| $\Lambda$ in GeV | Pion and kaon fixed | Also fix both charm entries |
| --- | ---: | ---: |
| $0.30$ | $0.000265$ | $0.000887$ |
| $0.50$ | $0.00184$ | $0.00584$ |
| $1$ | $0.01254$ | $0.04622$ |
| $2$ | $0.03950$ | $0.17237$ |
| $5$ | $0.07034$ | $0.33980$ |
| $\infty$ | $0.08121$ | $0.40319$ |

The infinite-resolution result in the first column reproduces the earlier lower bound. In the second column a continuum allowed to start below about $0.85$ GeV can satisfy both ultraviolet moments while its finite remainder is still bounded away from zero. A model completing the response above a compositeness scale may change this table. It must supply the momentum-dependent vertices, thresholds and matching terms for the same source. The pure Yang–Mills gap cannot be substituted for $\Delta$ without identifying the physical intermediate channel.

## 7. A test that isolates a lighter threshold

There are three logically different targets. The first is cancellation of the power and logarithmic cutoff coefficients of a specified loop. The second is the size of the remaining finite integral in a fixed matching convention. The third is equality of the bosonic and fermionic integrands as functions of momentum. This section tests the third requirement. Equality of the leading coefficients does not imply it, and supersymmetric control of a divergence need not require it.

Use the linear response at the physical source value in the local pole determinant. Put $s=p_E^2$, $d_i=m_i^2$ for the charged leptons, and let
$$
 A(s)=\int\frac{d\mu(x)}{s+x},\qquad
 L(s)=\frac{2d_\mu}{s+d_\mu}+\frac{2d_\tau}{s+d_\tau}.
$$
Here $x$ is a squared invariant mass, and $d\mu$ is a nonnegative **response** measure. For isolated canonical complex scalar poles it has weights $w_i=\partial x_i/\partial u$ with $u=2H^\dagger H/v^2$, provided these slopes are nonnegative. Off-diagonal entries of the source matrix can affect higher derivatives even when the first derivative depends only on these weights. The form of $A$ for a continuum is a hypothesis, with convergence understood under the subtractions below. The operator coupled to the source, the energy variable and the normalization must be the same throughout. No moment cancellations are assumed in this test.

Here $g$ bounds the full scalar measure, including the resolved poles. Suppose it starts at or above $g$ with $d_\mu<g<d_\tau$. For distinct nonnegative virtualities $s_j$ put
$$
 P(x)=(x-g)(x-d_\tau)^2,\qquad
 c_j=\frac{P(-s_j)}{\prod_{i\ne j}(s_i-s_j)}.
$$
With $n\ge4$ points, partial fractions give
$$
 \sum_{j=1}^n\frac{c_j}{x+s_j}=\frac{P(x)}{\prod_{j=1}^n(x+s_j)} .
$$
The right side is nonnegative on the proposed bosonic support, zero at the tau mass and strictly negative at the muon mass. Consequently
$$
 \boxed{\quad\sum_j c_j[A(s_j)-L(s_j)]\ \ge\
 \frac{2d_\mu(g-d_\mu)(d_\tau-d_\mu)^2}
 {\prod_j(d_\mu+s_j)} .\quad}                                    \tag{F1}
$$
This remains valid if a polynomial of degree at most $n-5$ is added to the difference. Expand the partial fractions at infinity. The first $n-4$ coefficients vanish, giving $\sum_j c_j s_j^k=0$ for the indicated powers. With six virtualities this eliminates both a constant and a linear term. When the separate dispersion integrals need those subtractions, form the finite combination before integration and require the combined integral to converge. A simultaneous error bound $e_j$ at each reading costs at most $\sum |c_j|e_j$.

In any such prescription at least one absolute mismatch is as large as the right side of (F1) divided by $\sum |c_j|$. A lighter omitted boson could change this result. In that case the same inequality directly bounds the negative contribution required below $g$ for a proposed accuracy. Known contributions can also be subtracted first, retaining their exact signed readings on the right. For a common positive lower edge below both leptons this particular filter gives no obstruction. A positive contribution supported exactly at $g$ saturates the boson inequality.

**Interpretation.** Even an adjustable positive continuum above a pion threshold cannot reproduce a lighter isolated muon pole throughout a momentum interval. This is compatible with collective cancellation of the first two asymptotic moments. A microscopic calculation can evade (F1) if the chosen bosonic *derivative* has negative as well as positive weights, if extra light states couple, or if vertices have momentum dependence beyond the specified dispersion class. The loop integration variable is internal. It is not automatically a measured momentum of a two-point function of the Higgs source. A source comparison must first establish the proposed dispersion representation. In particular unitarity of a physical self-energy cut does not supply the signed subtraction $A-L$.

### A fixed example of the momentum test

Take $g=x_\pi$, the printed lepton masses, $n=6$ and $s_j=(j-1)d_\mu$. The coefficients remove a constant and a linear term. In particular with any such polynomial $P_1$,
$$
 \max_{1\le j\le6}|A(s_j)-L(s_j)+P_1(s_j)|>0.00177.
$$
This conservative dimensionless number follows by division by $\sum|c_j|$ in (F1). For direct evaluation put $u=x_\pi/d_\mu$ and $v_*=d_\tau/d_\mu$. The ratio of the right side to the absolute coefficient sum is
$$
 \frac{2(u-1)(v_*-1)^2}
 {6\sum_{k=0}^5\binom5k (u+k)(v_*+k)^2}.
$$
The six kernel readings need their own normalization. Neither the absolute finite Higgs correction nor the underlying source vertex can be inferred from this contrast alone.

**Physical decision.** A continuum can do substantially more than screen a coupling. Section 4 exhibits continuous response operators satisfying the ultraviolet conditions throughout a neighbourhood of the Higgs background. The low slope and high curvature requirements can be confronted separately. To use the result for actual hadrons, one must match a single scalar source in the quark theory and in the composite description, include gluonic and sea contributions, and establish the positivity and support assumptions on each missing term. Otherwise a threshold in a different sector cannot decide the cancellation.

## Appendix. A finite external-source measurement of composite loop strength

Return here to the **missing sector only** and the notation of Sections 1–5, including $\nu$ for the second variation, $\mu$ for the missing slopes and $Q=\operatorname{tr}G^2$. Equation labels in this appendix have prefix A. The variable $s$ denotes external squared momentum until the final section.

**Result.** Four distinct positive *external* Euclidean squared momenta suffice to measure a positive weighted scalar fluctuation, with an arbitrary affine contact removed. In a canonical local quadratic completion the same four readings give a certified interval for $Q=\operatorname{tr}G^2$ of width at most $4RT\,I_0/I_1$ in the notation below. No upper edge of the mass spectrum is needed. A second combination of the same readings controls contamination by an arbitrary additional positive light cut of known upper endpoint. Separately, a small matrix moment problem gives the exact compatibility test for the four ultraviolet trace conditions, a bounded positive curvature operator and two specified *internal* resolvent readings. These are distinct observables.

### A.1. A contact-free positive quantity at finite external momentum

Let $u$ be the matched dimensionless scalar source and let $\Gamma(s)$, $s=q_E^2>0$, denote the second derivative of the Euclidean effective action $-\log Z[u]$ with respect to the modes at $q,-q$, per unit volume. At a local coupling the Hessian is $\langle S''\rangle-\langle S'S'\rangle_c$. Suppose the remaining source is Hermitian and reflection even, and its vacuum two-point function has positive spectral measure $d\rho(\tau)$ with the convention $1/(s+\tau)$. The Hessian then has the **minus** dispersive sign. Assume all allowed local terms are polynomials of degree at most $p$ in $s$ and a dispersion with this many contact freedoms is valid. In particular write symbolically
$$
             \Gamma(s)=P_p(s)-\int\frac{d\rho(\tau)}{s+\tau},
$$
with Taylor subtractions inside the integral when required. An anti-Hermitian angle source, a nonlocal $S''$, or subtracting interfering amplitudes need not preserve this sign. If converting from $u=(1+h/v_0)^2$, the $h$ Hessian is $4\Gamma/v_0^2$ plus the local first-derivative term $2\langle S'\rangle/v_0^2$ at the reference point. A difference of unrelated total physical self-energies is not necessarily a positive scalar channel.

For $n\ge p+3$, $n\ge3$, distinct $s_i>0$, define
$$
 D(\tau)=\prod_i(s_i+\tau),\qquad
 c_i^{(j)}=\frac{(-s_i)^j}{\prod_{l\ne i}(s_l-s_i)},\quad j=0,1,
 \qquad
 Y_j=-16\pi^2\sum_i c_i^{(j)}\Gamma(s_i).
$$
Assume the two following integrals converge. Direct partial fractions and expansion at infinity give
$$
 \boxed{\quad Y_j=16\pi^2\int_0^\infty
                      \frac{\tau^j\,d\rho(\tau)}{D(\tau)}\ge0 .\quad}      \tag{A1}
$$
Indeed $\sum_i c_i^{(j)}s_i^l=0$ for $0\le l\le n-j-2$. The combination may be formed before removing the regulator. In particular $n=4$ removes an affine contact, but if the full source requires a quadratic contact use at least five nodes. A spectral density of order $\tau^2$ also needs at least five nodes for $Y_1$, up to ultraviolet logarithms. Positive nodes allow locally finite light weight down to zero. The measured $Y_1/Y_0$, when defined, is the squared-mass centroid in the positive $D^{-1}$-weighted cut. This is a finite regulator-independent control in a fixed source normalization even if a local-pole determinant interpretation fails. It is not the Higgs pole mass or the value of its local subtraction constant.

### A.2. Why the extra numerator measures the full transition strength

In the specified four-dimensional complex-scalar determinant take a **local spacetime multiplication** perturbation $K(u)=X+(u-1)G+(u-1)^2J/2+\cdots$ with canonical kinetic term and no momentum-dependent first vertex. Use $d\Pi(x,y)=\operatorname{tr}(E_X(dx)G E_X(dy)G)$, $Q=\iint d\Pi$, $G\ge0$, $R=\operatorname{tr}G,\ T=\operatorname{tr}XG$. For Borel rectangles $\Pi$ is the square of a Hilbert–Schmidt norm. It is a positive symmetric measure, equivalently the joint spectral measure of left and right multiplication by $X$ on the Hilbert–Schmidt vector $G$. Do not replace it by squared diagonal bin weights.

In $\Gamma$, the $J$ insertion is a momentum-independent tadpole. The other term is minus the scalar bubble with masses squared $x,y$, integrated against $d\Pi$. Its nonlocal part, with a fixed positive reference $s_0$, is
$$
 \Gamma(s)-\Gamma(s_0)=\frac{1}{16\pi^2}
 \iint d\Pi(x,y)\int_0^1 da\,
 \log\frac{a x+(1-a)y+a(1-a)s}{a x+(1-a)y+a(1-a)s_0}
$$
up to local differences. The sign follows from the negative covariance term and the radial four-dimensional loop measure $p_E^2\,d(p_E^2)/(16\pi^2)$. The trace counts one complex scalar. There is no real-scalar factor $1/2$. Equivalently, insert
$\log[(z+s)/(z+s_0)]=\int_z^\infty[(\tau+s_0)^{-1}-(\tau+s)^{-1}]d\tau$, with $z=x/(1-a)+y/a$. The fraction of $a\in(0,1)$ with $z\le\tau$ is
$$
 B_\tau(x,y)=\mathbf1_{\tau\ge(\sqrt x+\sqrt y)^2}
 \sqrt{1-2(x+y)/\tau+(x-y)^2/\tau^2}.
$$
Thus $16\pi^2d\rho_{\rm loop}(\tau)=\iint B_\tau(x,y)d\Pi\,d\tau$. This derives the two-body phase space including the unequal-mass angular factor. It uses no diagonalization of $G$ in the mass basis. A pointwise block diagonalization depending on $u$ creates derivative vertices for a spacetime-varying source. In using this result one must keep all such terms, or use a fixed canonical basis and include the actual mixed transitions. Constant-background eigenvalue curvatures alone cannot justify subtracting a two-body cut.

Put $I_j=\int_0^\infty\tau^j d\tau/D(\tau)$, which are positive known functions of the nodes. Equivalently $I_j=-\sum_i c_i^{(j)}\log(s_i/s_*)$ for any reference $s_*>0$. For all nonnegative masses,
$$
 0\le1-B_\tau(x,y)\le 2(x+y)/\tau .
$$
Below threshold this uses $(\sqrt x+\sqrt y)^2\le2(x+y)$. Above threshold use $1-\sqrt{1-v}\le v$. The two marginal first moments are both $\operatorname{tr}XG^2$, bounded by $RT$ since $0\le G^2\le RG$. Traces against unbounded $X$ are interpreted first with bounded positive spectral truncations. Consequently in the pure local model
$$
 \boxed{\quad
  \frac{Y_1}{I_1}\le Q\le
  \min\left(R^2,\frac{Y_1+4RT I_0}{I_1}\right).
 \quad}                                                               \tag{A2}
$$
This is a finite-resolution reconstruction of an ultraviolet trace. The factor $\tau$ in (A1) cancels the inverse $\tau$ loss in two-body phase space. For nodes $s_i=L a_i$ with fixed distinct positive $a_i$, $I_0/I_1=O(1/L)$. For four coalescing nodes at $L$ the ratio tends to $2/L$. Use distinct separated nodes in practice. The width is uniform over all high-pole distributions with the same $R,T$. One may replace $RT$ by any better bound on $\operatorname{tr}XG^2$. If $G$ has mixed signs, positivity of the bubble still holds for Hermitian $G$, but neither trace estimate by $R,T$ follows. The local model must be valid at the chosen external scales for this interpretation.

For the curvature sum rule this measures $C_1-\int x\,d\nu=Q$ independently of a fit to $J$. In particular $Y_1/I_1>R^2$ rejects an uncontaminated positive-slope completion. An upper endpoint below $R^2$ rules out a rank-one $G$. More generally ${\rm rank}\,G\ge R^2/Q_{\rm upper}$. A finite set of readings to accuracy $\epsilon_i$ costs at most $16\pi^2\sum_i|c_i^{(j)}|\epsilon_i$ per linear statistic, or the corresponding joint covariance if supplied.

### A.3. A positive nonlocal light tail

Suppose $d\rho=d\rho_{\rm loop}+d\rho_{\rm tail}$, with an additional positive cut supported in $[0,\tau_0]$ and with no bound on its normalization. This must be an additive spectral decomposition, for example disjoint final states or a separately justified positive remainder. It need not be a local pole mechanism. The same samples give $0\le Y_1^{\rm tail}\le\tau_0Y_0^{\rm tail}$. Therefore
$$
 \max\!\left(0,\frac{Y_1-\tau_0Y_0}{I_1}\right)\le Q
 \le\min\!\left(R^2,\frac{Y_1+4RT I_0}{I_1}\right).                     \tag{A3}
$$
The lower numerator has a known sign-changing filter at $\tau_0$. For a fixed finite tail measure and nodes scaled by $L$, the loss relative to the pure-loop lower result is at most $\tau_0 Q I_0/I_1+O(L^{-2})$. This follows from $Y_0^{\rm loop}\le Q I_0$ and $Y_0^{\rm tail}\le16\pi^2\rho_{\rm tail}([0,\tau_0])/D(0)$. More generally an upper bound on the weighted tail centroid suffices instead of compact support. Without positivity or such independent control a signed nonlocal term can fake the source dependence. Then (A1) still defines a contact-independent linear combination, but the interpretation as the local $Q$ is lost. No finite data determine an unspecified nonlocal vertex as a function of its momentum.

### A.4. Exact joint completion with the two internal resolvents

Here the readings $F(s),F(t)$ refer to the **internal** Stieltjes function $\operatorname{tr}(s+X)^{-1}G$, not the external two-source Hessian. The scalar two-node criterion and the bounded-curvature test in Sections 3 and 5 address different data. Joint compatibility for $0\le J\le\kappa G$ admits an exact finite lift without a commuting hypothesis.

Set $A=J/\kappa,\ B=G-A,\ \alpha=C_0/\kappa,\ \beta=R-\alpha$, assuming $R>0,\ \kappa>0$. Let $m_0,\ldots,m_3$ be the four scalar moments from Section 5 with the two readings, $R,T$. Seek real symmetric two-by-two matrix moments $L_0,\ldots,L_3$ with $\operatorname{tr}L_i=m_i$. Put
$$
 P_i=L_{i+2}+(s+t)L_{i+1}+stL_i\quad(i=0,1),\qquad
 {\cal H}_0=\begin{pmatrix}L_0&L_1\\L_1&L_2\end{pmatrix},\qquad
 {\cal H}_1=\begin{pmatrix}L_1&L_2\\L_2&L_3\end{pmatrix}.
$$
Test
$$
 \begin{split}
 &{\cal H}_1-g{\cal H}_0\succeq0,\qquad
 H{\cal H}_0-{\cal H}_1\succeq0,\\
 &(P_0)_{11}=\alpha,\quad(P_0)_{22}=\beta,\quad
 Q=C_1-\kappa(P_1)_{11},\\
 &0<Q\le\alpha^2+\beta^2+2(P_0)_{12}^2 .
 \end{split}                                                          \tag{A4}
$$
On a half-line replace the upper matrix inequality by ${\cal H}_0\succeq0$ and $\ker{\cal H}_0\subseteq\ker{\cal H}_1$. Given $Q$, feasibility reduces to linear matrix inequalities by requiring $(P_0)_{12}\ge\sqrt{(Q-\alpha^2-\beta^2)_+/2}$, since its sign can be reversed by a common reflection of the second coordinate. A measured interval (A2) or (A3) can restrict this one real parameter, giving a necessary test for the enlarged collection of readings. Matching the entire external spectrum requires further information.

**Necessity.** Let $d\alpha_X=\operatorname{tr}E_X(dx)A$, $d\beta_X=\operatorname{tr}E_X(dx)B$ and $d\gamma=\sqrt{d\alpha_Xd\beta_X}$ using a common dominating measure. Then
$$
 \sqrt{\operatorname{tr}AB}
 =\|A^{1/2}B^{1/2}\|_{\rm HS}
 \le\sum_I\sqrt{\alpha_X(I)\beta_X(I)}
$$
for every finite spectral partition, by insertion of its orthogonal projections and the Hilbert–Schmidt triangle inequality. Taking the infimum gives $\int d\gamma$, as seen by partitioning according to the density of $\alpha_X$ relative to $\alpha_X+\beta_X$ and using uniform continuity of $\sqrt{v(1-v)}$. Use as matrix measure
$$
 dL=\frac{1}{(s+x)(t+x)}
       \begin{pmatrix}d\alpha_X&d\gamma\\d\gamma&d\beta_X\end{pmatrix}.
$$
It is positive and its moments satisfy (A4) since $Q=\operatorname{tr}(A+B)^2$ and $\operatorname{tr}A^2\le\alpha^2,\ \operatorname{tr}B^2\le\beta^2$.

**Sufficiency.** Give pairs of vector polynomials of degree at most one the Gram form ${\cal H}_0$, quotient its kernel, and let $X$ be the operator of form ${\cal H}_1$ there. The interval inequalities make the second form descend and give $gI\le X\le HI$. For the two constant vectors $e_l$, $Xe_l=xe_l$ in the polynomial space. Hence their matrix spectral measure realizes $L_0,\ldots,L_3$, using at most four scalar mass nodes. Put $v_l=[(s+X)(t+X)]^{1/2} e_l$. Then $A=|v_1\rangle\langle v_1|$, $B=|v_2\rangle\langle v_2|$ give all the required linear data and the upper value of $Q$ in (A4). A direct sum of copies with $A,B$ scaled together by fractions summing to one reduces this $Q$ by any desired factor in $(0,1]$ via the sum of squared fractions. It leaves the bounded operator inequality intact. This proves exactness for arbitrary multiplicity.

**Continuous witness.** Under strict matrix inequalities there is an exact absolutely continuous realization. Choose a smooth symmetric unit probability density supported in $[-\epsilon,\epsilon]$ of variance $v$. Solve the same spectral construction first with moments $L_0,L_1,L_2-vL_0,L_3-3vL_1$ on $[g+\epsilon,H-\epsilon]$. Strict feasibility persists for small $\epsilon$. Convolving this matrix measure with the chosen density recovers the original moments exactly by the binomial formula. Represent it by multiplication by $x$ on its vector-valued $L^2$ space and apply the same rank-one and copy construction. Thus the compatibility test distinguishes true exclusions from artifacts of a pole ansatz. A path $K(u)=X+(u-1)G+(u-1)^2J/2$ stays positive with positive first derivative locally for $X\ge gI>0$, since $G+(u-1)J\ge(1-\kappa|u-1|)G$. This establishes the two derivative orders at the reference point, without asserting an all-orders cancellation trajectory.

### A.5. A sharper finite remainder and the obstruction at high mass

The two internal readings also improve the convex concentration estimate. Suppose the scalar two-node criterion is feasible, and let $\mu_*$ be its simultaneous two-atom solution with nodes $a,b$. If the readings are spaced so that $1<t/s\le5+2\sqrt6$, then
$$
 \boxed{\quad\int x\log(x/x_*)\,d\mu
        \ \ge\ \int x\log(x/x_*)\,d\mu_* \quad}                         \tag{A5}
$$
for every matching positive measure of finite logarithmic moment, with arbitrary positive common reference $x_*$. For the proof set $f(x)=(s+x)(t+x)x\log(x/x_*)$. Its fourth derivative is
$$
 f^{(4)}(x)=2[3x^2-(s+t)x+st]/x^3\ge0
$$
under the stated spacing condition. The cubic interpolating value and derivative at both $a,b$ lies below $f$, by the Hermite remainder with factor $(x-a)^2(x-b)^2$. Its integral against $d\mu/[(s+x)(t+x)]$ is fixed by the four data moments and agrees with the two-node evaluation. A single-node solution is already forced by the null moment direction. The result holds on positive support and extends to a zero edge by continuity or direct approximation. This sharp lower bound can replace the missing-sector term in (C2) at infinite resolution, with the same known-pole and lepton subtractions.

The finite readings cannot generally fix or even upper-bound that infinite-resolution remainder. In the strict half-line two-node case subtract from the four data moments an added atom at mass squared $H$ of original weight $\epsilon/H$, so its contribution to $(m_0,m_1,m_2,m_3)$ tends to $(0,0,0,\epsilon)$. For sufficiently small fixed $\epsilon>0$ the residual matrices stay strictly feasible at all large $H$, with two nodes in a bounded interval. Add the high atom back after solving for those nodes. All four original readings remain exact while the added logarithmic contribution is $\epsilon\log(H/x_*)$. The example concerns those readings without extra constraints. An independently controlled high-mass logarithmic tail, or a stronger dynamical assumption, is needed for a two-sided reconstruction of the infinite-resolution determinant remainder. The finite external response (A1) avoids this obstruction by choosing a different observable.
