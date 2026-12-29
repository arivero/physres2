# Colour and electric embeddings in the nine-dimensional kernel and one E8 ideal

Fix long root length squared two, \(q=3Q\), \(H_c=(1,1,-2)\) in colour and the orientation for which \(q=-1\pmod3\) on a fundamental triplet. A circle of period \(2\pi\) in \(q\) descends to the colour quotient when \((q+H_c)/3\) is a cocharacter. A faithful \(U(3)\) with this period also needs primitive \(q\). A nonprimitive winding of the same Lie subgroup changes the reported normalization.

The target is [ConnesKK's round kernel](https://github.com/arivero/conneskk/blob/13a635e/results/issues/01.md#L300-L314), \(W_9=\Lambda^\bullet K\), \(K=3_{-1}+1_3\) in integer \(q\) units. Its **triplet** weights are \(-1,2\), the conjugate weights are opposite, and the singlet weights are \(0,0,3,-3\). This is an electromagnetic test without a weak-isospin assignment.

## Spin(6) and Spin(9)

In \(SU(4)=\operatorname{Spin}(6)\) a nontrivial colour action on the four is \(3+1\) up to conjugation. Tracelessness fixes \(K=3_m+1_{-3m}\). Descent requires \(m\equiv-1\pmod3\) and faithfulness gives \(m=-1\), \(\kappa=q^2=12\). The winding \(m=2\) gives 48 and is nonprimitive.

In \(\operatorname{Spin}(9)\) the real nine must complexify to \(3+\bar3+3\cdot1\). The other nontrivial small real possibility \(8+1\) kills the colour centre and has no continuous commutant. These exhaust the choices since the complex six would require its conjugate as well. Choose the first three positive vector weights for the triplet. The commuting Cartan then has
\[
 q=(a,a,a,b),\quad a\equiv-1\pmod3,\quad b\equiv0\pmod3,\quad
 3a+b\equiv0\pmod2,\qquad \kappa=3a^2+b^2.
\]
The parity comes from the even-sum cocharacter lattice and also gives the parity for \((q+H_c)/3\). The sign of \(b\) is Weyl-equivalent. The sixteen half-sign weights give triplets \((-a\pm b)/2\) and singlets \(\pm(3a\pm b)/2\). The required triplets force \((a,|b|)=(-1,3)\), which also gives the singlet list. This is the triality choice in [the projected source](nine-dim.md).

For completeness put \(b=3k\) and use \(a^2+3k^2=\kappa/3\). At 12 the second solution \((a,|b|)=(2,0)\) is primitive in Spin(9) since \((1,1,1,0)\) fails parity. It gives two identical down triplets and no neutral singlets. At 30 there is no solution since the only possible remainders after subtracting \(3k^2\) from 10 are 10 and 7. At 48 the solutions \((-4,0),(2,6)\) both divide by two in the cocharacter lattice.

## E6 chamber calculation

Use the regular \(A_2+E_6\subset E_8\) with \(248=(8,1)+(1,78)+(3,27)+(\bar3,\bar{27})\), \(27=V_{\omega_1}\). The \(E_6\) numbering is \(1-3-4-5-6\) with 2 attached to 4. Colour orthogonality and the quotient say \(q=3\lambda\) with \(\lambda\in E_6^*\) in the glue class of \(\omega_6\). Indeed \(H_c/3\) pairs to \(1/3\bmod 1\) on colour 3 and \(\omega_6\cdot\omega_1=2/3\). The two root lattices have discriminant three and their linked classes give the index-three unimodular extension. Conjugating both conventions exchanges nodes \(1,6\) and \(3,5\).

Take \(\lambda=\sum m_i\omega_i\) dominant. Direct inversion of the Cartan matrix gives
\[
\kappa=3m^t Bm,\qquad B=3C^{-1}=
\begin{pmatrix}
4&3&5&6&4&2\\
3&6&6&9&6&3\\
5&6&10&12&8&4\\
6&9&12&18&12&6\\
4&6&8&12&10&5\\
2&3&4&6&5&4
\end{pmatrix}.
\]
All entries are strictly positive. Up to \(m^t Bm=16\), node 4 is impossible, nodes 3 and 5 occur only alone, and node 2 can be joined to only one end with both coefficients one. The two ends together give 12 and a doubled end gives 16. The determinant-three class then gives the complete list below. The displayed Levi is inside \(E_6\), before possible axion masses.

| \(\kappa\) | Dominant \(\lambda=q/3\) | Levi algebra | \(27\) as multiplicity with \(q\) subscript | Positive \(q\) in \(78\) |
|---|---|---|---|---|
| 12 | \(\omega_6\) | \(D_5+\mathfrak u(1)\) | \(10_2+16_{-1}+1_{-4}\) | \(16_3\) |
| 30 | \(\omega_3\) | \(A_1+A_4+\mathfrak u(1)\) | \(2_5+10_2+10_{-1}+5_{-4}\) | \(20_3+5_6\) |
| 48 | \(2\omega_1\) | \(D_5+\mathfrak u(1)\) | \(1_8+16_2+10_{-4}\) | \(16_6\) |
| 48 | \(\omega_6+\omega_2\) | \(A_4+2\mathfrak u(1)\) | \(5_5+6_2+10_{-1}+5_{-4}+1_{-7}\) | \(15_3+10_6+1_9\) |

The zero nodes give the semisimple Levi. The maximal and minimal \(27\) charges are the pairings with \(\omega_1,-\omega_6\), and all other charges are in the same residue class modulo three. The two extreme faces are Levi multiplets generated from the highest and lowest weights, since only lowering or raising along zero nodes keeps the extremal charge. For \(\omega_3\) their dimensions are 2 and 5. For \(\omega_6+\omega_2\) they are 5 and 1. Dimension, vanishing trace and \(\operatorname{tr}_{27}q^2=6\kappa\) give the remaining counts. For the adjoint repeat with highest root \(\omega_2\), opposite charges paired, zero multiplicity the Levi dimension and \(\operatorname{tr}_{78}q^2=24\kappa\). The trace constants follow from the highest-weight Casimir \((\mu,\mu+2\rho)\dim V_\mu/78\) and the same inverse Cartan matrix.

## What the centralizer can exclude

For a gauge group defined purely by the common centralizer of internal holonomy, every holonomy commuting with the required colour and photon lies in \(C_{E_6}(q)\). The centralizer of regular colour in \(E_8\) is the connected \(E_6\), and the circle centralizer in it is a connected Levi. One can see connectedness of the first by fixing the colour torus pointwise. Its centralizer is generated by that torus and \(E_6\). The part of the colour torus centralizing all colour root subgroups is the centre already identified with the \(E_6\) centre. Consequently the whole connected centre of the Levi survives any such holonomy. For \(\omega_6+\omega_2\) there is **at least one extra Abelian generator**. The charge-nine adjoint line is an \(SU(5)\) singlet, but need not itself survive flux. An axionic mass for an orthogonal current is a separate dynamical possibility. The bundle and index analysis must test it.

For \(2\omega_1\) the image circle is the norm-12 one with reversed orientation and doubled winding. It has no odd \(q\) on any adjoint weight. Its Lie-algebra centralizer can still be pure after suitable holonomy, but it does not give a new faithful norm-48 lift. At 12 and 30 taking the whole connected Levi as holonomy leaves precisely colour and a single Lie-algebra circle. This is a centralizer construction only. It does not construct an allowed bundle or remove exotic matter by its index.

Finally in one regular level-one ideal \(e^2/g_3^2=9/(2\kappa)\). The [Einstein Berger comparison](https://github.com/arivero/conneskk/blob/13a635e/results/issues/01.md#L265-L269) would require \(\eta^2=3\kappa/(48-\kappa)\). The cases 12 and 30 give \(1,5\) and 48 is only the infinite-squashing asymptote. Matching this single kinetic ratio does not change the triality or fermion-weight test.
