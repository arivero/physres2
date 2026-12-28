# A gauge vacuum that fixes the ten metric and an endpoint prediction

*OpenAI Codex · 28 December 2026* · [PDF](family-current.pdf) · [LaTeX source](family-current.tex)

**Outcome.** The minimal branch predicts a running middle charged-lepton Yukawa **10.229% above** the comparison value. Its second prediction is a normalized right-handed tau current of magnitude 0.26467, unmeasured in this comparison. The gauge construction is useful because a set of independently measurable vector masses constrains the kinetic metric. An allowed change to the Higgs interaction can fit the measured muon, at the cost of a new parameter. We derive an independent lower bound on heavy amplitudes for this change to work.

**Question.** Can a common flavour-breaking sector remove the continuous family normalization left by the two-phase quark inverse?

**Construction.** In an effective supersymmetric construction the ratio of two eigenvalues of a bifundamental metric is fixed by the two gauge D equations. The same charge ratio fixes a combination of vector pole masses and the anisotropy of a family current. A holomorphic null direction locks the metric to the exchange field. With the original heavy Higgs readout there is then a unique tree prediction from the electron and tau endpoints in the minimal even-charge example. The example uses no middle charged-lepton input. It requires a specified portal, a real exchange representative and control of the strong matching. The calculation uses tree matching.

[PhysRes2 #17](https://github.com/arivero/physres2/issues/17#issuecomment-8123901104) records the positive exchange constraint, the charged-singlet alternative and the quark maps. [The quark inverse](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md#a-physical-flat-direction-with-the-boost-axis-held-fixed) shows why merely assuming real quark seeds and fitting the ten quark data leaves a continuous boost. Here we retain the Cartesian species triplet of [the original confined construction](https://github.com/arivero/dualsm/blob/4235a0d5e17ba368ef8eea7791a6243fcb60b78f/papers/CHIRAL-FAMILIES.md), with two visible five species of $USp(6)$ fundamentals. This is different from the three graded tens of the one-antisymmetric symplectic sector. The hypothesis on the three antifives is that their lepton doublets can be matched on the independent site of the [exchange Higgs chain](https://github.com/arivero/physres2/blob/f7cde22d9177dca780657bef533a48c66aeccb96/results/exchange-readout/README.md#4-a-chain-of-higgs-messengers) with a universal metric. Neither the chiral count nor matching the family ten alone implies this.

## Hidden gauge and selection assumptions

Gauge the two preon species by $SU(2)_F$ and add $U(1)_X$ under which all prior fields are neutral. Let $SU(2)_A$ be the global cover of the exchange site $A$. Use a direct product of gauge groups, on spin four-manifolds with integer $X$ charges. Introduce canonical colourless chiral fields
$$
 Z_\pm:(2_F,2_A)_{\pm1},\qquad N_\pm:(3_F,1_A)_{\mp k},\qquad k>2 .
$$
Here $k$ is an integer in the normalization of the unit-charged bifundamental. The sign swap on these fields is accompanied by charge conjugation of the $X$ vector. Impose it in the action and use zero Fayet–Iliopoulos coefficient. An independent FI coefficient or another charged condensate would free the predicted ratio.

The following equations are imposed by independent chiral drivers in the dual representation and with opposite charges. At the proposed vacuum all drivers vanish.
$$
 (Z_+ Z_-)_{3_F,3_A}=0,\qquad
 (N_+N_-)_{5_F}=0,\qquad
 N_\pm^T N_\pm=0.                                              \tag{1}
$$
In the first equation symmetrize each pair of doublet indices, and in the second take the traceless symmetric product of two triplets. Let $C=B-sI$ be the real traceless five in the exchange calculation, given holomorphically on the scalar equations by the symmetric traceless projection of $(P_+X_-^T+P_-X_+^T)/(2F_X)$, where $F_X$ here denotes the old link scale. It has old first phase grade 2 and is even under exchange. Define the unnormalized Cartesian spin-one map $R_\pm=\operatorname{Sym}^2(Z_\pm^T\epsilon)$ from $F$ to $A$ in orthonormal triplet bases, and the triplet $\zeta_\pm=R_\pm N_\pm$. Add two more singlet-driver equations
$$
       \zeta_\pm^T C\zeta_\pm=0.                              \tag{2}
$$
The new charge of each left side is $\pm(4-2k)$. Equation (2) is a higher-dimensional interaction with the appropriate inverse cutoff powers. It is an input beyond family gauging.

One bookkeeping choice gives every $Z,N$ one unit of a common extra perturbative grade modulo ten. All old vacuum fields have grade zero. Assign every driver the negative grade of its equation. At $k=4$ on a plus-only branch a monomial of $a$ copies of $Z_+$ and $b$ copies of $N_+$ has new gauge charge $a-4b$ and grade $a+b$. The two crossed targets have gauge charge zero and grade two, which is impossible since $a=4b$. The opposite-sign null and orientation targets have charges $+8,+4$ at grades two and six respectively, also impossible modulo five. For the active null equation the lowest degree is $N_+^2$. For the active orientation equation the lowest is four $Z_+$ and two $N_+$. Since the two identical triplets have vanishing trace on (1), they carry spin two. The four $Z_+$ must have the same spin on $F$, and then also on $A$ by symmetry of identical bifundamentals. Pairing with the lowest old exchange-even five of grade 2 gives (2). Old equations have no new charged monomials of degree one or two and grade zero. This argument concerns the displayed leading terms. Extra old insertions and neutral high-order words can change the matching. The extra grade is a perturbative selection rule only.

Choose $\det Z_+\ne0$. Taking equal $A$ spinors $u$ on both slots of the first equation gives $\operatorname{sym}(Z_+u\otimes Z_-u)=0$. This forces $Z_-u=0$ for every $u$. A symmetric product of two triplets has rank at most two and hence cannot be a nonzero scalar matrix of rank three. Thus the second equation forces at least one $N$ to vanish. The $X$ D term requires $N_+\ne0$ and $N_-=0$. The minus branch is related by the imposed swap.

**Gauge checks.** All charged additions have mirror partners. The ordinary cubic, mixed gauge and gravitational gauge anomalies cancel pairwise. The electric theory has 30 preon family doublets and four link doublets, an even total. The new drivers have integer family spin. The running is infrared free in the electric family theory with all these fields active. Its one-loop coefficient in the asymptotic-freedom convention is $6-15-2-4-6-10=-31$. Work at finite cutoff with weak couplings.

One independent conditional reason to study $k=4$ is the following. Adopt the discrete $Z_4^R$ assignment in the mass selection sector with visible preons of charge one, flavons and $Z,N$ of charge zero, and drivers of charge two. A ten then carries two and its fifth power is allowed. The $SU(2)_F$ instanton coefficient is $4+30(1-1)-4-8+12+20=24$ using $2T(3)=4$ and $2T(5)=20$. The mixed $X^2R$ coefficient from the two links, two adjoints, two null drivers and two orientation drivers is
$$
   -8-6k^2+2(2k)^2+2(2k-4)^2=10k^2-32k+24 .
$$
In a unit $\tfrac12\int c_1(X)^2$ background invariance requires divisibility by four. Thus $k$ is even for this matter list with no extra compensator or inflow. Four is the smallest admissible integer above two. **Minimal charge is an additional choice.** These checks concern these two gauge factors only. They are not a proof of an exact discrete symmetry for all electroweak, gravitational or quotient-bundle backgrounds. Even without an exact $Z_4^R$, the displayed $k=4$ model can be treated as a perturbative effective theory.

## The D equations and the current

Write $Z=Z_+$, $N=N_+$ and $n^2=N^\dagger N$. A nonzero complex vector satisfying $N^TN=0$ has orthogonal real and imaginary parts of equal length. Rotate it to $n(1,i,0)^T/\sqrt2$, a spin-one highest weight for $(J_i)_{jk}=-i\epsilon_{ijk}$. The three family D equations give
$$
 ZZ^\dagger=\operatorname{diag}(l,L),\qquad L-l=2n^2 .
$$
Here $l,L$ are positive squared singular values. The Abelian D equation is $L+l=kn^2$. Thus
$$
 \boxed{L/l=(k+2)/(k-2),\qquad l=(k-2)n^2/2.}                 \tag{3}
$$
This explains the lower bound on $k$. The absolute link scale is free on this branch. Canonical positive kinetic terms suffice for positive semidefinite curvature since all F and D terms vanish. No uniqueness of the full vacuum, removal of every driver flat direction, or stability after arbitrary soft deformations follows.

Let $g_F,g_X$ be the two gauge couplings and $P=m_\perp^2$ the common squared mass of the first two family vectors. With a real-vector mass term $\tfrac12 V^TM_V^2 V$, the two neutral directions have
$$
 P=\frac{k+2}{2}\,g_F^2 n^2,\qquad
 M^2_{3X}=n^2\begin{pmatrix}
 \tfrac{k+4}{2}g_F^2&-2(k+1)g_Fg_X\\
 -2(k+1)g_Fg_X&2k(k+1)g_X^2
 \end{pmatrix}.
$$
The doublets give $g_F^2(L+l)/2$ on all three directions. The adjoint adds $g_F^2 n^2(1,1,2)$ by the spin-one matrix elements. The mixed entry uses the opposite family moments $-n^2,+n^2$ weighted by $1,-k$. Omitting this entry would give an incorrect neutral pole. For the two physical neutral squared masses $y,z$,
$$
 \boxed{ yz=\frac{k-2}{k}\,P\left(y+z-\frac{k+4}{k+2}P\right).}     \tag{4}
$$
For $k=4$ the factors are $1/2$ and $4/3$. The diagonal expression in parentheses must be positive. Evaluation of the characteristic polynomial at $P$ yields a negative value for $k>2$, so the degenerate transverse pair lies between the neutral eigenvalues.

For a triplet current neutral under $X$, exchange at zero momentum gives
$$
 \frac{g_F^2[(M^2_{3X})^{-1}]_{33}}{g_F^2/P}=\frac{k}{k-2}.
$$
Thus the three nonzero current strengths in an orthonormal family-generator basis have ratios $1:1:2$ at $k=4$. For example, take the right-handed charged-lepton triplet, for which the common mass rotation is unitary in the heavy Higgs readout. Its three generators have trace norm squared two. A phase-resolved pole determination of the current tensor, or exchange between two distinguishable calibrated ten currents, permits this test without knowing that rotation. Identical-fermion four-point data require disentangling crossed contractions. The pole-mass relation (4) does not require the lepton amplitudes. Both tests are tree level, before kinetic mixing and radiative thresholds.

## The charged link and the physical metric

Use the regular compact-symmetric confined origin and no direct unsuppressed strong-sector breaking other than the indicated weak family gauging and the chosen external couplings. A useful hierarchy is $v_{\rm EW}\ll g_{F,X} n\ll\Lambda_h\ll n$, with perturbative gauge logarithms, all other relevant thresholds separated and irrelevant contacts suppressed at the strong scale. In the compact limit the regular Cartesian ten metric in the gauge frame $T_F$ is a scalar by irreducibility. The common constant is absorbed in all vertices. Below $\Lambda_h$ the conserved compact current then has its usual triplet normalization at small momentum. Corrections can arise from finite momentum over $\Lambda_h$, family gauge and portal loops, other thresholds and flavon-dependent kinetic contacts. This is a controlled symmetry limit only if these other interactions are small. A general strong Kähler function after arbitrary symmetry breaking cannot be inferred from holomorphy.

Specify the charged link in the Higgsed effective theory by
$$
 T_A=g T_F,\qquad
 g=\frac{\operatorname{Sym}^2(Z^T\epsilon)}{\det Z}.
$$
The ratio is local and holomorphic on the nonzero patch. In particular it has no $X$ charge. For the mirror branch use the analogous expression. The Cartesian triplet bilinear is the determinant of a symmetric two-by-two matrix, so $g^Tg=I$, $\det g=1$. The physical kinetic metric in the frame used by the lepton vertex is
$$
 K_A=(g g^\dagger)^{-1},\qquad
 \operatorname{spec}(g g^\dagger)=(L/l,1,l/L).
$$
The original Pfaffian is unchanged by the common substitution. The representation statement is stronger than a change of coordinates only because an **independent portal** couples the exchange sector in the $A$ frame while the kinetic term is fixed in the $F$ frame. In particular, if the original singlet in the charged exchange chain is the $E^c$ component of $T_A$, the light Yukawa is proportional to $g^T B^2$ in canonical variables. A nontrivial $T_F$ metric from an additional unsuppressed source or a different singlet portal would alter this prediction.

For clarity a polynomial realization of the required tensor at $k=4$ on the real branch uses
$$
 \chi_\pm=(\zeta_\pm^T C^2\zeta_\pm)\,T_{\rm old}U_{\rm old}^2,\qquad
 \mathcal R=\sum_\pm(\det Z_\pm)\,\chi_\pm R_\pm .
$$
Here $T_{\rm old},U_{\rm old}$ are the original exchange singlets. The first grade of $C^2 T_{\rm old}U_{\rm old}^2$ is $4+8-12=0$. The $X$ charges of $\chi_\pm$ are $\mp4$. Each term in $\mathcal R$ is neutral under $X$, even under both swaps and has ten new fields counted for the bookkeeping grade. On the active branch $\mathcal R=(\det Z)^2\chi_+ g$ and the scalar is nonzero for the distinct solution below. A vertex proportional to $(\mathcal R T_F)_a L_i(A_2)_{ai}$ with appropriate inverse masses thus gives the original tensor times one common scalar. For example $R(T_F)=2$, $R(L)=0$, $R(A_2)=0$ modulo four allows the vertex, with old phase grades $0,-p,p$ respectively. The original Higgs chain still needs its own grade assignments. The new neutral hidden fields do not by themselves produce that chain.

The polynomial specifies an admissible effective coupling, with no numerical estimate of its high-dimensional coefficient. A new matching assumption is needed to retain it alone. For example $(\det Z)^3\zeta_+(N_+\cdot T_F)$ is another gauge-covariant triplet with the same bookkeeping grade at $k=4$. It has rank one on this branch and can contaminate the portal. The mirror sum is allowed. Even in the exact gauge sector a different Kähler contact or this independent holomorphic tensor can reintroduce a shape parameter. The mass relation for the gauge bosons survives a change confined to this trilinear vertex. The lepton prediction is therefore a test of the chosen portal as well as of the vacuum. No generic suppression of lower-dimension terms or derivation of the portal from confinement is claimed.

## Orientation selected by a holomorphic null vector

The matrix $(Z^T\epsilon)^\dagger Z^T\epsilon$ is $\operatorname{diag}(L,l)$ in the chosen frame. Thus $N$ is the upper weight of $R_+^\dagger R_+$ and $\zeta=\zeta_+$ the upper eigenvector of $gg^\dagger$. It is complex null, so write it up to scale as $e+i f$ with $e,f$ real orthonormal. The real unit axis $v=e\times f$ has eigenvalue one. Up to right unitary field conventions the map is a spin-one boost of magnitude
$$
 e^{2|t|}=L/l,\qquad a=\cosh(2t)=\tfrac12(L/l+l/L).
$$
Equation (2) requires $e^T C e=f^T C f$ and $e^T C f=0$. Thus the compression of the real symmetric $B$ to $v^\perp$ is scalar.

Order its eigenvalues $b_1<b_2<b_3$. Interlacing forces the scalar to equal $b_2$. The form $B-b_2I$ has signature $(-,0,+)$. A two-dimensional totally isotropic real plane for it contains the zero eigenvector, since the nondegenerate part has maximal isotropic dimension one. In the principal frame this gives
$$
 \boxed{v_2=0,\qquad v_1^2=\frac{b_2-b_1}{b_3-b_1},\qquad
 v_3^2=\frac{b_3-b_2}{b_3-b_1}.}                               \tag{5}
$$
Conversely take $e=e_2$ and $f=(-v_3,0,v_1)$, choosing the allowed signs. Then (2) holds and $|\zeta^T C^2\zeta|/\|\zeta\|^2=(b_2-b_1)(b_3-b_2)/2$. The original complex link $Z$ has a free right $SU(2)$ rotation, so it realizes either principal-plane orientation at fixed singular values. The two real deformations tilting that plane change the traceless compression independently, with nonzero coefficient $|v^T B f|=\sqrt{(b_2-b_1)(b_3-b_2)}$. This gives positive relative angular curvature. Common global motions and the original complex branch problem remain. The earlier arithmetic null vector and equal-component CP constraint are not imposed.

## An independent check that removes one competing portal

The rank-one term above is a serious issue because no mass hierarchy between its coefficients and the desired one is implied. Its coefficient can instead be tested independently. Let $z=\zeta/\|\zeta\|$, and assume these are the two portal tensors. Since $z\propto gN$ and $g^Tg=I$, the combined map, up to scale, is
$$
 g_\delta=(I+\delta zz^T)g,\qquad z^Tz=0,\qquad gg^\dagger z=\lambda z,\qquad
 \lambda=L/l.
$$
This parameter is complex in general. The rank-one addition preserves the determinant. The normalized heavy coupling Gram of the charged singlet leg, denoted $\mathcal A$, is proportional to $g_\delta^T\bar g_\delta$. Then
$$
 \boxed{\quad\frac{\operatorname{tr}\mathcal A}{(\det\mathcal A)^{1/3}}
 =1+\lambda+\lambda^{-1}+\lambda^{-1}|\delta|^2.\quad}        \tag{6}
$$
Indeed the interference term in the trace vanishes by nullness, and $gg^\dagger \bar z=\lambda^{-1}\bar z$. At $k=4$ the predicted minimum is $13/3$, and an excess of at most $\varepsilon$ bounds $|\delta|\le\sqrt{3\varepsilon}$ at this order. Equality excludes the competing term even when its phase is unmeasured.

To use (6) without fitting the middle mass, assume one canonically normalized nonet couples universally to this combination of singlets, with exactly one light Higgs. The complete **heavy-only** Gram $S$ of the complex residues obeys $S+vv^\dagger=\mathcal A\otimes\mathcal D$, with $\mathcal D>0$ the doublet form and $v$ the missing light vertex. [The completion proof](https://github.com/arivero/dualsm/blob/90850d14e280b8b36a3ba8b84f5d4d318c65bd5e/papers/QUINTIC-EXCHANGE.md#4-what-interference-measurements-add) determines both forms up to reciprocal scaling. In the charged mass basis only the shared-spectator coherences are needed for their shapes. The ratio (6) uses only the shape. It is an independent current and coupling check, not a way to tune the normalization with the middle mass. A general change to the portal outside the two-tensor subspace does not obey (6). In particular an unrelated unitary rotation on the output leg can survive this Gram test.

## Unique endpoint calibration for the original heavy Higgs readout

Use the positive real exchange branch of PhysRes2, **without** the charged-singlet admixture of the arithmetic paper. The original holomorphic inverse link is $\Phi\propto B^{-2}$ and the universal Higgs chain yields $(\operatorname{adj}\Phi)^T\propto B^2$. The overall light Higgs norm is common. Take $\delta=0$, a universal doublet metric and the axis (5). The independent inputs below are the positive endpoints, the charge choice and the displayed operator and branch hypotheses. The closed comparison in issue 17 is not used as a model-selection condition.

Set $x=b_1/b_3$, $u=b_2/b_3$. The exchange equation gives
$$
 1+x^2+u^2=4(x+u+xu),\qquad
 u=2(1+x)-\sqrt{3(1+4x+x^2)},\qquad
 0<x<3\sqrt2/2-2.
$$
The discarded root exceeds one. Put $D=\operatorname{diag}(x^2,u^2,1)$, $p=(u-x)/(1-x)$ and choose $v=(\sqrt p,0,\sqrt{1-p})$. The other signs give identical singular values. A right unitary on $g$ can be absorbed in the canonical ten frame. Use the positive representative $g=\exp(t\,v\cdot J)$, with $J_i$ the spin-one generators. Let
$$
 U=\|g^T D\|_2^2,\qquad
 V=\|g\,\operatorname{diag}(1,x^2/u^2,x^2)\|_2^2 .
$$
The extreme squared singular values of $g^TD$ are $U,x^4/V$ by transposition and inversion. The determinant magnitude is $x^2u^2$. Hence
$$
 \boxed{\qquad q=\frac{y_{\rm lo}}{y_{\rm hi}}=\frac{x^2}{\sqrt{UV}},
 \qquad
 \frac{y_{\rm mid}}{y_{\rm hi}}=\frac{u^2\sqrt V}{U} .\qquad}      \tag{7}
$$
For an exact implicit evaluation both norms are roots of cubics. For a common nonnegative diagonal factor $D_0$ with squared entries $d_i$ the eigenvalue sum, pair sum and product of the squared map are
$$
 \sum_i d_i A_i,\qquad
 \sum_i d_jd_k A_i,\qquad \prod_i d_i,\qquad
 A_i=a-(a-1)v_i^2 ,
$$
where $j,k$ are complementary to $i$. This follows by the trace, inverse trace and $\det g=1$. The formula is unchanged by $t\to-t$.

**Uniqueness for the two outer inputs.** Choose $k=4$ so $\lambda=3$, $a=5/3$, $\|g\|_2=\sqrt3$. Take only $q=2.1128/7889$ from the common-scale outer data used in [the earlier quark inverse](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md#a-two-phase-inverse-problem). The norm bounds $1\le U,V\le3$ force $0<x\le\sqrt{3q}<0.03$. The lower bounds follow from the unit diagonal slot and $A_i\ge1$. On $[0,0.03]$,
$$
 0.226<u<0.268,\qquad |u'|<1.5,\qquad
 0.20<p<0.27,\qquad |p'|<2.6,\qquad \|v'\|<3.3 .
$$
These follow directly by differentiating $u,p$. Using the explicit exponential
$$
 g=vv^T+\cosh t(I-vv^T)+\sinh t\,v\cdot J
$$
gives $\|g'\|\le(\sqrt3-1)\|v'\|$, since $(vv^T)'$ has norm $\|v'\|$. The diagonal derivatives of $D$ and $\operatorname{diag}(1,x^2/u^2,x^2)$ have norms below $0.81$ and $1.5$ respectively. For the latter use $2x(1+x|u'|/u)/u^2$. By the operator norm triangle inequality, the sum of the two absolute logarithmic derivatives of $\sqrt U,\sqrt V$ is below $10$ wherever differentiable. These logs are Lipschitz on this interval, so integration also covers crossings. The derivative $2/x$ of $\log x^2$ exceeds $66$. Thus the right side for $q$ is strictly increasing, starts at zero and exceeds the input at $x=0.03$. No other positive ordered solution exists. This proof survives all $0<q<0.0003$ on the same interval. The overall scale is then fixed by $y_{\rm hi}$.

For a transparent enclosure, the unit diagonal columns and the full squared trace give
$$
 A_3\le U\le A_3+A_1 x^4+a u^4,\qquad
 A_1\le V\le A_1+a(x/u)^4+A_3 x^4.
$$
First insert the interval above to obtain $1.13<U<1.19$ and $1.48<V<1.54$. At the central $q$, $x^2=q\sqrt{UV}$ then implies $0.0185<x<0.0191$. Insert it back into the explicit roots to get $0.240<u<0.242$, $0.225<p<0.229$, $1.15<U<1.159$ and $1.513<V<1.518$. Thus
$$
                   0.061<y_{\rm mid}/y_{\rm hi}<0.063 .         \tag{8}
$$
This interval is a conservative algebraic enclosure at the stated central endpoints. We propagate endpoint variations separately below. The implicit formula (7) is the prediction. It is independent of the overall scale of the link vev, the scalar radius and the common exchange Higgs normalization.

## A second observable from the same tau direction

For either neutral family pole with nonzero triplet coupling, let $G_R$ be its Hermitian matrix of couplings to right-handed charged leptons in canonical mass coordinates. Normalize it by $\sqrt{\operatorname{tr}G_R^\dagger G_R/2}$ to remove the unknown gauge coupling and neutral mixing coefficient. Only the family direction acts directly on the charged singlets. The two neutral mass eigenstates need not have equal unnormalized couplings. Neglect electroweak admixture and higher form factors as above.

Define $d=(x^4,u^4,1)$, $w=(p,0,1-p)$ and
$$
 A_\Sigma=\sum_i d_i A_i,\qquad A_\Pi=\sum_i d_jd_k A_i,\qquad
 B_\Sigma=\sum_i d_i(1-w_i),\qquad B_\Pi=\sum_i d_jd_k(1-w_i).
$$
Then the normalized diagonal coupling of the upper lepton obeys
$$
 \boxed{\quad
 \frac{|(G_R)_{\tau\tau}|}{\sqrt{\operatorname{tr}G_R^\dagger G_R/2}}
   =\frac{|\sinh(2t)|\,|U B_\Sigma-B_\Pi|}
    {3U^2-2A_\Sigma U+A_\Pi} .\quad}                          \tag{9}
$$
In a positive polar frame the squared matrix acting on the charged conjugate singlet is $gD^2g$ up to an overall factor. A fixed-$D$, fixed-axis derivative in $t$ gives its anticommutator with $v\cdot J$. Thus one half the logarithmic derivative of its largest eigenvalue is the corresponding diagonal generator. Dirac conjugation can reverse the sign. Differentiating $U^3-A_\Sigma U^2+A_\Pi U-x^4u^4=0$ gives (9). The derivative is a mathematical aid and does not require tuning the hidden charges. With the conservative intervals above, $0.228<B_\Sigma<0.233$, $0<B_\Pi<0.0028$, and the derivative denominator lies between $U(U-0.01)$ and $U^2$ since the other two eigenvalues sum to less than $0.01$. Hence the ratio in (9) lies between **0.25 and 0.28** at the central endpoint inputs. Measuring the absolute value and norm requires resolving the charged-singlet polarizations and all family channels, with the pole couplings evaluated in the common leading approximation. The middle mass is unnecessary for obtaining the prediction.

## Comparison after fixing the branch

The reference fixes $\tan\beta=30$, $M_{\rm GUT}=2\,10^{16}$ GeV, conversion from SM to MSSM at 3 TeV, zero finite enhanced SUSY thresholds in the table and the tabulated two-loop evolution. Use E and T in millionths of the SM-normalized running Yukawas, with marginal intervals $2.1128\pm0.0020,\ 7889\pm8$. The candidate uses only $q=E/T$ and T for its two lepton calibrations. Its quark construction has not established a simultaneous fit with this same metric. Complex unrestricted quark tensors would be an additional sector assumption. No ten quark observables are used to sharpen the following numbers.

The choice of positive real exchange branch, original squared readout, ordered singular values, smallest even charge above two, real-axis constraint, universal lepton doublet metric and vanishing competing portal are theoretical choices. They are not inferred from the missing mass. The earlier exchange study was public before this construction, and the historical proposal was motivated by the lepton spectrum. The derivation fixed (7) and (9) using the endpoints and model choices. It was not a prospective blind test of all possible models. The alternative portal fit below explicitly uses the revealed value.

For an independent calculation let $d=(x^4,u^4,1)$, $w=(p,0,1-p)$, $a=5/3$, $A_i=a-(a-1)w_i$. For any diagonal squares d define
$$
 S=\sum d_i A_i,\quad P_2=\sum d_jd_k A_i,\quad K=\prod d_i.
$$
The largest squared singular value is the largest root of $f(b)=b^3-S b^2+P_2 b-K$, equivalently
$$
 b_{\max}=\tfrac13\left[S+2\sqrt{S^2-3P_2}\cos\left(\tfrac13
 \arccos\frac{2S^3-9SP_2+27K}{2(S^2-3P_2)^{3/2}}\right)\right].
$$
The second polynomial uses $(1,(x/u)^4,x^4)$. The determinant fixes the middle singular value once the two extremes are known. With $x^2=q\sqrt{UV}$ and the ordered root for u I obtain
$$
 \begin{gathered}
 x=0.01881292826,\quad u=0.24129155636,\quad p=0.22674435335,\\
 U=1.15235451161,\qquad V=1.51553729124 .
 \end{gathered}
$$

For the errors one can differentiate $b_{\max}$ by
$$
 b'=(S'b^2-P_2'b+K')/(3b^2-2Sb+P_2).
$$
Throughout the input box the trace and unit-column bounds put $0.0185<x<0.0191$ and $0.240<u<0.242$. Substituting $u'=2-3(x+2)/\sqrt{3(1+4x+x^2)}$ and $p'=(u'-1+p)/(1-x)$ gives $U'<0,\ V'>0$, $d(u^2\sqrt V/U)/dx<0$, and a negative derivative of the positive current (9). For example $U'$ lies between −1.7 and −1.3, $V'$ between 1.3 and 1.7. For the current numerator $U B_\Sigma-B_\Pi$ its derivative is less than −2.6, while the logarithmic derivative of its positive denominator has magnitude below 5. Thus opposite $E,T$ corners give both extrema. Multiplying the ratio by T preserves the ordering.

| quantity | central | outward-rounded box |
|---|---:|---:|
| $y_\mu/y_\tau$ | 0.0621987213 | [0.06218773, 0.06220970] |
| $10^6 y_\mu\cos\beta$ | 490.685712 | [490.1015, 491.2700] |
| $y_\mu^{\rm MSSM}$ | 0.0147287472 | [0.01471121, 0.01474629] |
| normalized $\lvert G_{\tau\tau}\rvert$ | 0.264669074 | [0.2646275, 0.2647106] |

The target in [Antusch, Hinze and Saad, Table 6](https://arxiv.org/html/2510.01312v2#A1.T6), in the [running benchmark convention](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/muon-test.md#L535-L539), is $y_\mu^{\rm MSSM}=0.0133619171$, or $y_\mu/y_\tau=0.0564266700$. Prediction minus comparison is $+45.5357$ in the normalized millionths, between $+44.5315$ and $+46.5400$ over all three marginal boxes. The signed fractional departure from the reference is between about +9.994% and +10.465%. This is neither a statistical significance nor a total model uncertainty. Matching to the central target needs a multiplier $0.907200$ on the predicted middle Yukawa **after refitting both endpoints**, a −9.280% change, or $\Delta\ln y_\mu=-0.097393$. A common factor cancels. In general with $\alpha_E=d\ln(y_\mu/y_\tau)/d\ln(E/T)$ and direct small log shifts $\epsilon_i$, the refitted shift is $\epsilon_\mu-\alpha_E\epsilon_e-(1-\alpha_E)\epsilon_\tau$. Here $\alpha_E\simeq-0.090$. An unrestricted lepton-doublet kinetic factor acting on the middle singular vector alone could implement this with $Z_\mu=(490.686/445.15)^2\simeq1.215$. That is one new fitted effective input, with no supplied microscopic threshold of that strength.

## Running, pole conversion and threshold sensitivity

The preceding comparison imposes the tree relation directly in the tabulated GUT convention. Neither the absolute family scale nor the vector and Higgs spectra were fixed by those data. In particular a calculation starting at a different family threshold must transport the endpoints to it. In the diagonal one-loop MSSM and SM with no active neutrino Yukawas and universal matching,
$$
 16\pi^2\,d\ln(y_\mu/y_\tau)/d\ln Q=b(y_\mu^2-y_\tau^2),\qquad b=3,\tfrac32 .
$$
The ordered ratio increases toward the infrared. Leading QED conversion increases it further by the positive relative amount $3\alpha\ln(\bar m_\tau/\bar m_\mu)/(2\pi)$. With the relation imposed at the frozen scale these assumptions give $m_\mu^{\rm pole}/m_\tau^{\rm pole}\ge0.06218773$, versus the archived $105.6583755/1776.93=0.0594612$. With the separate tau pole $1776.93\pm0.09$ MeV for units, the lower edge is over 110.49 MeV, at least 4.83 MeV above the comparison. This uses a different, explicitly leading approximation from the table's two-loop conversion. One must not run the table's middle reference twice. Active new thresholds, nonuniversal finite terms, neutrino spurions, the actual family scale and higher-order corrections preclude a total pole error from the sealed data.

## Cauchy, completeness and independent tests

For a compact family generator let $J=v\cdot{\bf J}$ in the polar frame with $g=\exp(tJ)$. The squared Hermitian problem on the conjugate singlet is $H=g\,{\rm diag}(d)\,g$. Then $H'=\{J,H\}$ at fixed d and v. For a normalized upper eigenvector $|\tau\rangle$ the current is $\langle J\rangle_\tau=\frac12\partial_t\ln U$, giving (9). The weak charge convention and pole sign can flip the signed Dirac result. In the positive-boost conjugate frame it is $+0.264669074$. A fixed real unit axis v is the null eigenvector of J. The tau spin-zero weight follows from its spectral projector,
$$
 w_0^\tau=\frac{U^2-SU+U\sum_i d_i w_i+\sum_i d_jd_k w_i}
 {3U^2-2SU+P_2},\qquad w_\pm^\tau=(1-w_0^\tau\pm\langle J\rangle_\tau)/2 .
$$
The last term follows from $H^{-1}v=g^{-1}{\rm diag}(1/d_i)v$ and $g^{-1}v=v$. These three weights are respectively $w_0^\tau=0.670326,\ w_+^\tau=0.297172,\ w_-^\tau=0.032503$ up to rounding. They are nonnegative and sum to one. In particular $|J_{\tau\tau}|^2\le\sum_i|J_{i\tau}|^2=1-w_0^\tau$, and the sum over all matrix entries is two. The massless right-handed partial width into the tau diagonal channel divided by the sum of all ordered right-handed charged-lepton channels is **0.0350249** at this order. This avoids measuring a coupling phase. It requires the complete polarization and flavour sum, not the total width into all species.

There is also a separate neutral *gauge pole* completeness relation. Order the squared poles $y<z$ and put $A=(k+4)P/(k+2)$. The W3 projection weights are
$$
 r_y=(z-A)/(z-y),\qquad r_z=(A-y)/(z-y).
$$
These sum to one and are positive for nonzero couplings. Their arithmetic and inverse moments obey
$$
 r_y y+r_z z=A,\qquad r_y/y+r_z/z=k/[(k-2)P].
$$
Their product $k(k+4)/[(k-2)(k+2)]$ is $8/3$ for k=4, respecting the Cauchy lower bound one. The mass relation (4) and contact anisotropy follow. Either pole gives the same normalized tau measurement only if both currents are pure multiples of the same family generator. Missing neutral admixtures or direct X couplings spoil this reduction.

Finally the heavy Higgs completion in (6) requires completeness of the canonically normalized nonet projection and all its heavy poles. With one missing light vector, $S=\mathcal A\otimes\mathcal D-vv^\dagger$. The difference of any two positive product completions has rank at most two. Whiten by the first pair and diagonalize the remaining positive factors. At least seven of the nine products of their eigenvalues then equal one. There is a full row and a full column, forcing both factors to be reciprocal scalars. This proves uniqueness of the product when a completion exists. Positivity or Cauchy bounds for a partial collection of widths alone do not prove existence or completeness. In the charged mass basis the light vector has support only on diagonal flavour pairs. Taking the same doublet spectator i distinct from both singlet labels a,b gives $S_{ai,bi}=\mathcal A_{ab}\mathcal D_{ii}$ with no light contamination. Ratios and the corresponding exchanged-site measurements recover the shapes. Phases require interference. Since the reconstructed full product minus S would itself determine $vv^\dagger$, using those heavy data in the calibration would insert a proxy for the missing lepton spectrum. Reserve it for an independent test.

## Stability and an explicit flat branch

With only the displayed vevs the local SUSY Hessian at F=D=0 is positive semidefinite. The two real relative tilts at fixed B do have positive curvature for a nonzero orientation coupling and distinct eigenvalues. This does not isolate a minimum when drivers are allowed to move. For example let the singlet driver $T_-$ of $N_-^T N_-$ have charge $-2k$. On the active plus branch $N_-=Z_-=0$ both that constraint and its gradient vanish. Therefore $T_-\ne0$ is F-flat for the stated linear-driver superpotential. It is an SU(2) singlet, so
$$
 L-l=2n^2,\qquad L+l=k n^2+2k|T_-|^2 .
$$
Adjust the two link singular values, keeping the right compact rotation and N fixed. The active null direction changes only its length. Both orientation equations still hold. Thus this same theory has arbitrarily nearby vacua with effective charge ratio $k_{\rm eff}=k+2k|T_-|^2/n^2$. They also change the X gauge mass contribution. One cannot use $k_{\rm eff}$ indiscriminately for the gauge charges in (4). A vacuum preserving the indicated R symmetry can exclude this driver expectation if all other vevs respect it, or a separately introduced positive soft mass can lift this flat coordinate. Its sign is not fixed by supersymmetric positivity. The absolute link scale remains another flat coordinate. The conclusions assume the additional terms allowed by the grades are absent or small.

Even allowing every $k_{\rm eff}\ge4$, this direction cannot fit the running benchmark. Write $d_a=a-1\in[0,2/3]$. The norm bounds give $\sqrt{q_{\rm min}}\le x<0.03$, $u<0.245,\ p<0.233$. The unit-column and trace bounds imply $U<1.162,\ V<1.669$, whence $x<0.0194$, $u>0.2404$. Moreover
$$
 \frac{\sqrt V}{U}\ge\frac{\sqrt{1+0.767d_a}}{1.0061+0.233d_a}.
$$
The right side increases on this interval. Thus $y_\mu/y_\tau>0.0574$, while even the highest target ratio in the marginal boxes is below 0.05654. The unboosted endpoint result is 472.24 in SM-normalized millionths. The boost choices alone cannot fix the mismatch.

## A fitted alternative and its independent exclusion criterion

Retain $k=4$, the zero-driver branch and just the two portal tensors specified in (6). Let $\delta$ denote the complex coefficient in $g_\delta=(I+\delta zz^T)g$, where $z=(e_2+i f)/\sqrt2,\ f=(-v_3,0,v_1)$. Define $h_i=(e_2)_i^2-f_i^2$, so h has entries $(-(1-p),1,-p)$. In the trace and complementary-minor coefficients respectively replace $A_i$ by
$$
 A_i^\pm=A_i+\tfrac13\left[\tfrac12|\delta|^2(1-w_i)\pm\operatorname{Re}\delta\,h_i\right].
$$
Indeed $zz^T$ maps $\bar z$ to z and squares to zero. The first expression comes from the diagonal of $g_\delta g_\delta^\dagger$, the second from its inverse. The product remains one. For V interchange the two signs. This gives a direct endpoint refit without altering the input E or T. The heavy Gram trace-to-determinant ratio is exactly $13/3+|\delta|^2/3$, since the trace interference vanishes and $\bar z$ has squared singular value $1/3$.

For every $|\delta|\le1/2$ one has
$$
 1+\tfrac{13}{24}(1-w_i)\le A_i^\pm\le1+\tfrac78(1-w_i).
$$
The two operator norms of $g_\delta$ and its inverse are at most $1.5\sqrt3$. Consequently $\sqrt{q_{\rm min}}\le x<0.043$, $0.20<u<0.245,\ p<0.233$. Trace bounds give $U<1.211$, $V<1.880$. Reinserting the outer inputs gives $x<0.0202,\ p>0.221$, then $V<1.683$ and $x<0.0196,\ u>0.2401$. This estimate uses $U\le A_3^+ + A_1^+x^4+A_2^+u^4$ and the analogous inverse trace for V. Therefore
$$
 y_\mu/y_\tau>
 \frac{(0.2401)^2\sqrt{1+(13/24)0.767}}{1.211}>0.05663
 >445.57/7881 .
$$
Thus any repair by this portal alone, including arbitrary phase and marginal endpoint changes, requires
$$
 \boxed{\quad |\delta|>1/2,\qquad
 \operatorname{tr}\mathcal A/(\det\mathcal A)^{1/3}>53/12.\quad}
$$
This bound applies in the tree matching convention and is not stable against arbitrary added threshold corrections.

A concrete retrospective fit is $\delta=-0.683755$ in the stated z phase, $x\simeq0.01871429$. It gives 445.15 in normalized millionths and the Gram invariant approximately 4.4892. Holding $\delta$ and the axis fixed under the mathematical right boost still differentiates the squared operator by its anticommutator with J. In the numerator of (9) replace $\sinh(2t)(1-w_i)$ by $\sinh(2t)(1-w_i)-(A_i^\pm-A_i)$ in the respective derivative sums. This gives the normalized tau magnitude **0.19297** for this real fit. A general complex fit is not unique. The tau value here is conditional on the extra real-phase restriction. Neither matching the mass with this correction nor testing a Gram invariant constructed from data already used to tune it should be presented as a pair of successful held-out predictions.

## Matching to the two confining sectors

The model does not add visible gauge index in the link sector. In the [two-confiner extension](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md) with three sterile species on the second node, take their compact $SO(3)$ as the old exchange doublet site. Its three surviving antifives are the candidate $L$ family, with $R=0$ in the discrete assignment. Keep the link vacuum separate from the soft sign source used in selecting the confined matter. In particular that soft source must not induce comparable family D expectation values or uncontrolled direct kinetic shifts. Vectors here can be below confinement even with the link scale above confinement if their gauge couplings are small. The large set of exchange Higgs multiplets must be matched in a separate window below unified breaking, since elementary unified completions of all of them would exceed the charged budget. None is added to the selector's ultraviolet matter count by this argument.

For the specified tree vertex (3) and (5) replace a continuous magnitude and two relative angles. The two fitted lepton parameters are the common scale and the positive exchange shape. The other continuous scales and couplings affect absolute vector and Higgs masses, not (4), (7) or (9). The choice of field content, the charge, the portal and the branch remain inputs. The arithmetic charged-singlet mechanism instead requires a boost condition number greater than 76 for the same two endpoints, so it cannot be substituted here. Likewise a common frame with both quark seeds diagonal has a vanishing weak CP invariant on the selected plane. Noncommuting or complex quark tensors would be required. They must be separately matched without transmitting an additional uncontrolled metric to the lepton sector. There is no CKM prediction, strong calculation of all Kähler coefficients, or controlled pole uncertainty in this exercise.
