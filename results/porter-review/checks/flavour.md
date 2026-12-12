# Tests of flavour and shape

[Review](../README.md) · [Koide discussion](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/) · [Algebra checks](controls.py) · [Numerical comparisons](shapes.py)

K numbers denote Mitchell Porter replies in the Koide discussion and P numbers his replies in the pairing discussion. For mass roots $x_i$ take $K=\sum x_i^2/(\sum x_i)^2$. Quotients below assume nonzero denominators. A sign requires an amplitude interpretation. Physical masses alone give its absolute value.

## Colour and interference

For K2, triplicating each entry of the six-quark vector divides $K$ by three and leaves the mean root unchanged. If neutrinos with total mass $b$ and total root $s$ are appended to charged leptons with corresponding totals $A,S$, the ratio changes by $(1+b/A)(1+s/S)^{-2}$. The first correction is linear in $s/S$. This is the scale-sensitive distinction behind [Kartavtsev Eq. 10](https://arxiv.org/abs/1111.0480).

For K55, [Close and Isgur](https://arxiv.org/abs/hep-ph/0102067) use final-state sums to discuss how interference cancels. Koide requires $2\sum_{i<j}x_ix_j=\sum_i x_i^2/2$. Complete cancellation gives zero on the left. A hypothesis using partial closure must specify the measured projector and show that the surviving cross term has the required sign and magnitude.

## A chain and a cube

For K14, K40, K46, K66, K98, K106, K144, K319, P132, P138–139, P176 and P330, let $F(x,y,z)=x^2+y^2+z^2-4(xy+yz+zx)$. A private Higgs VEV appears linearly in a fermion mass. The root constraint instead acts on a field whose square supplies that VEV or Yukawa. A series of independent loop factors does not imply $F=0$. With a constant positive transfer $x_{n+1}=r x_n$, the equation forces $r+1/r=5$. The two-trace inverse for unequal transfers and the enormous cost of literal shared Fourier vectors are in [the matrix calculation](../../porter-matrices/README.md).

A realization of this restricted transfer uses a rectangular vectorlike mass matrix whose row $j$ has entries $(1,-r)$ in consecutive columns. Its normalized null vector has entries proportional to $r^{-j}$. Coupling both left and right overlaps at the same sites squares the suppression. This gives the geometric branch with a specially chosen $r$ and equal vertex factors. A lone null mode has only one chiral degree of freedom. Obtaining three mass eigenstates still needs independent light modes and controlled mixing. Compare [the actual vectorlike-chain paper](https://arxiv.org/abs/2602.17754), which allows different chains and entries.

**K106 asks about the quadratic correction in K105.** For real eigenvalues with $\sum\lambda_i=0,\sum\lambda_i^2=3$, the proposed positive masses in units of $M$ are $m_i=1+\lambda_i+\lambda_i^2$. They sum to six and each is at least $3/4$. Koide would need $|\sum x_i|=3$. The all-positive sum is at least $2\sqrt{3/4}+\sqrt{9/2}>3$ by concavity. With mixed signs the largest absolute sum is bounded by $2\sqrt{21/8}-\sqrt{3/4}<3$ after a possible overall reversal. No sign choice works. Replacing the linear coefficient by two gives $(1+\lambda_i)^2$ and the signed roots $1+\lambda_i$ obey the relation identically.

**K98 and the cube.** [Goffinet §3.2.1](https://inspirehep.net/files/f1b7ce78d9a0a597c693491d9282ae9c#page=79) eliminates radicals. For masses $i=x^2,j=y^2,k=z^2$, put $P=i+j+k$, $Q=ij+jk+ki$. Multiplication over the four relative sign choices gives

$$
 \prod_{u,v=\pm1}F(x,uy,vz)=(P^2-16Q)^2-1536ijkP .
$$

Summing the square of this polynomial over all eight vertices gives a cube-invariant potential allowing separate signs at each vertex. Summing $F^2$ with one signed root per face tests the stronger fixed-sign system. A zero of the former need not give a consistent choice for the latter. The [full eight-vertex analysis](../../mild-susy/README.md) includes repeated faces. Removing them from an elimination polynomial can change the answer. The [all-triples optimization](../../porter-potential/README.md) concerns twenty triples, a third question.

## Circulants and charge

For K73, K82, K86, K101, K291, K317, K345 and K346 the printed Hermitian three-by-three block has trace $3\sqrt2$. Three roots of unity cannot have that sum. If one uses the genuine cyclic permutations instead, direct closure on six positions gives 360 even permutations from the four contiguous cycles. The two interleaved cycles are already in that group. Exactly 18 elements preserve the alternating charge sets, since the two permutations of three labels must have the same parity. The six-dimensional embedding does not make a neutral mass term connecting different electric charges permissible.

If a block projection $\Pi$ deletes off-diagonal charge sectors, $\Pi(X^2)$ retains the product of those off-diagonal blocks whereas $(\Pi X)^2$ drops it. The [two-source construction](../../porter-sign/README.md) gives a gauge-compatible use for charged matrix entries without a charged vacuum. For the colour comparison in [Kerner v2, Eqs. 12–15](https://arxiv.org/abs/2601.06694v2), the shift and clock obey a Weyl relation. Their nine products are orthogonal under the trace inner product because a nonzero shift has zero diagonal and a nontrivial clock sums to zero. This statement concerns the full complex matrix algebra.

## A residual family symmetry

For K10, K21, K92, K108, K141, K212, K252, K316, K343, K352, K354 and P127, P130, P148, P169, begin with a rank-one democratic matrix $X={\bf1}{\bf1}^T/3$. The seesaw factor in [Koide and Nishiura](https://arxiv.org/abs/1701.06287) is

$$
 (I+bX)^{-1}=I-\frac{b}{1+b}X .
$$

At $b=-1$ inversion is undefined. In the full one-direction block with off-diagonal masses $l,r$ and zero diagonal entries the singular values are $|l|,|r|$. With additional mixing keep the full null direction until the enlarged matrix is diagonalized. The apparent pole signals failure of the reduced seesaw. It does not fix a scale ratio close to three.

A rank-one core leaves a two-dimensional light subspace. At first order project a perturbation between the left and right null spaces and take its singular values. An unbroken pair exchange singles out the odd direction $(1,-1,0)/\sqrt2$ up to relabelling. A family-universal circulant instead fixes Fourier directions. The [Saad classification, Table 2](https://arxiv.org/abs/2610.28143) tests how many directions are fixed. The [K1 and K2 examples](https://arxiv.org/abs/2610.10696) should be compared only after including the neutrino sector. For P148 a right 23 rotation of tribimaximal mixing preserves its first column and thus $c_{12}^2 c_{13}^2=2/3$. A measured departure tests that particular rotation.

The original Georgi–Jarlskog Clebsch is a statement about specified operators. A simultaneous tripling of scale and phase would be additional information. For a common cyclical relabelling $z\mapsto\omega z$ the candidate $z^3$ is invariant. It cannot itself transform as another charge-one coefficient. A second spurion or differently identified cyclic action would be needed. Modular transformations likewise restrict Fourier indices to congruence classes. A leading power need not be the only term.

## Spectral data and currents

For K70, K199 and K268 the numbers in [Kolodrubetz–Marcolli Eq. 2.6](https://arxiv.org/abs/1006.4000) see the first two power sums of the squared charged-lepton Yukawas with other sectors fixed. The spectra $(1,4,4)$ and $(2,2,5)$ give $9,33$ in both cases. Their third moments are 129 and 141. The Koide ratios computed from the fourth roots of these entries are 0.341137 and 0.337497. This elementary test motivates [ConnesKK #37](https://github.com/arivero/conneskk/issues/37). An internal model may restrict which spectra are admissible.

In [Yu–Ma Eqs. 87–89](https://arxiv.org/abs/1810.10189), identifying half the sum of squared lengths with one third the square of their sum already gives the cone. Permutations preserve each form separately. Replacing their coefficients by $\alpha,\beta$ changes the ratio to $\beta/\alpha$ without changing permutation symmetry. The later mass identification is another premise. A Hilbert–Schmidt norm has to act on the right matrix, with $\operatorname{tr}Y^\dagger Y$ the **squared** norm.

For K89, K93, K96, K101 and K219 see [the common family frame](../../porter-currents/README.md). For K152, unitarity cancels $\sum_k V_{ik}V_{jk}^* f_0$ when $i\ne j$. The next term is sensitive to $\sum V_{ik}V_{jk}^*m_k^2$ for a regular expansion. A common shift of all squared masses drops out at this order. A bound on this term alone cannot supply an absolute meson–lepton splitting. For K225 the separate neutral currents in [Koide Eq. 1.6](https://arxiv.org/abs/1507.07639) do not generate a charged $b\to c$ semileptonic vertex by one neutral exchange.

## A qubit and three directions

For K257, K305 and K307 the nine dyads from three spinors in a two-dimensional space have complex span of dimension at most four, with equality when the spinors span the space. Products of matrix units reproduce transition composition. The Hamiltonian, state and probability rule still need to be specified.

For three equally likely spin-up states with Bloch vectors $n_i$ along the three positive axes put $\bar n=\sum_i n_i/3$ and $r=\sqrt{2/3}$. The effects $E_i=(I+(n_i-\bar n)\cdot\sigma/r)/3$ are positive and sum to identity. They give success $(1+r)/3$. This is optimal since $Y=((1+r)I+\bar n\cdot\sigma)/6$ satisfies $Y\ge\rho_i/3$ for all three states and has trace $(1+r)/3$. Thus the directions can be distinguished with probability about 0.6055 in one copy. A three-dimensional label set on a qubit does not give three mutually orthogonal fermion poles.
