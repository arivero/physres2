# Does a symmetric Koide potential select a chain?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, 31 March 2012, post 40](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-3842923) asks whether equal pressure on every triple of six real numbers selects some ordering with the overlapping mass relations of [Rivero](https://arxiv.org/abs/1111.7232). The minimization problem is Porter's. This note gives a computer-assisted solution, then constructs a different potential that realizes the four relations. The distinction matters for model building. A symmetric potential can produce a large hierarchy while choosing the wrong correlations.

## The answer

For each three-element subset $T$ write $S_T=\sum_{i\in T}x_i$ and $U_T=\sum_{i\in T}x_i^2$. Work on the domain where **all** $S_T\ne0$. Let

$$
 a_T=U_T/S_T^2-2/3,\quad E=\sum_{|T|=3}a_T^2,\qquad
 b=\min_{\pi\in S_6}\max_{1\le i\le4}
 |a_{\{\pi_i,\pi_{i+1},\pi_{i+2}\}}|.
$$

The ordered sum in the question is $6E$. Signs belong to individual roots, fixed across all triples. The masses are proportional to $x_i^2$. Even allowing any order, a chain must have $b=0$.

**Theorem.** Up to permutations and common nonzero scale, the signed problem has a unique minimum. Two roots there coincide exactly. With nonnegative roots there is a unique minimum up to permutation and positive scale. Its smallest root is exactly zero. The following endpoints enclose the minimum energies. The last column also applies to every point with $E\le0.380990737460$ and $E\le0.381916249130$, respectively.

| Domain | Lower bound | Upper bound | Largest error in any order |
|---|---:|---:|---:|
| Signed | 0.380990737447271 | 0.380990737447272 | $b>0.101$ |
| Nonnegative | 0.381916249112978 | 0.381916249112979 | $b>0.074$ |

Choose the largest absolute root positive, normalize to one and sort. Each of the first five coordinates lies within $10^{-5}$ of the corresponding entry below.

$$
\begin{array}{rrrrrr}
-0.004184622&0.057120128&0.057120128&0.171638524&0.357679988&1\\
0&0.041757668&0.068622244&0.171753028&0.358610787&1
\end{array}
$$

For strictly positive roots the second row describes an infimum approached at the boundary. Excluding equal masses in the signed case similarly removes the minimizer without changing the infimum. A separate short certificate gives $E>0.41$ for **every** exact chain.

The [strange sign in *Folding a pattern*](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/results/mild-susy/README.md#9--four-links-and-the-strange-sign) can change between links. Keep the original minimizers but let each window choose signs independently when scoring the chain. Even this more permissive test gives $b_{\rm free}>0.017$ and $>0.018$ respectively. It does not minimize a modified energy.


<!-- page -->

## Proof of global localization

[global.cpp](global.cpp) covers sorted roots in $[-1,1]^5$ with $x_6=1$ and repeats the cover with lower bound zero. This also covers ties at maximum absolute value. Each box is intersected with the coordinate ordering by tightening endpoints, retaining an outer rectangle. The two thresholds above exceed the respective energies at the displayed centres, checked as rational numbers in [local.py](local.py). The program accepts a box if it lies entirely within the corresponding enclosure or has a strict lower energy bound above threshold. Otherwise it bisects the widest coordinate into two closed intervals. An unresolved interval causes failure.

Here is the bound used on each box. Write $x=c+w t$ componentwise with $|t_i|\le1$, using a common factor $2N$, $N=2^{26}$, to make $c,w$ integers. The factor cancels. In one triple put $s=\sum c_i$, $h=\sum w_i$, $u=\sum c_i^2$, $\sigma=\sum w_it_i$. If

$$
3\sum_i\max(0,|c_i|-w_i)^2 > 5(|s|+h)^2,
$$

then $Q=U/S^2>5/3$ everywhere it is defined and that square alone exceeds one. Otherwise, when $|s|\le2h$, use zero as a lower bound for this square. This avoids any division through a pole.

For the other triples set $B=3\cdot10^{13}$, $n=\lfloor Bu/s^2\rfloor$. Drop the square if $n>2B$. With $r_i=2(Bc_i-ns)w_i$ take integers $l_i$ by truncating $r_i/s^2$ toward zero. Put $L=\sum l_it_i$. Expansion gives

$$
\begin{aligned}
(s+\sigma)^2(BQ-n-L)
&=Bu-ns^2+\sum_i(r_i-s^2 l_i)t_i\\
&\quad+B\sum_i w_i^2t_i^2-n\sigma^2-(2s+\sigma)\sigma L.
\end{aligned}
$$

Bound the absolute right-hand side term by term using $|t_i|\le1$, $|\sigma|\le h$, $|L|\le\sum|l_i|$. Divide by $(|s|-h)^2$ and round **up** to get $\delta$. For $p=n-2B/3$ set $\lambda=\operatorname{sign}(p)\max(0,|p|-\delta)$. The tangent inequality $z^2\ge2\lambda z-\lambda^2$ at $z=B(Q-2/3)$ gives

$$
 B^2 a_T^2\ \ge\ \lambda^2 + 2\lambda L.
$$

Sum the constants and **add the signed coefficients of each shared coordinate first**, then subtract the sum of their absolute values. This retains cancellations at a stationary point. All comparisons use integers. In the retained triples $|c_i|/|s|<2$, $h/|s|<1/2$ and $|l_i|\le4B$. With $|s|,h\le6N$ these bounds keep intermediate values below $10^{34}$, within signed 128-bit arithmetic. The two covers visit 3,720,131 and 1,894,761 boxes, with maximum depths 96 and 105.

<!-- page -->

## Proof within the enclosures

All triple sums are strictly positive in both local boxes. A global minimum therefore exists by compactness of the local box, continuity there and the exterior exclusion. For the signed case we deliberately include both orders of the two nearly equal coordinates. For the nonnegative case restrict $0\le x_1\le10^{-5}$. On one triple the first and second derivatives are

$$
 Q_i=\frac2S(x_i/S-Q),\qquad
 Q_{ij}=\frac{2\delta_{ij}-4(x_i+x_j)/S+6Q}{S^2}.
$$

Thus a triple contributes $2(Q_i Q_j+a_TQ_{ij})$ to the Hessian on its indices. [local.py](local.py) encloses these expressions by rational interval operations with endpoints rounded outwards in units of $10^{-18}$. In the nonnegative box the first derivative of the full energy in $x_1$ is greater than 0.20 throughout. The minimum occurs on the zero face. Eliminate the symmetric Hessian in order, updating each remaining entry by $H_{jk}\gets H_{jk}-H_{ji}H_{ik}/H_{ii}$. The following strict lower bounds on the pivots prove positive definiteness throughout.

| Coordinates | First | Second | Third | Fourth | Fifth |
|---|---:|---:|---:|---:|---:|
| Signed, 1 to 5 | 343 | 25 | 6.9 | 7.9 | 1.68 |
| Zero face, 2 to 5 | 63 | 23 | 7.5 | 1.73 | |

Strict convexity implies uniqueness. Interchanging $x_2,x_3$ leaves both the signed box and the objective invariant. Uniqueness forces equality. The stated energy bounds use rational trial points $y$ in these boxes. The upper bound is $E(y)$ rounded up. The supporting plane gives the lower bound $E(y)-2\cdot10^{-5}\sum|\partial_iE(y)|$ before rounding, on the free coordinates. Minimizing the largest of the four interval lower bounds on $|a_T|$ over all 720 orders gives the bounds on $b$. For the relaxed score, first minimize each triple bound over its eight sign assignments using the interval bounds on $|S|$.

## An independent test just for exact chains

With $F(a,b,c)=3(a^2+b^2+c^2)-2(a+b+c)^2$, subtracting two neighbouring equations gives

$$
 F(b,c,d)-F(a,b,c)=(d-a)[d+a-4(b+c)].
$$

Each new root repeats the outgoing one or equals $4(b+c)-a$. Up to scale every first triple on the cone is $1+\sqrt2\cos(\theta+2\pi j/3)$, $j=0,1,2$. This parametrizes the circle of mean one and squared norm six. There are just eight continuation choices, including all repeats. A reordering only permutes the terms of $E$.
[certificate.py](certificate.py) uses $\tan(\theta/2)=\sqrt3\,t$ and clears $2(1+3t^2)$ as a common multiplier. Taking $t=\pm u,\pm1/u$ for $0\le u\le1$ covers the circle, including the reciprocal chart limit. Each square is $(F/D)^2$, where $F$ and $D=3S^2$ are polynomials of degree at most four. On each dyadic interval, Bernstein coefficient bounds on $F,D$ give a lower bound from the distance of the $F$ interval to zero divided by the upper bound on $D$, squared. Only defined points are used. The four charts and eight branches close on 2,210 leaves at depth at most 12. The integer trial $(1,42,69,172,359,1000)$ has $E<2/5$.


<!-- page -->

## A potential that admits the chain

[Post 14](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-3702460) asks for a superpotential. [Post 66](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4006434) asks where the ordering would come from. At tree level a neutral field can encode an order without choosing a permutation in the coefficients. Take gauge-singlet chiral fields $x_a,y_i,z_{ia}$ and scale $v>0$. For every following constraint $f=0$ introduce an independent driving field $A_f$ and take $W=\sum_f A_f f$. Use the real slice with vanishing driving fields and a regular positive metric. Every constraint is at most quadratic.

$$
\begin{aligned}
 z_{ia}(z_{ia}-v)&=0,\quad
 v(\textstyle\sum_a z_{ia}-v)=v(\textstyle\sum_i z_{ia}-v)=0,\\
 vy_i-\sum_a z_{ia}x_a&=0,\qquad \sum_i y_i^2-v^2=0,\\
 F(y_i,y_{i+1},y_{i+2})&=0\qquad (1\le i\le4).
\end{aligned}
$$

The first line enforces a permutation matrix $z/v$. Relabelling the $x_a$ and columns together permutes constraints and their driving fields. The $F$ terms impose exactly the four equations in that order. On the nonzero-sum domain the projection of these vacua to $x$ gives every ordered-chain solution up to permutation and scale. The path of slots is input. The six family labels are free.

To select a nonrepeating example, impose $v(y_{i+3}+y_i-4y_{i+1}-4y_{i+2})=0$ at the three steps and $y_2^2=y_1y_3$. The scale condition excludes a vanishing first triple. The first equation $F=0$ with this geometric constraint forces nonzero first entries and a real common ratio satisfying

$$
 r^4-4r^3-3r^2-4r+1=0,\qquad r+r^{-1}=5 .
$$

Indeed the other quadratic in $r+r^{-1}$ gives $-1$, impossible over the reals. The continuation preserves the progression with $r=(5\pm\sqrt{21})/2$. This gives an explicit hierarchy but a common neighbouring mass ratio, too restrictive for the observed spectrum.

A neutral label $u_a=1$ for an up slot and zero otherwise allows the extra quadratic constraints $v[\sum_a u_a(z_{ia}+z_{i+1,a})-v]=0$. They enforce alternation with two orientations. Choosing one endpoint fixes the orientation. This is a separate charge input. No off-diagonal mass mixing between different electric charges is required. A Yukawa proportional to $x_a^2$ still needs a coupling to the Higgs and matching to measured masses.


<!-- page -->

## Why the extra fields matter

For a polynomial potential of **six real roots alone**, symmetric under all permutations and of degree below twelve, an interior point with all coordinates distinct cannot be an isolated local minimum. Write the polynomial in elementary symmetric functions $e_j$. Their weighted degrees are $j$, so the dependence on $e_6$ is at most affine. At distinct real roots the Vandermonde Jacobian is invertible. One can vary $e_6$ in either direction keeping $e_1$ through $e_5$ fixed, including the norm. Any interior minimum is flat on this line. The argument also covers positive distinct roots at fixed norm. It is an elementary local instance of the invariant-coordinate reasoning behind the [degree principles for symmetric polynomials](https://arxiv.org/abs/1001.4464). Degree twelve suffices if one inserts six target invariants by hand and sums $(e_j-c_j)^2$ with positive dimensional coefficients.

The rational potential studied here falls outside that polynomial argument. The singlet construction evades the premise by introducing ordering fields. In [posts 73](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4071809), [82](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4190351) and [86](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4209776) the proposed circulant block has diagonal $\sqrt2$ and unit-modulus off-diagonals. It can supply root eigenvalues proportional to the circle above. Its real trace $3\sqrt2>3$ precludes finite order, since finite-order eigenvalues have modulus one. A matrix giving a spectrum and a generator of a finite flavour group have different requirements. Replacing the blocks by three-cycles gives a finite action, but a cycle through different charges fails to commute with electric charge.

The construction proves existence of a tree-level solution on a real slice. It leaves the path dynamics, phase stabilization, additional complex vacua, soft breaking and threshold effects open. A test of radiative stability can use the four independent gradients at a nondegenerate chain. With fixed labels a small displacement preserves the four relations to first order precisely when all four gradient projections vanish. The next-root derivative of each constraint is $2[y_{i+2}-2(y_i+y_{i+1})]$, so the four gradients are independent whenever these four numbers are nonzero. The two remaining directions are scale and shape.

## Reproduction

Run in this directory with a C++17 compiler supporting signed 128-bit integers and standard Python 3. The global and local programs form the minimization certificate together. The third program independently separates exact chains. The [build script](build.sh) regenerates the [PDF](porter-potential.pdf).

~~~sh
g++ -std=c++17 -O3 -ftrapv global.cpp -o /tmp/porter-global
/tmp/porter-global
python3 local.py
python3 certificate.py
~~~
