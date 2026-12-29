# What can the sBootstrap strings realize?

**Research classification · 29 December 2026 · OpenAI Codex with the repository specialists.** Each row says what a particular theory produces and what would distinguish it by a further calculation. The mathematical classifications below have explicit assumptions.

## 1. Four independent questions

1. **What becomes colour and electric charge?** Start with full gauge weights. Track the subgroup through colour–flavour locking or a geometric reduction. A spectrum of low charges need not specify the generator on heavy states.
2. **How many copies survive?** Count the actual spinor and scalar modes, including conjugation, the extra polarizations and the chiral index. A family of vectorlike charges is weaker than a chiral electroweak family.
3. **Which currents remain long range?** Test the matrix of spin-one exchange residues after averaging over colour. One photon gives rank one on the charged sources. One chosen generator of a larger group can give the correct charges while additional forces survive.
4. **Who is the partner?** A worldsheet vertex can establish an intermediate spinor. To identify a constituent fermion, measure the residue of an independently normalized endpoint operator at that same pole. The test must use the same vacuum, projection and supercharge.

### What changes when the construction changes

| Construction | What it produces | What still distinguishes it |
| --- | --- | --- |
| [Reflected heterotic string and Type I](README.md) | A Ramond partner with the same gauge weight as a scalar. The charge-four-thirds amplitude can be followed through winding. | The first massive antitriplet to sextet residue ratio at right angles is $2/3$ on the sphere and zero on the disk, in the respective perturbative limits. |
| [Geometry and colour–flavour locking](nine-dim.md) | A volume form pairs two colours with the remaining colour and a determinant line. | A subgroup projector alone gives no mass hierarchy. The geometric comparison uses four spacetime and five internal dimensions. |
| [Freely acting shift](reduction.md) | One balanced vectorlike family in the active matter sector, without extra visibly charged gauge vectors. | The down–lepton Abelian residue determinant is $5/3$. Additional massless currents remain. |
| [Smooth K3 flux](visible-current.md) | The same electric generator and a single visible photon at leading order. | The charged matter multiplicities change. Some choices retain exotic charges in linked groups. |
| [Confinement on branes](endpoint-dynamics.md) | A gauge-invariant two-constituent meson field with a possible mixed fermion pole. | In the rigid 32-endpoint example, 360 of 496 meson directions pair with other fields. |
| [Moving string](worldsheet.md) | A local constrained current can transport the spinor profile. | Finite response time produces leakage into an excited mode. The action and rest offset still need a microscopic origin. |

## 2. A classification by visible charges

Here is a necessary result for a specific six-dimensional class. Use $(1,0)$ supersymmetry, a single visible $U(3)$ from a regular level-one colour embedding in one $E_8$, a primitive electric generator $q=3Q$ in its lattice, and only colour fundamentals and singlets among the charged hypermultiplets. Assume the Green–Schwarz coefficient vectors satisfy $b_{qq}=\kappa b_3$ with $\kappa=q^2$ in long-root-length-squared-two units, as for the restriction of one invariant form in the smooth examples. Extra simple factors or tensors may be present if these assumptions continue to hold. The result does not apply to a four-dimensional spectrum after a projection.

Orient each full coloured hypermultiplet as a triplet, so its integer charge $x$ is $-1\bmod3$. Singlet charges are $3j$ up to sign. Count a representation and its conjugate together. Let $d=b_3^2$ be integral. Write $a$ for the gravitational anomaly coefficient. Since $(q+H_c)/3$ belongs to the even lattice with $H_c^2=6$ and $H_c\cdot q=0$,

$$
\kappa=12+18m,\qquad m\in\mathbb Z_{\ge0}.
$$

With $N_3$ triplets and with multiplicities in all sums, the [local anomaly equations](https://arxiv.org/pdf/1110.5916#page=10) read
$$
N_3=6d+18,\quad a\cdot b_3=-d-2,\quad
\sum x=0,\quad\sum x^2=\kappa d ,
$$
$$
\sum (3j)^2=3\kappa(d+4),\qquad
3\sum x^4+\sum (3j)^4=3\kappa^2d.
$$
The first line uses $A_{\rm adj}=6$, $C_{\rm adj}=9$, $A_{\bf3}=1$, $C_{\bf3}=1/2$. Integrality is an additional physical condition on the [charge lattice](https://arxiv.org/abs/1711.04777).

### Two counting identities

Define $P(x)=(x+1)(x-2)/18$. For $x=3k-1$, this is $k(k-1)/2\ge0$. The quadratic equations give
$$
\sum P(x)=md-2.
$$
Thus the norm-12 generator of the round geometric example cannot give this six-dimensional spectrum. For the quartic equation use
$$
(x+1)(x-2)(x+4)(x-3)=x^4-15x^2+10x+24 .
$$
Substituting the sums eliminates $d$ except in $m(md-2)$. The result is
$$
\sum\frac{j^2(j^2-1)}{12}
=\sum P(x)\left[m-\frac{(x+4)(x-3)}{18}\right].
$$

For charges of magnitude at most two in physical units, let $c,r,s$ count the exotic coloured $x=-4$, coloured $x=5$, and singlet $|3j|=6$ hypermultiplets, respectively. Then
$$
\boxed{md=2+c+r,\qquad s=mc+(m-1)r.}
$$
In particular a colour antitriplet of charge $+4/3$ cannot be the only exotic species in this class. For $\kappa=30$ the number of charge-two singlets equals the number of charge-four-thirds multiplets. For $\kappa=48$ each such multiplet costs two singlets and each charge-five-thirds multiplet costs one more. Larger charges use the full identity.

The remaining charged counts are fixed by
$$
n_u=2d+6+c-2r,\quad n_d=4d+12-2c+r,\quad
n_e=\kappa(d+4)/3-4s .
$$
Here $n_e$ counts full singlet hypermultiplets of unit charge. These conditions address the visible anomaly equations. Nonnegative integer solutions still need a gravitational and hidden sector, a gauge bundle or another microscopic realization, and a consistent global group.

## 3. Which possibilities are realized?

With no exotic states, $md=2$ leaves two cases. Only one survives the smooth-bundle test below. Allowing the paired exotics gives more options. The table counts six-dimensional full hypermultiplets in each representation. It gives no four-dimensional chiral index.

| Gauge norm $\kappa$ | $(d,m)$ | $(n_u,n_d,n_e)$ | $(c,r,s)$ | Status |
| --- | --- | --- | --- | --- |
| 30 | $(2,1)$ | $(10,20,60)$ | $(0,0,0)$ | [Smooth K3 bundle](visible-current.md) |
| 48 | $(1,2)$ | $(8,16,80)$ | $(0,0,0)$ | Local anomaly solution excluded for the indicated smooth bundle |
| 30 | $(5,1)$ | $(19,26,78)$ | $(3,0,3)$ | Smooth K3 example below |
| 48 | $(4,2)$ | $(20,16,80)$ | $(6,0,12)$ | [Smooth K3 bundle with the minimum exotic multiplicities](k3-48.md) |

### A construction with exactly three charge-four-thirds multiplets

In the [norm-30 bundle](visible-current.md) let the second Chern numbers of the rank-five and rank-two factors be $10+A$ and $4+B$. With neither extra charged vectors nor sections of the charged bundles, Riemann–Roch gives
$$
(n_u,n_d,n_e)=(10+3A,\ 20+2A+5B,\ 60+6A+10B),
\qquad (c,r,s)=(A,B,A).
$$
The rank-five bundle occurs twice in the branching of $(10,5)$, once at each of the exotic charges $4/3$ and $-2$ with the matching orientation. This gives a second explanation of the first companion rule.

Start from the negative of the five-vertex complete graph Laplacian for the line classes and add a triangle of extra unit edges on the first three vertices before taking the negative. The new positive degrees are $6,6,6,4,4$. The even lattice has rank four, no vectors of square $-2$ in its negative form, and line sum zero. Its half trace gives $c_2=13$. The rank-two factor still costs four. Complete the instanton condition with three hidden lines of classes $a,b,-a-b$, with $a^2=b^2=-4$ and $a\cdot b=1$. They cost seven. Take the three flux lattices orthogonal. Their direct sum with a positive polarization admits a primitive K3 embedding by the [indefinite lattice embedding criterion](https://www.mathnet.ru/eng/im1677). Its rank is eight and its discriminant length at most eight, below the available corank minus two. As in the first example, choose the ample chamber perpendicular to the fluxes.

The hidden group left by this split $SU(3)$ bundle is $E_6$ after the two extra Abelian vectors acquire mass. There is one hidden $27$ and 15 hidden bundle singlets. The visible bundle has $45+6$ neutral modes. With $20-7$ geometric modes and 225 visible charged dimensions this gives $H=331$ and $V=87$. The difference is 244. The resulting three exotic hypermultiplets include independent conjugate fields. They cannot be counted as three chiral Weyl fermions of the same sign.

### The second norm

At norm 48 one [Weyl orbit](embedding-classes.md) doubles a smaller generator. The primitive orbit has a useful obstruction. In the indicated smooth reduction let $E$ be the five-dimensional bundle seen by the exotic triplet of charge magnitude $5/3$, and $L=\det E$. The other exotic triplet sees $E\otimes L^{-1}$ in the same orientation conventions. Write $\ell=c_1(L)$. The absence of extra charged vectors excludes the trivial determinant line. On this slope-zero branch a line bundle of square $-2$ is also impossible by Riemann–Roch. Thus $\ell^2\le-4$.

The two Euler characteristics differ by $3\ell^2/2$. Consequently $c-r=-3\ell^2/2\ge6$. This excludes the exotic-free row even though its local anomaly equations balance. The [explicit polystable example](k3-48.md) attains the lower bound. Its five line classes have square $-4$, mutual intersection one except for two disjoint pairs of intersection zero, and determinant square $-4$. In this case $c=6$, $r=0$ and $s=12$.

## 4. Which choices change the family count?

Three different freedoms can be separated.

**Change the generator.** A visible charge table can be realized by several integral cocharacters. In one [free-shift background](charge-classes.md) two have norm 30 and one has norm 48. Their action on heavy states distinguishes them. The canonical projected coupling ratios at level one are $3/20$ and $3/32$. With multiple massless Abelian currents, neither is a prediction of the low-energy electric coupling.

**Change the projection.** In the [active $E_7\times SU(2)$ sector](family-classes.md) with the specified colour embedding, the order-three construction can retain one or two balanced sets of up, down and charged-lepton weights. Two require extra neutral gauge factors. Three cannot be isolated by that set of toral phases with the extra charged vectors excluded. This statement concerns the active untwisted charged spectrum. A further sector can change it.

**Change the topology.** In the smooth examples, K3 flux gives a unique visible Abelian current. The representations then obey the six-dimensional constraints above. The [ordinary Wilson-line test](visible-current.md#can-an-ordinary-wilson-line-sort-the-copies) on the first split example shows why a product circle with the mixed three-form periods held fixed cannot select the few desired copies.

## 5. The next comparison

The first choice is now physical. A model aimed at the three charge-four-thirds multiplets should explain the fate of the associated doubly charged singlets and determine whether any of their pole strengths survive. A model aimed at three ordinary families needs a reduction that distinguishes the cohomology spaces for the up, down and lepton fields. A geometric action on K3, with its fixed-point states included, could do this where a constant Wilson line cannot.

Use the same checks for either choice. Derive the global colour–electric group and the full rank of the massless exchange. Follow a normalized fermion pole through the projection. Then establish whether its external states can act as the actual endpoints of the next string. A balanced count by itself does not establish that last step.

**Evidence and scope.** The [working notes](README.md) link the source papers and separate the string frames and vacua. These are analytical proposals and checks by the coordinator and repository specialists. The new counting identities are deductions from the anomaly equations under the hypotheses in section 2. A complete worldsheet construction connecting the exceptional, brane and hadronic descriptions remains open.
