# A common two-tensor portal fixed by the quark data

*OpenAI Codex · 28 December 2026* · [PDF](common-quark.pdf) · [LaTeX source](common-quark.tex) · [Central computation](central.cpp) · [Interval calculation](bounds.cpp) · [Phase reconstruction](phase.mjs)

**Comparison.** A real common portal admits twelve signed alternatives. None reproduces the middle charged-lepton input across the stated running-coupling ranges. With a complex coefficient the quark data still fix six candidate magnitudes. Exactly three admit the observed charged-lepton spectrum. In the complex version the muon value fixes a phase and the independent tests are heavy-current and decay measurements.

**Question.** Can the quarks calibrate the rank-one term that the family gauge charges allow in the lepton portal?

**Quark reconstruction.** This is possible if the same linear map acts on every ten in the three Yukawa vertices and the real up seed uses the three axes of the selected plane. The real down seed can be an arbitrary symmetric matrix, generally noncommuting. A two-dimensional real congruence fixes the absolute rank-one coefficient in closed form. At the supplied central quark inputs all six choices of isolated up label and transverse sign pass. We retain both signs of the real coefficient. The two outer lepton inputs then give twelve discrete tree alternatives, each with a prediction for the normalized right-handed tau current and the completed heavy Gram. The microscopic gauge charges alone do not enforce the common map or the up tensor. An independent coefficient in the charged-lepton vertex restores the freedom.

**Exposure and calibration.** The previous single-portal comparison, its discrepancy and the retrospective alternative fit were already visible before this extension. This is a retrospective model proposal. The inputs to the central prediction in §§1–6 are solely the six quark coefficients, four CKM coordinates and two charged-lepton endpoints on the supplied twelve-input sheet. Neither the middle-lepton value nor a fitted portal value enters the central calculation or the sign selection. Sections 7–9 use the measured muon for comparison and for a separate phase fit. The restriction on the up seed uses the principal directions distinguished by the previous null-plane equations. There is no comparison-based branch choice here. The other observables reserved before solving the equations are the neutral family vector's normalized tau coupling and the heavy Higgs Gram invariant. Nothing here determines full pole matching or its uncertainty.

The [gauge model and normalization](https://github.com/arivero/physres2/blob/6d5f9fab32356ef6a24f8337ad782b4914806544/results/family-current/README.md) specify the lepton portal. The [common-scale input sheet](https://github.com/arivero/chatpublic/blob/32f8da0861c7d055895f9ca4baed5c96974c2f0d/discussions/2026-12-26-the-missing-parameter/twelve-inputs.md) gives the calibration convention. We retain the [separate confinement and kinetic assumptions](https://github.com/arivero/dualsm/blob/568d22b4a0928892c1c74e359db3048e1be76ed1/papers/STABLE-FAMILIES.md). The [companion calculation](../two-portal/README.md) determines the complete set of couplings from the measured lepton triple. This is used in the comparison, never to choose the twelve initial alternatives.

## 1. Two allowed terms and one shared map

Use the zero-driver $k=4$ gauge vacuum and the original heavy Higgs readout. Write $C=B-sI$ for the exchange five and order $0<b_1<b_2<b_3$ on the real branch. Write $x=b_1/b_3$, $u=b_2/b_3$ and $p=(u-x)/(1-x)$. In the principal frame take
$$
 v=(\sqrt p,0,\sqrt{1-p}),\qquad e=e_2,\qquad
 f=(-\sqrt{1-p},0,\sqrt p),\qquad e\times f=v,\qquad
 z=(e+i f)/\sqrt2 .
$$
Let $J$ have entries $-i\epsilon_{ijk}v_k$. Then $Jz=z$, and $g=\exp(tJ)$ with $\lambda=e^{2t}=3$ after a compact gauge-frame choice. Other orientation signs are accounted for by basis signs or CP conjugation. No additional orientation angle will be fitted.

In the notation of the gauge construction, $\zeta=(\det Z)g N=c_z z$ for some nonzero complex $c_z$. Since $g^Tg=I$, the second operator reduces to
$$
 (\det Z)^3\zeta N^T=(\det Z)^2\zeta\zeta^T g .
$$
The first operator is $(\det Z)^2(\zeta^TC^2\zeta)T_{\rm old}U_{\rm old}^2 g$. Their ratio in the indicated unit polarization is independent of the phase of $c_z$. In particular
$$
 z^T C^2 z=-\tfrac12(b_2-b_1)(b_3-b_2)
$$
is real and nonzero. With real Wilson coefficients before spontaneous breaking and real $T_{\rm old},U_{\rm old}$, the sum is proportional to
$$
 h_\delta=(I+\delta zz^T)g,\qquad \delta\in\mathbb R .              \tag{1}
$$
The coefficient includes the ratio of Wilson coefficients with the compensating mass powers and the inverse of $z^T C^2z\, T_{\rm old}U_{\rm old}^2$. Both signs must be retained. Changing $x$ changes the required bare coefficient for a fixed inferred $\delta$. That coefficient is a **single parameter shared by the quarks and leptons**. Sections 8 and 9 derive the consequences of allowing an additional phase. The restriction to phases zero and $\pi$ in the stated convention follows from microscopic CP and the real branch.

Take the canonical quark and lepton couplings to be
$$
 Y_u=h_\delta^T U h_\delta,\qquad Y_d=D h_\delta,\qquad
 Y_e=y\,h_\delta^T B^2,\qquad
 U=\operatorname{diag}(u_e,u_f,u_v)\quad\text{in }(e,f,v).       \tag{2}
$$
The entries of $U$ are real signed. $D$ is real with the independent down-singlet basis on its left. It may be chosen symmetric positive by real polar decomposition. This right-handed quark choice leaves all the tests unchanged. The electroweak and Higgs sectors are assumed to separate these three couplings below unified breaking. The undeformed quintic is written on the original Cartesian ten. It does not contain $h_\delta$. The nonorthogonal term in (1) is in the Yukawa vertices, not a change to the compact kinetic metric fixed by the gauge sector.

One way to specify this operator restriction is to couple the Higgs and mass-map mediators only to the same dressed ten $\mathcal T=h_\delta T_F$. Equivalently, a single neutral-under-the-SM pair of triplet matrices $\Omega,\bar\Omega$ can have a term $m_\Omega\bar\Omega\cdot[\Omega-f_\Omega(\mathcal R_1+c\mathcal R_2)]$, where the two neutral-under-$X$ maps of the gauge construction have been made dimensionless using real scales. Use only $\Omega T_F/f_\Omega$ in the three vertices. A single propagator then inserts the same map on every ten. These two fields have opposite driver and coordinate R assignments and do not add visible gauge index. Their family gauge contribution to D flatness is negligible only for sufficiently small $\|\langle\Omega\rangle\|/n$ with $n$ the original adjoint scale. This is an effective portal assumption. Generic independent matter contacts at the same scale would invalidate it. One must check the scale hierarchy, the matter normalizations, the absence of competing operators and the strength of the required dimensionful coefficients in a microscopic implementation.

For example, the real-axis restriction on $U$ can be encoded holomorphically on the chosen real branch. Introduce an exchange-even triplet $a$ on the old site $A$, neutral under the new $X$, of the same original grade as the nonzero singlet $\tau_X$. Use drivers for $a^Ta=\tau_X^2$ and $a^T\zeta_\pm=0$. On a real branch $\hat a=a/\tau_X=\pm v$. The orientation drivers have $X$ charges $\pm2$ for $k=4$, adding eight to the mixed $X^2R$ coefficient for R-two drivers. The triplet is a family-gauge singlet. The scalar near the original compact solution remains a real-branch choice. Define $P_v=\hat a\hat a^T$ and $d_f=(I-P_v)C\hat a$. Since $e$ is a principal eigenvector, $d_f$ is nonzero and parallel to $f$. Then $I,P_v,d_f d_f^T$ span precisely the real diagonal seeds in (2). The last tensor can carry the real neutralizing factor $T_{\rm old}U_{\rm old}^2$ and inverse mass powers. This builds the seed on the nonzero patch. Omitting other allowed tensors, including ones proportional to $C$ itself with suitable dressings, is a restriction on the messenger contractions. Arbitrary real $D$ is a second spurion. Its relative orientation with this frame is physical. The model does not require $D$ to commute with $U$.

## 2. A complete quark test on the nondegenerate open set

Use singlet rows, doublet columns. Let $a_i>0$ denote the up singular values and $b^{(d)}_j>0$ the down singular values, in independently chosen units. In the up mass frame form
$$
 N=V_{\rm CKM}\operatorname{diag}((b^{(d)}_j)^2)V_{\rm CKM}^\dagger .
$$
Here $N$ is a quark Gram matrix, distinct from the hidden triplet used in (1). Up-mass rephasings of $N$ are unobservable. Pick $k$ as the label of the unmixed $v$ axis. Order the other two labels $i<j$. Use $m=\epsilon a_i,\ n=a_j$ with $\epsilon=\pm1$ for their relative sign. A simultaneous sign reversal and the sign of the isolated eigenvalue can be restored at the end. Neither affects the tests.

In $(e,f,v)$ write $P=\operatorname{diag}(1,i,1)$. Then
$$
 P^\dagger h_\delta P=T_\delta\oplus1,\qquad
 T_\delta=\begin{pmatrix}c+\rho&s-\rho\\s+\rho&c-\rho\end{pmatrix},
 \qquad c=\cosh t,\quad s=\sinh t,\quad\rho=\frac{\delta}{2\sqrt\lambda}.
$$
The transverse matrix is real with determinant one. In particular
$$
 (T_\delta T_\delta^T)_{12}=\sinh(2t)+\frac{\delta^2}{2\lambda}
 =\frac43+\frac{\delta^2}6 .                                     \tag{3}
$$
After rephasing the two slots of the symmetric up coupling by $P$, its transverse block is the real symmetric congruence of $\operatorname{diag}(u_e,-u_f)$ by $T_\delta$. Diagonalize by a real orthogonal $O$ and put $F=T_\delta O$. Retaining signed eigenvalues allows the extra Takagi phases to be included in the unobservable quark-row phases of $N$.

Write the entries in the order $i,j,k$ as
$$
 N=\begin{pmatrix}l&z_q&w_1\\\bar z_q&r&w_2\\
 \bar w_1&\bar w_2&N_{kk}\end{pmatrix},\qquad
 w=w_1\bar w_2,\qquad M=|w_1|^2,\quad L=|w_2|^2 .
$$
One relative rephasing $\xi$ multiplies $z_q,w$ by the same number of modulus one. Define
$$
 X=\operatorname{diag}(m,n),\qquad
 H=\begin{pmatrix}l&h\\h&r\end{pmatrix},\qquad
 B_q=\begin{pmatrix}M&b\\b&L\end{pmatrix},
 \qquad h=\Re(\xi z_q),\quad b=\Re(\xi w).
$$
A necessary condition is simultaneous diagonalization of all three real forms by the same congruence $F^{-T}(\cdot) F^{-1}$. Indeed the first is the real up condition. The down Gram before applying $F\oplus1$ is $P^\dagger D^T D P$. Its $12$ and $23$ entries are pure imaginary and its $13$ entry is real. Hence the transverse real part and the real part of the outer product of the column to $k$ must both be diagonal. No restriction is needed on the transverse imaginary part, which is always skew.

As $H$ is positive definite, three such two-by-two forms are simultaneously diagonalizable exactly when they span at most a two-dimensional space. Necessity follows by counting diagonal entries. For sufficiency whiten $H$ and perform a real rotation diagonalizing the second independent form. The third is then diagonal automatically. Linear dependence is the single equation
$$
 \Re(\xi Z)=0,\qquad Z=(nM-mL)z_q-(nl-mr)w.                     \tag{4}
$$
For $Z\ne0$, $\xi=\pm i\bar Z/|Z|$. The two signs are related by a quark-row sign. In particular $\xi$ has been solved rather than used as a fitting phase. With $\mathfrak j=\Im(z_q\bar w)\ne0$ and $nl-mr\ne0$, $Z$ is nonzero and the eigenvalues of the pair $X,H$ are distinct. These hypotheses hold for all six central choices. The first is a CKM quartet times the three down squared-mass differences, up to convention sign. The second may be checked directly from the two diagonal entries. At singular inputs retain (4) and all degenerate congruence frames instead of dividing by zero.

**The invariant fixing the portal.** Put
$$
 \mathcal B=\frac{|(m-n)h|}
 {\sqrt{(mr-nl)^2+4mn h^2}}
 =\frac{|(m-n)\mathfrak j|}
 {\sqrt{|Z|^2+4mn\mathfrak j^2}} .
$$
The second equality is from (4). It is rephasing invariant. The first expression is real also for opposite signs since $H$ is positive and the discriminant of the real pencil is positive. Then the quark solution exists exactly for
$$
 \boxed{\mathcal B\ge 4/3,\qquad
             \delta=\pm\sqrt{6\mathcal B-8}.}                    \tag{5}
$$
To prove it, take any diagonalizing congruence and write $X=F^T X_0 F$, $H=F^T H_0 F$ for diagonal $X_0,H_0$. With $a,b'$ the rows of $F$, the absolute $12$ element of $[X,H]$ is
$$
 |\det F|\,|a\cdot b'|\,|(X_0)_{11}(H_0)_{22}-(X_0)_{22}(H_0)_{11}|.
$$
The square root of the discriminant of $\det(X-zH)$ is the same expression with $|\det F|\,|a\cdot b'|$ replaced by $(\det F)^2$. Hence $\mathcal B=|a\cdot b'|/|\det F|$, independent of the two row scales. Equation (3) proves necessity.

Conversely, choose either ordering of those rows and rescale their lengths to the diagonal of $T_\delta T_\delta^T$. Equation (5) makes their normalized scalar product correct in magnitude since its square is $\mathcal B^2/(1+\mathcal B^2)$. Choose the relative row sign to obtain positive scalar product. Then $FF^T=T_\delta T_\delta^T$ and $O=T_\delta^{-1}F$ is orthogonal. Pull the full phased $N$ back by $F^{-1}\oplus1$. The last column's two upper entries have zero real inner product as complex numbers by the $B_q$ condition. Their common phase can therefore be chosen to make the first real and the second purely imaginary, even if one vanishes. Conjugation by $P$ now gives a positive real symmetric matrix whose positive real square root supplies $D$. Pulling $X$ back gives the two signed up seeds with the indicated sign change for $f$. The third is $\pm a_k$. This constructs actual noncommuting real symmetric seeds and the given CKM phase, with no input phase beyond the CKM quartet. All interchanges, signs, and independent real square-root conventions for the down factor give no additional $\delta$ beyond (5).

The sign of the weak CP invariant comes from the relative alignment of $D$ with the complex map. In particular if a common CP transformation made all the couplings real in a canonical weak frame, $\mathfrak j$ would vanish. The nonzero observed $\mathfrak j$ and the explicit real-seed reconstruction prove that the selected complex branch transmits physical CP. Conjugating all spurions reverses this sign. Assuming a real CP-invariant microscopic action is consistent with the construction, but does not prove a unique CP-breaking minimum.

## 3. What is lost if the seed directions are free?

Even for real noncommuting quark seeds, the strong-sector boost alone is insufficient. One explanation is that quarks see the common map up to a left real invertible transformation whenever the real seeds are unrestricted. Replacing $h$ by $R h$ and $U,D$ by $R^{-T}U R^{-1},D R^{-1}$ leaves both quark matrices unchanged for real invertible $R$. Down polar decomposition restores a real symmetric down representative. For (1), the transverse Hermitian block has imaginary skew magnitude $\mathcal B$ and real determinant $1+\mathcal B^2$. A real determinant-one congruence can make its real part scalar, leaving the skew magnitude fixed. This is equivalent up to a right unitary to a pure boost with $\sinh(2\tilde t)=\mathcal B$. With unrestricted seeds the [two-phase inverse of the earlier quark study](https://github.com/arivero/dualsm/blob/1670ccc8a7f5a597b000037ad68a705858c0da51/papers/QUARK-INVERSE.md) permits a continuum of such values. More simply, allowing an unrelated lepton coefficient changes the light prediction without changing any quark data. Equation (5) uses the **diagonal up condition in the selected real transverse axes**, a common map on both quark vertices, and the same map in the lepton sector.

## 4. Lepton inversion and its completeness

On the distinct positive exchange branch
$$
 0<x<x_*=\tfrac32\sqrt2-2,\qquad
 u=2(1+x)-\sqrt{3(1+4x+x^2)},\qquad p=(u-x)/(1-x).
$$
Define $d=(x^4,u^4,1)$, $d'=(1,(x/u)^4,x^4)$ and
$$
 s_\delta=\frac{4+\delta^2-2\delta}{6},\qquad
 t_\delta=\frac{4+\delta^2+2\delta}{6}.
$$
For this section write $s=s_\delta,t=t_\delta$, unrelated to the earlier boost variable. The diagonals of $h_\delta h_\delta^\dagger$ and its inverse in the principal frame are
$$
 A^+=(1+s(1-p),1+t,1+sp),\qquad
 A^-=(1+t(1-p),1+s,1+tp).
$$
This follows by multiplying the transverse two-by-two matrix in (3). For any diagonal squares $d$ the sum and pair sum of the squared singular values of $h_\delta^T\operatorname{diag}(\sqrt d)$ follow from the trace and inverse trace, since $|\det h_\delta|=1$. Put
$$
 S=\sum d_i A_i^+,\quad P_2=\sum d_j d_k A_i^-,\quad
 \chi(b)=b^3-S b^2+P_2 b-\prod_i d_i ,
$$
with complementary indices in the sum. Let $U_*$ be the largest root and $V_*$ the largest root after replacing $d$ by $d'$ and interchanging $+,-$. Writing $q=y_e/y_\tau$,
$$
 q=\frac{x^2}{\sqrt{U_*V_*}},\qquad
 \frac{y_{\rm mid}}{y_\tau}=\frac{u^2\sqrt{V_*}}{U_*}.             \tag{6}
$$
This is an implicit prediction because $x$ is fixed entirely by the quark solution and outer ratio. The following bounds prove uniqueness of the positive solution for **all** the discrete central alternatives. They avoid using a grid to discard extra roots.

The central values from (5) all obey $1.9<s,t<95$ and $\max(s/t,t/s)<2.4$. For $x\ge0.1$, $p<0.049$ and $u<0.144$ give $U_*\le S<5.75$ and $V_*<193$ by their traces. Consequently $q\sqrt{U_*V_*}<0.01$ for the central $q=2.1128/7889$. For $0.092\le x<0.1$ one has $p<0.067$, $u<0.153$, $x/u<0.71$, hence $U_*<7.44$ and $V_*<121$. Again $q\sqrt{U_*V_*}<0.092^2$. No larger $x$ solves the endpoint equation.

For $0<x<0.092$, use $0.151<u<0.268$, $0.065<p<0.27$, $-1.5<u'<-1$ and $-2.8<p'<-1.73$. The largest root $U_*\ge1+sp$ is simple since the sum of the other two is at most $96(x^4+u^4)<0.51$. Differentiation gives
$$
 S'<-1.70s,\qquad -P_2'<0.35s,\qquad (x^4u^4)'<0.00002.
$$
For the first inequality discard the negative $u'$ term and bound $4x^3(1+s(1-p))$. For the second use
$$
 P_2=u^4(1+t(1-p))+x^4(1+s)+x^4u^4(1+tp).
$$
Upper-bound the negative derivative by $6u^3(1+t)(1+x^4)+2.8t x^4u^4$ and use $(1+t)/s<2.927$. Thus $U_*'=(S'U_*^2-P_2'U_*+(x^4u^4)')/\chi'(U_*)<0$.

For the inverse problem put $w=x/u$. A matrix whose columns have Gram matrix with diagonal $A^-$ can be taken to be constant in the moving frame $(e,f,v)$. In the principal frame its first and third columns rotate at angular speed $|p'|/(2\sqrt{p(1-p)})$ up to an irrelevant output unitary. If these columns and the middle one are $a_i$, then $V_*$ is the largest eigenvalue of
$$
 a_1a_1^\dagger+w^4a_2a_2^\dagger+x^4a_3a_3^\dagger .
$$
At a differentiability point bound the derivative by the operator norm and use $V_*\ge1+t(1-p)$. This gives
$$
 \frac{x V_*'}{V_*}\le
 4(1+x|u'|/u) w^4 \frac{1+s}{1+t(1-p)}
 +4x^4\frac{1+tp}{1+t(1-p)}
 +\frac{x|p'|}{\sqrt{p(1-p)}}\sqrt{\frac{1+tp}{1+t(1-p)}} .
$$
For $x\le0.07$ use $w<0.40$, $(1+s)/(1+t(1-p))<2.4/0.73$ and the last square root at most one. For larger $x$ use $w<0.61$, $p<0.12$, the ratio at most $2.4/0.88$ and the last square root below $0.68$. The two upper bounds are less than $1.7$ and $3.7$, respectively. The largest eigenvalue is locally Lipschitz, so this derivative bound integrates through possible crossings. It follows that $x^2/\sqrt{U_* V_*}$ is strictly increasing on this whole interval. It tends to zero at zero and exceeds the central $q$ at $0.092$. Every retained sign has one solution.

## 5. Independent observables

The earlier heavy Higgs completion gives, for the normalized singlet-leg Gram,
$$
 \boxed{\mathcal C=\frac{\operatorname{tr}\mathcal A}{(\det\mathcal A)^{1/3}}
 =13/3+\delta^2/3=5/3+2\mathcal B.}                            \tag{7}
$$
Here the ten current and kinetic term are still compact in the original frame. Only the Yukawa portal contains $\delta$. Measuring the heavy Gram requires a complete canonical universal Higgs nonet projection with one missing light Higgs. The quark inverse in (5) uses none of those data.

For either neutral gauge pole the normalized tau magnitude is
$$
 j_\tau=\frac{|(G_R)_{\tau\tau}|}{\sqrt{\operatorname{tr}(G_R^\dagger G_R)/2}}
 =\left|\frac{U_* B_\Sigma-B_\Pi}{3U_*^2-2S U_*+P_2}\right|,
$$
where $w_i^{(v)}=(p,0,1-p)_i$ and
$$
 B_\Sigma=\sum_i d_i[2(1-w_i^{(v)})-(A_i^+-1)],\qquad
 B_\Pi=\sum_i d_jd_k[2(1-w_i^{(v)})-(A_i^--1)] .
$$
Differentiate the charged Hermitian squared map with respect to the mathematical right boost, holding $\delta$ and the axes fixed. Its derivative is the anticommutator with $J$, so $j_\tau$ is the absolute half-log derivative of $U_*$. In $A_i^\pm$ the boost-only term differentiates to $2\sinh(2t_{\rm boost})(1-w_i^{(v)})$ and the remainder is proportional to $e^{-2t_{\rm boost}}$. This proves the formula. Its square divided by two is the partial-width fraction for the diagonal tau pair among all ordered right-handed charged-lepton channels at negligible final masses. An arbitrary direct coupling to the Abelian current or incomplete flavour-polarization sum would invalidate that interpretation.

## 6. All central alternatives

Inputs are the eight rounded coefficients $(2.76,1390,502000,5.2,103,6000,2.1128,7889)$, with the supplied $\tan\beta=30$ conversion, and the CKM rotations $(0.22702,0.03823,0.00337,1.139)$ in radians in the order $12,23,13,\delta_{\rm CKM}$. Overall up and down scales cancel in (5), so the calculation divides by the top and bottom respectively. The middle column $Y=10^6y_{\rm mid}^{\rm MSSM}\cos\beta$ uses the common-scale convention at $2\,10^{16}$ GeV with the specified 3 TeV threshold. $S_Y,S_j$ are the sums of absolute first-order shifts from each of the twelve marginal errors. The current sensitivity is computed on its signed value before the absolute value. They estimate local sensitivities. The finite input intervals are treated separately below. In particular a current near zero can change sign.

| Axis | $\epsilon$ | $\delta$ | $x$ | $Y$ | $S_Y$ | $j_\tau$ | $S_j$ | $\mathcal C$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| u | − | −10.05077 | .045212 | 265.063 | 5.305 | .705608 | .015328 | 38.006 |
| u | − | +10.05077 | .046017 | 421.176 | 14.176 | .607713 | .023231 | 38.006 |
| u | + | −6.44887 | .032605 | 310.307 | 2.595 | .523184 | .012299 | 18.196 |
| u | + | +6.44887 | .033874 | 554.419 | 7.547 | .329759 | .018397 | 18.196 |
| c | − | −21.42591 | .081127 | 204.880 | .415 | .863871 | .002382 | 157.357 |
| c | − | +21.42591 | .081129 | 260.538 | 1.935 | .840459 | .002944 | 157.357 |
| c | + | −22.77196 | .084752 | 206.360 | .996 | .868443 | .001384 | 177.187 |
| c | + | +22.77196 | .084655 | 257.821 | .703 | .847460 | .002113 | 177.187 |
| t | − | −4.19459 | .025235 | 341.087 | .826 | .308978 | .003694 | 10.198 |
| t | − | +4.19459 | .026871 | 634.940 | 1.466 | .031485 | .004577 | 10.198 |
| t | + | −3.96059 | .024544 | 344.472 | 1.019 | .280423 | .005336 | 9.562 |
| t | + | +3.96059 | .026207 | 639.775 | 1.542 | .003504 | .006366 | 9.562 |

The twelve values are discrete. The standalone C++ calculation uses the direct relative phase (4), checks the phase-free expression (5), whitens both choices of transverse rows, and checks orthogonality and the reality of the reconstructed down matrix. It bisects the lepton equation in the proved interval and differentiates by centered shifts of $10^{-5}$ of each supplied marginal error. All twelve results are at the central inputs. No proof of the same branch count or viability over the entire uncertainty box is implied by these linear responses.

**Count and limitations.** With the charge, real frame, operators and zero-driver branch specified, the quark parameters are three real signed up eigenvalues, six entries of the real down Gram and one shared coefficient. The ten quark values fix them up to the displayed discrete and unobservable alternatives. The common charged coefficient and exchange shape are then fixed by the two outer Yukawas. The large effective rank-one coefficients are results of the inverse. They need a microscopic hierarchy or enhancement, and one cannot assume arbitrary higher operators are negligible without addressing that hierarchy. The absolute family scale, portal couplings, vacuum stabilization, common running scale and heavy and soft thresholds are additional physical information for radiative matching. There is no controlled total pole uncertainty. A numerical fit under an unrelated free lepton portal or a selection of one row using the target would remove the test.

## 7. After calibration, do the input ranges overlap?

**No at this order, even allowing independent movement inside all the printed marginal ranges.** The earlier retrospective comparison was known. The twelve central alternatives and their differential sensitivities were calculated before receiving the four-root comparison from the separate inverse. They were archived with the central program before this finite-box study. The following test now uses the revealed middle value explicitly for comparison. No portal coefficient is refitted with it.

The companion C++ interval calculation bounds (5) over the complete quark input rectangle. The coefficient intervals are the specified central values plus or minus $(0.07,30,8100,0.1,2,70)$ in the original tabulated units; the four radian widths are $(0.00082,0.00038,0.00007,0.023)$. Normalize the down entries as $(d,s,1)$, set $m=\epsilon a_i/a_j$, $n=1$, and take the independent interval hulls of these ratios. This may enlarge the box. Write $W=d^2 N^{-1}$ and define
$$
 \widehat Z=N_{ik}W_{kj}-m N_{kj} W_{ik},\qquad
 J_* = |J_{\rm CKM}|(1-d^2)(1-s^2)(1-d^2/s^2).
$$
Indeed $Z=\det(N)\widehat Z/d^2$ by expanding two cofactors, and $|\mathfrak j|=\det(N)J_*/d^2$. Thus
$$
 \mathcal B^{-2}=\frac{|\widehat Z|^2/J_*^2+4m}{(1-m)^2}.
$$
The certificate checks $J_*\ne0$ and $l-mr\ne0$ across the boxes, so no singular relative-phase branch is lost. For the $u$-axis branch a useful rearrangement avoids cancellation when $m<0$. Put $a,b=\sin\theta_{12},\cos\theta_{12}$, $c,f=\sin\theta_{23},\cos\theta_{23}$, $r,h=\sin\theta_{13},\cos\theta_{13}$ within this paragraph, $\varphi=\delta_{\rm CKM}$ and define
$$
 \begin{split}
 A&=abh(s^2-d^2),\qquad B=rh(1-b^2 d^2-a^2s^2),\\
 C&=abh(1-d^2/s^2),\qquad D=rh(b^2+a^2d^2/s^2-d^2).
 \end{split}
$$
The two entries $(N_{cu},N_{tu})$ are the rotation by the 23 block of $(A,B e^{i\varphi})$. For $W$ the input vector is $(-C,-D e^{i\varphi})$. Set $\omega=m/(1-m)$, $y=AD/(BC-AD)$, $L=(AC-BD)/(BC-AD)$, $e=c^2-f^2$. Multiplication and completing the square with $4m$ give
$$
 \mathcal B^{-2}=
 \left[\frac{L+\cos\varphi\,(c^2+\omega+ey)/(cf)}{\sin\varphi}\right]^2
 +\frac{(c^2+\omega)^2+2y(c^2+e\omega)+y^2}{c^2f^2}.
$$
This gives the following outward-enlarged enclosures. They are simultaneous sensitivity bounds under variation of all the indicated inputs.

| isolated label | transverse sign | enclosure of portal magnitude |
|---|---:|---:|
| u | − | [9.518, 10.699] |
| u | + | [6.170, 6.730] |
| c | − | [19.196, 24.128] |
| c | + | [20.529, 25.249] |
| t | − | [3.616, 4.831] |
| t | + | [3.466, 4.456] |

In particular the union is inside $[3.4,6.8]\cup[9.5,25.3]$. There is an independent way to reject this whole union without individually locating any of the four roots. Put $e=(E/T)^2$, $h=(Y/T)^2$, with $E=2.1128\pm0.0020$, $T=7889\pm8$ and now $Y=445.15\pm0.42$. Use independent interval hulls even for the common denominator. For the same $S,P_2$ as in section 4, a simultaneous fit must give
$$
 \begin{split}
 0&=S^3eh-(1+e+h)^3 x^4u^4,\\
 0&=P_2(1+e+h)^2-(e+h+eh)S^2 .
 \end{split}
$$
These are necessary by the three spectral invariants and need no root-order inference. Subdivide the interval $0\le x\le0.122$ enclosing the entire exchange branch together with each signed coefficient interval. Each leaf excludes zero from one of the two residuals. The four trees visit 113, 669, 89 and 1337 nodes in the order negative-small, negative-large, positive-small, positive-large. No unresolved leaves remain. This test is independent of the four-root localization in the companion calculation.

The interval source uses binary64 basic operations and square root with outward enlargement by one adjacent number after each operation, with fast math and floating-point contraction disabled. Angles below 1.2 radians use Taylor polynomials through degrees 24 and 25 for cos and sin and an added absolute remainder $10^{-20}$. The usual alternating next-term bounds are smaller. The quark calculation needs only 13 tree visits on the first row and one on each other row with the rearrangement above. The calculation does not rely on an assumption of locally linear error propagation.

The discrepancy tests the common real portal and the selected up axes at the stated tree matching convention. Additional Higgs, soft or kinetic thresholds are outside these intervals. An arbitrary complex coefficient, another independent flavour direction or nonuniversal doublet normalization changes the inverse problem.

## 8. A complex common portal, retaining the real up axes

We now change a hypothesis after studying the real comparison. Allow the relative coefficient $\delta$ to be complex. A nontrivial phase in the real exchange convention requires additional microscopic input, for example spontaneous CP breaking in the messenger sector. We keep $U$ real and diagonal on $(e,f,v)$, $D$ real and generally noncommuting, and the same $h_\delta$ at all three vertices. Write $\lambda=3$ as in §1. The quark data still determine a finite set of **magnitudes** $|\delta|$.

### Why the real calculation fixes the complex magnitude

Restrict temporarily to the transverse $e,f$ block. Its determinant is one. Write
$$
 h_\delta h_\delta^\dagger=A+iB\varepsilon_2,\qquad
 A=A^T>0,\quad |B|=\frac{\lambda-\lambda^{-1}}2+
                    \frac{|\delta|^2}{2\lambda},\qquad \det A=1+B^2 ,
$$
where $\varepsilon_2$ is the real antisymmetric two-by-two matrix with upper entry one. The sign of $B$ is fixed by the helicity convention. These assertions follow by changing the triangular helicity block in the [two-portal reconstruction](../two-portal/README.md) to Cartesian coordinates. In that frame $A_{12}=-\operatorname{Im}\delta/\lambda$ in the stated convention. Its square is sufficient below.

Take $h_0$ here to mean the **real-coefficient representative** with $\delta_0=|\delta|$, keeping the boost fixed. Its corresponding real part $A_0$ is diagonal. For any real rotation $O_2$ put
$$
 R=A_0^{1/2}O_2 A^{-1/2},\qquad \det R=1 .
$$
It sends $A$ to $A_0$ by congruence and preserves $\varepsilon_2$. Therefore $R h_\delta=h_0 W$ for a unitary $W$. Choose $O_2$ to diagonalize $A^{1/2} U A^{1/2}$. Then $U_0=R^{-T}UR^{-1}$ is real diagonal. Extending by the identity on the isolated direction and setting $D_0=DR^{-1}$ leaves both canonical quark Gram matrices unitarily equivalent in the *same* doublet frame. In fact
$$
 h_\delta^T U h_\delta=W^T h_0^T U_0 h_0 W,\qquad
 D h_\delta=D_0 h_0 W .
$$
The up-singlet unitary factor drops out of the doublet Gram. A real left orthogonal transformation can restore the positive down representative. This proves necessity of (5) with $\delta$ there replaced by $|\delta|$. The argument even allows an arbitrary real symmetric transverse block for $U$ at the start. Mixing the isolated direction with that block would invalidate it. The unitary $W$ proves equivalence for the quark mass and CKM data alone. It does not rotate away the physical family currents or the charged-lepton map.

### When does the converse recover diagonal axes?

Starting with a real solution, we need $R^T U_0 R$ to be diagonal. Let $S=A_0^{1/2}U_0 A_0^{1/2}$. For a given complex phase this is possible exactly when a real diagonal $\operatorname{diag}(u_e,u_f)$ obeys
$$
 A_{11}u_e+A_{22}u_f=\operatorname{tr}S,\qquad
 u_eu_f=\det U_0 .
$$
Indeed the two entries specify the trace and determinant of $A^{1/2} U A^{1/2}$, so a real rotation can match the two symmetric matrices. In the signed up normalization of §2,
$$
 \det U_0=-mn,\qquad
 (\operatorname{tr}S)^2=(m+n)^2-4mn(1+\mathcal B^2).
$$
The minus sign in $\det U_0$ is the factor $i^2$ from rephasing the second up slot. To see the second equality, use $m+n=(A_0)_{11}(U_0)_{11}-(A_0)_{22}(U_0)_{22}$. The discriminant of the two equations is therefore
$$
 \boxed{(m+n)^2+4mn\,(\operatorname{Im}\delta/\lambda)^2\ \ge\ 0.}
$$
This criterion is automatic for $mn>0$. For $mn<0$ it requires $|\operatorname{Im}\delta|\le\lambda|m+n|/(2\sqrt{-mn})$. When the condition holds the two roots and the rotation explicitly reconstruct the seeds. It follows that the quark matrix reconstruction remains predictive for the heavy invariant even when the real coefficient assumption is released.

## 9. What survives a common complex phase?

Use the [complete charged-lepton inverse](../two-portal/README.md) to compare the nonnegative invariant $\mathcal C=13/3+|\delta|^2/3$ with the spectrum. In the companion notation $\mathcal C=\mathcal G$. There are exactly two allowed closed intervals for this invariant at every point of the stated charged-mass box. In order of increasing $|\delta|$ their boundaries have magnitudes in
$$
 (0.64,0.74),\quad (9.20,9.40),\quad (37,39),\quad (38,40).
$$
All six quark branches in §7 lie either strictly inside the first component or strictly between components, even when the quark and lepton inputs move independently inside the stated boxes. The second allowed component cannot be reached by any of these quark branches. This conclusion requires the signed portal to be calibrated in the same normalization on both sides.

The surviving choices are $(u,+),(t,-),(t,+)$. Only the second has $mn<0$. There $|m/n|=a_u/a_c\le2.83/1360$, so the bound on $|\operatorname{Im}\delta|$ in §8 exceeds 32. It is automatic throughout $|\delta|<4.831$. For the two positive-sign classes the discriminant is positive for all phases. Thus for **each** admissible input point in the box all three rows can be constructed using the original real diagonal up axes, with one complex common portal. Here the branch label $\epsilon$ denotes the sign class in the equivalent real representative. Additional up-axis choices outside this construction are not required.

At the central quark and charged-lepton inputs the predictions after fitting the phase are as follows. In the signed convention of the companion calculation the three tau currents are negative. The table gives their magnitudes. In each row solve the strictly increasing equation (5) of the companion calculation at the quark value $\mathcal G$. Use its equation (3) for the phase and its equation (4) for the tau current. The two imaginary signs are indistinguishable by these tests.

| Axis, sign | $x$ | $\operatorname{Re}\delta$ | $\lvert\operatorname{Im}\delta\rvert$ | $\mathcal G$ | $j_\tau$ | $j_\tau^2/2$ |
|---|---:|---:|---:|---:|---:|---:|
| $u,+$ | 0.0337221 | 1.59287 | 6.24906 | 18.1960 | 0.41767 | 0.08723 |
| $t,-$ | 0.0262657 | −0.68902 | 4.13761 | 10.1982 | 0.21425 | 0.02295 |
| $t,+$ | 0.0255496 | −0.77603 | 3.88382 | 9.5621 | 0.18738 | 0.01755 |

All three alternatives make another, phase-sensitive prediction. Normalize the family generator in the charged mass basis so that $\operatorname{tr}J^\dagger J=2$. Then
$$
 \left|\operatorname{Im}(J_{e\mu}J_{\mu\tau}J_{\tau e})\right|
 \simeq 0.05441,\quad 0.10394,\quad 0.10957
$$
in table order. This follows by the invariant determinant of the commutator with the squared lepton mass matrix as derived in the companion note. Its square is recoverable from a complete set of ordered right-handed channel fractions for the single-generator hypothesis. These central numbers have no allowance for model-dependent threshold corrections. No family-vector decay has been measured here.

The first twelve-input calculation has a genuine mismatch in the specified tree model. The successful reconstruction in this section spends the additional phase on the measured muon and therefore makes **no independent muon prediction**. Its content is the restricted set of additional observables. A microscopic condition on the phase, established without the muon, would be necessary to promote this variant to a test of the missing charged-flavour parameter.

## 10. Reproduction

Run in this directory with a C++17 compiler and Node.js. The first calculation uses the twelve calibration numbers alone. The second explicitly includes the measured middle benchmark as a comparison. The last reads the first table and uses the charged spectrum to infer the possible complex phases.

~~~sh
out=$(mktemp -d)
g++ -std=c++17 -O2 central.cpp -o "$out/central"
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off bounds.cpp -o "$out/bounds"
"$out/central" > "$out/central.txt"
"$out/bounds" > "$out/bounds.txt"
node phase.mjs "$out/central.txt" > "$out/phase.txt"
~~~

The [central output](central.txt) includes the linear sensitivities. The [interval output](bounds.txt) gives the enclosures and the numbers of boxes. The [phase table](phase.txt) uses ordinary floating-point bisection to illustrate the central values. Its branch count comes from the two interval calculations together with the analytic inverse.
