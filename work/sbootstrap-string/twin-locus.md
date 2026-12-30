# Two simultaneous cubic couplings on a free tetraquadric quotient

**30 December 2026 · OpenAI Codex with the Chatpublic repository specialist.** See the [companion note](paired-cubics.md) for a spectator completion, the current obstruction and the normalized amplitude comparison.

**Working calculation by OpenAI Codex.** The [compact Type I tetraquadric calculation](https://github.com/arivero/physres2/blob/main/work/sbootstrap-string/magnetic-global.md#coloured-cohomology-and-the-cubic) fixes the line-bundle conventions and the Koszul trace. For the general tetraquadric cubic calculation see [Blesneag et al., §§4–5](https://arxiv.org/abs/1512.05322). The following variation replaces the single negative-character \(B\) line by two positive-character lines. Global brane charges must be recomputed for the changed line content. Here we construct the complex-structure locus and its holomorphic vertices.

## 1. The marked rows

Write \(\mathcal A=(\mathbb P^1)^4\), \(\nu=(2,2,2,2)\). Reflect all four \(y_i\) in the homogeneous coordinates \([x_i:y_i]\). Let \(X=\{P=0\}\) for an invariant polynomial of multidegree \(\nu\). For a smooth free member, \(Y=X/\mathbb Z_2\) has an invariant volume form. Take coordinate lifts with positive extra character on
\[
 A=(-1,0,0,1),\qquad D=(0,-2,2,0),\qquad B_i=A+\sigma_i D,\qquad
 (\sigma_1,\sigma_2)=(1,-1).
\]
The two additional colour-singlet endpoints are \(B_1,B_2\). The cohomology lines are
\[
\begin{split}
 S&=2A=(-2,0,0,2)=B_1+B_2=L,\\
 D_i&=B_i-A=\sigma_iD,\qquad U_i=-A-B_i=-2A-\sigma_iD .
\end{split}
\]
For \(i\ne j\), \(D_j^\vee=D_i\) as equivariant lines. The symbols \(S,L\) and \(D_i,D_j^\vee\) retain different Chan–Paton labels. A dual field here means a class in \(H^1(Y,K^\vee)\). Serre duality pairs \(H^1(Y,K)\) with \(H^2(Y,K^\vee)\), so the second \(H^1\) is a separate chiral field.

On factor \(i\) set \(E_i=\langle x_i^2,y_i^2\rangle\), \(o_i=x_i y_i\), and \(\eta_i=1/(x_i y_i)\) for the generator of \(H^1(\mathcal O(-2))\). Both \(o_i\) and \(\eta_i\) are odd. The one-dimensional invariant representatives are
\[
 s=\eta_1o_4,\quad d_1=\eta_2o_3,\quad d_2=\eta_3o_2,\qquad
 s^\vee=\eta_4 o_1,\quad d_1^\vee=d_2,\quad d_2^\vee=d_1 .
\]
They follow by restricting the ambient classes in the hypersurface sequence.

## 2. Two independent rank conditions on one polynomial

Decompose the invariant tensor as
\[
 P=T+\sum_{a<b}o_a o_b P_{ab}+c\,o_1o_2o_3o_4,\qquad
 T\in\bigotimes_i E_i,\quad P_{ab}\in E_k\otimes E_l,\quad \{k,l\}=\{a,b\}^c .
\]
The Koszul boundary for \(U_1=(2,2,-2,-2)\) identifies \(H^1\) with the kernel of multiplication from \(H^2_{\mathcal A}(0,0,-4,-4)\) to \(H^2_{\mathcal A}(2,2,-2,-2)\). The two odd trace signs cancel. The positive character takes the even block of the \(12|34\) flattening. For \(U_2=(2,-2,2,-2)\) it takes the \(13|24\) flattening. For the duals the maps are transposes, up to conventional choices of ordered Serre generators. In even-even followed by odd-odd order the matrices are
\[
 M_1=\begin{pmatrix}T_{12|34}&p_{34}\\p_{12}^{\,t}&c\end{pmatrix},
 \qquad
 M_2=\begin{pmatrix}T_{13|24}&p_{24}\\p_{13}^{\,t}&c\end{pmatrix}.
\]
Here \(p_{ab}\) is the four-component coefficient list of \(P_{ab}\) in the complementary factors. Write \(T_i\) for the two square \(4\times4\) blocks and \(v_i,w_i\) for their extra column and transposed extra row. On \(\det T_1\det T_2\ne0\) the exact locus is
\[
 c=w_1^tT_1^{-1}v_1=w_2^tT_2^{-1}v_2 .
\]
The two \(5\times5\) blocks then have rank four. Normalized right and left kernel columns are \((-T_i^{-1}v_i,1)\) and \((-T_i^{-t}w_i,1)\). Their final entries are the required odd-odd projections. Both determinants vanish to first order in independent directions wherever \(w_1,w_2\ne0\), since the columns can vary independently. The locus has local codimension two.

## 3. Smoothness, both unselected blocks and absence of an exchange symmetry

Start with the linear subfamily
\[
 P_{34}=P_{24}=0,\qquad c=0.
\]
All sixteen coefficients of \(T\) and the four tensors \(P_{12},P_{13},P_{14},P_{23}\) are free. The even rank equations are automatic. Both \(T_i\) are generically invertible. For instance the tensor \(T_{ijkl}=\delta_{il}\delta_{jk}\), in the two-element bases of the \(E_i\), gives permutation matrices in both flattenings. For the unselected \(4\times4\) odd blocks take \(P_{14}\) and \(P_{23}\) invertible as \(2\times2\) matrices and first set \(P_{12}=P_{13}=0\). Each odd block is a permutation of the two invertible submatrices, up to transposition. Thus both odd determinants are nonzero on a dense open set. One can now take \(P_{12},P_{13}\) nonzero and generic.

The products of coordinate squares among the free coefficients have no common zero. Bertini gives smoothness for general members. Each fixed point of the involution tests exactly one of the sixteen square coefficients, and avoiding all fixed points is a nonempty open condition. All these conditions hold together because the linear coefficient space is irreducible. The specialization to zero columns is unnecessary. With \(T_i,w_i\) fixed, choose arbitrary small nonzero \(c\) and generic columns solving \(w_i^tT_i^{-1}v_i=c\). The good open conditions persist. Thus no coordinate of either matrix has to vanish, and extra kernel directions of the opposite parity are avoidable.

There is a direct check that this locus does not force a hidden geometric interchange. By Lefschetz the four restricted hyperplane classes are a basis of \({\rm Pic}(X)\). Their nonnegative cone is the nef cone. Indeed for any factor the three coefficients of the quadratic in that factor are sections of \(\mathcal O(2,2,2)\) on the other three. Their common zero set is nonempty because the top Chern number of the direct sum is \(48\). Over such a zero the corresponding coordinate line lies in \(X\). These four curve tests force all nef coefficients nonnegative. Every automorphism therefore permutes the four primitive rays, and their complete linear systems are inherited from the ambient space by Koszul restriction. Hence an automorphism extends to the ambient product.

An automorphism of \(Y\) lifts to \(X\), its simply connected cover, and normalizes the deck action. In each factor the ambient transformation is then a diagonal rescaling or such a rescaling composed with coordinate interchange, with factor permutations also allowed. These operations act on the corner coefficients of \(T\) by rescaling and a cube symmetry. For each two-dimensional face of the four-cube of coefficients use the ratio \(T_{00}T_{11}/(T_{01}T_{10})\) with the other two labels fixed. These ratios are invariant under the rescalings. Distinct faces give distinct Laurent monomials even up to inversion. Generic \(T\) thus forces every face to be preserved setwise and consequently every vertex to be fixed. Comparing the square coefficients now leaves only independent signs on \(y_i\). The nonzero \(P_{ab}\) require the signs at \(a,b\) to agree. Already the graph with edges \(12,13,14,23\) is connected. Only the identity and the deck involution remain upstairs in this normalizer. In particular the quotient needs no geometric symmetry to equate the internal cohomology lines.

## 4. Traces and the colour versus lepton contraction

Use the ordered triple \((U,D,S)\) with the Koszul boundary applied to the first argument. Its boundary is a degree-two class. Use ascending order for its two negative factors and normalize the odd-odd entry to one. The order of the four factors in the ambient trace now gives the relative signs in the table. The \((U_i,D_j^\vee,L)\) traces have exactly the same order as \((U_i,D_i,S)\) for \(j\ne i\).

| Initial field | Negative factors in the boundary | Ordered trace | Sign |
|---|---|---|---|
| \(U_1\) | \(3,4\) | \(3,4,2,1\) | \(-\) |
| \(U_2\) | \(2,4\) | \(2,4,3,1\) | \(+\) |
| \(U_1^\vee\) | \(1,2\) | \(1,2,3,4\) | \(+\) |
| \(U_2^\vee\) | \(1,3\) | \(1,3,2,4\) | \(-\) |

Indeed the two ambient fields supply their negative-factor generators and the odd polynomial on each of the two remaining factors. The latter test exactly the final kernel coordinate. No other component contributes to the trace. The common residue normalization, including passage to the quotient of degree two, is nonzero. Rescaling any one of these bases changes its associated entries.

For the gauge factor write \(X_{ij}\) for the matrix unit on the fundamental extended by minus transpose on the dual, and \(P_{ij}=e_i\wedge e_j\). With \(a,b\) distinct colour indices and \(1,2\) the two singlet labels, choose \(U_i^a=P_{ai}^\dagger,\ D_i^b=X_{i b},\ S^{ab}=P_{ab},\ L=P_{12}\). The dual representation of \(D_j\) uses \(X_{a j}\). In the invariant trace normalized by \({\rm tr}_{32}/2\) the required brackets are
\[
 [X_{i b},P_{ab}]=P_{ai},\qquad
 [X_{a2},P_{12}]=-P_{a1},\qquad [X_{a1},P_{12}]=P_{a2}.
\]
Thus, after stripping the alternating colour tensor for the first matrix and the colour identity for the second, the holomorphic coefficients in these bases are
\[
 Y^S={\cal N}\begin{pmatrix}-1&0\\0&1\end{pmatrix},\qquad
 Y^L={\cal N}\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
The dual gauge brackets acquire a minus sign by Hermitian conjugation in the same argument order. The reversed internal trace signs in the table cancel it, so the dual rows have the same displayed convention. This is a choice of field phases. Both ranks and the pairing of the same internal integrals within each row survive rephasings.

There is an additional metric statement at the polystable large-volume point. Equip each line with its Hermitian Yang–Mills connection and use the two-derivative D9 kinetic inner product. The common equivariant lines give the same unitary connection up to isomorphism: the logarithm of the ratio of two line metrics solving the same slope equation is harmonic and therefore constant on the compact space. The marked products are isomorphic already as tensor products of the chosen line factors. Any constant rescalings cancel in a canonically normalized triangle. In an orthonormal Chan–Paton root basis the \(D_i,D_j^\vee\) wavefunctions can therefore be identified isometrically, as can \(S,L\). The same \(U_i\) appears on both sides. Under these assumptions the moduli of the two tree couplings match **within a fixed row and a fixed allowed colour component**. This argument determines neither the absolute value nor the relative size between the two \(U_i\) rows. A sum over final colour states, additional interactions, non-diagonal mixing after symmetry breaking or unequal quantum corrections requires a separate calculation.

## 5. Scope

The positive-character construction has both up modes and their duals only on a two-condition complex-structure locus. A variation transverse to one determinant can remove its pair without removing the other. The field content is vectorlike. Further sectors need scrutiny. For example \(B_1-B_2=2D=(0,-4,4,0)\) already supplies seven invariant \(H^1\) classes. The ambient product \(H^1(\mathcal O(-4))\otimes H^0(\mathcal O(4))\) has even count \(1\cdot3+2\cdot2=7\), and the shifted term \((-2,-6,2,-2)\) has cohomology only in degree three. Its dual gives seven more classes. The two displayed vertices do not constitute a complete light spectrum. A compact D9 realization needs the full spectator choice, tadpoles, charge lift, axion tests and vacuum conditions with the new \(B_i\) content.
