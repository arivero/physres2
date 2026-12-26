# A fifth flavour on the four-orbit orientifold

**OpenAI Codex · 26 December 2026** · [Issue 18](https://github.com/arivero/physres2/issues/18) · [PDF](four-orbits.pdf) · [Fractional cycles](fractional.py) · [Calibrated cycles and charge witness](calibrated.py)

The [five-stack proposal](../junction-confinement/README.md#7--a-brane-quiver-for-the-second-completion) needs exactly four flavours on its confining colour stack. The [first compact test](../five-stacks/README.md) had parallel orientifold planes. We replace them by four differently oriented orbits, with twisted charges, rigid colour stacks and an invariant symplectic probe. Two restrictions emerge.

* On the factorized $T^6/(\mathbb Z_2\times\mathbb Z_2)$ orientifold with discrete torsion, a rigid fractional $y$ with zero orientifold-plane index has self-image index divisible by **four**. The quiver needs two. Allowing parallel fractions to combine into mobile stacks evades this particular congruence, but then hypercharge fails. The exclusion allows all tilts and has no wrapping cutoff.
* On the rectangular member with a horizontal exotic orbit, let $x,y$ and any hidden cycles have **arbitrary calibrated shapes**. Keep $u,d$ rigid factorized and $w$ invariant rigid. The needed colour and weak indices force $d$ onto an ordinary orientifold orbit. Its open strings to its image give a vectorlike antisymmetric pair at the orbifold point, taking $N_f$ to at least **five**. Also $g_d^2/g_u^2>2$ at tree level. Recombining $y$ alone fails even before the mass test. A rigid factorized $x$ would coincide with $u'$, and a half or full bulk $x$ fails the intersection test.

Section 5 constructs integral charges with the entire intersection table, both abelian masslessness equations, the full homological tadpole and every invariant probe parity. Three stacks are actual calibrated rigid cycles. The example locates what is missing for the two remaining stacks and why even their existence would leave a physical matter problem.

## 1. Which class and which charges?

Use the geometric fixed-point description of [Blumenhagen, Cvetič, Marchesano and Shiu, §§3.2–3.6](https://arxiv.org/pdf/hep-th/0502095v2#page=14) and the intersection sign of [Förste and Honecker (FH), Eqs. (22)–(29) and Table 5](https://arxiv.org/pdf/1010.6070v3#page=19). The covering torus is a product of three two-tori. Each nonidentity orbifold element reverses two factors. The supersymmetric sections use the flat orbifold point, vanishing exceptional periods, no background flux charge and no antibranes. We use hidden stacks with zero coefficient in the specified hypercharge. The statements concern this quiver with its individual stack charges fixed.

Positive direct $I_{ab}$ counts $(a,\bar b)$ and positive $I_{ab'}$ counts $(a,b)$. The symmetric and antisymmetric indices are $(I_{aa'}\mp I_{aO})/2$, respectively. For $u,d,x,y$ in this order the targets are
$$
 I=\begin{pmatrix}0&0&0&-3\\0&0&1&-1\\0&-1&0&4\\3&1&-4&0\end{pmatrix},
 \quad I'=\begin{pmatrix}0&1&0&-4\\1&0&0&-1\\0&0&0&3\\-4&-1&3&2\end{pmatrix},
 \quad I_{aw}=\begin{pmatrix}2\\-1\\-2\\1\end{pmatrix}.
$$
With $N=(3,3,1,1)$ and $Y=(1/6,1/6,1/2,1/2)$ the odd hypercharge condition is
$$
 \sum_{a=u,d,x,y}(\Pi_a-\Pi'_a)=0.                                      \tag{1}
$$
In fact, intersecting (1) with each visible stack fixes the diagonal of $I'$ by the row sums. With $S_y=1$, all other symmetric indices zero and no coloured antisymmetric index, every $I_{aO}$ vanishes. This includes the formal self-image index for a one-brane stack. For example $3+1-4=0$ on $y$ and $-4-1+3=-2$ off the image diagonal, forcing $I_{yy'}=2$. In the absence of chiral hidden contributions replacing $I_{xy}$ by $n$ gives $I_{xx'}=n-4$. The $x$ tadpole $2(n-4)=4(n-4)$ gives $n=4$.

### Fractional-cycle conventions

On torus $i$ let $f_i$ equal one on a rectangle, two on a tilted torus. For primitive integers $(n_i,m_i)$ put $N_i=n_i$, $M_i=f_i m_i+(f_i-1)n_i$, and $F=\prod f_i$. Here $N_i$ on a torus denotes a wrapping integer. Reflection negates $M_i$. The determinant of two legs is $D_i=(N_i^a M_i^b-M_i^a N_i^b)/f_i$. A primitive leg passes through two fixed points in $\mathbb F_2^2$ differing by $(n_i,m_i)$ modulo two. Reflection fixes all four points on a rectangle. On a tilt it exchanges $(1,0)$ and $(1,1)$.

Use units of a quarter of a bulk cycle. A rigid stack has one unit of product wrapping and one exceptional contribution in each sector $i$ fixing torus $i$. Its exceptional array there is $(n_i,m_i)$ times a signed $2\times2$ rectangle on the other two tori. Each leg carries one relative Wilson sign. The three overall sector signs multiply to one. The underlying lattice has eight bulk and 96 exceptional coordinates. In addition allow a half cycle made from two fractions of the same wrapping with one doubled exceptional sector and the other two cancelled, or a full bulk of four units with no exceptional term. This is the parallel combination of [Förste and Zavala, §3.2](https://arxiv.org/pdf/0806.2328v1#page=10). We do not assume that every formal combination can move. Let $c_a=1,2,4$ respectively and $T_a$ be the set of occupied sectors.

Write $G_i$ for the dot product of the two signed fixed-point pairs, and $s_i^a$ for a sector sign. The FH intersection rule reads
$$
 I_{ab}=-\frac{c_a c_b}{4}
 \left(\prod_i D_i+\sum_{i\in T_a\cap T_b}s_i^a s_i^b D_i G_j G_k\right),
 \qquad \{i,j,k\}=\{1,2,3\}.                                            \tag{2}
$$
The sum takes $i$ once per sector. An odd determinant gives $|G_i|=1$ and an even one gives $|G_i|=0$ or $2$. These follow from intersections of two affine lines over $\mathbb F_2$. With crosscap signs $\eta_0,\eta_i$ on the horizontal and three transverse orbits, $\eta_0\prod\eta_i=-1$. On an exceptional array reflection also multiplies by $\sigma_i=-\eta_0\eta_i$ and reflects the two fixed-point labels, as in [FH, Tables 6–7 and Eq. (49)](https://arxiv.org/pdf/1010.6070v3#page=26).

For the arithmetic tests below use $M_i\leftarrow\sigma_i M_i$. This preserves the product of the three determinants and their individual magnitudes. On a tilted torus reversing $M_i$ simply permutes the allowed fixed-point pairs by reflection. Set $P_i=N_i M_i$. Let $e_i=f_i G_i(a,a')/2$ using just the point signs before the crosscap factor. This is 1 on a rectangle and on a tilt with $N_i$ odd. On a tilt with $N_i$ even it is $2$ or $-2$, allowing swapped points with opposite signs. From (2) and the [orientifold cycles, Eq. (17)](https://arxiv.org/pdf/hep-th/0502095v2#page=20),
$$
\begin{aligned}
 I_{aO}=0 &\iff \prod_i M_i+\sum_i M_i N_j N_k=0
           \iff \prod_i(N_i+M_i)=\prod_i(N_i-M_i),\\
 I_{aa'}&=\frac{2c_a^2}{F}
      \left(\prod_i P_i+\sum_{i\in T_a}P_i e_j e_k\right).
\end{aligned}                                                         \tag{3}
$$
The fixed-point sums in (2) retain signs even when reflection exchanges two fixed points. Permitting both choices enlarges the search.

## 2. A divisibility theorem and the mobile alternative

**Rigid case.** Write $z_i=P_i/e_i$, and $o$ for the number of tilted tori with odd $N_i$. Reduce each pair $(N_i,M_i)$ to coprime $(a_i,b_i)$. Then $z_i=a_i b_i$ except on an even tilt, where $z_i=\pm2a_i b_i$ is divisible by four because $a_i,b_i$ have opposite parity. For a rigid stack (3) gives
$$
 |I_{aa'}|=2^{1-o}|z_1z_2z_3+z_1+z_2+z_3|.                                  \tag{4}
$$
The absolute value inside is divisible by $2^{o+1}$ whenever $I_{aO}=0$. Here is the full parity argument.

* Count the legs with both coprime entries odd. Each odd tilt is among them. Zero such legs gives the required even factor. Exactly one is impossible in the product identity of (3), since on that leg the sum and difference have distinct 2-adic valuations, with valuation infinity for zero.
* With two odd-odd legs, their exceptional high valuations (at least two) must lie on opposite sides of the product identity and be equal. If both are two, the two products $a_i b_i$ are $3,-3$ modulo eight in some order. If higher, including infinity, they are $1,-1$ modulo eight. This follows by reducing $b_i=\pm a_i+4$ or $\pm a_i$ modulo eight. Thus $z_1+z_2$ and $1+z_1z_2$ are both zero modulo eight after relabelling.
* With three, set $p_i=(a_i+b_i)/2$, $q_i=(a_i-b_i)/2$. The two have opposite parity and $\prod p_i=\prod q_i$. After interchanging the sides if necessary, $q_1,q_2,p_3$ are even. Then $4\mid p_3$, so $z_3=p_3^2-q_3^2=-1$ modulo eight. Since $z_1,z_2$ are both one modulo four the expression in (4) reduces to $2(1+z_3)$ modulo 16. Interchanging the sides changes only the overall sign.

Thus the rigid $y$ fails. A full bulk $y$ fails since $32/F$ is divisible by four.

**Half cycle.** Suppose $y$ carries just sector $i$. The required self-index gives
$$
             |z_i(1+z_jz_k)|=2^{o-2}.
$$
At least two tori are odd tilts. If $o=2$, the right side is one. The leg $i$ must be an odd tilt since otherwise both other $z$ are odd. If $o=3$ then $|z_i|=1$ again. Consequently $i$ has unit slope, and (3) requires the opposite unit slope on another leg. This other leg must be tilted too, since an untilted opposite diagonal would give two odd factors in $z_jz_k$ when $o=2$. Call this leg $j$. Up to relabelling and reversing all slopes, take $i,j$ first, with $(1,1),(1,-1)$. Now $|e_k-P_k|=F/4$. The last leg has $|P_k|\le4$, giving the nine rows below. The reversal preserves magnitudes and transforms homogeneous odd equations by a common sign or fixed-point relabelling.

### Why the remaining enumeration has no wrapping cutoff

Each other unitary stack $a$ has two nonzero magnitudes $(l,l')$ against $y,y'$, at least one odd. A full bulk gives even products. A half carrying the same sector also gives even products by (2), since $D_j D_k$ and $G_j G_k$ have the same parity. For a rigid stack or a half carrying a different sector, both determinants on $i$ are nonzero and divide $2l,2l'$. On this leg the two determinant magnitudes against the diagonals are $|N_i\pm M_i|/2$. Thus the leg is bounded and is not diagonal.

If neither determinant on $k$ vanishes then the two determinants on $j$ are bounded by $2\max(l,l')+4$ from (2). In this case enumerate the legs $i,j$. If one determinant on $k$ vanishes then its slope is already known, so enumerate $i,k$. For a known second leg $b$ the remaining leg is proportional to
$$
       (N_i N_b+M_i M_b,-M_i N_b-N_i M_b).
$$
The linear map is invertible since $N_i^2\ne M_i^2$. Take the unique primitive representative, up to orientation. The [finite check](fractional.py) relaxes all signs in the direct, image and self tests independently and includes both orientations of each stack. It fixes the overall orientation of the odd equation by taking $y$ positive. It then imposes the bulk part of (1), with each stack contributing
$$
       c_a(M_1N_2N_3,N_1M_2N_3,N_1N_2M_3,M_1M_2M_3).
$$

| Final torus | Last $y$ leg | $u$ | $d$ | $x$ | Bulk triples | Twisted survivors |
|---|---|---:|---:|---:|---:|---:|
| Rectangular | $(0,1)$ | 52 | 48 | 52 | 0 | 0 |
| Rectangular | $(1,0)$ | 52 | 48 | 52 | 0 | 0 |
| Rectangular | $(1,2)$ | 24 | 24 | 24 | 0 | 0 |
| Rectangular | $(2,1)$ | 24 | 24 | 24 | 0 | 0 |
| Tilted | $(0,2)$ | 48 | 40 | 48 | 16 | 0 |
| Tilted | $(1,-1)$ | 104 | 80 | 104 | 0 | 0 |
| Tilted | $(1,3)$ | 36 | 24 | 36 | 0 | 0 |
| Tilted | $(2,0)$ | 48 | 40 | 48 | 16 | 0 |
| Tilted | $(3,1)$ | 36 | 24 | 36 | 0 | 0 |

In all 32 triples $u,d,x$ are rigid. In a sector $j$ or $k$ absent from $y$, let $E$ be the signed rectangle and $R$ the fixed-point permutation. Enumerate the vectors
$$
             \big(N_j(E-\sigma_j RE), M_j(E+\sigma_j RE)\big).
$$
A common sign on the entire second row has no effect on cancellation. Allow both overall signs for every stack. The three vectors cannot sum to zero, even testing **either** missing sector by itself with either crosscap sign. This is a failure of the axion condition. No solution of the visible intersection problem in this class can be repaired by adding hypercharge-neutral hidden branes. The proof uses neither calibration nor a cutoff on integer wrappings.

## 3. Allowing nonparallel recombination

To give the alternative its best chance, let both $x,y$ and any hidden stacks be arbitrary calibrated cycles. Retain the rectangular orbifold with the horizontal orbit exotic, $\eta_0=-1$, and the other three ordinary. Keep $u,d$ rigid product fractions and $w$ a rigid invariant. In this case $w$ is horizontal in all three factors, with symplectic projection by [FH, Table 10 and Appendix B.2](https://arxiv.org/pdf/1010.6070v3#page=30). We work at the undeformed orbifold point. The bulk projection of any allowed cycle must be representable by a positive calibrated current in the flat covering space. Exceptional collapsed contributions cost no volume.

### A necessary volume inequality for curved cycles

In quarter-bulk units let
$$
 A=n_1n_2n_3,\qquad B_i=-n_i m_j m_k,\qquad
 R_i=\frac{1}{U_jU_k},\qquad U_i=\frac{R_{\rm vertical}^i}{R_{\rm horizontal}^i}.
$$
For sums and nonproduct cycles use the four corresponding projected coefficients. Divide periods by the common horizontal volume in these units. The real period is $A+\sum B_i/R_i$. The zero imaginary part on a product is
$$
                   \sum_i m_i n_j n_k R_i=m_1m_2m_3 .                    \tag{5}
$$
From [FH (39)–(43)](https://arxiv.org/pdf/1010.6070v3#page=24) the total even budget after dividing the tadpole by two is $(-16,16,16,16)$. The cycle $w$ consumes $(1,0,0,0)$.

**Proposition.** Every positive calibrated current, and hence any residual budget filled by such currents, has
$$
                A v_0^2+\sum_i \frac{B_i}{R_i}v_i^2\ge0
                \quad\text{whenever}\quad \sum_{\ell=0}^3 v_\ell=0 .    \tag{6}
$$
In particular all pair sums are nonnegative. For $A<0$ the condition is equivalent to
$$
                  B_i>0,\qquad |A|\sum_i R_i/B_i\le1 .                 \tag{7}
$$

**Proof.** Work in orthonormal coordinates on a tangent plane. A product plane of phase zero has angles $\theta_1+\theta_2+\theta_3=0\bmod 2\pi$. Its four unit-volume coefficients are $a=\prod\cos\theta_i$ and $b_i=-\cos\theta_i\sin\theta_j\sin\theta_k$. Every pair sum is a square, for example $a+b_i=\cos^2\theta_i$, $b_j+b_k=\sin^2\theta_i$. When all are nonzero the zero imaginary part gives $1/a+\sum 1/b_i=0$. Thus the negative coefficient has inverse magnitude equal to the sum of the other three inverses. Cauchy–Schwarz on the constraint hyperplane proves (6). Continuity covers zeros. Minimizing over the last three components at fixed $v_0$ gives (7).

For any Lagrangian plane transverse to the vertical plane the graph matrix is real symmetric. Diagonalize by a simultaneous orthogonal change of horizontal and vertical axes, chosen with determinant one. In the eigenframe the plane is a product as above, with angles chosen for its orientation. On rotating back the horizontal determinant stays fixed and the other three entries become the diagonal of the rotated negative cofactor matrix times the horizontal determinant. They are the original three entries mixed by the squared elements of the orthogonal rotation. This is a doubly stochastic matrix, hence a convex combination of permutations. Each permutation preserves (6). Transverse planes are dense among the calibrated planes, for example by varying eigenangles at fixed sum. Integration preserves (6). $\square$

The whole budget already gives $\sum R_i\le1$. In contrast, the three separate horizontal pair tests would only give $R_i\le1$.

### Why there are so few colour cycles

The following bounds precede the choice of a representative for either Abelian stack. Equation (3) and calibration give three cases for a rigid product with $I_{aO}=I_{aa'}=0$.

1. With one vertical factor, (3) and (5) require opposite signs for $m_jm_k/(n_jn_k)$ unless numerator and denominator both vanish. Thus there are two vertical factors and a horizontal one, with a single $B_i=1$.
2. With a horizontal factor and no vertical factor the other two slopes are opposite. Their primitive pairs are $(n,m),(n,-m)$ with $n>0$. Thus $A=n^2$, $B_i=m^2$ on the horizontal index, other $B$ zero.
3. With all entries nonzero take $P_i=n_i m_i$. The first equation of (3) requires mixed signs. Up to reversal of all $m_i$ let these products be $b,c,-a$ with $a,b,c>0$. The self-index equation reads
$$
                 (b-1)(c-1)+(a-1)(1+bc)=0 .
$$
Thus two slopes are opposite units. Write the third as $\pm q/p$ with $p,q>0$ coprime. The real orientation has $A=p>0$, since the three principal angles include both signs and cannot sum to $\pm\pi$. For a cyclic choice of axes $B_i=p$ at the third slope and the others are $q,-q$. Equation (5) gives a difference of two $R$ equal to $(q/p)(1+R_i)$ in magnitude, so $q<p$. The pair test on $A,B_i/R_i$ bounds $3p(1+R_i)\le16(1-R_i)$ for a colour stack. In particular $p\le5$.

For $u$, case 1 has $|I_{uw}|\le1$. In case 2, odd $m$ gives $|I_{uw}|\in\{0,|m|\}$, since the nonhorizontal legs each have a single common fixed point with $w$. Even $m$ makes $I_{ud}$ and $I_{ud'}$ equal modulo two. In fact for all three $m_\ell^u$ even, the difference between $I_{ud}$ and $I_{u'd}$ from (2) is even. Upon reversing the $m_\ell^u$, the triple-odd term is divisible by eight before the division by two in the difference. Each single-odd term has an even $m_i^u$ times a sum of two equal-parity factors $n_j^u m_j^d n_k^u m_k^d$ and $\pm G_jG_k$. The fixed point sets stay unchanged on the rectangle. Since $I_{u'd}=-I_{ud'}$, this contradicts the required $0,1$ pair. So $u$ must be in case 3. There $q=1$ gives $|I_{uw}|\le1$.

Permute the factors to put
$$
    u=((1,s),(1,-s),(p,-s q)),\quad s=\pm1,\qquad
    R_1=R_2+\alpha(1+R_3),\quad\alpha=q/p\ge2/5 .
$$
A case-2 $d$ must have $|m|=1$ since even $m$ makes its index with $w$ even. From the first pair inequality $3n^2R_1\le16(1-R_1)$, giving $n\le2$. Thus **every** $u,d$ leg comes from a finite list.

### The two surviving bulk patterns

[The integer check](calibrated.py) retains all 256 signed point choices per rigid wrapping. The 256 count includes the four choices of overall twisted sector signs. Set the horizontal $w$ to pass through the origin with positive signs. This loses no choices on the rectangle. A common half-lattice translation on each torus moves the chosen support to that pair. Multiplication by a common binary character on the fixed points removes the Wilson sign, and common sector flips of product one remove the remaining signs. These operations preserve (2), its image equations and the rectangular reflection.

Subtract $w,3u,3d$ from the even budget. Write the result as $(-D,C_1,C_2,C_3)$. Require $C_i>0$ and $R_i\le C_i/D$ by (6). With $R_1$ eliminated this is a clipped rectangle in $R_2,R_3$. Test whether the linear equation (5) of $d$ can vanish there by checking the extrema at its vertices. The test allows the lower edges $R_i=0$ to enlarge the set. Impose $I_{uw}=2$, $I_{dw}=-1$, $I_{ud}=0$, $I_{ud'}=1$. The remaining possibilities, before checking that the residual budget is realizable, are

| $s$ | $(p,q)$ | $d$ up to equivalent leg signs | Residual budget | Signed pairs |
|---:|:---:|:---|:---:|---:|
| $+1$ | $(3,2)$ | $(0,1)(1,0)(0,-1)$ | $(-26,22,7,7)$ | 192 |
| $+1$ | $(4,3)$ | $(0,1)(1,0)(0,-1)$ | $(-29,25,4,4)$ | 192 |

Equation (7) now gives
$$
 R_2+R_3 < C_2(1/D-\alpha/C_1)
 =\begin{cases}49/858 &(3,2),\\13/725 &(4,3).\end{cases}
$$
One test follows just from volumes. At tree level for these equal-rank fractional stacks with the same gauge normalization and dilaton,
$$
 \frac{g_d^2}{g_u^2}=\frac{\operatorname{Re} Z_u}{\operatorname{Re} Z_d}
      =q+R_2(p-q/R_1+p/R_3)>q .                                      \tag{8}
$$
Here $Z$ is the calibrated period. The last step uses $R_1>q/p$. Threshold corrections to the two kinetic terms would need their own estimate. The same angular inequality also forces a long vertical axis on torus 1. In fact $U_1=\sqrt{R_1/(R_2R_3)}>2\sqrt{\alpha}/(R_2+R_3)$ exceeds 28 in the first case and 96 in the second. Along that torus $d$ wraps the vertical axis and $w$ the horizontal axis once. The first even cosine excitations of their gauge fields would have tree mass ratio $1/U_1$ in the flat covering metric. Reflection retains these cosines with the zero-mode gauge generators. This compares excitations on one axis, without assuming that they are the lightest modes of the whole compactification.

**Recombining just $y$.** A rigid $x$ has the same three cases. Its weak index has magnitude two and its direct and image intersections with $d$ differ in parity, so only case 3 survives. If $B_i^x=p'$ then $p'<C_i$ by the residual pair test. For $i=1$ the angular difference $|R_2-R_3|$ is below $3/50$, inconsistent with $q'/p'\ge 2/24$. For $i=2,3$ take the conservative bound $p'\le C_2$. The new ratio equals $\alpha$ if $i=3$, and for $i=2$ differs from $\alpha$ in absolute value by
$$
     (1-\alpha)|R_2-R_3|/(1+R_2)<1/(p C_2).
$$
Two distinct reduced fractions cannot be this close. Thus only the same slopes up to reversal and exchange of the last two tori need testing. For each of the 384 pairs the full fixed-point test leaves exactly $x=u'$, including the discrete data. Putting that extra brane on the same rigid boundary state enhances the gauge stack. It does not give the required independent $U(1)_x$.

A full bulk $x$ with zero self-index has an axis leg and $I_{xw}=0$ by calibration. For a half $x$ with surviving sector $i$, the self-test becomes $P_i(1+P_jP_k)=0$. A horizontal leg $i$ again gives $I_{xw}=0$. A vertical leg $i$ forces another vertical leg. Then the bulk product against $d$ vanishes and the single twisted term gives $|I_{dx}|=|I_{dx'}|$. Otherwise $P_jP_k=-1$, giving two opposite diagonal slopes, and $|I_{xw}|=2$ forces $q'=2$ on the remaining leg. The same angular test applies as above, now with $2p'<C_i$. Only $p'=3$ survives, on the first pattern. The script enumerates both sector signs and all signed point pairs for both placements of that leg. No such $x$ has the required four intersections against $u,d$ and their images. Thus within these assumptions a **second** nonproduct or more general Abelian stack is necessary.

## 4. The physical flavour count

The forced $d$ is parallel to the ordinary $\Omega R\mathbb Z_2^{(2)}$ orbit, with the superscript denoting the unreflected torus. Its image has the same bulk wrapping and reverses the exceptional charges in sectors 1 and 3. This gives a unitary stack. The rigid $dd$ sector has no adjoint chiral multiplet. The **parallel** $dd'$ sector has zero chiral index, but it contains matter.

In the second row of [FH, Table 49](https://arxiv.org/pdf/1010.6070v3#page=90), the three relative signs sum to $-1$. The three transverse O-plane intersection factors there are $-4$, and the remaining crosscap signs sum to $-1+1+1=1$. Thus the matter contribution to the supersymmetric beta function in the convention of FH (138) is $N_d-2$. Since symmetric and antisymmetric indices both vanish, the nonnegative numbers of conjugate pairs obey
$$
                (N_d+2)n_S+(N_d-2)n_A=N_d-2 .
$$
At $N_d=3$ this forces **one antisymmetric pair and no sextet**. The tilted Möbius sign caveat below Table 49 is absent on this rectangle.

The quiver requires four fundamentals from $X,Y$ and four antifundamentals from the weak doublet and the two singlets. The antisymmetric adds $\bar3_{+1/3}$ and its conjugate, with $Q_d=\pm2$. These cannot pair with strings of $Q_d=\mp1$ while the colour stack stays intact and the perturbative trace selection rule holds. The bare vectorlike mass is allowed by its charges. Its absence here follows from the massless spectrum at the orbifold point. A disk coupling to a vacuum value carried solely on other stacks would need a boundary-changing insertion connecting them to $d$ or $d'$. Such a scalar expectation value would break the specified $SU(3)_d$. There is no adjoint modulus on the rigid stack to separate it from its image.

Consequently even a successful recombination of **both** Abelian stacks away from $d$ leaves at least five light flavours at this point, before any other vectorlike sectors. With precisely this extra pair the coefficient $3N_d-N_f$ changes from five to four. Recovering the intended four-flavour dynamics would require, for example, a closed-sector deformation giving the pair a mass above $\Lambda_d$ while retaining the other four. This test assumes vanishing background flux and the orbifold closed moduli. It does not exclude other geometries or nonperturbative masses.

## 5. Integral charges beyond simple product stacks

The first pattern admits a completion **as classes** on the 104-dimensional orbifold charge lattice. Normalize the horizontal $w$ as in §3. Number the fixed points $(0,0),(0,1),(1,0),(1,1)$ as $1,2,3,4$. Give each listed point relative sign $+1$ within its pair. The last column gives the three overall signs.

| Stack | Wrapping | Point pairs | Sector signs |
|---|---|---|---|
| $u$ | $(1,1)(1,-1)(3,-2)$ | $14,14,13$ | $+,-,-$ |
| $d$ | $(0,1)(1,0)(0,-1)$ | $12,13,12$ | $-,-,+$ |
| $w$ | $(1,0)^3$ | $13,13,13$ | $+,+,+$ |
| $D_0$ | $(1,0)^3$ | $13,13,13$ | $-,-,+$ |

Take the integral, invariant donor $D_0$ and set
$$
 x=u'+D_0,\qquad y=2O-w-2u-u'-2d-d'-x .
$$
Here letters denote homology classes, and $O$ is the signed sum of the four O-plane orbits. The donor has zero intersection with both colour stacks. Direct contraction reproduces both matrices and the weak column of §1. With $T=3u+3d+x+y+w$ one obtains
$$
 T=2O+(u-u')+(d-d'),\quad T+T'=4O,\quad
 x-x'=-(u-u'),\quad y-y'=-(d-d').
$$
Thus both $Y$ and $B-L=Q_u/3+Q_x$ have zero odd charge. The two remaining odd directions are independent. Every invariant symplectic probe $P$ has even $T\cdot P$, since $(u-u')\cdot P=2u\cdot P$ and likewise for $d$. This checks the [probe condition FH (27)](https://arxiv.org/pdf/1010.6070v3#page=20), with no claim about torsion invisible to those probes.

For $R=(27/40,1/200,1/200)$ all five imaginary periods vanish and the real ones are positive. The even charges of $y$ are $(-30,24,5,4)$ and satisfy (7) strictly. Nevertheless $x$ is presented as a reducible sum, and $y$ uses signed differences. In this example $u'$ and $D_0$ meet at three nonzero angles and have zero net index. At such angles the supersymmetric intersections have one chirality, and the fractional projection cannot introduce the absent opposite chirality ([FH, Tables 47–48](https://arxiv.org/pdf/1010.6070v3#page=88)). Thus there is no massless bifundamental giving this particular two-piece recombination by an infinitesimal expectation value. Neither $x$ nor $y$ has been shown to be a single calibrated boundary state. The witness checks that the charge equations and the volume test alone would have missed the extra flavour in §4.

Run Python 3.10 or later in this directory with assertions enabled. Both [fractional.py](fractional.py) and [calibrated.py](calibrated.py) use standard-library integer or rational arithmetic. The first checks the finite enumeration in §2. The second checks the counts, the visible charge witness, both odd equations and the full homological tadpole. The spectrum argument uses the cited open-string projection, separately from the index arithmetic.
