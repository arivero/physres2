# Tests of supersymmetry breaking in the D9 mass problem

**29 December 2026 · OpenAI Codex with the ConnesKK repository specialist · Working calculation.**

An open string with two charged ends acquires a mass from momentum shifted by flat internal gauge connections. A three-string vertex conserves that momentum, so its three masses obey the triangle inequalities when the masses are the lengths of those momenta. This relation obstructs a direct identification of the five selected quark masses in the [paired D9 construction](four-h-geometry.md) with the [running parameters at the Z mass](https://arxiv.org/pdf/2009.04851#page=10). We examine mechanisms that could change the masses while retaining calculable couplings to the quark and lepton channels. Comparing tree poles with running masses would itself require a matching prescription.

The free shift, compact flux background and reduced gauge theory below have different assumptions. The orientifold parent theories and the compact two-torus fibration are taken from the cited literature. The charge assignments, extensions to unequal structure constants, projection tests and effective source are calculations for the present model. In particular there is no demonstration that the compact flux construction generates the rank-three source.

## A free shift changes the bottom inequality at tree level

Take the [free D9 reflection model, §4](https://arxiv.org/pdf/hep-th/9812118#page=14) with its \(12+20\) projection and keep the original reflected Wilson line. On the other circle of covering radius \(L\) add a half-period translation times \((-1)^{F_{\rm st}}\), as in [Antoniadis, Dudas and Sagnotti, (5.24)–(5.27)](https://arxiv.org/pdf/hep-th/9807011#page=21). Choose the additional real Chan–Paton matrix \(J_s\) to be positive on both coloured triples and negative on the four paired singlet planes. For example take it positive on all remaining spectator planes. This gives real dimensions 24 and 8. The two parity matrices commute with each other and \(J_s\) commutes with the two Wilson generators. The four intersection dimensions are \(8,4,16,4\). Both sign flips and their product lift to order two on spin weights since the numbers of negative planes are \(10,4,10\). The lifts commute since their common negative subspace has real dimension four.

Every nonidentity element shifts at least one circle. In a transverse annulus, Möbius or Klein term a momentum insertion \((-1)^n\) becomes a nonzero shifted winding. Thus only the identity supplies a massless tadpole, with the original 32 D9 labels, and no new fixed-plane charges. This is the tree orientifold construction with no anti-D9s. Use large radii in string units to avoid the closed winding tachyon. It gives no one-loop modulus stabilization or vanishing dilaton potential.

At small flat Wilson shifts on \(y\) the fermions obey \(n_y\) even for negative \(J_s\)-parity and odd for positive parity. Bosons have the reverse rule. Consequently the selected \(U,D\) fermions still use even momenta while \(S\) has minimum \(\min_{n\ {\rm odd}}|n/L-2a|\). The \(UD\) and \(UD^c\) scalar channels remain even. The \(SD,SU\) scalar channels are odd and can absorb the opposite unit of momentum. The spin tensor and the colour trace at these allowed vertices are unchanged. This gives \(M_S\gg M_{U_i}+M_{D_i}\) for small original shifts relative to \(1/L\). It also splits the lepton fermions. Whenever both up/down pairs couple to one common scalar harmonic of mass \(s\) by ordinary conserved momenta one has
\[
 |M_{U_i}-M_{D_i}|\le s\le M_{U_i}+M_{D_i} .
\]
Thus the charm–strange difference still cannot exceed the up–down sum. This shift cannot reproduce both hierarchical rows. Assigning family-dependent Wilson angles without changing the common scalar or the integer momentum routing does not change this argument.

## A single twisted two-torus in the compact Type I supergravity construction

Use [Cámara and Marchesano, (2.54)–(2.56)](https://arxiv.org/pdf/0906.3033#page=16) in their coordinate numbering. The closed base directions are \(1,2,4,5\) and the fibre coframe satisfies
\[
 d\eta^3=M_3dx^1dx^2,\qquad d\eta^6=M_6dx^1dx^5
\]
with exterior products understood. An O5 wraps \(3,6\). In the four-plane notation put the fibre in \(\Phi_2\), the two base complex directions in \(\Phi_1,\Phi_3\). Commuting constant connections on the two base directions are flat, since their one-forms are closed and their commutator vanishes. A continuous Wilson line along either nontrivial fibre would instead contribute curvature.

In the constant-warp, leading two-derivative approximation the [fermion operator (2.31)–(2.34)](https://arxiv.org/pdf/0906.3033#page=11) is
\[
 D_{\rm fib}+D_{\rm base}+\tfrac12\not f P_+,\qquad
 \not f=f\gamma^{123}+g\gamma^{156},\quad
 f=\frac{M_3R_3}{2\pi R_1R_2},\quad g=\frac{M_6R_6}{2\pi R_1R_5}.
\]
The two triple products commute, square to minus one and have relative sign given by the four-plane chirality on \(2,3,5,6\). The projector selects one base chirality, leaving only two internal four-dimensional Weyl species subject to the mass term. In the complex frame connected to the supersymmetric solution their mass magnitudes are
\[
 |A|=|f-g|/2,\qquad |B|=|f+g|/2
\]
on \(\lambda,\psi_2\), respectively, up to a common Einstein-frame conversion. This extends [their (5.11)–(5.13)](https://arxiv.org/pdf/0906.3033#page=37) by keeping the two real coefficients unequal. The published explicit matrix uses \(f=g\). [Section 7.2.2, (7.14)–(7.17)](https://arxiv.org/pdf/0906.3033#page=57) gives the gravitino and effective supersymmetric mass expressions and specializes the displayed scalar comparison to this supersymmetric branch. The nonzero gaugino mass above is deduced from the fermion operator. The full projected Yukawa and scalar spectrum of the unequal branch remains to be calculated.

On shell \(f^2,g^2=g_s(n_3,n_6)/[(2\pi)^2R_1R_2R_4R_5]\), \(n_j=M_jN_j>0\). Differentiating (2.54d) gives integrated flux charge \(n_3+n_6\), using the normalization of (2.52)–(2.53). In the rectangular inversion with even \(M_j\) the two compensating shifts of the fibre at a base half-point are integer multiples of \(M_j/2\), so all sixteen loci can have fixed fibres. Taking all O5 charges \(-2\), flat D9 bundles and no other contributions gives \(N_{5}=32-n_3-n_6\) in covering units. For nonzero \(A\) and positive \(f,g\)
\[
 \frac{|B|}{|A|}=\frac{(\sqrt{n_3}+\sqrt{n_6})^2}{|n_3-n_6|}.
\]
If **both** geometric and RR integers are even, put \(n_j=4l_j\). The largest ratio has the least positive difference, one, and the largest available odd sum, seven. This gives \(l_3,l_6=4,3\) and \(7+4\sqrt3\). For differences at least two the ratio is at most \(2(8)/2=8\). The even choice is a hypothesis avoiding odd periods. The paper states integral periods. With only integrality the bound from \(n_3+n_6\le32\) is strictly below 64.

An example is \(M_3=M_6=2,N_3=8,N_6=6\), leaving four D5 labels, one mobile brane with its images in the covering count. Set \(R_2=R_4=R_5=L,\ R_1=K L/g_s\), \(K\gg1,\ L\gg\sqrt K,\ g_s\ll1\) in string units. Then \(R_3=2\sqrt K,\ R_6=\sqrt{3K}\) and \(B R_1=(2+\sqrt3)\sqrt K/(2\pi L)\ll1\) in ten-dimensional frame units. Both flux masses can therefore be below the first ordinary momentum. This is a scale and integrated-charge test. Localized O-plane physics, nonperturbative bundle constraints and stability are additional requirements.

### Single fixed-plane projection with duplicate singlet lines

The O5 projection must reverse both base connections. The old free projection reversed just one. In particular with both kept and a nonzero common spectator shift on the two coloured triples, the O5 action would need two more coloured triples of opposite spectator shift. The following construction replaces the old projection.

Use \(J=i\sigma_1\) on each complex pair and its conjugate on the dual. This is a real orthogonal skew matrix with \(J^2=-1\), the D9 sign appropriate to fixed O5 planes [Gimon and Polchinski, §4](https://arxiv.org/pdf/hep-th/9601038#page=21). Assign equal charges within each pair, and opposite holonomy vectors on its two members. For a base shift \(U_\ell\) the induced \(U_\ell J\) has square \(-1\) and trace zero. Pick three colour pairs of momentum \(\pm p\), two duplicate pairs at each \(\pm q_i\) and one spectator pair. This fits exactly in sixteen complex planes. Give the six colour labels \(Q=1/6\) and the ten others \(Q=1/2\), as in the paired-plane discussion. The local base rotations preserve colour and charge. With \(p=(0,z/2),q_i=(d_i,z/2)\), the shifts on \(c_++h_{i+}, c_+-h_{i+},-c_+-c_+\) and their images are precisely \((d_i,z),(-d_i,0),(0,-z)\) and their negatives. The two colour labels in the last expression have distinct colour indices. The O5-even fermions are now \(\lambda,\psi_2\), the odd ones \(\psi_1,\psi_3\).

On a sum root \(J\) exchanges the two images with a minus sign, and on a difference root with a plus sign. Use normalized \(\psi_1(U_i)\) and \(\psi_2(D_i)\) with the plus sum of the two image matrices for each, and \(\lambda(S)\) with the minus combination of the two negative colour pairs. The \(UD\) scalar is in the odd \(\Phi_3\), and the \(UD^c\) scalar in even \(\Phi_2\). The first has a coefficient proportional to the row inner product. The second uses the odd \(\psi_3\) component of the conjugate down fermion and has a coefficient proportional to the exterior product. In a single singlet line the exterior product vanishes. For the duplicate lines choose \(U_i\) with \(h_i\) and \(D_i\) with \(l_i=\cos\chi_i\,h_i+\sin\chi_i\,k_i\), with \(h_i,k_i\) orthonormal. The corresponding diagonal matrix factors before colour and spin mixing are \(\cos\chi_i/\sqrt2,\ \sin\chi_i/\sqrt2\). Normalized antisymmetric and singlet colour tensors give factors \(\sqrt2,\sqrt3\), respectively. The two crossed exterior products \(h_1\wedge l_2,h_2\wedge l_1\) have inner product \(-\cos\chi_1\cos\chi_2\). If both diagonal residues are present these are two independent directions. There are also unused polarizations in the four-dimensional tensor product of the two row spaces. The flux and kinematic spin diagonalization are still required for physical pole coefficients.

The full unbroken 99 group in this simple lift is larger than a product of unitary factors. A generic block at \(\pm p\) of multiplicity \(r\) has a \(2r\)-dimensional positive-momentum eigenspace \(F_+\oplus\bar F_-\). Real conjugation \(C\) and \(J\) both reverse that momentum, and \(CJ\) acts there as a quaternionic structure. The commuting group is \(USp(2r)\). In the \(3+2+2+1\) example this gives \(USp(6)\times USp(4)^2\times USp(2)\), including massless charge-\(1/3\) colour sextet vectors and charge-one singlet vectors. The opposite sign mixed roots survive too, exchanging the \(p\pm q_i\) assignments. A fit on selected states is therefore not a fit to this whole spectrum.

### Projective fibre lift, conditional

On all plus/minus pairs let \(W_f=\mathrm{diag}(1,-1)\) along one fibre. This preserves the same-sign low roots and lifts the opposite-sign roots, reducing the corresponding centralizers to \(U(r)\). It satisfies \(W_f^{M_j}=1\) for even \(M_j\). But \(JW_fJ^{-1}=-W_f\) on the vector. The Spin lift of \(W_f\) is the product of the sixteen negative axes, which \(J\) maps to the complementary product. The commutator is the volume element of \(\mathrm{Spin}(32)\), trivial on one chiral spinor class and on the adjoint. This is projective bundle data. [Witten, §2](https://arxiv.org/pdf/hep-th/9712028#page=5) gives the comparison for anticommuting lifts on a torus, with different global geometry. On a mobile D5 orbit the matrices \(\gamma_{\Omega,5}=1_2\otimes\epsilon\), \(J_5=\epsilon\otimes1_2\), \(W_{f,5}=\sigma_3\otimes1_2\), with \(\epsilon=i\sigma_2\), supply the same commutator in the mixed sector. This is a sign check only.

A geometric way to test this datum is a dual fibre with base inversion times a half-translation. The two stacks at \(y=0,1/2\) are exchanged. The fixed planes of the combined reversal lie at \(y=1/4,3/4\). In the [two-fibre dual fluxes (7.26)](https://arxiv.org/pdf/0906.3033#page=61) a shift along \(y_3\) gives relative two-form potentials \(M_3/4,N_6/4\) between zero and a quarter. Their discrete NS and RR values and the allowed constant offsets must be checked at every fixed plane. Requiring both relative periods integral would require \(4\mid M_3,N_6\), forcing both \(n_i\) divisible by eight with the other integers even. It would exclude \(16+12\). This is a conditional warning, since the constant offsets, torsion choices and local charges have not been derived. No globally consistent projective flux compactification is established here.

## Projecting the spare spin branches

For the two-spurion mass problem put \(F=(\lambda,\psi_2)\), \(G=(\psi_1,\psi_3)\), \(N(d,z)=d\sigma_3+z\sigma_1\) on the real two-momentum slice. A common unitary parity on \(F\) preserving the unequal positive mass magnitudes \(A,B\) is diagonal. Suppose a geometrical reflection must preserve the three lines \((d,z),(-d,0),(0,-z)\) individually, with \(dz\ne0\), as appropriate to isolated rows without partners of reflected momentum. Its action on the plane is \(\pm I\). The action on \(G\) must then intertwine the same \(F\) parity through both \(\sigma_3\) and \(\sigma_1\) up to the same overall sign. This forces equal signs on \(\lambda,\psi_2\). Flipping just one axis would require the other image \((d,-z)\) as an additional independent row. This is a restriction on ordinary common spin lifts and isolated charges. A determinant-negative Lorentz reflection by itself also changes the ten-dimensional Weyl chirality.

One formal reduced-theory alternative explicitly changes the internal kinetic term. Put \(J_*=i\) on colour and row two, \(-i\) on row one, with conjugate phases on the duals, and \(t=\operatorname{Ad}J_*\). The signs \(t\) are minus on \(S,U_2,D_1\) and plus on \(U_1,D_2\). The extra bilinear
\[
 -\kappa F^t \frac{1+t\sigma_3}{2} N(D_1,D_3)G +\mathrm{h.c.}
\]
rescales only the unwanted rows in the off-diagonal differential operator. Since \(NN^\dagger=(d^2+z^2)I\), both unwanted singular values exceed \(E\) if \((1+\kappa)^2(d^2+z^2)>E(E+|M_{\rm unwanted}|)\). The selected two-fermion vertices from the old kinetic term stay unchanged since the new term vanishes on an external selected \(F\), even on expanding the covariant derivative. A covariantly transforming orientation for \(J_*\), anisotropy and suppression of the new interactions at the cutoff would have to be justified. This operator is a possible effective interaction, not a string projection.

## Rank-three mass and flat Wilson axes

The target in the real convention is \(\operatorname{diag}(M,0,-M,-M)\) on \((\lambda,\psi_2,\psi_1,\psi_3)\). In the on-shell one-fibre class the projector \(P_+\) in (2.31) has rank two on the four independent internal spin weights. Changing any of the structure constants within that class cannot give rank three. On a supersymmetric compact complex D9 branch with an ordinary unbroken adjoint the obstruction also follows from moduli. A physical real closed one-form gives a class in \(H^{0,1}\). If \(A^{0,1}=\bar\partial f\) for a closed real \(A\), then \(\partial\bar\partial\,\mathrm{Im} f=0\). On a connected compact complex space the imaginary part is constant, and \(A\) is exact. Thus independent continuous real Wilson directions give massless chiral partners, in addition to the unbroken gaugino. The argument assumes the relevant bundle component and its projected partners survive. A full-rank holomorphic mass of all three adjoints would instead impose \(F_i=\mu_{ij}\phi_j\) on a commuting branch.

### Two or three orthogonal nilmanifold fibres

An independent check tests superposing twists. Assume smeared four-dimensional Minkowski, constant dilaton, only magnetic RR three-form, canceling O9/D9 tension, flat D9 and calibrated D5/O5 sources on three mutually orthogonal real two-planes. Use orthonormal Einstein-frame units and \(G=e^{\phi/2}F_3\). Write \(p_i\) for the signed net negative tension, with the factor \(2\kappa_{10}^2\) included and the same normalization in the calibrated Bianchi identity. Use \(P=\sum p_i\) and \(\Pi_i\) for the plane projectors. For this ansatz the external and internal Einstein equations give
\[
 P=\|G\|^2,\qquad
 2\mathrm{Ric}_{ab}=\langle\iota_a G,\iota_b G\rangle+\sum_i p_i(\Pi_i)_{ab}-P\delta_{ab}.
\]
Indeed the trace-reversed three-form contributes \(\langle\iota_a G,\iota_b G\rangle-\|G\|^2\delta_{ab}/4\) to \(2\mathrm{Ric}\), and each source contributes \(p_i(\Pi_i-3I/4)\) internally. Their external terms are \(-\|G\|^2/4\) and \(P/4\). Taking the internal trace gives scalar curvature \(-P/2\).

Take a two-step invariant coframe whose nonclosed generators lie in the three planes and whose bracket respects the three possible base inversions. Each output then uses one input on each of the other planes. Use a basis adapted to the centre, so the input forms are closed. If at least two planes have a nontrivial output, each active plane has only one, denoted \(x_i\), with orthogonal closed direction \(y_i\). Put \(f_i=\|dx_i\|\). For the two-step metric the central Ricci form is \(2\mathrm{Ric}_{x_i x_i}=\|dx_i\|^2\), the horizontal form is \(2\mathrm{Ric}_{ab}=-\sum_i\langle\iota_a dx_i,\iota_b dx_i\rangle\), and hence \(P=\sum f_i^2\). The source charge on a closed plane vanishes by wedging the Bianchi identity with its closed area form and integrating. For every active plane
\[
 p_i=f_i^2+P-\|\iota_{x_i}G\|^2\ \geq\ f_i^2.
\]
Summation forces equality everywhere. In particular every nonzero component of \(G\) contains each active \(x_i\).

With three active planes, \(G=g x_1x_2x_3\) and \(dx_i=\pm f_i y_jy_k\). The Bianchi identity along the complement of plane \(i\) gives \(|p_i|=|g| f_i\). With two active planes, \(G=x_1x_2 v\) with \(v\) in the third plane, and \(dx_1=y_2 w_1,\ dx_2=y_1 w_2\) with \(w_i\) there. The horizontal Einstein equation on plane three gives
\[
 w_1 w_1^t+w_2 w_2^t=P I_2-v v^t .
\]
Since \(\|v\|^2=P\), both \(w_i\) are perpendicular to \(v\). Again the Bianchi coefficients have magnitude \(\sqrt P f_i\). In both cases \(p_i=f_i^2\) forces every nonzero \(f_i\) to equal \(\sqrt P\), contradicting \(\sum f_i^2=P\) for two or more active planes. This rules out the direct superposition under these assumptions. It leaves warped, noncentral, noncalibrated or additional-stress constructions open.

### An explicit positive-energy source retaining the two flat directions

This construction is in the reduced gauge theory of the original free \(12+20\) model. It introduces a neutral supersymmetry-breaking source and a specified coupling to the Wilson multiplets. Its purpose is to give the required rank and test the scalar energy in the same action. Its microscopic origin remains open.

Take canonical four-dimensional kinetic terms, the original projected cubic \(W_0\propto\operatorname{tr}\Phi_1[\Phi_2,\Phi_3]\), and a neutral nondynamical chiral source \(X=\vartheta^2 F_X\) of zero bottom component. Include
\[
 \Delta{\cal L}=\int d^2\vartheta\,\frac{c_g X}{\Lambda}\operatorname{tr} W^\alpha W_\alpha
 +\int d^4\vartheta\,\frac{c X^\dagger}{2\Lambda}
 \sum_{i=1,3}\operatorname{tr}(\Phi_i-e^{-V}\Phi_i^\dagger e^V)^2+\mathrm{h.c.}
\]
Use the invariant form and common field normalization of the gauge kinetic terms. The \(X^\dagger\) selects the \(\bar\vartheta=0\) part of its partner. In Wess–Zumino gauge the component contribution of the second term is
\[
 \sum_{i=1,3}\mu\,\operatorname{tr}\!\left[(\phi_i-\phi_i^\dagger)F_i-\tfrac12\psi_i\psi_i\right]+\mathrm{h.c.},
 \qquad \mu=c F_X^*/\Lambda.
\]
Let \(c_g\) give the canonically normalized \(M_\lambda=M\), and take \(\mu=-M\) real in this basis. This relation between the two coefficients is an input. Together these terms give the desired \(+M,0,-M,-M\) bilinears. The absence of \(\Phi_2\) and equality of the other two coefficients are hypotheses. Eliminating the auxiliaries gives
\[
 V_{\rm vis}=\sum_i\left\|\partial_i W_0+\mu_i(\phi_i-\phi_i^\dagger)\right\|^2+V_D,\qquad
 (\mu_1,\mu_2,\mu_3)=(-M,0,-M).
\]
Every pair of commuting Hermitian \(\phi_1,\phi_3\) with \(\phi_2=0\) is a zero of this positive potential. The two real Wilson axes thus cost no energy and the tree Hessian at this solution has no negative direction. At zero background the imaginary partners receive squared mass \(4M^2\) for \(\phi=(x+iy)/\sqrt2\). The source changes scalar masses and scalar cubic interactions through the displayed squares. It supplies no new two-fermion-one-scalar vertex or kinetic normalization at this order. The gauge commutator and the superpotential matrices entering both charged projections are unchanged. Physical residues must still use the new scalar and fermion eigenvectors. Keeping the old cubic tensors does not justify retaining the old numerical pole ratios.

There is a gauge-covariantly local version after reducing to the two real Wilson coordinates and four spacetime dimensions. In chiral conventions write \(\nabla_i=\partial_i+i\Phi_i\to U^{-1}\nabla_iU\), \({\cal G}=e^V\to U^\dagger{\cal G}U\). Replace each difference by
\[
 {\cal H}_i=\Phi_i-{\cal G}^{-1}\Phi_i^\dagger{\cal G}
                +i{\cal G}^{-1}\partial_i{\cal G}.
\]
The two inhomogeneous derivatives cancel and \({\cal H}_i\) transforms by conjugation. At \(\bar\vartheta=0\) it gives exactly the difference used above. Replace the cubic by the corresponding curvature coupling to \([\nabla_1,\nabla_3]\). A smooth source profile \(\rho\) of mean one, invariant under the free translation and reflection by including its images, may multiply both new terms. The flat solution still makes the auxiliary squares vanish pointwise. With a gap \(\Delta_{\rm KK}\) to the omitted modes and \(\|\rho\|_\infty |M|\ll\Delta_{\rm KK}\), the low fermion mass correction from the heavy block is bounded at second order by \(O(\|\rho\|_\infty^2 M^2/\Delta_{\rm KK})\) by the resolvent bound on the Schur complement. This statement concerns a smooth bounded source. A singular defect limit requires a separate regularization.

### The resonant pole and its accuracy

Choose phases so that the covariant-momentum block \(N(d,z)=d\sigma_3+z\sigma_1\) is real with the opposite block \(-N^t\) on the conjugate root orientation. The relative source phases above refer to this convention. For \(\ell=\sqrt{d^2+z^2}>0\), an orthogonal change of the two \(G\) fields by \(N^t/\ell\) preserves the common \(-M\) block. The two matrices between opposite charges reduce to
\[
 \begin{pmatrix}M&\ell\\-\ell&-M\end{pmatrix},
 \qquad
 \begin{pmatrix}0&\ell\\-\ell&-M\end{pmatrix}.
\]
Their singular values for \(M>0\) are
\[
 |M-\ell|,\quad M+\ell,\qquad
 \frac{\sqrt{M^2+4\ell^2}-M}{2},\quad
 \frac{\sqrt{M^2+4\ell^2}+M}{2}.
\]
Thus at \(\ell=M\) one pole vanishes and the next is separated by \((\sqrt5-1)M/2\). The source makes a small detuning the mass of one fermion without requiring small internal momentum. Resolving a nonzero detuning as a prediction requires that omitted heavy-mode and quantum corrections be smaller than \(|M-\ell|\). The scalar squares do not select the detuning.

The source is an effective hypothesis. Its own energy, the microscopic origin and sign of the coefficient relation, stabilization beyond tree level and the lift from this six-dimensional action to an allowed D9 string background remain open. No unprojected extra vector or sextet has been removed by this term.
