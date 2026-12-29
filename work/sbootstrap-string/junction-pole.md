# A neutral Wilson line joining two odd root strings

This calculation uses a **second point** of the same perturbative \(T^4/\mathbb Z_2\times T^2\) family as [the Ramond pole](heterotic.md). The background twist and right spin conventions are unchanged. Lower-case \(u,d,h\) initially name two three-planes and one line. They need no electric or weak interpretation.

## Result

A flat spectator Wilson line gives a supersymmetric Dirac mass between a two-label channel and a channel with one triplet label and the extra line. Each colour has a closed two-state root string with an exactly normalized cubic and no leakage under the chosen mass operator. The mass-shell eigenspace is larger. An unbroken raising current connects the pair to another pair of identical mass. One even Weyl transformation sends the entire three-colour construction into a common-spectator, zero-winding basis, rotating the colour and charge embedding as well. This qualifies the physical meaning of the constituent labels.

## 1. Enhancement before any charge assignment

The circle enhancement at \(p=7\) is known from [Fraiman, Graña and Núñez, §3.2.3](https://arxiv.org/pdf/1805.11128v2#page=24), with the opposite Wilson sign. The count here retains momentum quantization explicitly. Among the candidates beside their Eq. (3.16), the 36 with \(|w|=2\), seven active entries of unit magnitude and one more unit on the inactive block have \(\lambda^2=8\). The root condition gives \(n=(2-8)/(2w)=\mp3/2\), so they are absent. The enhancement adds \(128+28=156\) roots, consistent with \(240-84\).

The left label is \(P=(w,n,\lambda)\in U\oplus D_{16}^+\), with \(P\cdot P'=wn'+nw'+\lambda\cdot\lambda'\). Take \(\mathcal S=(u_1,u_2,u_3,d_1,d_2,d_3,h=16)\), \(O\) its nine-element complement, and \(A=-{\bf1}_{\mathcal S}/2,\ R^2=1/8\). The right numerator \(n-A\cdot\lambda-w(R^2+A^2/2)\) vanishes for
\[
 n=w-s/2,\qquad s=\sum_{i\in\mathcal S}\lambda_i,\qquad
 P^2=|\lambda_{\mathcal S}-w{\bf1}/2|^2+w^2/4+|\lambda_O|^2 .
\]
Thus \(s\) is even integral, excluding the half-integral spinor coset from this kernel. The integral \(\lambda_O\) has even sum as well. There are no mixed active–inactive roots. At \(w=0\) the roots form \(D_7+D_9\). At \(w=1\) every active entry is 0 or 1, with even total, giving 64 roots. At \(w=2\) the displacement from \({\bf1}_{\mathcal S}\) is one signed active unit, giving 14. Negative windings supply the opposites. No higher winding can reach norm two.

Put \(t_i=\lambda_i-w/2\) on the seven entries and \(t_8=-w/2\). The inverse is \(\lambda_i=t_i-t_8\). The kernel in these coordinates is \(E_8\oplus D_9\). Indeed the eight entries are all integral or all half integral with even sum, and every such vector lifts by the displayed inverse. The orthogonal-frame shift \(V=(1^{15},-3)/4\) assigns the sign \((-1)^{(s+\sum_O\lambda_i)/2}\). On the active roots this is \((-1)^{\sum t_i/2}\). Write \(\rho=-{\bf1}_8/2\), the image of \((1,1,0)\). The even active roots are the differences \(e_i-e_j\), the 70 four-forms \(\sum_{i\in I}e_i+\rho\), \(|I|=4\), and \(\pm\rho\). The first two sets give \(E_7\) in its \(SU(8)\) frame. The last gives a commuting \(A_1\). The odd roots are
\[
 \pm(e_i+e_j),\qquad \pm(e_i+e_j+\rho),\qquad i<j\le8 .
\]
They give \((56,2)\). The inactive even algebra is \(\mathfrak u(9)\), with odd \(36+\overline{36}\). These are the enhanced gauge-current data. Spectator torus and gravity vectors outside this current block, and twisted matter, have separate roles. The six-dimensional parent is [Aldazabal et al., Table 2](https://arxiv.org/pdf/hep-th/9706158#page=8).

## 2. A closed two-state mass operator

For cyclic \(i,j,k\) in \(1,2,3\) set
\[
 \alpha_i=(0,-1,e_{d_j}+e_{d_k}),\qquad
 \beta_i=(1,0,e_{u_i}+e_h),\qquad \gamma_i=\alpha_i+\beta_i.
\]
These all have norm two and zero right momentum. The first two are odd and the last is even. In the eight-coordinate frame \(\alpha_i=e_{d_j}+e_{d_k},\ \beta_i=e_{u_i}+e_h+\rho\). Direct pairings give
\[
 \gamma_i\cdot\gamma_j=2\delta_{ij},\qquad
 \gamma_j\cdot\alpha_i=\gamma_j\cdot\beta_i=\delta_{ij}.
\]
Thus the three root \(SU(2)\)'s commute. The only possible shifts of \(\alpha_i,-\beta_i\) by any \(\pm\gamma_j\) staying on the root shell are precisely \(\alpha_i\leftrightarrow-\beta_i\). There is a conjugate string \(\beta_i\leftrightarrow-\alpha_i\). For \(i\ne j\) no other root can enter. This proves closure under this particular linear operator, even in the full enhanced algebra.

Choose the cyclic phases so that \(\mathcal E=\sum_i\eta_i E_{\gamma_i}\), \(|\eta_i|=1\), represents the alternating tensor \(\sum_i u_i\wedge d_j\wedge d_k\wedge h\). The three root normalizations are \(\kappa(E_\gamma,E_\gamma^\dagger)=1\). With \(H=[\mathcal E,\mathcal E^\dagger]=\sum_i H_{\gamma_i}\), the operators \(\mathcal E,\mathcal E^\dagger,H\) generate a diagonal \(SU(2)\). The unit Hermitian direction \(T=(\mathcal E+\mathcal E^\dagger)/\sqrt6\) is conjugate to \(H/\sqrt6\). In the \(t\) coordinates
\[
 H=((-1/2)^3,(1/2)^3,3/2,-3/2).
\]
On each \((\alpha_i,-\beta_i)\) doublet \({\rm ad}\,T\) is the off-diagonal Pauli matrix divided by \(\sqrt6\) up to phase.

For a real expectation value \(\Phi_3=vT,\ \Phi_{1,2}=0\) the commutator D and all F terms vanish. This is a Wilson line on the other spectator circle in the enhanced theory. The original reflection preserves two supercharges of each four-dimensional spinor chirality. In canonical chiral coordinates the cubic is \(\sqrt2 g\,\kappa(\Phi_1,[\Phi_2,\Phi_3])\) up to a common phase. The term \(\Phi_{1,\alpha_i}\Phi_{2,\beta_i}\Phi_{3,-\gamma_i}\) and its interchange have unit root coefficients with opposite signs. Thus \(m=\sqrt2g|v|/\sqrt6\) for each chiral pair at small Wilson line. For a finite holonomy \(\exp(2\pi i aT)\) the corresponding zero-winding tower has shifts \(\pm a/\sqrt6\) in KK units. The small-line relation assumes canonical tree matching, below the first crossing of KK levels.

At zero lift the Ramond three-point product also exists directly. Use NS \(+H_1\) at \(\alpha_i\), the \(L=(-,-,+)/2\) gaugino at \(-\gamma_i\) and \(\rho_1=(-,+,-)/2\) spinor at \(\beta_i\), as in [the vertex calculation](heterotic.md). The root phases and right phases multiply to \(+1\) on each leg. The crossed physical fermion carries \(-\beta_i\). A unit complex probe \(\mathcal E^\dagger/\sqrt3\) has reduced amplitude \(1/\sqrt3\) per colour, whereas a real unit \(T\) gives \(1/\sqrt6\). The first is a gauge vertex and the Wilson mass uses the second. The holomorphic cubic takes the opposite NS polarization to the gauge Yukawa. Its internal sums are \(-r_1+\rho_2+\rho_3=0\) and \(-r_3+\rho_1+\rho_2=0\).

A mass term \(mAB\) puts the Weyl spinors into one Dirac pole, with a mixed chiral propagator proportional to \(m^*/(p^2-m^2)\) in mostly-minus convention. Its residue follows from the quadratic action. The transition by a neutral spacetime supercharge still acts on the same gauge label at the enhanced point. In the Wilson vacuum the eigenstates are equal superpositions with opposite \(T\) eigenvalues. The mass squared on their space is a multiple of the identity. The mixed chiral propagator does not imply oscillations between separately conserved \(T\) charges.

## 3. One electromagnetic family from a rotated spectator circle

For comparison, [Florakis and Zein Assi, §2](https://arxiv.org/pdf/1511.02887#page=4) use a freely acting translation and internal rotation in a heterotic construction with eight supercharges. The order-three generator, embedding and light-state test below are specified separately.

This is a different colour embedding at the same enhanced point. Put \(K=(d_1,d_2,d_3,h)\), \(P=(p,p_2,p_3,p_4)=(u_1,u_2,u_3,8)\). Colour acts only on the \(d\)'s. The subgroup \(D\mapsto D\oplus(\det D)^{-1}\oplus I_P\) is a \(U(3)\) in \(SU(8)\), with \(q=3Q=(-1,-1,-1,3,0,0,0,0)\). This \(q\) belongs to the lattice and \(q\cdot V=-3\) in the original coordinates. The centre-cancelling cocharacter \((q+(1,1,-2)_d)/3\) is also integral with integral pairing with \(V\). It has no inactive or second-circle component. The triplet with unit \(q\) magnitude detects the faithful \(U(3)\) quotient. Neither a weak group nor colour on the other three-plane is assumed.

Use a \(T^4\) crystallographic for rotations by \(\omega,\omega^{-1}\), \(\omega=e^{2\pi i/3}\), for example the product of two hexagonal two-tori. Besides the original reflection introduce an order-three translation by one third of the other spectator circle together with the twist \(v_3=(r,-r,0)\), \(r=1/3\), and the inactive gauge character \(V_3=(e_i-e_j)/3\), \(i\ne j\in O\). The translation is a null shift of the momentum–winding lattice, with phase \(n_2/3\) on the covering momentum. Use the commuting spin lifts with the displayed rotation angles. Both elements preserve the two supercharges with equal first and second internal signs, and the original reflection removes the others. Thus four-dimensional \(\mathcal N=2\) is retained. The group is cyclic of order six. \(2(V^2-v^2)=2\), \(3(V_3^2-v_3^2)=0\), \(V\cdot V_3=0\) and \(v\cdot v_3=1/3\). For the product element the order-six test gives \(6(1-2/3)=2\). The inverse relative orientation gives \(6(1+2/3)=10\). The shifts have the stated orders on the even self-dual lattice. No additional torsion is used.

### 3.1 Covering holonomy and projection

Let \(a=(b,b,b,b+2r,b-2r,z,2b-z,-7b)\) in \(K,P\) order, \(t=2b-r\), with \(1,b,z\) rationally independent. The trace of \(a\) vanishes. Use \(\theta=-\rho={\bf1}_8/2\) and quotient-circle Cartan vector \(Y=a+t\theta\). The covering holonomy vector is \(3Y\). It lives in the positive \(E_8\) summand of the first-circle Narain lattice. This is a Wilson deformation in the enhanced theory. Using the full lattice vector keeps the appropriate metric and antisymmetric tensor components when converting back to the original frame.

For zero winding on the covering circle, a massless state must satisfy the old right-momentum kernel and \(n_2=3Y\cdot P_{\rm old}\), where \(P_{\rm old}\) includes the old gauge and first-circle charges. Choose conventions where the extra phase is \(n_2/3+V_3\cdot\lambda+v_3\cdot h_R\). The active roots have vanishing \(V_3\) pairing. The right phase of an even vector is zero. Reflected scalars have phases \(\pm r\). This is a new selection rule in addition to the original parity. The Ramond states have the corresponding phases by the neutral supercharges.

The odd pair \(e_i+e_j\) has \(\theta\)-weight \(+1\), and \(e_i+e_j-\theta\) has weight \(-1\). Hence their gauge phases are \(a_i+a_j\pm t\). Only a pair with coefficient \(\pm2\) of \(b\) and vanishing coefficient of \(z\) can be massless. Among the first five entries every pair has coefficient 2. The only other possibility is \(p_2p_3\), also with coefficient 2. Thus only the \(-t\) orientation and its CPT conjugate can survive. The resulting list is

| Pair with \(-\theta\) | Gauge phase before reducing modulo one | \(n_2\) | Survives | Colour and \(Q\) |
|---|---:|---:|---|---|
| \(dd\) | \(r\) | \(1\) | yes | \(\bar3,-2/3\) |
| \(dh\) | \(3r\) | \(3\) | no | \(3,+2/3\) |
| \(dp\) | \(-r\) | \(-1\) | yes | \(3,-1/3\) |
| \(hp\) | \(r\) | \(1\) | yes | \(1,+1\) |
| \(p_2p_3\) | \(r\) | \(1\) | yes | \(1,0\) |

All conjugate rows have both charges and momentum reversed. The positive-phase surviving pairs have right scalar polarizations \(-H_1,+H_2\), the negative-phase ones \(+H_1,-H_2\), denoting their bosonized exponents. Each root pair gives two complex scalar fields and two Weyl fermions, one quaternionic dimension. Thus \(3+3+1+1=8\) dimensions give 32 real scalar components and 16 Weyl components. In one fixed \(+H_1\) polarization the weights are \(-dd,+dp,-hp,-p_2p_3\), with opposite weights for \(+H_2\), using the table's shifted labels. This is the colour and electromagnetic character of one Dirac family including a neutral Dirac species. The spectrum is vectorlike. Only this restricted character agrees with \(\Lambda^\bullet4\). The two neutral sources are a \(P\)-pair and its conjugate, and the conjugate up orientation is supplied by \(-dd\), while \(dh\) has been projected out.

### 3.2 All current roots, windings and other sectors

The only coincident \(a_i\) modulo one are the three \(d\)'s. In particular \(a_h-a_p=4r\) is nonintegral. The \(\pm\theta\) phases are \(\pm2t\). Each four-form phase is the sum of its four \(a_i\). Cancellation of the \(z\) coefficient requires both \(p_2,p_3\) or neither, leaving \(+4b\) or \(-4b\) up to rational offsets. Thus the active currents are exactly the Cartans and the \(SU(3)_d\) root currents. There are no extra visible charged vector roots. All seven Cartans and the eighth one from \(SU(2)_\rho\) remain, two of them furnishing the Cartans of colour. This is a rank-preserving construction.

The free twist has not removed pairs by a parity swap within the original \(N=2\) matter block. It distinguishes the right polarizations. For example \(dd\) and \(dp\) can share a colour index. Their root difference is even but its phase is \(2r\), so the corresponding vector is absent. A charge-neutral four-form \(\Gamma=\sum_Ke_i-\theta\) rotates \(dd-\theta\) and \(-dh\). Its phase \(4b+2r\) is generic. The conjugate Wilson direction obtained by a constant rotation within \(SU(2)_\Gamma\) is equally admissible and yields a rotated light eigenline. It does not give two independent light poles. The mixed \(K P\) labels are \(\Gamma\) singlets.

A covering-sector exclusion can be made uniform. Let the dimensionless covering radius be \(R_2\) in the convention \(p_{R,2}=(n_2-B\cdot P_{\rm old}-w_2(R_2^2+B^2/2))/(\sqrt2 R_2)\), \(B=3Y\). The left counterpart differs by \(\sqrt2 w_2R_2\). For spacetime fermions the Ramond ground energy, including the geometric twist and its supersymmetric partner, saturates the right mass bound. A massless state must have zero right momenta on the spectator directions. Supersymmetry extends this necessity to the bosons. The left mass equation requires \(p_{L,2}^2/2\le1\), hence \(|w_2| R_2\le1\). Choose \(R_2>3\). All winding, including thirds in the twisted sectors of the free action, is then excluded. At \(w_2=0\) the only nontrivial old twist sector is the original reflection. There \(s(\lambda+V)\) has fractional part \(3/4\) or \(1/4\), so the first-circle right kernel \(n=w-s/2\) is impossible. The chosen spectator Wilson line lies in the old positive subspace and leaves this exclusion unchanged. Pick the reflected torus away from further Narain enhancement, keeping its crystallographic automorphism.

With only the inactive character \(V_3\) the odd roots \(e_i+e_k,\ e_j+e_k\), \(k\notin\{i,j\}\) in the inactive nine, and their opposites give 14 further hypermultiplet dimensions, all neutral under the specified visible group. A generic extra inactive Cartan Wilson vector on the second circle removes these charged hidden roots if desired. Neither choice removes the neutral gravity, torus or orbifold moduli. The claim is about the indicated matter character.

A global charge caveat applies on the free winding sectors. A bare cocharacter \(q\) on canonical lattice labels has integral \((q+H_c)/3\) pairing in the shifted sectors, \(H_c=(1,1,-2)_d\). In the deformed lattice its purely left realization \(q_L\) differs from this generator by \((3Y\cdot q)\widehat n_2=6\widehat n_2\), where \(\widehat n_2\) pairs to \(w_2\). Thus the pure left centre test shifts by \(2w_2\), visible on third-winding states. The bare global generator includes a compensating winding current. All massless charges in the table agree in either convention. A kinetic comparison must specify which current is used.

### 3.3 An extra massless current that ordinary neutral roots cannot remove

Use the colour averages before squaring and put \(D_0=\sum_i e_{d_i}\). Suppress \(e\)'s for the other unit vectors. In the positive gauge space
\[
 v_U=2D_0/3-\theta,\quad v_D=D_0/3+p-\theta,\quad
 v_L=h+p-\theta,\quad v_N=p_2+p_3-\theta .
\]
Then \(Q=v_L-v_D\), \(X=3v_D+v_L=(-1,-1,-1,-1,2,-2,-2,-2)\). The unit tree probes in root conventions are \(Q/\sqrt{4/3}\) and \(X/\sqrt{20}\). They are orthogonal. \(X\) has charges \((2,5,5,0)\), and \(3Y\cdot X=-2\). In particular
\[
 {\rm Gram}(v_D,v_L)=
 \begin{pmatrix}4/3&1\\1&2\end{pmatrix},\qquad \det=5/3 .
\]
This rank test does not require identification of a photon. Removing the purely left \(Q\) projection leaves \(X/4\) on both rows. Their residual tree pole matrix in units of \(g^2\) is \(5/4\) times the all-ones matrix. The four-row Gram determinant is \(8/3\), with \(v_N^2=2\) and \(v_N\) orthogonal to the other three. This is a result for the specified canonical gauge currents with all Cartans retained.

Take any other visible-neutral odd massless root \(Z\) in the same class. Its pairing with each \(d_i+p-\theta\) and with \(h+p-\theta\) is the same, since it is colour neutral and orthogonal to \(Q\). It cannot coincide with those charged roots or their opposites. A common pairing \(+1\) gives two difference roots, and one survives as an even vector because the input phases are opposite and \(Z\)'s phase is \(\pm r\). A common pairing \(-1\) gives the same conclusion for sums. Thus in the absence of additional charged vectors, \(Z\cdot X=0\). An even neutral surviving root with a nonzero pairing would rotate one of the isolated rows to a different light weight of the same visible representation. For the actual solution only Cartans and colour remain. The only active neutral hypermultiplet has no independent flat Higgs direction at vanishing FI parameters, since \(|N|^2=|\widetilde N|^2\) and \(N\widetilde N=0\) force both fields to vanish.

The extra Cartan is a physical vector in the perturbative massless tree spectrum. At zero covering Wilson line its generator lies in the semisimple \(E_7\times SU(2)\) algebra untouched by the free inactive character. A quantized Abelian axion gauging singling out this direction is incompatible with that nonabelian point. A continuously varying flat spectator Wilson line introduces no internal field strength. Vectorlike matter has no four-dimensional chiral anomaly demanding such a gauging. These facts give no lifting term on this branch. An additional flux, gauged axion, resolution, twisted or nonperturbative sector would require a separate calculation of its charges, supersymmetric vacuum and current kinetic matrix.

## 4. Original two-triplet branch, maximal group and partial colour identification

Return to §2 with the two three-planes \(u,d\). In \(SU(8)\) write the block subgroup as \({\rm diag}(U,D,z_h,z_8)\), \(U,D\in U(3)\), \(z_8=(\det U\det D\,z_h)^{-1}\). The alternating tensor of §2 transforms by \(z_h\det D\,U D^{-1}\). Its stabilizer within these blocks obeys
\[
 U=(\det D\,z_h)^{-1} D,\qquad z_8=\det D\,z_h^2 .
\]
Thus \(\Lambda^2D=(\det D)\bar D=(U z_h)^*\) before any electric assignment. This is a partial identification of two formerly independent rotations. Fixing \(z_h=1\) gives the faithful \(U(3)\) action \(8=(\det D)^{-1}D\oplus D\oplus1\oplus\det D\) on the root system. The inactive nine can separately carry \((\det D)^{-1}D\oplus D\oplus D\) in \(SU(9)\). That identification across the two algebras requires extra input. The nine-dimensional label space is distinct from [a compactification with five extra spacetime coordinates](https://github.com/arivero/conneskk/blob/13a635e/STRATEGY.md#L43-L45).

The maximal active Lie algebra after a generic small rotation along \(T\) follows from the \(H\) frame. On the adjoint of \(E_7\) the multiplicities at \(H=0,1,2,3\) are \(39,30,15,2\), with the negative mirror. Indeed the \(SU(8)\) block gives \(19,15,6,1\) by differences, the four-forms \(20,15,9,1\) by sums. The centralizer is \(\mathfrak{su}(6)\oplus\mathfrak{su}(2)\oplus\mathfrak u(1)\) with 32 neutral non-Cartan roots. The commuting \(\mathfrak{su}(2)_\rho\) and inactive \(\mathfrak u(9)\) remain. On the 112 active odd directions the full count including signs is

| \(|H|\) | Pair labels before the \(\rho\) doublet and conjugates | Number |
|---|---|---:|
| 1 | \(dd,uh,uu,d8\) | 48 |
| 2 | \(dh,u8\) | 24 |
| 0 | \(ud,h8\) | 40 |

In particular the even root \(\zeta=(1,-1,\sum_i e_{u_i}+e_h)\) commutes with every \(\gamma_i\) and its opposite. It acts with unit magnitude from \(-\beta_i\) to \(e_{u_j}+e_{u_k}\) and from \(\alpha_i\) to \(\alpha_i+\zeta\). The extra pair therefore has the same mass. Its connecting vector carries the locked character \(\det U\,z_h=(\det D\,z_h)^{-2}\). In the illustrative choice \(Q_d=-1/3,\ Q_h=0\) this vector has charge \(+2\) and the companions \(+4/3\). Other choices change those names while leaving the root relation intact.

### One zero-winding frame for all three transitions

Order the active \(t\) coordinates as \((u_1,u_2,u_3,d_1,d_2,d_3,h,8)\). The three roots
\[
 \delta=(+,+,-,+,+,-,-,-)/2,\quad
 \delta'=(+,+,-,-,-,+,+,-)/2,\quad
 r_0=e_{u_3}-e_8
\]
are even and mutually orthogonal. Apply \(W=s_{r_0}s_{\delta'}s_\delta\) with \(s_\delta x=x-(x\cdot\delta)\delta\). Direct substitution gives, for \(K'=(d_2,d_1,h),\ L'=(u_2,u_1,u_3)\),
\[
 W\alpha_i=e_{d_3}+e_{K'_i},\quad
 W\beta_i=-e_{d_3}-e_{L'_i},\quad
 W\gamma_i=e_{K'_i}-e_{L'_i}.
\]
All have \(w=0\). The action is an ordinary off-diagonal \(U(6)\) generator between two pairs sharing \(d_3\). The original diagonal colour transports to two antitriplets on \(K',L'\). The illustrative \(Q=( (2/3)^3,(-1/3)^3,0,-1)\) transports to \(-1/6\) on the six entries, \(-1/2\) on \(d_3\), \(+3/2\) on coordinate 8. This last entry is a circle contribution in the original coordinates. The transformation is a symmetry of the enhanced current algebra and requires transporting the probes as well.

No even Weyl map holding that \(Q\) fixed sends all six roots to zero winding. Indeed \(f=W^{-1}e_8\) would be orthogonal to all \(\alpha_i,\beta_i\), hence \(f=(x^3,0^3,l,l-x)\). Preserving the distinguished \(A_1\) up to sign gives \(x+l=\pm1/2\), and \(Q\cdot f=-1\) gives \(l=3x+1\). Neither \(x=-1/8\) nor \(x=-3/8\) is compatible with \(2f\in E_8\). The obstruction depends on the fixed generator. This check and the phase transport were cross-checked with the lattice calculation.

## 5. Why ordinary Wilson lines miss the clean family

For two labels \(I,J\) of size two in the \(t\) frame, write the odd roots \(e_I\) or \(e_I-\theta\), \(e_I=\sum_{i\in I} e_i\). Equal \(\theta\)-sign and one shared index give an even difference root. Opposite signs and disjoint indices give an even four-form sum root. With gauge holonomies alone its phase is the corresponding sum or difference. On a common spectator torus its lowest mass is at most the sum of the two matter masses, by taking the sum or difference of the minimizing momenta.

For the \(K,P\) embedding of §3 an up orientation must use \(dd\) or \(dh\), and a down orientation \(dp_i\). Up to CPT, their \(\theta\) signs can be chosen independently. At equal signs choose a shared colour, giving \(d-p_i\) or \(h-p_i\). At opposite signs choose disjoint colours, giving \(dddp_i\) or \(ddhp_i\). Each vector is visibly charged. Using a different \(P\) label for the lepton cannot remove it.

The same result can be seen for arbitrary invariant flavour directions of gauge projections that commute with the chosen colour and charge and preserve the gauge brackets. The visible commutant inside the active algebra is \(\mathfrak{su}(4)_P+\mathfrak{su}(2)_\Gamma+\mathfrak{su}(2)_\rho+\mathfrak u(1)_Q\). For each colour the up state has coefficients \(A_{gr}\) in \(2_\Gamma\otimes2_\rho\) and the down state \(B_{ir}\) in \(4_P\otimes2_\rho\). The disjoint-colour sum projects to the colour singlet \(A\epsilon B^{\mathsf T}\), and the shared-index difference to the triplet \(AB^\dagger\), up to unit basis phases. The contractions follow by \(\rho\)-invariance and their unit coefficients from a single pair of roots. Summing the two-component determinant identity over the rows gives
\[
 \|A\epsilon B^{\mathsf T}\|_F^2+\|AB^\dagger\|_F^2
 =\|A\|_F^2\|B\|_F^2.
\]
At least one of the two even brackets is nonzero and invariant when both inputs are invariant. The free twist of §3 evades precisely the common gauge-invariance premise.

### Two triplets

For the diagonal colour of §4 take one light up, down and charged lepton orientation, with respective absolute charges \(2/3,1/3,1\). Suppose the \(ud\) pair is excluded since the common colour phase also leaves its sextet. In the illustrative assignment the options are \(dd\) or \(uh\), \(dh\) or \(u8\), and \(h8\). The pairs \((dd,dh)\) or \((uh,u8)\) admit both a shared and a disjoint choice by changing colours. For \((dd,u8)\), avoiding the disjoint sum with \(dd\) forces both \(u8,h8\) to have its sign. They then share 8 and give an even difference. In \((uh,dh,h8)\) two signs agree and all three pairs share \(h\).

More generally for any traceless visible Cartan in \(SU(8)\) commuting with the two-triplet colour, the only charged lepton pair is \(h8\). Avoiding an even root with that pair forces every pure pair \(uu,dd\) to have its sign and every mixed pair \(uh,u8,dh,d8\) to have the other sign. A pure pair plus a mixed one admits disjoint colours. Two mixed same-sign pairs give a difference unless complementary, namely \((uh,d8)\) or \((u8,dh)\). Thus only the complementary options or \((uu,dd)\) could work. In all three cases the absolute charge sum of the two indicated orientations is \(2|Q_u+Q_d|=2|Q_h+Q_8|/3=2/3\), impossible for two charges of magnitudes \(1/3,2/3\). All forced vectors are charged. This generalization assumes no visible component along \(\rho\).

Commuting aligned Wilson rotations within the enhanced group preserving the illustrative \(Q\) and colour reduce to the phase calculation. In the rotated frame of §4 the \(E_7\) centralizer of \(Q\) has algebra \(\mathfrak{su}(6)+2\mathfrak u(1)\). The six labels contain two identical colour representations. Commuting unitary rotations on that multiplicity space can be diagonalized preserving colour. Equivalently one can use the \(SU(2)_\Gamma\) acting on the two equivalent blocks and the independent \(SU(2)_\rho\) Cartan. This argument assumes commuting lifts and does not analyze a different discrete action on the spacetime polarizations.

A partial solution takes unrotated phases \((a^3,b^3,c,d)=(3^3,(-2)^3,1,-4)\) plus \(H\) of §2 and \(t=3\) along \(\theta\), all times one sufficiently small common real scale. The rotated phases are \(5/2,-3/2,5/2,-11/2\) by block. Only \(dd,u8,h8\) with the appropriate \(\theta\) sign and their conjugates are massless active odd labels. But \(a=c\) enhances \(SU(4)_{u,h}\), linking the down and charged lepton through a triplet of charge \(2/3\). The active algebra is \(\mathfrak{su}(4)+\mathfrak{su}(3)+3\mathfrak u(1)\). A four-form with \(r,s,k\) indices in the equal \(5/2\), equal \(-3/2\), and \(-11/2\) blocks would require \(r+s+k=4\) and \(5r-3s-11k=0\), hence \(r=3/2+k\), which is impossible.
