# A charge-four-thirds Ramond pole and its excited tower

Calculation for pages 2–4 of the Rivero plan. Tree level throughout.

## Result

In the specified heterotic vacuum, one neutral spacetime supercharge pairs the reflected scalar at gauge root \(\alpha=e_1+e_9\) with the very Ramond state exchanged when a charge \(+1/3\) scalar absorbs a charge \(+1\) gaugino. The two scalar–gaugino channels have a rank-one massless residue. For a common colour-singlet flavour probe the symmetric-flavour antitriplet \(B\) has reduced residue \(2/3\) and its antisymmetric-flavour sextet companion \(D\) has zero. This follows from the gauge action. Both states exist.

An independent test comes at the excited charged poles. Write \((S,U,T)=\alpha'(s,u,t)/4\), \(S+U+T=0\). At \(S=n=1,2,\ldots\), away from common zeros, crossed poles and kinematic zeros, the elastic **amplitude** residues obey

\[
 \frac{\operatorname{Res}\mathcal M_B}{\operatorname{Res}\mathcal M_D}
 =1-\frac{2T(1+T)}{3nU}.
\]

At the first level this reduces to \(1+2T/3\), giving \(2/3\) at right angles. The coupling and helicity factor cancel. This tests the left-moving level-one current correlator in addition to its Lie bracket. Each resonance sums over the allowed intermediate polarizations at that level. The calculation assumes fixed coherent external probes before any low-energy symmetry breaking.

## 1. Physical vertices and one choice of supercharge

Use the perturbative \(\mathrm{Spin}(32)/\mathbb Z_2\) heterotic string on \(T^4/\mathbb Z_2\times T^2\), with no reflected Wilson lines, generic spectator moduli in the orthogonal frame and \(v=(1/2,-1/2,0),\,V=(1^{15},-3)/4\). Then \(2(V^2-v^2)=2\). The six-dimensional parent and its two antisymmetric hypermultiplets are in [Aldazabal et al., Table 2](https://arxiv.org/pdf/hep-th/9706158#page=8). The [existing spin and lattice calculation](https://github.com/arivero/physres2/blob/bddbb10/results/scalar-projection/scalar-projection.tex#L104-L220) gives the even \(\mathfrak u(16)\) and odd \(120+\overline{120}\) gauge labels. The charge assignment \(x=-1\) and the identification of \(W=(5,3_c)+1_x\) are additional choices. Set \(Q_i=2/3\) at \(i=1,5,9,10,11,12\), \(Q_{16}=-1\), and \(-1/3\) elsewhere.

Take the left coordinate \(z\), right \(\bar z\), with \(X^\mu X^\nu\sim-(\alpha'/2)\eta^{\mu\nu}\log z\) in each chiral half, \(H_i H_j\sim-\delta_{ij}\log\bar z\) and superghost \(\varphi\varphi\sim-\log\bar z\). The currents satisfy

\[
 j_M(z)j_N(0)\sim \frac{\kappa(M,N)}{z^2}+\frac{j_{[M,N]}(0)}z,\qquad
 \kappa(M,N)=\tfrac12\operatorname{tr}_{32}(MN),\quad
 \kappa|_{\mathfrak{gl}(W)}=\operatorname{tr}_{16}.
\]

Use \(j_P=c_P:e^{iP\cdot Y_L}:\) for \(P^2=2\), \(Y_LY_L\sim-\log z\), and \(i\partial Y_L\) for Cartan currents. Choose unit roots with \(j_P^\dagger=j_{-P}\). The root phases implement the exterior algebra signs below. See [Fraiman, Graña and Núñez, Eq. (2.42) and §4](https://arxiv.org/pdf/1805.11128#page=42).

Suppressing the common \(c\tilde c\,e^{ikX}j_M\), representatives are

\[
 V^{(-1)}_{i}=N_b e^{-\varphi} e^{ir_i\cdot H},\quad
 V^{(-1)}_{\epsilon}=N_b e^{-\varphi}\epsilon\cdot\psi,\quad
 V^{(-1/2)}_{h}=N_f e^{-\varphi/2}\ell^\alpha S_\alpha e^{ih\cdot H}.
\]

The dotted conjugate uses \(\tilde\ell^{\dot\alpha}\bar S_{\dot\alpha}\) and \(-h\). Write \(k_{\alpha\dot\alpha}=\ell_\alpha\tilde\ell_{\dot\alpha}\). In the small Hilbert space the matter plus superghost weights are \(1\) on each side. In particular the Ramond weights add as \(3/8+1/4+3/8=1\). BRST closure requires \(k^2=0\), \(k\cdot\epsilon=0\) modulo \(\epsilon\sim\epsilon+\xi k\), and \(k\!\!\!/\ u=0\) on the spinor. Internal polarizations are transverse because \(p_R^{\rm int}=0\). The scalar lives at NS oscillator number \(1/2\), the fermion at R number zero. Only nonzero physical momenta are used for picture equivalence. For the chiral RNS construction see [Friedan, Martinec and Shenker](https://doi.org/10.1016/0550-3213(86)80006-2) and [Stieberger and Taylor, Eqs. (2.10)–(2.19)](https://arxiv.org/pdf/0708.0574#page=6). The latter uses disk conventions, so the heterotic sphere normalization is derived here.

Set \(r_1=(1,0,0),r_2=(0,1,0),r_3=(0,0,-1)\), \(L=(-,-,+)/2\), \(\rho_i=-L-r_i\). Choose the gaugino internal weight \(L\) and the other fermion \(\rho_i\). In the covariant five-sign notation one nonzero component uses

\[
 \lambda=(--;--+)/2,\qquad
 \psi_1=(++;-+-)/2,\quad \psi_2=(++;+--)/2,\quad
 \psi_3=(++;+++)/2 .
\]

Each has even minus-sign count. The two four-dimensional spin components contract with \(\epsilon_{\alpha\beta}\). The reflection phases \(e^{2\pi i h\cdot v}\) are even for \(\lambda,\psi_3\) and odd for \(\psi_1,\psi_2\), matching \(e^{2\pi i P\cdot V}\). Each \(r_i+L+\rho_i=0\). Conjugation reverses all three internal signs and one spacetime sign in each spin field to keep the GSO projection. Fixing \(r_i\) and the gaugino helicity selects one channel.

The preserved charge is \(\mathcal Q_\alpha=C_Q\oint (d\bar z/2\pi i)e^{-\varphi/2}S_\alpha e^{iL\cdot H}\), with no left current. Use the picture changer with matter term \(e^\varphi i\sqrt{2/\alpha'}\psi\cdot\bar\partial X\). The \(\mathcal Q\bar{\mathcal Q}\) OPE gives \(C_Q^2\sigma^\mu e^{-\varphi}\psi_\mu/\sqrt2\) in its simple pole. Picture changing and integrating on \(e^{ikX}\) gives \(C_Q^2\sqrt{\alpha'}\,k_{\alpha\dot\alpha}/2\). In the convention \(\{\mathcal Q_\alpha,\bar{\mathcal Q}_{\dot\alpha}\}=2k_{\alpha\dot\alpha}\),

\[
 C_Q=2(\alpha')^{-1/4},\qquad \frac{N_f}{N_b}=\frac{(\alpha')^{1/4}}{\sqrt2}.
\]

Indeed the scalar OPE with \(\mathcal Q\) has powers \(-1/2\) each from ghost and internal matter. Its \(-3/2\) picture residue has internal \(L+r_i=-\rho_i\). Changing to \(-1/2\) supplies \(\sqrt{\alpha'}\,k_{\alpha\dot\alpha}/2\) by the spin OPE. Conversely \(\bar{\mathcal Q}\) on this physical dotted fermion has coefficient \(C_Q N_f/N_b\) in picture \(-1\). Setting the two transition coefficients equal in unit state norms gives the ratio above. Up to single-state phases,

\[
 \mathcal Q_\alpha |S_i(P)\rangle=\sqrt2\,\ell_\alpha|\bar\psi_i^+(P)\rangle,\qquad
 \bar{\mathcal Q}_{\dot\alpha}|\bar\psi_i^+(P)\rangle
 =\sqrt2\,\tilde\ell_{\dot\alpha}|S_i(P)\rangle.
\]

The reversed actions vanish on this pair. The same charge relates \(A^-\to\lambda^-\) and \(\bar\lambda^+\to A^+\) with coefficient \(\sqrt2\ell_\alpha\), modulo vector gauge shifts. The other even internal weight \(L'=(+,+,+)/2\) gives the second supercharge. Since \(L'+r_3=-L\), the even scalar also reaches \(\bar\lambda^+\) under that charge, then \(A^+\) under the first. The meson vector is therefore compulsory. For \(r_1\) the conjugate second charge reaches the other reflected fermion. An amplitude obeys the graded sum of these single-leg variations by moving the conserved contour. No variation changes \(P\).

## 2. Canonical three-point product and massless pole

With all momenta incoming take \(S_i(X),\lambda^-(A),\psi_i^-(-P)\). In the exterior basis let \(f_{A X}{}^P=\langle P|[A,X]\rangle\). The current three-point function contributes \(f\) divided by the cyclic coordinate product, up to ordering sign. At pictures \((-1,-1/2,-1/2)\), the right internal, spin and ghost exponents add to \(-1\) on every pair. The ghost determinants cancel both coordinate products. The spin factor is \(\langle 2\,3\rangle\). Match the sphere constant \(\mathcal C\) to \(D_\mu=\partial_\mu-ig A_\mu^a T_a\). The zero-picture transverse vector in the scalar–vector–scalar vertex gives \(\mathcal C N_b^3\sqrt{\alpha'/2}=2g\) because \(\epsilon\cdot(k_1-k_3)=2\epsilon\cdot k_1\). Thus \(\mathcal C N_b N_f^2=\sqrt2g\). Equivalently a spacetime vector insertion between the two spin fields has the extra \(\sigma^\mu/\sqrt2\) and gives \(g\). No extra image multiplicity occurs for invariant unit untwisted states.

\[
 \mathcal M_3=\sqrt2g\,f_{A X}{}^P\langle2\,3\rangle,\qquad
 \mathcal M_{4,ij}\underset{s\to0}{=}
 \frac{2g^2\,K}{s}\sum_P f_{i}{}^P f_{j}{}^{P*}+O(s^0),\qquad
 K=\langle2|k_1|4].
\]

Strip a common scattering phase. On the branch \([12]=\langle34\rangle=0\) the sewn numerator is \(\langle2p\rangle[p4]=\pm\langle21\rangle[14]\ne0\) generically, \(p^2=0\). Use the CPT-conjugate right vertex and analytic continuation from generic momenta. Real collinear three-point momenta alone would give zero. The pole statement concerns the analytic amplitude.

Use \(x=e_1\wedge e_6,\ y=e_9\wedge e_2,\ A=E_{96},\ A'=E_{12}\). The indices \(1,9,10\) and \(2,6,3\) label corresponding up and down colours. Acting on both legs gives \(A x=+\alpha,\ A'y=-\alpha\), where the unit state \(\alpha=e_1\wedge e_9\) carries momentum \(e_1+e_9\). The incoming scalar and gaugino charges are \(1/3,1\). The all-incoming third vertex has charge \(-4/3\). Its crossed physical state is precisely \(\bar\psi_1^+(\alpha)\) reached by \(\mathcal Q S_1(\alpha)\). The probe gaugino and the gauge-neutral supercharge have different roles.

At fixed total \(P=\alpha\), the left conformal weight is exhausted by \(P^2/2=1\). No oscillator, gauge half-spinor, graviton-sector state or distinct root can enter. Untwisted OPEs carry no twist field. The right internal weight is fixed by \(r_1+L\), and the on-shell Weyl equation leaves one helicity. Thus the selected massless intermediate is unique even though the entire multiplet contains further states.

For the two **pair** inputs \((x,A),(y,A')\) the reduced Gram matrix is \(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\), eigenvalues \(2,0\). These inputs correlate different gauginos with different scalars. For the same gaugino on both scalar inputs take

\[
 J=(A+A'+E_{10,3})/\sqrt3,\qquad
 B=(x-y)/\sqrt2,\quad D=(x+y)/\sqrt2.
\]

Then \(JB=\sqrt{2/3}\,\alpha,\ JD=0\). The scalar eigenstates are respectively in \((15,\bar3)\) and \((10,6)\). Changing to the traceless colour probe \((A'-A)/\sqrt2\) exchanges the selection, with zero and unit squared matrix elements. Thus a zero with \(J\) supplies no sextet mass. For the mixed channel take \(c=(5,11,12)\) and \(J_{uc}=(E_{15}+E_{9,11}+E_{10,12})/\sqrt3\). It sends \(e_5\wedge e_{11}\) to \((e_1\wedge e_{11}-e_9\wedge e_5)/\sqrt3\), then the normalized mixed state to \(\sqrt{2/3}\,\alpha\). The two mixed components have different total winding in the exceptional frame. Their inclusive strengths add. To identify a coherent mixed state one must also transport the flavour reference.

Summing the selected gauge residues over normalized flavour or colour probes gives the Casimirs and projectors on page 3. Their eigenvalues are group identities. For even adjoint external pairs remove a possible singlet contraction by projecting orthogonally to \(\Omega=\sum_a|a\rangle\otimes T_a\) before tracing over probes. The commutator vertex annihilates \(\Omega\), so this leaves the gauge contribution unchanged. These chosen probes distinguish representation labels inside a larger gauge theory. They select neither a physical mass hierarchy nor an isolated Standard Model.

## 3. Four-point sphere and the massive poles

Use \(X(0),J(z),X^\dagger(1),J^\dagger(\infty)\) in that order, with \(X=B,D\) and right polarizations \(S_1,\lambda^-,S_1^\dagger,\bar\lambda^+\). Fix legs 1,3,4, integrate 2. Let \(s=-(k_1+k_2)^2,\ u=-(k_2+k_3)^2,\ t=-(k_1+k_3)^2\) in mostly-plus metric, and \((S,U,T)=\alpha'(s,u,t)/4\).

The right pictures are \((-1,-1/2,0,-1/2)\). The internal derivative on the third vertex has no right momentum to contract. Its other term is \(\sqrt{\alpha'/2}(k_3\cdot\psi)e^{-iH_1}\) up to phase. The internal exponentials, spin fields and ghosts give \((\bar z_{12}\bar z_{13}\bar z_{24}\bar z_{34})^{-1}\) before the \(c\)-ghost determinant. In particular the exponents on \(23\) cancel, \(+1/2-1/2=0\). The surviving right dependence is \(K/\bar z\) since \(\langle2|k_3|4]=-K\). The other common factors can be fixed by the massless pole above.

The left meromorphic correlator has no double poles at 0 or 1 because the even and odd currents are orthogonal. Its simple residues from the affine Ward identity are

\[
 \kappa(J^\dagger,[X^\dagger,[J,X]])=-\|[J,X]\|^2,\qquad
 \kappa(J^\dagger,[[J,X^\dagger],X])=+\|[J^\dagger,X]\|^2,
\]

where \(\|Y\|^2=\kappa(Y^\dagger,Y)\). Its value at infinity is 1 from the central term. In particular \(J^\dagger D=0\) and \(\|J^\dagger B\|^2=2/3\), so

\[
 L_D=1,\qquad L_B=1-\frac{C}{z(1-z)},\quad C=2/3 .
\]

The amplitude in the massless-pole convention is

\[
 \mathcal M_X=2g^2\frac{\alpha'}4 K I_X,\qquad
 I_X=\int_{\mathbb C}\frac{d^2z}{\pi}
 |z|^{-2S}|1-z|^{-2U}\frac{L_X(z)}{\bar z}.
\]

**Local check.** Expand near \(0\) with \((1-z)^{-U}=\sum_{m\ge0}a_m z^m\), \(a_m=(U)_m/m!\) in rising factorial notation. The integral of \(|z|^{2(n-1-S)}\) over a small disk has singular part \(1/(n-S)\). At \(S=0\) the angular integral keeps only \(-C/(z\bar z)\) in \(B\), giving \(+C/S\). The sign relative to the central term is thus fixed. For \(n\ge1\) the surviving terms give

\[
 [I_D]_{1/(n-S)}=a_{n-1}a_n,\qquad
 [I_B]_{1/(n-S)}=a_{n-1}a_n-C a_n\frac{(U+1)_n}{n!}.
\]

In the difference the extra \(1/z\) requires \(z^n\) and the extra \(1/(1-z)\) shifts the rising factorial. Dividing gives \(1-C(U+n)(U+n-1)/(nU)\), the ratio above. At \(n=1\) the coefficients are \(U\) and \(U[1-C(1+U)]\). For \(n\ge2\) the physical interior angles \(U=-1,\ldots,-(n-1)\) give zero in both polynomials. A finite continuation of the ratio there is not a measurement. Also exclude endpoint kinematics and crossed singularities. For generic physical \(-n<U<0\), \(T=-n-U\).

The first resonance is a charged Ramond sum with tree mass squared \(4/\alpha'\). For \(D\) its left excited current state \(j_{J,-1}|D\rangle\) has unit norm by the level-one commutator and \(J D=J^\dagger D=0\). It is Virasoro primary in this internal sector since \(L_1\) gives \(J D=0\).

**Angular check and spin content.** At \(S=1\) write \(x_\theta=\cos\theta\), \(T=-(1-x_\theta)/2\), \(U=-(1+x_\theta)/2\), taking the angle between the initial and final scalars. The helicity-conserving elastic amplitude has spin projection difference of magnitude \(1/2\) on each side. In the scattering plane choose the common spinor phase with \(|K|=\sqrt{-su}=s\cos(\theta/2)\). Divide the residue polynomials including \(K\) by their analytically continued forward value, taking the pole before the forward limit. This gives

\[
 f_D=\cos^3(\theta/2),\qquad f_B=\cos^3(\theta/2)(2+x_\theta)/3 .
\]

In the Wigner functions \(d^j_{1/2,1/2}=\cos(\theta/2)P^{(0,1)}_{j-1/2}(x_\theta)\), the coefficients at \(j=(1/2,3/2,5/2)\) are

\[
 D:\ (2/3,1/3,0),\qquad B:\ (5/9,17/45,1/15).
\]

This follows by substitution of \(P_0=1,\ P_1=(3x_\theta-1)/2,\ P_2=(5x_\theta^2-2x_\theta-1)/2\). All coefficients are nonnegative and each row sums to one. The spin-\(5/2\) term singles out \(B\) at this level. These weights are normalized contributions to a forward pole residue, inclusive over degeneracies. They give no branching fractions.

**Meromorphic check.** Writing \(G=\prod_{\xi=S,U,T}\Gamma(1-\xi)/\Gamma(1+\xi)\), the complex beta integrals give

\[
 I_D=\frac{\Gamma(1-S)\Gamma(1-U)\Gamma(-T)}
 {\Gamma(1+S)\Gamma(U)\Gamma(2+T)}
 =-\frac{U G}{T(1+T)},\qquad I_B-I_D=\frac{C G}{S}.
\]

For \(F=|z|^{-2S}|1-z|^{-2U}\), integrate \(\bar\partial[(1-\bar z)F]\) to express \(I_D\) as \((S+U-1)/S\) times the scalar integral of \(F\). For the difference integrate \(\partial[F/\bar z]\) to get \(\int F/(|z|^2(1-z))=(1+S/U)\int F/|z|^2\). The right side evaluates to \(-G/S\). Work in a convergence domain for each integral and continue meromorphically. The common massless \(t\)-channel pole cancels in the difference. Expanding \(G\) at \(S=n\) reproduces the local signs.

The single- and double-trace structure of the left correlator is standard, see [heterotic current correlators, §2.2.1, Eqs. (16)–(17)](https://arxiv.org/pdf/1608.00130#page=7). The common \(G\) agrees with [Stieberger and Taylor, Eq. (5.2)](https://arxiv.org/pdf/1806.05688#page=15) in dimensionless variables. The projection onto \(B,D\) and its pole ratio above are deductions for the specified states. Keeping only the single-trace amplitude would lose the entire \(D\) signal.

The [disk result](type-i.md) gives \(\Delta I_{\rm I}=C V_{\rm I}(S,U)/S\) for the reduced difference \(B-D\), with \(V_{\rm I}=\Gamma(1-S)\Gamma(1-U)/\Gamma(1+T)\). Hence, at formally matched dimensionless invariants,

\[
 \Delta I_{\rm H}=\Delta I_{\rm I}/V_{\rm I}(-S,-U),\qquad
 \operatorname{Res}_{S=n}\Delta I_{\rm H}
 =\frac{(1+U)_n}{n!}\operatorname{Res}_{S=n}\Delta I_{\rm I}
\]

for generic \(U\). This factorization of the difference does not extend to deleting the double-trace term from either individual channel.

## 4. What is compared

Unitary rephasing of the external pair basis conjugates its residue matrix. The sign of an off-diagonal entry depends on that basis. Coherent \(B,D,J\) are defined using the same exterior action, so their elastic residues are unchanged when the sources are transported too. Under the signed circle isometry of page 2 and its cocycle lift, the common intermediate has \((w,n,\lambda)=(1,-1,2e_1)\). The affine form, brackets, external norms and supersymmetric right correlator are all preserved. Hence the entire sphere formula agrees in exceptional coordinates. Setting the exceptional Wilson line to zero changes the vacuum. See the [companion lattice calculation](lattice-vertices.md) for signs and excited-state support.

For comparison with the open-string calculation, the same massless coefficient is required by the gauge action. At the first open-string level the symmetric Chan–Paton product distinguishes the two probes differently. With \(H(J)=\operatorname{diag}(J,-J^t)\) and \(P(X)\) the upper-right skew block, \(\{H(J),P(B)\}=0\) whereas \(\{H(J),P(D)\}\ne0\). The [companion 99 disk analysis](type-i.md) gives zero for the first-resonance ratio. The comparison uses each perturbative description at its own first string mass. Weak heterotic and weak Type I couplings occupy different regimes. The sphere calculation by itself establishes no disagreement with strong–weak duality.

The string-scale ratio is conditional on the specified background, polarization, current embeddings and a tree approximation. It does not construct a QCD supercharge, a constituent endpoint map, a weak chiral projection, or a mechanism splitting the unwanted states.
