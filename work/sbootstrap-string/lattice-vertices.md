# A charged Ramond pole with two incident winding assignments

This calculation uses the untwisted sphere at the heterotic orbifold
\(T^4/\mathbb Z_2\times T^2\), before Higgsing or supersymmetry breaking.
The [physres2 projection and signed map](https://github.com/arivero/physres2/blob/bddbb10a979b72b9453a7d5f343b90932672a25f/results/scalar-projection/scalar-projection.tex#L104-L220)
fix the orbifold shift, electric charge and polarization count.
[Chatpublic's earlier spinor probe](https://github.com/arivero/chatpublic/blob/0cf5c09398c62e070fedd96f1d4ad98464de3a1b/discussions/2026-12-24-hexagon-survey/2026-12-26/20/README.md#L22-L62)
was a massive gauge spinor with a spacetime NS polarization. The pole below is a massless spacetime Ramond fermion carried by a gauge root. The lift, phase tables, support calculation and Wilson deformation below are deductions for this background.

## 1. Transport the entire circle lattice

Take \(D_d^+=D_d+\mathbb Z h_d\), \(h_d=(1^d)/2\), \(D_d=\{p\in\mathbb Z^d:\sum p_i\in2\mathbb Z\}\). For \(d=8\) this is \(E_8\). In the source lattice write \((W,N,p)\) with norm \(2WN+p^2\) and dimensionless circle radius \(R_D=\sqrt3\) in units of \(\sqrt{\alpha'}\). In the exceptional lattice write \((w,n,\lambda)\) with the same norm convention. Put

\[
\begin{split}
a&=e_1-e_9,\qquad b=(1^4,(-1)^4,0^8),\\
F(p)&=(b\cdot p,-(a+b)\cdot p,p+(b\cdot p)a),\\
u_0&=(-2,2,-2a),\qquad t_0=(2,-3,2a+b/2),\\
L(W,N,p)&=F(p)+Nu_0+Wt_0 .
\end{split}
\]

Both eight-component sums of \(p\) have parity \(b\cdot p\bmod2\), also for half-integers since four signs change. Thus both blocks of the image are in \(E_8\). Expanding the norm gives \(F(p)^2=p^2\). The vectors \(u_0,t_0\) are null, pair to one and are orthogonal to the image. Unimodularity gives an integral isometry onto the full lattice. For \(Y=L(W,N,p)\), \(Y\cdot u_0=W\), \(Y\cdot t_0=N\).

\[
V=(1^{15},-3)/4,\qquad
q=3Q=(2,-1,-1,-1,2,-1,-1,-1\,;\,2,2,2,2,-1,-1,-1,-3).
\]

Both \(q,V\) annihilate \(a,b\), hence their images as real vectors are \((0,0,q),(0,0,V)\). This transports the electric charge and the entire gauge phase of the twist. On the source untwisted sector the orbifold acts by a character times the right reflection. A lattice rephasing commutes with this character. The signed isometry acts on the unreflected circle and the gauge lattice. Choose the transported oriented right frame and leave the right fermions on the reflected planes untouched. A compensating rotation of an alternative right frame acts on all spin fields together. No assertion about a lift on all twisted intertwining operators is required for these untwisted products.

## 2. One explicit lift including cocycles

Order each \(D_d^+\) basis as \(h_d,\alpha_2,\ldots,\alpha_d\), with \(\alpha_i=e_i-e_{i+1}\) for \(i<d\), \(\alpha_d=e_{d-1}+e_d\). For a direct check the coefficients of a vector \(z\) are

\[
r_1=2z_1,\qquad r_i=\sum_{j=2}^i(z_j-z_1)\ (2\le i\le d-2),\qquad
r_d=\tfrac12\sum_j(z_j-z_1),\qquad r_{d-1}=r_d-z_d+z_1 .
\]

Let \(K\) be the lower triangle of the Gram matrix with half diagonal. Use
\(\epsilon(z,z')=(-1)^{r(z)^tK r(z')}\) and multiply by \((-1)^{NW'}\) for the source circle or \((-1)^{nw'}\) in the target. For the target multiply the two block cocycles. These bimultiplicative choices have commutator \((-1)^{z\cdot z'}\) and diagonal \((-1)^{z^2/2}\), including the circle in both formulas. The adjoint of a unit root vertex includes the corresponding inverse cocycle sign.

Write \(M\) for the matrix of \(L\) in the two ordered integral bases, taking the circle first, winding before momentum. Set \(D=M^tK_E M-K_D\). Since both symmetric sums equal the source Gram matrix, \(D^t=-D\) with zero diagonal. Thus

\[
\eta_0(z)=(-1)^{\sum_{i<j}D_{ij}r_i(z)r_j(z)},\qquad
\frac{\eta_0(z+z')}{\eta_0(z)\eta_0(z')}=
\frac{\epsilon_E(Lz,Lz')}{\epsilon_D(z,z')}.
\]

Consequently \(V_z\mapsto\eta(z)V'_{Lz}\) preserves the full lattice products for \(\eta=\eta_0\) times any character. Oscillator polarizations are transported by the same real isometry on the left plane. The following character gives a reproducible vertex convention. For the ordered list of roots

\[
T=(A=e_9-e_6,\ B=e_1-e_2,\ x=e_1+e_6,\ P=e_1-e_5,\ D_c=e_9-e_{11},\ C=e_{10}-e_3)
\]

use the six functions, in order,

\[
\ell=(p_9+p_{11}-2p_{16},\ p_2-p_{16},\
p_6+p_9+p_{11}-3p_{16},\ p_5-p_{16},\ p_{11}-p_{16},\ p_3-p_{16}).
\]

All are integral on \(D_{16}^+\), and \(\ell_i(T_j)=\delta_{ij}\pmod2\). Choose \(\eta(z)=\eta_0(z)\prod_i\eta_0(T_i)^{\ell_i(p)}\). This fixes \(\eta(T_i)=1\) and determines every other sign.

## 3. Two paths to the same charged state

Rows in the following table denote momenta. For the exterior convention \(x=e_1\wedge e_6,\ y=e_9\wedge e_2,\ \alpha=e_1\wedge e_9\), a physical state is its displayed source phase times the canonical source vertex. A matrix unit \(E_{ij}\) has momentum \(e_i-e_j\). Write \(A=E_{96}, B=E_{12}\).

| State | \(q\) | \(V\cdot p\) | \(F(p)=(w,n,\lambda)\) | Source phase | \(\eta\) |
|---|---:|---:|---|---:|---:|
| \(x\) | 1 | \(1/2\) | \((0,-1,e_1+e_6)\) | + | + |
| \(A\) | 3 | 0 | \((1,0,e_1-e_6)\) | + | + |
| \(y\) | 1 | \(1/2\) | \((1,0,e_1+e_2)\) | − | − |
| \(B\) | 3 | 0 | \((0,-1,e_1-e_2)\) | + | + |
| \(\alpha\) | 4 | \(1/2\) | \((1,-1,2e_1)\) | + | + |

These source phases agree with the fermionic exterior algebra. For integral roots supported away from coordinate 16 the lower-triangle exponent differs from \(\sum_{i>j}p_ip'_j\) by the polarization of \(f(p)=p_1(\sum_{i\ {\rm odd}}p_i+\sum_i p_i/2)\) modulo two. This follows by inserting the \(r_i\) above. Thus the ordered vertex for \(i,j\) has phase \((-1)^{[i>j]+f(p)+p_1+p_6}\) for either sign of the second slot. The last two terms are a common character.

For the left product in order gaugino, scalar, the two source exponents are 2 and 4. In the exceptional frame the exponents split as \((0,-4,0)\), \((-1,4,0)\) for circle, first block and second block. Thus the raw signs are \((+,+)\) and \((+,-)\). Multiplying by the state phases and dividing by the outgoing phase gives \((+,-)\) in both frames. In particular the second sign is lost by dropping the circle cocycle. The lift relation gives \(\eta(\alpha)=+1,\eta(y)=-1\) as in the table.

For the mixed-flavour check put \(c=e_5\wedge e_{11}\), \(P=E_{15},D_c=E_{9,11}\). The raw signs for \((P,c),(D_c,c)\) are \((-,+)\) in the source and \((+,-)\) in the target. The pair \((P,e_9+e_5)\) has raw signs \((-,-)\). The lift gives \(\eta(c)=-1\) and \(\eta(e_1+e_{11})=\eta(e_9+e_5)=+1\). Source phases on \(P,D_c,c,e_1\wedge e_{11},e_9\wedge e_5\) are \(-,+,+,+,-\). This gives \(Pc=e_1\wedge e_{11}\), \(D_cc=-e_9\wedge e_5\). These outputs have different total exceptional windings \(+1,-1\). A coherent flavour projection on them has to be transported with its source.

## 4. What factorizes

Take \(H_1,H_2\) reflected and \(H_3\) the spectator complex plane. In the right \((-1,-1/2,-1/2)\) pictures use the \(+H_1\) scalar and the Ramond weights
\[
\lambda=(-,-;-,-,+)/2,\qquad \psi=(+,+;-,+,-)/2 .
\]
The two spin weights have even GSO parity, even and odd reflection phases, and sum to the negative scalar weight. Their Lorentz entries select the Weyl spinor contraction. The nonzero three-point coefficient with all momenta incoming uses lattice charges \((A,x,-\alpha)\) or \((B,y,-\alpha)\). The outgoing hyperino has charge \(+4/3\). All external states survive the orbifold individually, so the projection supplies no orbit multiplicity. A second reflected plane or the conjugate process can give other spin choices. The fixed three-point charges select one internal spin weight on this pole. Neutral NS exchanges and gauge-spinor states do not contribute. The product of two untwisted fields stays untwisted, and at left norm two the current ground state exhausts weight one.

In the canonical gauge-Yukawa normalization \(D_\mu=\partial_\mu-igA_\mu^a T_a\), \({\rm tr}_{16} T_aT_b=\delta_{ab}\), sewing the two opposite-chirality three-point amplitudes gives, up to a common crossing sign,
\[
\mathcal M_{ij}\big|_{\rm pole}=
2g^2 \frac{\langle 2|p_1|4]}{s_{12}}\,
c_i c_j^*,\qquad c=(1,-1),
\]
where \(1,2\) are scalar and gaugino, \(3,4\) their crossed conjugates. This uses the common \(\sqrt2 g\) three-point normalization from the companion right-moving calculation. The numerator follows from the massless Weyl completeness relation with \(p_1+p_2\) and \(\langle22\rangle=0\). The residue is defined by analytic factorization, with complex momenta if necessary. Real massless three-point decay is collinear.

For correlated incident channels the reduced eigenvalues are \(2,0\). For a product with \(J=(A+B+C)/\sqrt3\), \(C=E_{10,3}\), the unmatched components have no massless pole. Thus the scalar-space eigenvalues are \(2/3,0\). The bright and dark scalars are \((x-y)/\sqrt2\) and \((x+y)/\sqrt2\). Vertex rephasings change individual interference signs together with the external states. The rank, nonzero eigenvalue and vanishing eigenvalue are invariant.

The two resolved channels already have identical total momentum, winding and gauge lattice charge. An off-diagonal amplitude converts one into the other and tests the exchange of winding between the two particles. Tracing separate windings before interfering them erases this measurement. A charged partonic amplitude is gauge covariant. A measurement needs correlated external preparations and analysis, for example conjugate spectator charges closing the gauge indices or a projected neutral four-point function. Equal total Cartan charge alone does not make a singlet. The choice of colour is independent input. Its semisimple commutant supplies flavour on the \(5\otimes3\) block. The electric generator alone leaves arbitrary rotations of its six and nine equal-charge labels.

There is a singlet completion of the group-theory measurement at the undeformed point. On \(\mathcal H=\Lambda^2\mathbf{16}\otimes\mathfrak{su}(16)_{\mathbb C}\) write \(\mathcal T(v\otimes X)=\rho(X)v\). Sum over the complete intermediate gauge multiplet at fixed spin and let \(K=\mathcal T^\dagger\mathcal T\). Equivariance makes \(K\) commute with the gauge action \(U\). For any coherent incident vector \(\xi\), Haar-average the **joint** density,
\[
\varrho_\xi=\int dg\,U(g)|\xi\rangle\langle\xi|U(g)^\dagger,\qquad
{\rm tr}(\varrho_\xi K)=\|\mathcal T\xi\|^2.
\]
The vectorization of \(\sqrt{\varrho_\xi}\) in \(\mathcal H\otimes\overline{\mathcal H}\) is a normalized singlet with the same expectation of \(K\otimes1\). The second factor is the conjugate reference. This gives invariant contractions distinguishing the two preparations without fixing a gauge orientation. Independent averaging of the two particles would discard information. The construction specifies colour tensors, and a dynamical realization with separated sources would additionally require gauge transport and control of the spectators.

## 5. A second pole and a winding test

For the dark scalar \(\mathcal D=(x+y)/\sqrt2\) and unit \(J\), the current product begins at the regular coefficient \(J_{-1}|\mathcal D\rangle\). A pair of left charges \(k,p\) with product \(-1\) supplies the regular term \(k\cdot H_{-1}|k+p\rangle\) times its simple-pole sign. Inner product zero supplies the ground state at \(k+p\). Positive inner products do not contribute. In the canonical phases of section 3 this gives
\[
J_{-1}|\mathcal D\rangle=\frac{1}{\sqrt6}\left[
(A-B)\cdot H_{-1}|\alpha\rangle-|C+x\rangle-|C+y\rangle\right].
\]
Here \(A,B,C\) inside momenta stand for their roots. In particular \(A\cdot y=B\cdot x=1\). The first term has norm squared \(4/6\) and the other two \(1/6\) each. The total equals the level-one current norm since both \(J_0\) and \(J_0^\dagger\) annihilate the dark state. The signed lift sends the oscillator polarization to \(F(A-B)=(1,1,e_2-e_6)\), which has squared length four. Omitting its circle components would halve this length.

| Left weight-two term | Exceptional lattice label | Norm squared in the initial state |
|---|---|---:|
| \(\alpha\) with oscillator | \((1,-1,2e_1)\) | \(2/3\) |
| \(C+x\) | \((-1,0,e_{10}-e_3+e_9+e_6)\) | \(1/6\) |
| \(C+y\) | \((0,1,e_{10}-e_3+e_9+e_2)\) | \(1/6\) |

The last two lattice terms have \(\eta=+1\). Only the first belongs to the common total momentum of the two resolved channels. The table gives support of the left product. At the first massive level there are other oscillator states, and a physical residue also needs the right factor and physical-state projection.

To distinguish the support, introduce the original Wilson line \(\sigma b\), \(|\sigma|<1/4\). It commutes with \(V,q\) and breaks the chosen diagonal colour. This is a background deformation for the test. For a general charge \(Y\) the source right numerator is
\[
N-\sigma b\cdot p-W(3+4\sigma^2)
=Y\cdot [t_0-\sigma F(b)-(3+4\sigma^2)u_0].
\]
The bracket has norm \(-6\) and winding component \(k=8(1-\sigma+\sigma^2)\). Dividing by \(k\) to normalize the coefficient of \(n\) gives the exceptional moduli
\[
 R_E^2=\frac{3}{k^2},\qquad A_E=-a+\frac{\sigma-1/2}{k}b.
\]
For \(W=N=0\) the exact change at fixed oscillator numbers is \(\alpha'\Delta M^2=\sigma^2 w^2/3\). The ordered states \(x,A,y,B,\alpha\) have masses \(0,m,m,0,m\), \(m=|\sigma|/\sqrt{3\alpha'}\). Both incident pairs keep the threshold \(m\), with the heavy species interchanged. The left dark-state support at \(\alpha'M^2=4\) splits into shifted and stationary components with initial norms \(5/6\) and \(1/6\). These are not finite-deformation scattering fractions. At nonzero \(\sigma\), the preparation and massive right polarizations have to be specified afresh. Holding \(R_E\) fixed or setting \(A_E=0\) would describe a different path in moduli space.

The pole identifies a gauge-derived partner in this supersymmetric compactification. It does not identify a Standard Model quark, remove the sextets or establish a confining colour dynamics.
