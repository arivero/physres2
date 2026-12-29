# Ten endpoint Majoranas in the paired D9 construction

This checks a proposed realization of the Chan–Paton matrices in [the paired-plane model](four-h-geometry.md). The [Marcus–Sagnotti boundary-fermion record](https://inspirehep.net/literature/233683) is a lead for the historical connection. The formulas and restrictions here follow directly from the Clifford algebra. No Evans attribution or identification of these auxiliary variables with observed quarks is assumed.

## Real structure and the two gradings

Use positive Clifford convention \(\{\gamma_a,\gamma_b\}=2\delta_{ab}\), with \(\gamma_a^t=\gamma_a\) in a real basis. Introduce \(f_j=(\gamma_{2j-1}+i\gamma_{2j})/2\), \(n_j=f_j^\dagger f_j\), \(Z_j=1-2n_j=-i\gamma_{2j-1}\gamma_{2j}\). On \(\Lambda^\bullet\mathbb C^5\), \(\Omega=\prod_j Z_j=(-i)^5\gamma_1\cdots\gamma_{10}\) is the occupation parity. Use the ordered creation basis. The antilinear operator
\[
 C|S\rangle=(-1)^{\sum_{j\in S}(j-1)}|S^c\rangle
\]
takes \(f_j\) to \(f_j^\dagger\), fixes each \(\gamma_a\), and satisfies \(C^2=(-1)^{10}=1\). This is the Hodge operation with its degree-dependent reversal sign. Its real fixed space has dimension 32. The complex Clifford monomials span all matrices by the creation and annihilation construction. Their real span acts on the fixed space, giving \({\rm Cl}(10,0)=M_{32}(\mathbb R)\). The positive occupation half \(W=\Lambda^{\rm even}\mathbb C^5\) has dimension 16 and \(CW=\bar W\) is the other half. They are exchanged, not separately real spinors.

A grade \(p\) monomial has transpose sign \((-1)^{p(p-1)/2}\). The real skew generators have grades \(2,3,6,7,10\), with dimensions \(45,120,210,120,1\). Their **Clifford-even** part is \(\mathfrak u(16)=45+210+1\), and the odd part is the realification of \(\Lambda^2 W\). The complex normalized matrices in the D9 calculation are the complexification of this algebra. A Hermitian charge or connection \(T\) has \(CTC^{-1}=-T\), so its differential generator \(iT\) is real skew. The orientifold transpose is with the real metric, which exchanges the two halves in complex coordinates.

The occupation parity \(\Omega\), the D9 orbifold parity \(P\), and the Ramond or Neveu–Schwarz worldsheet sector are distinct. Here \(P\) commutes with \(\Omega\). Conjugation by \(P\) combines with the oscillator sign and the circle translation to select string states. The origin of this projection and the supersymmetric spectrum is the [free D9 orientifold, §4](https://arxiv.org/pdf/hep-th/9812118#page=14).

## Explicit action and exact degrees in the specified polarization

On \(W\) put \(u_a=|a4\rangle,\ d_a=|a5\rangle\), \(h_{1+}=|\varnothing\rangle,\ h_{1-}=|45\rangle,\ h_{2+}=|1234\rangle,\ h_{2-}=|1235\rangle\). The six other states are \(|ab\rangle,|ab45\rangle\) with \(1\leq a<b\leq3\). Take the positive \(P\)-eigenspace on \(W\) to be the \(d_a\), both \(h_{i+}\) and one chosen inert state. Extend by \(CPC^{-1}=P\). This gives \(12+20\) real directions, \(\det P=1\), and the lift with ten negative planes has square \(+1\).

Write
\[
 A_3=\frac{1+Z_1Z_2+Z_1Z_3+Z_2Z_3}{4},\quad
 B_{45}=\frac{1-Z_4Z_5}{2},\qquad \chi_c=(1-A_3)B_{45}.
\]
The first factor projects to \(N_3=0,3\) and the second to \(n_4+n_5=1\). On \(W\), \(\chi_c\) selects just the two colour triples. A traceless Hermitian colour generator \(t\) acts by
\[
 \widehat t=B_{45}\sum_{a,b\le3} f_a^\dagger t_{ab} f_b,\qquad
 q=3Q=\Omega(3/2-\chi_c).
\]
The traceless bilinear already vanishes at \(N_3=0,3\). Consequently \(\widehat t\) gives two copies of the defining representation on \(W\), their conjugates on \(CW\) and zero on the inert labels. Since \(B_{45}^2=B_{45}\) and it commutes with the bilinears, the colour brackets are exact. The operator \(\widehat t\) has Clifford grades two and six. In particular a bilinear acting on the first three modes without the projector would also act on the two-particle inert states.

Define Hermitian operators
\[
 H=f_4^\dagger f_5+f_5^\dagger f_4,\qquad
 B=f_4^\dagger f_5^\dagger+f_5 f_4,\qquad
 T=m H+(k_2-m) A_3 H+k_1 A_3 B .
\]
They have the required conjugation sign. The first swap acts on \(u_a,d_a\) and the second pair of singlets. The \(A_3\) term changes only the coefficient on that singlet pair. The pair-creation term joins the vacuum to \(|45\rangle\) and kills the inert \(|ab\rangle,|ab45\rangle\) transitions. Hence \(\{P,T\}=0\) and \([q,T]=[\widehat t,T]=0\). The second, unreflected Wilson line is diagonal with equal weights on the two members of each coupled pair and the opposite weights on their \(C\)-images.

The following cutoffs are exact for the displayed operators in this fixed occupation basis.

- \(T\) needs grades up to **six** for \(k_1\ne0\). A quadratic 45 pair creation with the same vacuum coefficient also joins each \(|ab\rangle\) to \(|ab45\rangle\). The degree-six coefficient \(Z_1Z_2 B\) in \(T\) is nonzero and independent of the swap terms. The prescribed colour generators also use grade six.
- The orthogonal symmetric matrix \(P\) uses grades \(0,4,8\). Indeed its diagonal expansion has only even numbers of \(Z_j\) since \(CP C^{-1}=P\). For the colour index \(a\) omitted from the chosen inert pair \(ab\) (or \(ab45\)), exactly two of the six positive \(W\)-states contain that omitted index. Thus the Fourier coefficient of \(\prod_{j\ne a}Z_j\) is \(\operatorname{tr}_W(PZ_a)/16=1/4\). Grade **eight** is necessary for every allowed inert choice.
- \(q\) has grades \(2,6,10\). The top coefficient is \(\operatorname{tr}_W q/16=18/16=9/8\) in the \(\Omega\) convention. No truncation below **ten** gives this generator with the specified spectator weights. Using products of lower-degree insertions and then taking commutators is a different restriction from bounding the degree of the resulting operator.

In the group picture \(q\) repeats \(1/2\) six times and \(3/2\) ten times on \(W\). The [global lift check](four-h-geometry.md) therefore applies unchanged. With \(H_c=(1,1,-2)\) on both triples, \(q,(q+H_c)/3\) have half-integral entries with even sums 18 and 6. Their pairings with the ten-plane shift are 6 and 2. This is the \(\mathrm{Spin}(32)/\mathbb Z_2\) convention. On the auxiliary real 32 a \(2\pi q\) turn is \(-I\). It acts trivially by conjugation on physical Chan–Paton matrices. A single endpoint vector need not descend by itself.

## Degrees of the charge-polarized vertices

Use \(H_{r s}=\operatorname{diag}(E_{r s},-E_{s r})\), and \(P_{r s}\) the upper-right block \(E_{r s}-E_{s r}\). Substitution into the [normalized four-plane vertices](four-h-geometry.md) gives, with colour \(a,b,c\) cyclic,
\[
 U_{ai}=\frac{P_{u_a,h_{i+}}-P_{d_a,h_{i-}}}{\sqrt2},\qquad
 D_{ai}=-\frac{H_{d_a,h_{i-}}+H_{u_a,h_{i+}}}{\sqrt2},\qquad
 S_c^\dagger=\frac{P_{d_a,d_b}-P_{u_a,u_b}}{\sqrt2}.
\]
Each \(L_{ij}\) is likewise an upper-right skew block. Here the indices \(+\) and \(-\) on the \(h\)'s denote the original parity lines before diagonalizing the connection.

A single upper-right charged matrix \(X\) obeys \(\Omega X=X\), since it maps \(\bar W\) to \(W\). The transpose condition makes it a sum \(X_3+X_7\) of grades three and seven. Multiplication by \(\Omega\) exchanges the grades, so \(X_7=\Omega X_3\) and \(\|X_7\|=\|X_3\|\) in the matrix trace norm. A lower-left polarization has the opposite sign. Thus a projected three-form suffices to specify each oriented \(U,S,L\) state. A bare three-form without its Hodge partner cannot specify just that orientation. In the full operator algebra the minimum upper degree is **seven**. This statement concerns the charged complex basis. A real, unoriented sum can be purely grade three.

The \(D\) matrices are traceless on \(W\), hence have grades two and six only. They are of rank two there. A nonzero spin bilinear acting on this chiral module has rank at least four. In the occupation basis every non-Cartan root operator flips two occupations and has four independent nonzero transitions. Different roots change different weights, so a matrix with just the two displayed transitions cannot be a sum of bilinears. The same rank bound follows by extracting a nonzero highest root component by Cartan scaling after conjugation. Thus the exact \(D\) needs degree **six**. The cubic traces for \(U,D,S\) and \(U,D^c,L\) have two Clifford-odd entries and one Clifford-even entry. They are allowed by this parity. Their nonzero values depend on the actual matrix brackets, reflection and worldsheet spin polarizations described in the D9 calculation.

## Why the quadratic spin action fails independently of basis

A spin rotation with vector angles \(\theta_j\) has real spin trace \(32\prod_j\cos(\theta_j/2)\), up to the lift sign. A nontrivial orthogonal involution in the vector image has a \(\pi\) angle and hence zero spin trace. The lifts of the identity have trace \(\pm32\). Our involution has trace \(12-20=-8\). Therefore \(P\) cannot be realized by a \(\mathrm{Spin}(10)\) rotation of the ten Majoranas, even after changing the spinor basis.

At \(k_1=k_2=m\ne0\) the Hermitian connection has eigenvalues \(m,-m,0\) of multiplicities \(10,10,12\) on the complexified real 32. A spin bilinear would have the full set of signed sums \(\sum_j\epsilon_j t_j\) of five nonnegative half-angles. The largest value fixes \(\sum t_j=m\). Flipping one sign then requires every \(t_j\in\{0,m/2,m\}\). A single \(m\) admits no zero. Two nonzero \(m/2\)'s give multiplicities \(8,8,16\), also incompatible. In addition every spin bilinear has zero trace on \(W\), whereas \(\operatorname{tr}_W q=18\). These obstructions refer to the first, Clifford-defined spin group. The residual orthogonal group on the active ten is a different embedding.

## What is forced, and what is physical

On the ten active complex labels and their conjugates the equal connection defines a real skew complex structure \(J=iT/m\) with \(PJ=-JP\). The active real parity spaces have dimension ten each. In bases identified by \(J\), the skew matrices commuting with it are
\[
 \begin{pmatrix}A&B\\-B&A\end{pmatrix},
 \qquad A^t=-A,\quad B^t=B .
\]
The gauge sector kept by \(P\) is the even \(A\), of dimension 45. The reflected NS polarizations retain the odd \(B\), of dimension 55. Under this residual \(SO(10)\), those 55 split into an invariant trace and the irreducible traceless 54. Consequently the 54 is enforced **once the real D9 projection, the active ten paired directions and their common nonzero eigenvalue are supplied**. The Clifford realization alone neither selects that vacuum nor removes the extra singlet, the sextets or the spectator states.

At the Chan–Paton matrix level this is an ordinary real 32-dimensional representation. A trace of an odd Clifford product vanishes. This ensures the elementary parity selection rule without identifying the Clifford parity with spacetime fermion number. For example \(U\) and its scalar share a Clifford-odd matrix while \(D\) and its scalar share a Clifford-even one. The NS and Ramond choices are oscillator choices on the same matrix. Projection uses the signs of \(P\), and the actual Yukawa vertices use the internal worldsheet spin correlators. Their statistics are not derived from the ten auxiliary oscillators.

A local boundary theory imposing separate conservation of the ten-variable fermion parity would remove an individual Clifford-odd matrix. To realize the full ungraded matrix algebra in a parity-even auxiliary formulation one can add a Klein factor and a partner. With twelve auxiliary Hermitian Majoranas \(\eta_1,\ldots,\eta_{12}\), restrict to one total parity of the 64-dimensional complex Fock space. The ten parity-even operators \(i\eta_j\eta_{11}\), \(1\le j\le10\), square to one and mutually anticommute. On this 32-dimensional sector they give the irreducible complex Clifford representation used above. Transport the real structure \(C\) and the orientifold transpose by the unitary identification. This is a finite-dimensional operator construction. A particular local boundary action, its measure and its GSO prescription require their own derivation. No new propagating string degree of freedom is inferred from this bookkeeping.
