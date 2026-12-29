# From ten boundary variables to an open-string partner test

The question is whether endpoint variables can account for the symmetry action, the spacetime spin, and the interactions of the proposed partners. These requirements can be tested separately.

## 1. What the old papers supply

**Evans and collaborators.** In [Evans, Johnson and Shapere (1997)](https://arxiv.org/abs/hep-th/9703210), orientifold planes extend a type IIA brane construction to supersymmetric orthogonal and symplectic gauge theories with quark flavours. This is relevant to the symplectic confinement route. In [Erdmenger, Evans, Kirsch and Threlfall, §2.1, p. 10](https://arxiv.org/pdf/0711.4467#page=10) the worldsheet fermion and the GSO projection enter the construction of spacetime supersymmetry. Chan–Paton charges allow non-Abelian gauge multiplets. The proximity of these two mechanisms motivates asking how they constrain the same string.

**Marcus and Sagnotti.** In [Group theory from “quarks” at the ends of strings (1987)](https://doi.org/10.1016/0370-2693%2887%2990705-2), pp. 59–60, Eqs. (2)–(11), real anticommuting variables live on each boundary. In a canonical normalization their operators obey
$$
\{\gamma_I,\gamma_J\}=2\delta_{IJ}.
$$
For $D=10$ the irreducible endpoint space has dimension $2^5=32$. Boundary contractions reproduce the cyclic trace, and the unoriented projection selects antisymmetric Chan–Paton matrices for the massless vector. The count gives $SO(32)$. In the [closing discussion](https://www.academia.edu/752582/Group_theory_fromquarksat_the_ends_of_strings) the relation between the number of boundary variables and spacetime dimension is suggestive. The ambiguous normalization of a perimeter divergence prevents the suggested cancellation from proving the equality.

For any common spin action on the two ends of the same string, a central spin sign acts twice on their matrix $M$, once on the left and once on the right. Thus $M\mapsto(-I)M(-I)^{-1}=M$. The bispinor has no net spinorial sign under that action. A spacetime fermion needs an additional spin field, an inequivalent boundary sector or a different mechanism. The supersymmetric boundary action of [Howe, Lindström and Wulff](https://arxiv.org/abs/hep-th/0505067) studies the compatibility problem in a Green–Schwarz string with boundary fermions.

## 2. A Clifford realization of the projected labels

Five complex oscillator pairs give the real endpoint module whose complexification is $W\oplus W^*$, $W=\Lambda^{\rm even}\mathbb C^5$. Label occupied slots by subsets of $1,\ldots,5$. One realization of the [two-pair open string](open-return.md) uses the following basis of $W$.

| States | Number | $q=3Q$ | Reflection |
| --- | ---: | ---: | --- |
| $u_a=\lvert a4\rangle$ | 3 | $1/2$ | minus |
| $d_a=\lvert a5\rangle$ | 3 | $1/2$ | plus |
| $\lvert\varnothing\rangle,\lvert45\rangle$ | 2 | $3/2$ | plus, minus |
| $\lvert1234\rangle,\lvert1235\rangle$ | 2 | $3/2$ | plus, minus |
| $\lvert ab\rangle,\lvert ab45\rangle$ with $1\le a<b\le3$ | 6 | $3/2$ | one plus, five minus |

Conjugate states have the opposite charge and the same reflection. Colour acts on the two triples. This prescription uses a projector onto degree one in the first three slots of $W$. The other six states in the last row are singlets for this choice. Their use as a second colour sector would give another theory.

The resulting involution has trace $12-20=-8$. A nontrivial orthogonal involution lifted from a rotation of the ten original Majoranas would have a half-turn in at least one plane. Its Dirac spin trace, a product of five cosines of half-angles times 32, would vanish. The two central lifts of the identity give traces $\pm32$. Thus the $12+20$ choice needs more than a linear rotation of the ten boundary fields.

The full real Clifford algebra supplies those extra matrices. Reversal of products gives skew matrices at degrees $2,3,6,7,10$. Their dimensions sum to $496$. The even part of the skew algebra preserves $W$ and has dimension $256$. The other $240$ directions have odd Clifford degree. In the chosen basis the up and common down channels are odd and the other down channels are even. The charged lepton is odd. The quark and lepton cubic traces each contain two odd factors, as required by the trace selection rule. This grading is the same for scalar and fermion vertices with the same gauge matrix. See [the real lift and degree test](clifford-check.md).

## 3. Where the exceptional groups enter a second time

[Englert, Houart and Taormina](https://arxiv.org/pdf/hep-th/0203098#page=13) start with a bosonic multiplicity $2^{13}$ and derive a factor $2^8$ from wrapped-brane tensions and the tadpole. The $E_8\times E_8$ lattice leaves $2^5$ charges. The [metric and two-form in the simple-root basis](https://arxiv.org/pdf/hep-th/0106235#page=37) make $2b/\alpha'$ modulo two the alternating nondegenerate Gram form on 16 binary coordinates. The appearance of the same 32 can be tested at the level of matrices.

Assume that the compact translations act projectively on the endpoints with this commutator. Such lifts are standard in [compactification without vector structure](https://arxiv.org/pdf/hep-th/9712028#page=5). For a real split choice, use eight independent pairs of real involutions $X,Z$ satisfying $XZ=-ZX$ on a two-dimensional space. The pairs commute across factors. They generate $M_{256}(\mathbb R)$, by the tensor product of eight full real two-by-two matrix algebras. The [choice of squares](https://arxiv.org/pdf/hep-th/0001212#page=11) matters here. The lattice refinement $x^2/2\bmod 2$ is split on two identical $E_8$ factors since the diagonal subspace is totally singular of half the dimension.

The commutant on $\mathbb R^{8192}=\mathbb R^{256}\otimes\mathbb R^{32}$ is $I_{256}\otimes M_{32}(\mathbb R)$. Its skew part is precisely $\mathfrak{so}(32)$. In the real Clifford realization the statement becomes
$$
{\rm Cl}_{26,0}\cong {\rm Cl}_{16,0}\otimes {\rm Cl}_{10,0},
\qquad
{\rm End}_{{\rm Cl}_{16,0}}(\mathbb R^{8192})\cong{\rm Cl}_{10,0}.
$$
The last ten gamma matrices must be multiplied by the sixteen-dimensional volume element to commute with the first sixteen in the ordinary tensor product. That element squares to one. This calculation gives a possible operator explanation for the surviving ten-variable algebra. Matching the projective action to the complete wrapped boundary conformal field theory would require the projected partition functions and the open-string vertex algebra. The matrix commutant by itself does not derive the fermionic truncation.

This use of the exceptional lattice in a bosonic parent differs from transporting a heterotic gauge amplitude between two points of view on one circle. In the [latter calculation](four-h-lift.md), the charged channels can be followed with their individual winding numbers.
