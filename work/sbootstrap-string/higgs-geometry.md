# Neutral endpoint Higgsing on the rigid Type I curve

This note uses the large-radius open-string theory in [the brane construction](brane-check.md) and [the endpoint calculation](endpoint-dynamics.md), specifically the positive orientation of the four D9 blocks. The distinction between a light fluctuation and a simultaneous vacuum expectation is essential. The results are local near the split configuration in the perturbative supersymmetric effective theory, with a formal holomorphic argument for higher orders. They do not establish an exact metric on a fully backreacted string background.

## Compact D-flatness

Let \(T\) be the exceptional section disjoint from the zero section in the rational elliptic surface over \(E_1\) of the degree-seven del Pezzo base. The D9 blocks \((A,B,C,N)\) have multiplicities \((9,3,3,1)\), classes \((D_2,D_3,D_1,2D_1)\), degrees \((2,3,1,2)\) on \(T\), and \(D_3=D_1+D_2\). The neutral block \(N\) has zero electric charge. Denote the two corresponding fundamental zero modes by \(H_1,H_2\). Their gauge-invariant symplectic contraction on the D5 is \(J(H_1,H_2)=v^2\). It is charged under \(U(1)_N\).

The trace densities of the D9 matter moment map, per Chan–Paton index, must lie in the two-dimensional space
\[
  (a,\ a+x,\ x,\ 2x).
\]
Indeed [the Type I FI and axion formulas](https://arxiv.org/pdf/hep-th/0510050#page=8) depend only on the indicated blocks' fluxes. The cubic and curvature corrections vanish separately for these classes. The generator \(2Q_C-3Q_N\) has identically zero axion image, since \(3\cdot 2D_1-3(2D_1)=0\). Its moment map on \(H\) alone is strictly negative. No Kähler displacement by itself permits this expectation.

There is a compensator in the original compactification. Turn on the positive \(99\) field
\[
 Y_{BC}\in B\otimes C\otimes H^1(B_{\rm base},\mathcal O(D_3+D_1)).
\]
Its colour tensor is the identity pairing \(3_{-1/3}\otimes\bar3_{1/3}\), and it carries no electric charge. Since \((D_3+D_1)^2=-16\) and its anticanonical degree vanishes, its multiplicity is seven. It is the upper triangular extension, opposite in charge to the \(99\) field coupling to \(P_B P_C\). Each \(B,C\) row receives the same positive moment \(x\) when the kinetic norm is included. Set \(2x=\|H_1\|^2+\|H_2\|^2\), using the matter metric. In a canonically normalized wavefunction basis take the two columns on an orthogonal symplectic plane with equal norms. Their sum of projectors on that plane is orthogonal to the compact symplectic Lie algebra. This solves the D5 D-terms. The D9 densities are \((0,x,x,2x)\). Nonabelian traceless moments vanish.

Write \(J_X=t(\sigma+bc)+p^*\delta J\), \(b>1,\ c=-K_B\). For any of the flux blocks the varying FI integral is \(\frac12\int J_X^2 D=t\,\delta J\cdot D\). In the \(D_1,D_2\) basis the intersection matrix is
\(\left(\begin{smallmatrix}-2&-1\\-1&-4\end{smallmatrix}\right)\), of determinant seven. Hence the two needed FI values of opposite sign to the matter densities can be chosen independently, with \(t\delta J\cdot D_2=0\) in this example. The perturbation is small for small vevs and lies inside the Kähler cone. This calculation uses common D-term units before multiplication by the four-dimensional gauge couplings. It solves the leading matter and FI equations. The two independent FI directions and complexified gauge rotations allow small smooth corrections to the positive kinetic norms at a regular point. No stabilization of either Kähler direction was imposed.

## The holomorphic test

On the rigid curve, write \(\mathcal P_i(z)\) for a D5 fundamental of polynomial degree \(d_i-1\). Its \(99\) coupling is the Serre pairing of \(J(\mathcal P_i(z),\mathcal P_j(z))\) with the restricted negative-charge class. For positive blocks \(U,V\), restriction of \(H^1(-U-V)\) to the base exceptional curve is onto by \(H^2(-U-V-E_1)=0\). The curve \(T\) projects isomorphically to \(E_1\). Thus the full space of polynomials of degree \(d_i+d_j-2\) is tested. For \(N,N\) the alternating Chan–Paton tensor is zero. In particular there is no \(99\) field testing \(H_1\wedge H_2\) as an independent constant. At a single point \(J(H(z),H(z))\) vanishes identically.

One can control higher holomorphic products for the positive branch. Give **all** the positively oriented D9 fundamentals charge \(+1\) under the common D9 centre in these coordinates. All chosen \(59\) vevs then have weight \(+1\), and all upper triangular \(99\) extensions have weight \(+2\). The open-string endomorphism complex has weights only \(0,\pm1,\pm2\). A perturbative equivariant minimal model of the [open-string deformation algebra](https://arxiv.org/pdf/hep-th/0412209#page=8) preserves these weights. The only possible obstruction with two or more positive inputs is the quadratic product of two \(59\) classes in weight two. It is the restriction test just given. Every higher product of the chosen vevs has weight greater than two. In particular a positive extension cannot change the cubic test on the positive slice. This argument uses perturbative Chan–Paton conservation, including for a centre with a Stückelberg mass. Axion-dependent instanton coefficients are outside it.

Take \(H(z)=h_0 z_0+h_1 z_1\) on the Higgs plane with \(J(h_0,h_1)\ne0\). The \(X_{iN}\) equation for a charged fluctuation in that plane is pointwise
\[
 J(H(z),\mathcal P_i(z))=0,\qquad
 \mathcal P_i(z)=f_i(z)H(z),\qquad f_i\in H^0(\mathcal O(d_i-2)).
\]
The two entries \(z_0,z_1\) have no common zero. This proves the divisibility globally. The other symplectic directions are not constrained by this equation. The surviving plane modes have dimension \(d_i-1\) per Chan–Paton index. Any two of them have zero local symplectic contraction on \(T\). The bilocal expression is \(f_i(z)f_j(w)J(h_0,h_1)(z_0w_1-z_1w_0)\), which can be nonzero. A coupling to that bilocal quantity requires another interaction.

Ordinary small \(99\) pullback deformations have no holomorphic mass term for the restricting field. For a \(c\)-semistable base bundle \(V\), \({\rm Hom}(V,V\otimes(K_B+E_1))=0\) by negative relative slope. This removes \(H^2({\rm ad}\,V(-E_1))\), and restriction remains onto. In the split model also \(H^0({\rm ad}\,V\otimes K_B)=0\), so Leray supplies no additional infinitesimal \(99\) deformation in the fibre direction. The positive \(Y_{BC}\) above restricts to a split extension by \(H^1(\mathcal O(4))=0\). In particular deforming its amplitude leaves the single-curve obstruction in place.

## Meaning of the Higgs branch for the D5 charge

The four-dimensional gauge group on the first stack decreases from \(USp(28)\) to \(USp(26)\) when the two independent columns acquire vevs. The D5 charge remains conserved. A check of local smooth dissolution uses the [Type I small-instanton description](https://arxiv.org/pdf/hep-th/9511030#page=14). At each point the condensate uses a single positive isotropic D9 line and spans only one direction in its symplectic two-plane. The transverse position fields have no holomorphic zero modes on this \((-1,-1)\) curve. With vanishing transverse ADHM matrices, the pointwise image cannot generate that two-plane. This fails the regular instanton stability test. The active orthogonal rank-two D9 pair also has no nonabelian instanton with a variable size at fixed first Chern class. The small expectation therefore supports a wrapped defect description with the same total charge. The four-dimensional Higgs calculation does not justify replacing the stack by a smooth rank-two D9 bundle with an extra unit of instanton number. Curve-dependent gauge connections and the real moment equations are essential to any microscopic smoothing analysis.

## Two disjoint sections with one restriction map

An alternative uses the same threefold and total charges, with a different representative of the residual D5 class. On the rational elliptic surface over \(E_1\) select \(T=e_1,\ T'=e_2\) and \(\sigma=e_9\) among the nine disjoint exceptional sections of the cubic pencil. Both \(T,T'\) are rigid in \(X\) with class \(\sigma E_1+F\), as in the section calculation in the brane note. Use fourteen units on \(T\) and one on \(T'\). Put \(\ell=H_{\rm plane}-E_1-E_2\), \(f_1=H_{\rm plane}-E_1,\ f_2=H_{\rm plane}-E_2\). The remainder is
\[
 3\sigma\ell+\sigma[24f_1+9f_2]+30F .
\]
After contraction of \(\ell\), choose the bidegree \((24,9)\) curve on the quadric to avoid the contracted point. Its genus is 184. Both section components miss the two occupied sections and generic fibres over other base points are disjoint. The new \(USp(2)\) stack has 32 fundamental components and is completely Higgsed by its two neutral modes. One can use the same positive \(Y_{BC}\) with \(2x\) now equal to the sum of the two condensate norms. This is the branch with the simplest higher-product argument.

The \(99\) fluctuations are pullbacks, and both restrictions identify with the same base class. Choose spin frames absorbing nonzero local trace constants. In holomorphic symplectic bases let \(H'=c_0 H\), with \(c_0\ne0\). This is possible for any two invertible maps of the two-dimensional neutral mode space by separate complexified gauge rotations, with \(c_0^2\) the ratio of their determinants. Canonical norms need not be the same on the two curves. The common linear condition is
\[
 J(H,\mathcal P_i+c_0\mathcal P'_i)=0,\qquad
 \mathcal P'_i=-\mathcal P_i/c_0+f_i H .
\]
The two plane spaces together have kernel dimension \(4d_i-(d_i+1)=3d_i-1\). On the subspace \(f_i=0\) the common \(99\) vertex on two fluctuations is
\[
 J(\mathcal P_i,\mathcal P_j)+J(\mathcal P'_i,\mathcal P'_j)
 =(1+c_0^{-2})J(\mathcal P_i,\mathcal P_j).
\]
Thus both individual local overlaps and the net interaction can be nonzero. For example take two different \(C\) labels of degree one and constant independent plane vectors. The \(X_{CC}\) field testing their product is a nonzero restriction, and no \(C\) expectation was used to pair it. The cubic on these tangent fields survives for generic \(c_0\). A field-dependent choice of basis or canonical normalization can change its numerical coefficient.

This is a nonzero derivative of the superpotential on light fluctuations. If both charged fields also condense then the combined \(X_{ij}\) F-term has to vanish. For \(c_0^2=-1\) the two local sources cancel on the indicated subspace, giving a vanishing net coupling there. No nonzero total source is compatible with that unmodified F-term. Nor has an infinitesimal motion from the previous spectator configuration been established. The new section is rigid. Equality of homology is insufficient to identify components of a brane moduli space.

### Alternative compensation on a third rigid section

One may instead add a single stack on a nonzero exceptional section \(T''\) over \(E_2\), disjoint from \(\sigma\). The base curves \(E_1,E_2\) are disjoint. The remaining representative is
\[
 4\sigma\ell+\sigma[23f_1+9f_2]+29F ,
\]
where the bidegree curve has genus 176. Indeed subtracting the fifteen sections over \(E_1\) and one over \(E_2\) consumes 16 of 45 fibre units and leaves \(12c-15E_1-E_2\) on the base. The degrees on \(T''\) in the original order are \((1,0,-1,-2)\). The third stack has 14 fundamental components, \(9A+3C^*+2N^*\), and no Wilson or normal modes. All three occupied stacks have even probe counts. The two conjugate neutral columns can completely Higgs this \(USp(2)\). Their squared norm is chosen to equal the sum of the two positive norms. Thus all D9 moments vanish at the original FI point.

For the neutral vevs alone one can also see formal holomorphic compatibility despite the opposite charges. Restrict to the orthogonal summand \(N\oplus N^{-1}\) and the three occupied D5 objects. On the complement of the negative support only positive vevs remain. On the complement of the positive supports only negative ones remain. On either open set higher obstructions from those inputs have no target, since a weight-two \(99\) tensor on a single line is alternating and vanishes. The common open set misses all three occupied curves. Its only remaining summand is the orthogonal line pair with weight-zero adjoint. Hence restrictions of the one-sign deformations are formally trivial there by equivariance, order by order in their parameters. Identifying them with the undeformed object on that overlap glues the two formal deformations. Other D9 blocks and unoccupied D5 stacks can be added as undeformed direct summands. This argument uses descent for local perfect complexes with the duality pairing. It does not evaluate arbitrary charged-field interactions on the resulting mixed-sign branch. In particular the weight bound protecting the charged cubic on the all-positive solution is stronger.

An opposite neutral expectation on the disjoint high-genus spectator is possible at the level of zero modes as well. In the original one-curve distribution the degree of \(N^*\) there is 28. With trivial symplectic rank two, Riemann–Roch gives at least 28 spin-twisted sections per component. Two independent orthonormal sections can form a symplectic pair of equal norms. The analogous degree for the two-section distribution is 30. This version retains the large spectator deformation sector. The positive \(99\) construction avoids depending on its detailed dynamics.

## A larger expectation on the original stack

There is a separate rank-26 solution of the same leading equations. Split \(A=A_1+A_2+A_3\) with colour and electric representations \(3_{2/3},\bar3_{-2/3},\bar3_{1/3}\). Take the colour pairing on \(A_1,A_2\) multiplied by the alternating wave tensor on \(H^0(\mathcal O(1))\). Pair \(A_3,B\) through the alternating wave tensor between \(H^0(\mathcal O(1))\) and its image under multiplication by a fixed \(\ell_0\in H^0(\mathcal O(1))\) in \(H^0(\mathcal O(2))\). In compatible monomial coordinates with \(\ell_0=z_0\), the two matrices are proportional to
\[
 \begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 \begin{pmatrix}0&1&0\\-1&0&0\end{pmatrix}.
\]
Each gives zero upon same-point polynomial multiplication. Add the neutral rank-two pair. These occupy orthogonal symplectic spaces of dimensions \(12,12,2\), leaving \(USp(2)\). The original diagonal colour and electric transformations on the paired columns are compensated by symplectic gauge transformations. The surviving group acts diagonally on the locked sectors.

For positive matter metrics pass to canonical bases. Each rectangular pair matrix admits singular-value decomposition with the square roots of its nonzero singular values assigned on both symplectic partners. This makes the D5 moment zero, with equal trace density on the two blocks paired for each colour. Rescale the two non-neutral matrices to a common density \(a>0\). The neutral pair supplies \(2x\), and the positive \(Y_{BC}\) adds \(x\) on each of \(B,C\). The total densities are precisely \((a,a+x,x,2x)\). The two FI displacements above solve the compact conditions without negative matter inputs. All the chosen vevs obey the same positive weight argument, so the quadratic obstruction is the only one on this slice.

The remaining fundamental flavour labels are \(B_{\rm rem}\oplus C\) of dimension six. The remnant \(B_{\rm rem}\) is the quotient of the quadratic polynomials by \(\ell_0 H^0(\mathcal O(1))\). Evaluate at the zero \(p_0\) of \(\ell_0\). The \(99\) tensors testing \(BB,BC,CC\) can be taken as evaluation at \(p_0\) on quartics, quadratics and constants respectively. Each annihilates the occupied \(B\) modes since they vanish at \(p_0\), and there is no occupied \(C\) mode. These coefficients test all the remaining symplectic mesons with ranks \(3,9,3\) at this order. A \(USp(2)\) theory with six fundamentals has a cubic Pfaffian in the confined description, but its fifteen mesons also have the indicated \(99\) couplings. Their canonically normalized masses and the energy window in which the Pfaffian can be probed are independent calculations.

Finally \(Q_A-3Q_B+3Q_C\) is a second axion-free generator. The \(Y_{BC}\) and neutral vevs preserve it. Upper extensions in \(A_1 A_2\) and \(A_3 B\) have charges \(+2,-2\) and can preserve the indicated colour and electric subgroup. Every colour- and electric-neutral two-ended \(99\) expectation used here is even under this generator. These extensions alone cannot remove its order-two action. A physical claim about an allowed transition must still test all unbroken continuous and discrete charges.
