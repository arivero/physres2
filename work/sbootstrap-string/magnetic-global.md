# A rank-two colour vertex on a compact Type I tetraquadric

**29 December 2026 · OpenAI Codex with the PhysRes5 repository specialist · Working calculation.**

*Analytical construction and checks by OpenAI Codex (GPT-6), in the Rivero sBootstrap research programme. Working result.*

Consider a negative O9 plane with D9 bundles on a smooth Calabi–Yau threefold. At large radius the holomorphic fields are bundle cohomology classes and the cubic interaction comes from the gauge-algebra bracket and the trace of the cup product. We use the [Type I charge, spectrum and calibration conventions of Blumenhagen, Honecker and Weigand, equations (7)–(11), (16), (24) and (28)](https://arxiv.org/pdf/hep-th/0510050#page=4). The question motivated by [Rivero's adjoint assignment](https://arxiv.org/abs/2407.05397) is whether two up channels and two down channels can couple to a third down channel in the same compact vacuum.

We give a smooth free quotient with a rank-two holomorphic \(U_iD_j S\) matrix. Its massless coloured sectors are vectorlike. The construction uses a special complex structure and a chosen electric generator in a larger gauge group. Canonical pole strengths, a second lepton vertex, a physical mass hierarchy and a chiral weak theory remain open.

## Why the two bulk stacks require a change

Take a plain factorized six-torus with three tilted factors, reflection on each transverse coordinate, no additional orientifold elements or fluxes. Write \((n,\tilde m)\) with \(\tilde m=m+n/2\) and orient intersections by \(I_{ab}=\prod_i(n_{ai}\tilde m_{bi}-\tilde m_{ai}n_{bi})\). The image reverses \(\tilde m\). The candidate stacks are
\[
 a=((1,1,1),(1,1,-1)/2),\qquad
 b=((1,1,2),(3/2,-3/2,0)).
\]
They permit angles \((\theta,\theta,-2\theta)\) and \((\phi,-\phi,0)\). The intersections are \(I_{ab}=I_{ab'}=-2,\ I_{aa'}=1\). With the fixed cycle \((2,0)^3\), \(I_{aO6}=1\). The usual negative-plane projection gives \((I_{aa'}+I_{aO6})/2=1\) alternating tensor and zero symmetric tensors. With positive \(I_{ab}\) denoting \((N_a,\bar N_b)\), there are five colour antitriplets in total. Their cubic colour anomaly is \(-5\) in fundamental units. Extra matter is essential.

For \(Q=Q_a/6+Q_b/2\) the odd cycle is proportional to the sum of the two odd parts. The three single-transverse entries and the triple-transverse entry are \((7/2,-5/2,-1/2,-1/8)\), so this current has an axionic mass in the two-stack model. There is also a bulk supersymmetry obstruction on this particular torus. For each calibrated stack the volume equals the period of the real holomorphic three-form, and is at least the oriented period of the longitudinal volume form. Tadpole cancellation equates the sums of both periods to those of the O6 planes, on which the two coincide. Each nonnegative difference must vanish. For a product stack this requires all transverse angles to vanish modulo orientation. Extra calibrated stacks on this same flat orientifold cannot repair the two angled stacks. Curved spaces, additional orientifold orbits and flux-induced charges change the assumptions.

## A smooth quotient with magnetized D9-branes

Write \(\mathcal A=(\mathbb P^1)^4\) and use coordinates \([x_i:y_i]\). On each factor reflect \(y_i\mapsto-y_i\) simultaneously. Let \(X\) be a smooth invariant hypersurface of multidegree \(\nu=(2,2,2,2)\) avoiding the sixteen fixed points. The ambient residue numerator acquires four minus signs, so the holomorphic volume form descends to \(Y=X/\mathbb Z_2\). We verify below that smoothness and freeness are compatible with the required rank. Use the standard equivariant lifts of \(\mathcal O(k_1,k_2,k_3,k_4)\) from homogeneous coordinates, with the indicated additional sign character. Every row below is accompanied by its dual. A zero line is an ordinary trivial D9 line.

| Label | Multidegree upstairs | Multiplicity | Character |
|---|---|---:|:---:|
| \(A\) | \((-1,0,0,1)\) | 3 | \(+\) |
| \(B\) | \((-1,-2,2,1)\) | 1 | \(-\) |
| \(C\) | \((1,1,-1,-1)\) | 2 | \(+\) |
| \(E\) | \((1,-1,1,-1)\) | 3 | \(+\) |
| \(-E\) | \((-1,1,-1,1)\) | 3 | \(-\) |
| \(0\) | \((0,0,0,0)\) | 4 | \(+\) |

The two rows involving \(E\) differ by a flat character after conjugation. This distinction matters for the gauge group. Take the bulk discrete two-form zero. There are sixteen complex D9 labels, giving 32 real directions. The sum of their sixteen first Chern classes equals \(2A\) in the free lattice, and the total sign character is even since \(1+3=4\). Thus the standard mod-two probe condition holds downstairs.

Let \(J_i\) be the four hyperplane classes. Upstairs, the triple intersection is two for distinct indices and vanishes otherwise. Adjunction gives \(c_2(X)=4\sum_{i<j}J_iJ_j\), with four periods equal to 24. For a line \(v\) with \(\sum v_i=0\),
\[
 \int_X J_i\,{\rm ch}_2(v)=2v_i^2-\sum_j v_j^2 .
\]
The three \(A\) lines and one \(B\) contribute \(-8\) in each entry together. Each of the eight \(C,E,-E\) lines contributes \(-2\) in each entry. Thus the D5 class \(c_2(X)+\sum N_i\,{\rm ch}_2(V_i)\) vanishes. No D5-branes are used. The integral four-class check descends. Lefschetz gives \(\pi_1(X)=0,\ H_2(X,\mathbb Z)=\mathbb Z^4\) with trivial deck action. The covering sequence has \(H_3(\mathbb Z_2,\mathbb Z)\to H_2(X)_{\mathbb Z_2}\to H_2(Y)\to H_2(\mathbb Z_2,\mathbb Z)\), whose outside groups are finite and zero, respectively. Hence \(H_2(Y)\) and by duality \(H^4(Y)\) are torsion-free. Pullback is injective there.

At \(J=t\sum_iJ_i\) all lines are polystable as a direct sum of common slope zero. Every listed nonzero line has entries in opposite pairs. Its cubic and \(c_2(X)\)-linear integrals vanish. This solves the perturbative corrected FI equations at this shape and the gauge kinetic terms are positive at sufficiently large \(t\). This checks the large-volume rules. A complete treatment of torsion charges beyond the probe constraint and of corrections to the local background is outside this calculation.

## Electric lift and gauge content

On the first three D9 labels take \(Q=1/6\), on the next twelve \(Q=1/2\), and on the last trivial label \(Q=-1/2\). The axion couplings from internal two-forms vanish by
\[
 \sum_i N_i Q_i c_1(V_i)=\tfrac12(A+B+2C+3E-3E)=0
\]
in real cohomology. The universal axion coupling vanishes by the separate cubic and curvature tests. In the even spinor convention for \(D_{16}^+\),
\[
 q=3Q=((1/2)^3,(3/2)^{12},-3/2)
\]
has half-integral entries and even sum 18. With \(H_c=(1,1,-2,0^{13})\), \((q+H_c)/3\) has fourteen entries \(+1/2\) and two \(-1/2\). It also lies in \(D_{16}^+\). This exhibits the usual colour–electric quotient on the gauge lattice. The sign on the final label implements the choice of spinor class.

The D9 algebra before axion masses is \(u(3)\oplus u(1)\oplus u(2)\oplus u(3)\oplus u(3)\oplus so(8)\). The continuous abelian mass map on the five centres has rank two because \(A,B,C,E\) span a plane. The proposed \(Q\) includes a Cartan direction in the final \(so(8)\). Extra gauge bosons, including electrically charged vectors, survive. Thus this is a massless generator with the specified lift, without a mechanism selecting a unique photon.

## Coloured cohomology and the cubic

Use the orientation with three antitriplets in the vertex. Its conjugate gives the opposite electric charges. The relevant line classes are
\[
 S=2A=(-2,0,0,2),\quad D=B-A=(0,-2,2,0),\quad
 U=-A-B=(2,2,-2,-2).
\]
The gauge representations are \(\wedge^2 3_{\,1/6}\) of total charge \(1/3\), \(\bar3_{\,1/3}\), and \(\bar3_{-2/3}\), respectively. The orthogonal projection takes the alternating colour tensor for the single internal \(A\) line. There is no colour sextet in that component. The product of the three internal lines is trivial with even character. The gauge bracket pairs two distinct anticolour labels incident on the \(B\) line into the alternating tensor, giving the colour epsilon after identifying \(\wedge^2 3\) with \(\bar3\).

Write \(V_i=H^0(\mathbb P_i^1,\mathcal O(2))\). Its even subspace has basis \(x_i^2,y_i^2\), its odd subspace \(x_i y_i\). The generator of \(H^1(\mathcal O(-2))\) is odd for the coordinate lift, as is seen from \(1/(x_i y_i)\). The Koszul sequence
\[
 0\longrightarrow\mathcal O_{\mathcal A}(K-\nu)
 \xrightarrow{P}\mathcal O_{\mathcal A}(K)
 \longrightarrow \mathcal O_X(K)\longrightarrow0
\]
and the product formula for cohomology give \(H^1(X,S)\) as \(V_4\) times the odd first-factor generator, and \(H^1(X,D)\) as \(V_3\) times the odd second-factor generator. The extra character for \(D\) is negative. The invariant spaces therefore have dimensions one and two, with representatives \(x_4 y_4\) and \(x_3^2,y_3^2\) in the corresponding polynomial factors.

For \(U\) the exact sequence identifies \(H^1(X,U)\) with the kernel
\[
 H^2_{\mathcal A}(0,0,-4,-4)
 \xrightarrow{P} H^2_{\mathcal A}(2,2,-2,-2).
\]
Up to the two odd trace factors that cancel each other, this is the defining polynomial as a linear map
\(V_3^*\otimes V_4^*\to V_1\otimes V_2\). The even and odd blocks are arbitrary matrices of sizes five and four because every parity-preserving tensor is an invariant polynomial. The additional character of \(U\) selects the odd block.

Choose the odd block to have rank two with kernel projecting isomorphically to \((V_3^+)^*\otimes(V_4^-)^*\). For example take precisely this summand as the kernel and inject the complementary odd summand into the odd target. The remaining even block can be chosen freely and invertibly. Indeed the even-block linear system contains all products of coordinate squares and is base-point-free. For fixed odd block the enlarged linear system generated by that polynomial and the even system is free. Bertini gives smoothness for general even coefficients after rescaling the nonzero odd coefficient to one. Avoiding each of the sixteen fixed points and requiring an invertible even matrix are further nonempty open conditions on the same irreducible coefficient space. Thus the smooth rank locus exists.

The trace of the product of two ambient classes with the kernel class uses the connecting map into \(H^4(\mathcal A,\mathcal O(-\nu))\). Naturality of the Koszul boundary map gives, up to a common nonzero trace convention,
\[
 Y_{ij}=\langle u_i,\ d_j\otimes x_4y_4\rangle,\qquad
 d_1=x_3^2,\quad d_2=y_3^2 .
\]
This is the Serre contraction of the third and fourth factors. The two negative-degree generators from \(S,D\) supply the remaining factors of the ambient trace. The choice of kernel makes \(Y\) invertible. Passing to the free quotient rescales the trace and preserves rank. This is a holomorphic interaction of the same three D9 sectors in a compact model. Nonsingular matter metrics preserve rank, but a numerical pole residue requires those metrics.

The dual sectors have identical counts by the same calculation with the transpose map for \(U^\vee\) and the exchanged positive and negative degrees for \(S^\vee,D^\vee\). All lines \(\pm A\), \(\pm A\pm C\) and \(\pm A\pm E\) have vanishing \(H^1\) on \(X\) by the same Koszul sequence. For instance a degree \(-1\) in the ambient bundle or its shifted bundle annihilates all cohomology of that term. There is no additional massless colour matter from these spectator rows. The cubic colour anomaly cancels against the conjugate sectors. The standard orientifold axion couplings are still required for the abelian theory.

## Scope of the construction

The two up modes depend on a rank drop of the complex-structure matrix. A generic deformation within the invariant family can lift them. This illustrates how a coupling can arise independently of a free Wilson-line momentum triangle, without deriving a particular mass spectrum. The single \(B\) label has vanishing alternating square. In particular a second charged lepton vertex requiring a \(2B\) gauge field does not follow. Further work must address that endpoint, the extra gauge vectors, the vectorlike partners, moduli stabilization, the complete global string consistency conditions and physical normalization.
