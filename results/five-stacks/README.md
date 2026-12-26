# Five brane stacks on a toroidal orientifold

**26 December 2026 · [PhysRes2 #18](https://github.com/arivero/physres2/issues/18) · [PDF](five-stacks.pdf) · [Integer checks](check.py)**

The [five-stack table](../junction-confinement/README.md#7--a-brane-quiver-for-the-second-completion) has integral homology data on a compact tilted torus. All visible indices, the covering tadpole, the massless hypercharge condition and the symplectic probe parities fit. **No straight three-torus can carry the required $y$ stack.** Even curved representatives fail if all branes share the calibration of the parallel orientifold planes and no flux carries charge. These conclusions separate the charge equations from the physical wrapping problem.

## The test and its signs

Take Type IIA on a flat product of three two-tori with the ordinary reflection orientifold, parallel negative O6 planes, no orbifold, no flux and no hidden stacks. Use integral one-cycles $a_i,b_i$ with $a_i\cdot b_i=1$. The product intersection is the product of the three determinants. Write $\Pi'$ for the reflected cycle. In a rectangular factor the image of $(n,m)$ is $(n,-m)$. In a tilted factor use $\tilde m=m+n/2$ with $\tilde m\mapsto-\tilde m$, so the integral image is $(n,-m-n)$. See [Cremades, Ibáñez and Marchesano, section 2 and Appendix I](https://arxiv.org/abs/hep-th/0203160).

Use the [covering conventions of Berasaluce-González et al., section 2, Table 4 and Appendix A](https://arxiv.org/abs/1106.4169). Positive $I_{ab}$ means $(a,\bar b)$ and positive $I_{ab'}$ means $(a,b)$. For the invariant $Sp(1)$ cycle count the two-dimensional weak representation once. Its coefficient in the covering sum is two, from $N_w=1$ and the image. Choose a weak stack on the two transverse axes and one fixed axis with symplectic projection. For unitary stacks put
$$
 S_a=(I_{aa'}-I_{aO})/2,\qquad A_a=(I_{aa'}+I_{aO})/2 .
$$
Here $O$ is the sum of geometric O6 components. The antisymmetric index on a one-brane stack is a formal index with zero representation dimension.

For $a,b$ ordered as $u,d,x,y$, the entire table for four neutral strings becomes
$$
 I_{ab}=\begin{pmatrix}
 0&0&0&-3\\0&0&1&-1\\0&-1&0&4\\3&1&-4&0
 \end{pmatrix},\qquad
 I_{ab'}=\begin{pmatrix}
 0&1&0&-4\\1&0&0&-1\\0&0&0&3\\-4&-1&3&2
 \end{pmatrix}.
$$
The column $I_{aw}$ is $(2,-1,-2,1)^T$. The only nonzero symmetric index is $S_y=1$. The two colour stacks have no antisymmetrics. All $I_{aO}$ vanish at this solution.

**Independent local check.** The covering equations are
$$
 \sum_a N_a(\Pi_a+\Pi_a')=4O,\qquad
 \sum_{a=u,d,x,y}(\Pi_a-\Pi_a')=0 .
$$
The first sum includes $w$. The second follows because $N_aY_a=1/2$ on all four stacks. Temporarily replace $I_{xy}=4$ by $n$ and leave the last two self-image entries free. Intersecting hypercharge with $x,y$ gives $I_{xx'}=n-4$ and $I_{yy'}=6-n$. The $x$ tadpole gives $n-4+I_{xx'}=4I_{xx'}$ since $S_x=0$. Hence $n=4$. The $y$ tadpole and both colour rows then hold. This fixes $A_y=1$ and $A_x=0$.

## Two obstructions

**Factorized cycles.** On each factor the odd total intersections of $d,w,y$ imply that their three reductions are distinct nonzero lines of $\mathbb F_2^2$. The reflection fixes the $w$ line. It cannot send $y$ to $w$, by invertibility, or to $d$, because $I_{dy'}$ is also odd. Thus it fixes the $y$ line and acts trivially modulo two. This holds on every factor. It would make $I_{ud}$ and $I_{ud'}$ equal modulo two, contrary to 0 and 1. This test precedes tadpoles and works for any tilts.

**Arbitrary straight cycles.** In the full six-dimensional real vector space let $F$ be the fixed three-plane of the reflection. The O6 class is a nonzero multiple of its oriented volume cycle. Since $I_{yO}=0$, a decomposable $y$ cycle has a nonzero tangent vector in $F$. This vector is also in the image plane of $y$, giving $I_{yy'}=0$ instead of 2. Translation of a plane does not change the homological intersection. This removes straight nonfactorized tori as well. Already at $n=4$ the hypercharge equation paired with $y$ and $S_y=1$ force these two indices. Hidden stacks neutral under the specified hypercharge cannot repair that contradiction.

## Integral data beyond a single plane

One might suspect that the obstruction is an inconsistent charge equation even for sums of cycles. The following explicit witness rules out that explanation. Tilt just the third factor and put $e=a_3-b_3,\ f=a_3$, so $e\cdot f=1$ and reflection exchanges them. Expand each class as $L\otimes e+R\otimes f$ in the order $a_1a_2,a_1b_2,b_1a_2,b_1b_2$. The image has columns $(D R,D L)$ with $D=\operatorname{diag}(1,-1,-1,1)$.

| Stack | $L$ | $R$ |
|---|---|---|
| $u$ | $(0,1,0,0)$ | $(2,0,0,0)$ |
| $d$ | $(1,0,1,0)$ | $(0,0,0,0)$ |
| $x$ | $(2,0,0,0)$ | $(0,-1,0,0)$ |
| $y$ | $(2,-2,-2,1)$ | $(3,2,1,1)$ |
| $w$ | $(0,0,0,-1)$ | $(0,0,0,-1)$ |
| $O$ | $(4,0,0,0)$ | $(4,0,0,0)$ |

The fixed set has four components parallel to $a_1a_2(2a_3-b_3)$. Direct multiplication gives the two intersection matrices and the two covering equations. With $B_i=\Pi_i-\Pi_i'$ one finds $B_x=-B_u$ and $B_y=-B_d$. The two remaining odd vectors are independent. This also realizes the homological masslessness condition for $B-L=Q_u/3+Q_x$ before any further breaking.

For any invariant symplectic probe $P$ the parity test counts its fundamental fermions modulo two ([Uranga, section 5](https://arxiv.org/abs/hep-th/0011048)). The sum of one representative per stack satisfies
$$
 \sum N_a\Pi_a=2O+B_u+B_d .
$$
Its pairing with $P$ is even since the reflection reverses intersection and $P\cdot B_i=2P\cdot\Pi_i$. The $w$ term pairs to zero. This argument covers all invariant probes, including those outside the displayed eight generators. It does not classify possible torsion charges on other spaces.

## Calibration and the four flavours

Assume a common positive special Lagrangian calibration $\varphi$ of all branes, their images and the O6 planes. In flat space the parallel unit volume form $\psi$ of $F$, extended by orthogonal projection, is closed and has comass one. On an oriented tangent three-plane its value is at most one with equality only on oriented $F$. Pair the covering tadpole with $\varphi-\psi$. The right side vanishes. Every brane term on the left integrates $1-\psi(T\Sigma)$ against its positive volume. Thus every tangent plane agrees with $F$ almost everywhere. All mutual intersection numbers vanish. This proof includes positive calibrated hidden stacks. Multiple O6 orientations, background flux carrying tadpole charge or a different geometry change the proof. Dropping common calibration still leaves the straight-cycle obstruction.

The required **chiral** $SU(3)_d$ content is three fundamentals from $X$ and one from $Y$, balanced by two antifundamentals in $\tilde q$ and one each in $a,b$. Neither a sextet nor a hidden flavour occurs in the indices. A fundamental $X$ carries a $u$ index which none of those antifundamentals cancels. Pairing $Y$ with $\tilde q$ leaves a weak doublet. Pairing $Y$ with $a$ or $b$ leaves nonzero $x,y$ charges. Thus no perturbative bare bilinear removes a required flavour. Singlet expectation values or nonperturbative terms would require a new check.

An index does not count additional vectorlike pairs or adjoints. To have exactly four flavours every unwanted conjugate pair needs a mass matrix of full rank above the confinement scale, with no removal of those four. The witness provides no such mass matrix. In this orientifold class there is no calibrated realization on which to obtain that spectrum. This rules out the embedding under the stated assumptions at any wrapping size. A further construction must change the geometry or charge sources and recompute the vectorlike spectrum. Vacuum stability and the soft determinant of [issue 11](https://github.com/arivero/physres2/issues/11) remain separate.

Run `python3 check.py` for the integer contractions and parity tests. The local scan is an auxiliary check. The algebra fixing the four strings does not require a bound on their number.
