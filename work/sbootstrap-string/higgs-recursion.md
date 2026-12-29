# Higgsing the split rigid D5 stack and testing its quark poles

OpenAI Codex with the DualSM, ConnesKK, PhysRes2 and PhysRes5 repository specialists · 29 December 2026. Working calculation. DualSM [0721453](https://github.com/arivero/dualsm/tree/072145318075ed40e0be9a408e3b154d16c2110f). Start with §§7–9 of [the D5–D9 calculation](endpoint-dynamics.md) and [the geometric checks](brane-check.md). The neutral pair and rank-26 choices define the comparison. These deductions use the leading four-dimensional supersymmetric action, ordinary local disk superpotential and weak D9 gauging. PhysRes5 supplied D-term completions. PhysRes2 independently checked the scalar decay factors. We do not assume a stabilized background, realistic weak group or identification with a measured particle.

## 1. The 59 and 99 modes

On the rigid visible curve $\mathbf P^1$ put $V_j=H^0(\mathcal O(j))$, $V_{-1}=0$. The 59 space is
\[
  F=A\otimes V_1\oplus B\otimes V_2\oplus C\otimes V_0\oplus N\otimes V_1 .
\]
Here $A=3_{2/3}\oplus\bar3_{-2/3}\oplus\bar3_{1/3}$, $B=3_{-1/3}$, $C=\bar3_{1/3}$, $N=1_0$ under diagonal colour and electric charge. Denote the $N$ polynomial by $H(z)$ and the others by $P_i(z)$. A 59 field takes values in the defining 28 of $USp(28)$ with skew form $J$. Its raw mesons $\mathcal M\in\Lambda^2 F$ have dimension two. The massless 99 cubic is
\[
 W_{\rm loc}=\sum_{i,j,\alpha} X_{ij,\alpha}
       \left\langle \ell_{ij,\alpha},\,P_i(z)^tJ P_j(z)\right\rangle .
\]
Count independent skew components once and include $H$ among the $P$ here. The $\ell$ include the disk coefficients. They span the dual of $V_{d_i+d_j-2}$ for each admissible Chan–Paton sum, where $(d_A,d_B,d_C,d_N)=(2,3,1,2)$. There is no $NN$ field because $\Lambda^2N=0$. The kernel of restriction to $z=w$ is
\[
  K=\ker r=\epsilon\,\mathrm{Sym}^2(E),\quad
  \epsilon(z,w)=z_0w_1-z_1w_0,\quad
  E=A\oplus B\otimes V_1\oplus N .
\]
Division by the equation of the diagonal reverses the exchange sign.

For $USp(2n)$ with $2n+4$ fundamentals the [Intriligator–Pouliot superpotential, Eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=6) at the regular origin is $-\mathrm{Pf}\,\mathcal M/(2^{n-1}\Lambda_n^{2n+1})$. On a Higgs patch with skew block $U$ of rank $2k$ and fixed orientation let
\[
 \mathcal M=\begin{pmatrix}U&Y\\-Y^t&Z\end{pmatrix},\quad
 \mathcal S=Z+Y^tU^{-1}Y,\quad
 \mathrm{Pf}\,\mathcal M=\mathrm{Pf}\,U\,\mathrm{Pf}\,\mathcal S .
\]
A unit triangular congruence proves the last identity. Matching both superpotentials **in the same holomorphic normalization** fixes
\[
 \Lambda_{n-k}^{\,2(n-k)+1}=\frac{2^k\Lambda_n^{2n+1}}{\mathrm{Pf}\,U}.
 \tag{1}
\]
The remaining $2(n-k)+4$ defining quarks have meson $\mathcal S$ after eliminating the components in the broken symplectic plane. Physical pole normalizations require the kinetic metric.

## 2. A neutral pair removes one rank and one degree

Choose a symplectic plane with basis $e_0,e_1$, $J(e_0,e_1)=1$, and take
\[
 H(z)=v(z_0e_0+z_1e_1),\qquad h=\mathcal M_{H_0H_1}=v^2,\qquad
 P_i(z)=p_i^0(z)e_0+p_i^1(z)e_1+q_i(z).
\]
The $q_i$ are symplectically orthogonal to the plane. Equal canonically normalized vevs solve the symplectic moment map. A change of polynomial basis handles a nonscalar harmonic Gram matrix. In this patch 55 broken generators eat 55 directions of the two defining fields. The remaining holomorphic modulus is $h$ before the D9 quotient. Equation (1) gives
\[
  \mathcal S_{ij}=q_i^tJ_{26}q_j,\quad
  \mathcal M_{ij}=\mathcal S_{ij}+p_i^0p_j^1-p_i^1p_j^0,\quad
  \Lambda_{13}^{27}=2\Lambda_{14}^{29}/h .
\]
There are thirty $USp(26)$ fundamentals. The Pfaffian is a function of $h,\mathcal S$ only. Eliminating the plane components inside the Pfaffian is essential.

**D9 condition.** In units of charges on $(A,B,C,N)$ the anomaly-free massless direction $(0,0,2,-3)$ excludes a lone $H$ vev. In the compact model an opposite neutral 59 vev on the disjoint genus-207 spectator can compensate its moment. Alternatively the positive 99 $B\otimes C$ field has a colour-preserving expectation and yields traces $(0,x,x,2x)$ with the neutral pair, as required by the two FI directions. This positive bundle extension restricts trivially to the rational curve because $H^1(\mathcal O(4))=0$. We assume a solution of all compact auxiliary equations of this kind. The algebra below concerns the visible stack and assumes the restriction maps remain onto.

The $X_{iH}$ mass map is $v L_i$ followed by the disk functionals. Coprimality of $z_0,z_1$ gives the exact sequence
\[
 0\longrightarrow V_{d_i-2}
 \xrightarrow{f\mapsto(z_0 f,z_1 f)}
 V_{d_i-1}^{\oplus2}
 \xrightarrow{L_i(p)=z_0p^1-z_1p^0} V_{d_i}\longrightarrow0 .
\]
Surjectivity follows by writing each monomial as a multiple of either coordinate. The ranks are $27,12,6$ in $A,B,C$, respectively. Of sixty plane components, forty-five acquire supersymmetric masses against 99 fields. Fifteen light chiral components remain,
\[
   p_i^a(z)=z_a f_i(z),\qquad f\in A\oplus 2B .
\]
The same linear embedding holds for both scalar and Weyl components. All pointwise light wedges vanish. At separated arguments
\[
 \mathcal M_{Hi}(z,w)=v\epsilon(z,w)f_i(w),\qquad
 \mathcal M_{ij}(z,w)=\mathcal S_{ij}(z,w)+\epsilon(z,w)f_i(z)f_j(w).
 \tag{2}
\]
The charged 435 raw mesons of the remaining strong theory lose $360-45=315$ directions to 99 couplings. The other 120 are $\epsilon\,\mathrm{Sym}^2(A\oplus2B)$. The count of unrestricted kernel coordinates on this patch is $1+15+120=136$ before the D9 quotient. This agrees with the un-Higgsed answer.

**Current and pole interpretation.** In a fixed holomorphic zero-mode frame take the first relative jet of the gauge-covariantly point-split $H(z)^tJ P_i(w)$ at $w=z$. In the undeformed flat 55 connection at leading order (2) gives $v f_i(z)(z_0dz_1-z_1dz_0)$. Equivalently divide by the equation of the diagonal before restricting. This is a section of $\mathcal O(d_i-2)$. The division defines a linear projection on four-dimensional 59 mode products. The corresponding microscopic Wilson line, its supersymmetric completion and any induced connection must be matched if the Higgs profile distorts the internal wavefunctions. The leading 55-singlet spinor term is $H^tJ\psi_{P_i}+\psi_H^tJP_i$. Its linear part after the same projection is $v\psi_{f_i}$. These are physical Higgs-dressed interpolators with a common chiral pole in the weak-gauging approximation. D9-charged operators still need an external dressing or a global probe limit.

For injection $I:f\mapsto z f$ and plane kinetic matrix $K_p$, $K_f=I^\dagger K_p I$. In dual jet coordinates the scalar residue is $|v|^2K_f^{-1}$ and the fermion residue has the same matrix times $p\cdot\sigma$. This is a common-current result at leading order, with a dimensional source normalization. In contrast the $f_if_j$ term is a two-particle operator at zero $\langle f\rangle$. Its existence does not identify a one-particle meson with a quark pole. The abelian generator $(1,-3,3,0)$ is orthogonal to the two Stückelberg directions and survives both the neutral pair and the positive $BC$ vev. The $f$ modes are odd under its order-two action, the 120 mesons even. In this branch a gauge-neutral supercharge cannot mix the two. Additional colour-preserving 99 bilinears with even charge preserve this parity.

## 3. One light and one lifted quark give a physical vertex

Keep the three lifted $A$ harmonics per Chan–Paton component. Write $p_i=z f_i+p_i^\perp$ for the orthogonal decomposition in the kinetic metric. On that complement $L_A$ is an isomorphism onto $V_2$. The mixed part of the $AA$ wedge is
\[
  f_i L_A(p_j^\perp)-f_j L_A(p_i^\perp).
\]
Its composition with the three active 99 rows has rank three for each distinct colour pair. The row bases for $AA$ and $AH$ need not coincide. The light–light vertex vanishes exactly at this order, but the **same up preon species** now supplies an allowed antisymmetric-colour vertex between distinct physical spinors. Completeness gives nonzero strength for every active $AA$ pole across the three heavy modes. It need not do so on each individual heavy mode.

For one mass-eigenstate channel, suppressing the normalized skew colour sign, write
\[
 W=M D\bar D+\mu S X+y X f D .
 \tag{3}
\]
Here $D$ is a lifted up component of $p^\perp$ of charge $+2/3$, $\bar D$ its 99 partner, $f$ a surviving up component, $S$ the $+4/3$ confined scalar superfield and $X$ the conjugate 99 field. The overbar on $\bar D$ labels an independent chiral multiplet. The mixed coefficient $y$ includes rotation into the $X$ and heavy mass frames. This is a contribution to the full action. Other vertices need not vanish.

Suppose $|\mu|\ll |M|\ll\Lambda_{13}\ll |v|$ and neglect final light masses and radiative corrections. This window allows the heavier up mode to decay into an antiquark and the exotic. Let $r=|\mu/M|^2$. For one colour contraction the following partial widths are given in units $|y|^2|M|(1-r)/(16\pi)$.

| Initial component | Final channel | Width in these units |
|---|---|---:|
| $d$ | $s+f_{\rm scalar}^\dagger$ | $r$ |
| $d$ | antifermions of $X,f$ | $1-r$ |
| $\bar d^\dagger$ | $x^\dagger+f_{\rm scalar}^\dagger$ | $1$ |
| massive up Dirac fermion | $x^\dagger+$ antifermion of $f$ | $(1-r)/2$ |
| massive up Dirac fermion | $f_{\rm scalar}^\dagger+$ antifermion of $X$ | $(1+r)/2$ |

Indeed $|W_X|^2$ gives the scalar coupling $\mu^*y$, $|W_D|^2$ gives $M^*y$, and the three fermionic vertices have coefficient $y$. The massless–massive two-body phase space supplies $1-r$. The spin sum gives $|M|^2-|\mu|^2$ for the scalar decay. For unpolarized fermion decay it gives $(|M|^2\mp|\mu|^2)/2$ depending on which final particle is massive. Each initial state has total one in these **specified** channels. The ratio $r:(1-r):1$ resolves the composite bottom scalar and the perturbative conjugate separately. No absolute production rate or total width follows without all channels and normalized overlaps.

For a consistency limit take $v/\Lambda_{14}\sim t^\delta$ in a large-volume family with normalized weak Yukawas of order $t^{-1}$ up to logarithms, as in §9 of the earlier calculation. Then $v/\Lambda_{13}\sim t^{29\delta/27}$ from (1). For $0<\delta<27/29$, $M\sim v/t$ can lie parametrically below confinement and above $|\mu|\sim\Lambda_{13}/t$. This argument assumes regular strong matching and neglects corrections from exchange of the heavy vectors, from higher operators and from the KK tower. Checking the hierarchy and all partial widths in a fixed vacuum is still required.

### A genuine light–light alternative in a changed brane configuration

The second visible D5 proposed by PhysRes5 and studied in [PhysRes2's pole calculation](endpoint-poles.md) wraps another section over $E_1$. The two restrictions of a pulled-back 99 form then use the same polynomial test. Assume the stack weights in the holomorphic cubic are $c_1,c_2$ and the neutral vevs are $v_1 z,v_2 z$. A simultaneous light direction for arbitrary polynomial $p$ is
\[
  p_1=c_2v_2 p,\qquad p_2=-c_1v_1 p .
\]
Indeed $c_1v_1L(p_1)+c_2v_2L(p_2)=0$. In the $AA$ vertex on two such directions the common wedge coefficient is $c_1c_2(c_2v_2^2+c_1v_1^2)$. It need not vanish. This conditional route restores an ordinary light–light coupling. A holomorphic cancellation in this subspace still requires testing mixed directions with the common syzygy. The actual residue uses the induced kinetic metric, and additional 59 fields and the charge selection rule must be kept. This is a different Higgs system from the following single-stack branch.

## 4. A rank-26 vacuum and the actual cubic

Split $A=A_1\oplus A_2\oplus A_3$ as in §1. Choose $E=E_0\oplus B'$ with $E_0=A\oplus Bz_0\oplus N$ of dimension 13 and $B'=Bz_1$. In $\mathrm{Sym}^2E_0$ use the nondegenerate colour-preserving pairings $A_1A_2$, $A_3(Bz_0)$ and $NN$. Multiplying by $\epsilon$ gives rank 26. The occupied space is $V_1\otimes E_0$ and the remaining space is
\[
  L=(Bz_1^2)\oplus C .
\]
This choice of the linear form $z_0$ just fixes a coordinate on the curve. A compact D-flat completion is assumed. The proposed $BC$ expectation ties the colour acting on $A_3,B$ to $C$. The orthogonal group on the six $A_1,A_2$ directions is still independent at the symmetric point. In particular diagonal colour on all the original quarks has not been isolated.

The Higgs coordinates before the D9 quotient have dimension $26\cdot25/2+26\cdot6=481$. The remaining $USp(2)$ theory has six doublets. Equation (1) gives
\[
 \Lambda_1^3=2^{13}\Lambda_{14}^{29}/\mathrm{Pf}\,U,\qquad
 W_{\rm dyn}=-\mathrm{Pf}\,\mathcal S/\Lambda_1^3.
\]
Every tensor in $K$ has $Z=0$. All $C$ entries vanish because $d_C=1$. The coefficient of $z_1^2w_1^2$ in $BB$ vanishes because of $\epsilon$. Consequently the rank of the restriction on the Higgs tangent space is $481-136=345$. The remaining 15 independent 99 constraints lift **all** the residual mesons. One sees them directly by testing the $z_1^4$ coefficient of $BB$, the $z_1^2$ coefficient of $BC$ and the constant coefficient of $CC$. They have dimensions $3,9,3$. These 99 rows can be taken to annihilate the whole Higgs tangent space. After metric normalization the appropriate projection must be applied to the rows.

### What two light Higgs components can create

Write the unrestricted symmetric coefficient tensor in $E_0\oplus B'$ as
\[
  \begin{pmatrix}G&D\\D^t&R\end{pmatrix},\qquad P:B\longrightarrow E_0,\qquad P(b)=b z_0 .
\]
Now $D$ denotes a rectangular matrix. In the first two blocks $z_0E_0,z_1E_0$ and the third block $Bz_1^2$, suppressing the identically zero $C$ rows, the polynomial tensor in $K$ is
\[
 \begin{pmatrix}
 0&G&D\\
 -G&PD^t-DP^t&PR\\
 -D^t&-RP^t&0
 \end{pmatrix}.
\]
Indeed $z_0(Bz_1)$ and $z_1(Bz_0)$ represent the same polynomial. Invert the occupied two-by-two block. Its inverse has blocks $G^{-1}(PD^t-DP^t)G^{-1},-G^{-1},G^{-1},0$. Thus the exact Schur complement on $K$ is
\[
 \mathcal S_{BB}=R_* T^t-T R_*,
 \quad T=D^tG^{-1}P,\quad R_*=R-D^tG^{-1}D,\quad
 \mathcal S_{BC}=\mathcal S_{CC}=0 .
 \tag{4}
\]
It follows that the Pfaffian is identically zero on $K$ even away from the original point in this patch. Elimination of the 99 fields cannot induce the putative residual cubic among the light Higgs coordinates.

At $D=R=0$ the only quadratic part of (4) uses $D_{A_3 B'}$ and $R$. The trace of the first factor cancels since the second is symmetric. Under common colour these inputs are an octet and a sextet. In particular $D_{NB'}$, $G_{NA_1}$, $G_{NA_2}$ and the other neutral-line quark coordinates do not yield a two-quark source for this residual pole. This is a statement about the leading holomorphic local vertex. Gauge dressing and the D9 orbit quotient must still be applied to identify physical external modes.

## 5. Retain the massive poles instead of integrating them out

With $B$ and $C$ locked to conjugate colour actions, the six remaining labels are $3_{-1/3}\oplus\bar3_{1/3}$. Use canonically normalized skew coordinates in the approximately $SU(6)$-symmetric confined theory. Define
\[
 S_{B_iB_j}=\epsilon_{ijk}U^c_k,\qquad
 S_{C_iC_j}=\epsilon_{ijk}U_k,\qquad
 S_{B_iC_j}=N_{ij}.
\]
Here $N$ denotes the residual meson matrix, whose meaning is distinct from the original neutral line. $U^c$ and $U$ have the exact colour and electric charges of left-handed anti-up and up fields. They are bound spinors of the residual quarks. Their spinor components have one scalar and one fermionic constituent. The sign of $\operatorname{Pf}S$ is fixed by ordering the three $B$ before the three $C$. Its term with three cross pairs is $-\det N$. Pairing the two same-type entries leaves one $N$ and gives $U^c_iN_{ij}U_j$. Up to a common phase the active superpotential is therefore
\[
 W_{\rm active}=\mu_b X_b U^c+\mu_c X_c U+
       \mu_0 X_0 n+\mu_8 X_a n_a+
       \lambda(U^c_i N_{ij}U_j-\det N)+\cdots ,
 \quad N=nI/\sqrt3+T_a n_a,\quad
 \operatorname{tr}(T_aT_b)=\delta_{ab}.
 \tag{5}
\]
The dots include copy mixings, other matter and field dependence of the Higgs threshold. The $X$ are the projected 99 partners after the 345 heavier pairings. A common Pfaffian origin of composite Yukawas with six $SU(2)$ doublets has precedent in [Nelson–Strassler, (2.1), (2.4)](https://arxiv.org/pdf/hep-ph/9607362#page=5).

**Which spinors are external?** In the displayed limit, the positive-charge Dirac fields are $(\psi_U,\bar\psi_{X_c})$ and $(\psi_{X_b},\bar\psi_{U^c})$. The Yukawa $n\,\psi_{U^c}\psi_U$ changes one Dirac species into the other. It is not a diagonal mass Yukawa of an observed up quark. Their opposite chiral components live on the 99 sector, and the same supercharge relates the scalar and fermion poles. The 59 bottom scalar $n$ couples to the two 59 composite Weyl spinors. The 99 scalar couples via the auxiliary relation $F_n=-\mu_0^* x_0^\dagger+\cdots$ and the scalar cross term in $|W_n|^2$. If the probe is instead one of the neutral-Higgs-dressed quarks of §2, equation (4) explains the missing vertex.

**Relative residues.** For a common canonical metric on the 15 directions, $\det N=n^3/(3\sqrt3)-n\sum_a n_a^2/(2\sqrt3)+\det(T_a n_a)$. Strip the spinor numerator, statistics and common phase-space factors. The squared three-point vertices are
\[
 |W_{nU^c_iU_i}|^2:|W_{n n_a n_a}|^2:|W_{nnn}|^2=1:1:4
 \quad\text{(no sums)} .
\]
For fixed incoming colour, summing over the other colour and all octet generators gives $8|\lambda|^2/3$, against $|\lambda|^2/3$ for the singlet. These are ratios of reduced pole couplings. Equal-mass three-point kinematics can require analytic factorization, so no physical decay rate follows from these ratios alone. If several copies share a pole, project and sum using their physical two-point residues. For nondegenerate poles identify each projected state. Explicit $SU(6)$ breaking in the kinetic metric changes the ratios.

### A comparison that cancels kinetic coefficients

Allow arbitrary positive diagonal matching weights $Z_U,Z_{U^c},Z_0,Z_8$ in the fixed holomorphic Pfaffian frame, preserving colour. Let $Y_0=W_{nU^c_iU_i}$ for one fixed colour and $Y_8^{aij}=W_{n_a U^c_iU_j}$ in canonical coordinates. Let $D_0=W_{nnn}$ and $D_8=W_{n n_a n_a}$ for one normalized octet direction. Then
\[
 \mathcal R=\frac{\sum_{a,j}|Y_8^{aij}|^2}{|Y_0|^2}
            =8\frac{Z_0}{Z_8},\qquad
 \left|\frac{D_8}{D_0}\right|=\frac{Z_0}{2Z_8},
 \qquad
 \boxed{\mathcal R^2\,|D_0|^2=256\,|D_8|^2}.
\]
The two powers of the quark wavefunction factors cancel in the first ratio. The determinant terms differ by replacement of two singlet legs with two octet legs, which supplies the same factor. This is stronger than the equal-metric ratios. It requires the same mass projections at both vertices, a nonzero singlet coupling and no other independent holomorphic tensors in these channels. Higher derivative form factors or nonlinear kinetic terms evaluated with nonzero masses can change a physical amplitude. Test the relation on amputated three-point coefficients in a common low-derivative regime or on the corresponding reduced factorization residues after controlling those corrections.

### An asymptotic normalization test

With the 99 masses small compared to the residual confinement scale the effective cubic is infrared free. For every skew component the derivative of the Pfaffian has three products of disjoint fields. For example $\partial_{12}\operatorname{Pf}S=S_{34}S_{56}-S_{35}S_{46}+S_{36}S_{45}$. The one-loop [chiral anomalous dimension](https://arxiv.org/pdf/hep-ph/9709356v7#page=67) gives $16\pi^2\gamma=3|\lambda|^2$ neglecting gauge and other Yukawa interactions. Thus $16\pi^2\beta_\lambda=9\lambda|\lambda|^2$ and
\[
 \frac1{|\lambda(E)|^2}=\frac1{|\lambda(E_*)|^2}
       +\frac9{8\pi^2}\log(E_*/E)
\]
to this order between perturbative scales, above the active masses. A long common flow with nonvanishing fixed matching gives the leading $|\lambda(E)|^2\sim 8\pi^2/[9\log(\Lambda_1/E)]$. Canonical matching and finite threshold terms remain undetermined. A common metric follows in the idealized symmetry limit of six equivalent defining fields after the heavy Higgs modes decouple, with D9 couplings and the 99 vertices tending to zero. At finite couplings the strong normalization is an input.

For all rank-26 Higgs entries of order $v^2$, $v/\Lambda_1$ scales as $(v/\Lambda_{14})^{29/3}$ up to fixed holomorphic factors. A double limit $v/\Lambda_{14}\sim t^\delta$ with $0<\delta<3/29$ puts plane masses of order $v/t$ below $\Lambda_1$ but above the residual masses of order $\Lambda_1/t$, up to logarithms in the large-volume scaling of §3. D9 masses induced by vevs, spectator couplings and the thresholds of the broken gauge factors must be treated explicitly before using this limit at a physical scale.

**Decisive test.** Resolve the massive 99–59 pairs after the full D9 quotient. Compute the normalized mixed heavy–light amplitude of §3 and the off-diagonal composite spinor pole of (5) with the same external source prescriptions. They belong to different Higgs choices. Neither supplies a light Standard Model spectrum, a weak doublet assignment or a reason to identify an elementary quark with a massive 59 composite in a single vacuum.
