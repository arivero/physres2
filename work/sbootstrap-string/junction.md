# Two physical 99 fermion vertices at the extra line

Use the half-five-brane BSGP projection and the vertex normalization in [the disk calculation](type-i.md). The background and unbroken supersymmetry are common to both vertices. The extra line is labeled \(h=16\). The first calculation uses no torus Wilson lines. An enhanced circle comparison follows separately.

## The physical central generator

On the D9 fundamental put \(Q_9=\operatorname{diag}((2/3)^6,(-1/3)^9,x)\). The massless central direction obeys \(A_I=-4\widetilde A\) at each D5 site in the conventions of [Berkooz et al., §3.2](https://arxiv.org/pdf/hep-th/9605184#page=23). At \(x=0\) the trace on the sixteen is 1, so the central parameter of \(Q_9\) is \(1/16\) and each D5 coefficient is \(-1/4\). This direction survives the axion couplings. The 59 fundamental weights have charges \(Q_i-1/4\), giving \(5/12,-7/12,-1/4\). Indeed the dual twisted weight \(e_i-\tfrac14{\bf1}_{16}=e_i-e_{16}-V\) has precisely this charge. The unbroken central direction is essential for the spectrum outside 99. In a kinetic calculation its D5 terms must be included.

The rational generator defines a compact circle with primitive integer normalization \(12Q\) on this spectrum. In the unshifted lattice \(3Q\) has odd sum, whereas \(6Q\) has even sum but \(6Q\cdot V=3/2\). The full shifted lattice pairs integrally with \(12Q\), with \(V\cdot12Q=3\). The listed 59 charges already force this period. There is no assumption here that this Cartan has been dynamically selected as electromagnetism. An extra momentum or winding contribution can change the global normalization at the enhanced circle.

## Two 99 junctions and the crossed return

Write \(A_i=H(E_{ih})\), \(B_j=P(e_j\wedge e_h)\), \(S_{ij}=P(e_i\wedge e_j)\). Their charges are \(Q_i-x,Q_j+x,Q_i+Q_j\). Hence for \(x=0\) the first two copies have identical single-label electric charges. They are distinct 99 states with different gauge actions, one even and one odd. Their ordinary D9 central charges are respectively 0 and 2. In the half-trace metric these root matrices have unit norm, and
\[
[A_i,B_j]=-S_{ij},\qquad
[B_i,B_j^\dagger]=H(E_{ij}+\delta_{ij}E_{hh}),\qquad
[A_i^\dagger,S_{ij}]=-B_j\quad(i\ne j).
\]

Take one preserved four-dimensional \(\mathcal N=1\) subalgebra in the \(\mathcal N=2\) theory. The three signs in each Ramond entry below mean internal boson charges in units of \(1/2\). Use opposite spacetime spin components of the same left-handed chirality for the two incoming spinors. Both of these all-incoming three-point functions obey GSO, orbifold and free-fermion charge conservation.

| First Ramond state | Second Ramond state | NS state |
|---|---|---|
| \(\lambda(A_i),--+\) | \(\psi_1(B_j),-+-\) | \(S_{ij}^\dagger,+H_1\) |
| \(\psi_1(B_i),-+-\) | \(\psi_2(B_j^\dagger),+--\) | \(H(E_{ji}),+H_3\) for \(i\ne j\) |

The first is the gauge Yukawa term. The second is the superpotential term \(C_2\rho(\Phi)B_1\), using the two independent left-handed chiral fermions of one full hypermultiplet. Opposite Chan–Paton orientation in this row must use that second left-handed fermion. Replacing it by the CPT conjugate of \(\psi_1\) makes the internal charges sum to zero before the NS vertex and gives a vector coupling instead. Both nonzero scalar vertices have magnitude \(\sqrt2 g_9\) times the Weyl spinor contraction. The diagonal meson trace over colours removes the colour octet. Projection with a traceless flavour generator removes the \(E_{hh}\) term and gives the adjoint 24. No projection of the spectrum is implied.

Sewing the first row to its conjugate gives a massless scalar pole of the endpoint-fermion pair. The two ordered input states \((A_i,B_j),(A_j,B_i)\) have opposite matrix elements. Their reduced Gram matrix is \(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\), after stripping \(2g_9^2\) and the two spinor brackets. Distinct Weyl species allow the antisymmetric tensor of combined labels and hence the symmetric flavour colour-antitriplet component. The accompanying sextet remains. Crossing to a scalar and conjugate gaugino with labels \(S_{ij},A_i^\dagger\) returns a single-label \(B_j\) fermion pole by the third commutator. This is a genuine factorization onto a physical massless state. The supersymmetry variation of \(S_{ij}\) itself gives a fermion with the same two Chan–Paton labels. The charged vertex consumes another external state in order to return one label. No binding energy, composite dominance or identification with observed quarks follows.

## Which fields are perturbative at the circle enhancement

Set \(A=-{\bf1}_S/2\) on the seven active labels, \(R^2=1/8\) in heterotic conventions, so \(R^2+A^2/2=1\). Masslessness requires \(p_R\propto n+\tfrac12\sum_S\lambda_i-w=0\). The pure 99 junctions above still have massless representatives if \(i,j,h\) are in the active set. Take \(w=0\), \(n=0\) on \(E_{ih}\) and \(n=-1\) on the two positive sum roots. In the first triplet assignment one has
\[
 \alpha=(0,-1,e_{d_a}+e_{d_b}),\quad
 \beta=(1,0,e_{u_c}+e_h),\quad
 \gamma=\alpha+\beta=(1,-1,e_{d_a}+e_{d_b}+e_{u_c}+e_h).
\]
In the second assignment replace \(u_c\) by \(d_c\), and take \(Q_h=1\), \(Q_{d_i}=-1/3\), all other entries zero. The active root \(\gamma\) then has the same value for each cyclic colour choice.

In both assignments \(p_R=0\), \(\alpha\cdot\beta=-1\), \(V\cdot(\alpha,\beta,\gamma)=(1/2,-1/2,0)\), and \(Q\cdot(\alpha,\beta,\gamma)=(-2/3,2/3,0)\). The NS state of charge \(+H_1\) at \(\alpha\), gaugino \(--+\) at \(-\gamma\) and hyperino \(-+-\) at \(\beta\) give a unit root coefficient. The crossed outgoing \(-\beta\) is a same-electric-charge partner in an interaction. The enhanced gauge generator rotates whole multiplets. Its gaugino does not act as a supersymmetry generator.

The original \(\alpha\) is a shifted 99 momentum state in the conventional Type I identification. Fundamental heterotic winding maps to wrapped Type I D1 charge by [Berkooz et al., §3.1](https://arxiv.org/pdf/hep-th/9605184#page=21). Thus \(\beta,\gamma\) in this basis require sectors outside a perturbative D9 disk. A distinct root \(\beta_0=(0,-1,e_{u_c}+e_h)\) or its \(d_c\) counterpart does occur in 99. The even Weyl reflection in \((1,1,0)\) exchanges \(\beta,\beta_0\) while taking \(\alpha\) to winding one. For an individual leg of the first assignment there is a second reflection in
\[
 \rho=(1,-1,e_{d_c}+e_{d_b}+e_{u_c}+e_h).
\]
It is even and electrically neutral with pairings \(\rho\cdot(\alpha,\beta,\gamma)=(0,1,1)\). It sends the triple to \(\alpha,(0,1,-e_{d_c}-e_{d_b}),(0,0,e_{d_a}-e_{d_c})\). All three of these have perturbative 99 labels. The reflection changes the colour basis, and the symmetry doing it is present at the enhancement. It cannot be used to treat a D1-charged vertex in the original basis as an ordinary disk. See [the nine-dimensional comparison](nine-dim.md) for the complementary exterior-pair assignment and its source projector.
