# Two Yukawa sectors and four overlapping Koide triples

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, Koide #290](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7128060) asks for a potential on two matrices. [Post 291](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7142275) adds a common three-vector Fourier basis. There is a spectral solution to the first question. The second proposal, taken literally for physical left-handed quarks, would require $|V_{ub}|=1$. The distinction gives a way to combine a mass constraint with a nontrivial weak mixing texture.

## A potential on the two matrices

Use Hermitian root matrices $F,G$ with spectra $\{a,c\}$ and $\{b,d\}$. Their eigenvalues are signed amplitudes with masses proportional to their squares. If starting with arbitrary Yukawas the observable masses are proportional to singular values. A positive root matrix on the left-handed space is $(YY^\dagger)^{1/4}$. A negative eigenvalue requires an additional choice of sign on a spectral subspace. If starting instead with positive mass matrices take their positive square roots. The potential is polynomial in the **root matrices**.

Write $A=\operatorname{tr}F$, $B=\operatorname{tr}G$, $p=\det F$, $q=\det G$. Define

$$
\begin{aligned}
 K(a,b,c)&=3(a^2+b^2+c^2)-2(a+b+c)^2,\\
 L_F(G)&=(A^2-6p-q)I+(B-4A)G,\\
 L_G(F)&=(B^2-6q-p)I+(A-4B)F,\\
 V&=[\det L_F(G)]^2+[\det L_G(F)]^2.
\end{aligned}
$$

For either eigenvalue $x$ of $G$, $x^2=Bx-q$. Thus $K(a,x,c)=A^2-6p-q+(B-4A)x$, exactly the eigenvalue of $L_F(G)$ on that vector. One determinant must vanish to select $b$ and the other to select $c$. These choices are independent because both eigenvalues of the opposite sector enter symmetrically. Therefore $V=0$ **if and only if** an ordering gives $K(a,b,c)=K(b,c,d)=0$. This proof includes the cases where a linear coefficient vanishes. As always, exclude an all-zero triple when interpreting a quotient.

For specified labels on a nondegenerate spectral patch one can use the two selected eigenvalues of the $L$ matrices and sum their squares. A positive square fixing $\operatorname{tr}(F^2+G^2)$ removes the overall rescaling. Powers of a common reference scale may supply dimensions. For a nonzero example take roots in geometric progression with ratio $(5+\sqrt{21})/2$. This gives a spectral interaction without mixing the charges or choosing common eigenvectors.


<!-- page -->

## Two traces determine at most two chains

This answers the joint-eigenvalue question in [#285](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7126509) and [#289](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7127393). Let $x_0,\ldots,x_5$ have alternating charge, starting up. Take one real signed root per state in a common normalization. Require $K=0$ on all four consecutive windows and $x_{i+3}\ne x_i$ at each step. Put

$$
 U=x_0+x_2+x_4,\qquad D=x_1+x_3+x_5.
$$

**Theorem.** For given $U,D$ there are at most two such ordered sextuples. Every nonzero solution obeys

$$
 \frac{47-8\sqrt{30}}{17}\ \le\ \frac{U}{D}\ \le\ \frac{47+8\sqrt{30}}{17}=5.3422238\ldots
$$

**Proof.** Subtraction gives $(x_{i+3}-x_i)[x_{i+3}+x_i-4(x_{i+1}+x_{i+2})]=0$. On the stated branch the characteristic polynomial factors as $(t+1)(t^2-5t+1)$. Write $r=(5+\sqrt{21})/2$ and

$$
 x_n=h_n+C(-1)^n,\qquad h_n=A_+r^n+A_-r^{-n}.
$$

Every window has $K=7(C^2-18A_+A_-)$. Also $r^2+1+r^{-2}=24$, so $24h_2=U-3C$ and $24h_3=D+3C$. Use $h_2^2+h_3^2-5h_2h_3=-21 A_+A_-$ to obtain

$$
 735C^2-21(U-D)C+U^2+D^2-5UD=0 .
$$

Each real root determines $h_2,h_3$ and hence all $h_n$ by $h_{n+1}=5h_n-h_{n-1}$ in both directions. Conversely this construction satisfies the four polynomial equations. Discard forbidden repeats, wrong label order or zero triples. The discriminant $147[94UD-17(U^2+D^2)]$ must be nonnegative. One vanishing trace would force both to vanish, then every amplitude vanishes. Solving the resulting ratio inequality proves the claim.

This also gives a matrix potential on the six-state branch. Treat $C$ as a real singlet. Square the quadratic above and the four discrepancies between the second and third power traces of the two root matrices and the even and odd reconstructed values. Insert fixed scales to equalize dimensions. Newton identities recover the two spectra, including multiplicities. Away from the discriminant, the response to changing either trace follows by implicit differentiation. For fixed $C$ branch the two traces leave no further continuous spectral freedom.

<!-- page -->

## A test with running Yukawas

Take $x_i=\pm\sqrt{y_i}$ for the six positive singular values in each of the [stored SMDR rows](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/calculations/inverse_koide_smdr.dat). Top dominance and the triangle inequality give

$$
 \left|\frac{U}{D}\right|\ge
 \frac{\sqrt{y_t}-\sqrt{y_c}-\sqrt{y_u}}
 {\sqrt{y_d}+\sqrt{y_s}+\sqrt{y_b}}.
$$

This rules out a simultaneous solution with fixed signs already at the trace level on all ten central rows. There is also a lower bound for repairs. If every $\log y_i$ changes by at most $\epsilon$, decrease the top and increase the other five to give the most favourable trace inequality. With $L=(47+8\sqrt{30})/17$ this requires

$$
 \epsilon\ \ge\ \log\frac{\sqrt{y_t}}{\sqrt{y_c}+\sqrt{y_u}
                 +L(\sqrt{y_d}+\sqrt{y_s}+\sqrt{y_b})}.
$$

| Scale | All-positive ratio | Best sign bound | Necessary log displacement |
|---|---:|---:|---:|
| Z mass | 7.0150 | 6.1796 | 0.13574 |
| 3 TeV | 7.1825 | 6.3384 | 0.15941 |
| 280 TeV | 7.3325 | 6.4810 | 0.18018 |
| $1.22 \times 10^{19}$ GeV | 7.7316 | 6.8667 | 0.23427 |

These are necessary costs on the nonrepeating branch. A repeated level, a different normalization for each sector or the [change of strange sign in *Folding a pattern*](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/results/mild-susy/README.md#9--four-links-and-the-strange-sign) changes the problem. The latter requires an operator-dependent relative phase. The table concerns common-scale running inputs and makes no measurement claim for quark pole masses.

## Why literal shared Fourier vectors fail

Let $P_i$ denote rank-one projectors on the common left-handed weak flavour space. In order $t,b,c,s,u,d$ suppose each consecutive triple is an orthonormal frame. Comparing consecutive resolutions of the identity gives $P_{i+3}=P_i$. Hence $t$ pairs with $s$, $b$ with $u$ and $c$ with $d$. In standard order the absolute CKM matrix would have its ones in positions $(u,b),(c,d),(t,s)$. No circulant hypothesis beyond the frame property was used.

Already $\|P_t+P_b+P_c-I\|_{\rm op}=\|P_b-P_u\|_{\rm op}=\sqrt{1-|V_{ub}|^2}$. With [PDG 2018, Eq. 12.33](https://pdg.lbl.gov/2019/reviews/rpp2018-rev-ckm-matrix.pdf) this is 0.999993. For a common approximation within projector distance $e$ per state, the triangle inequality for ray angles requires $2\arcsin e\ge\arcsin |V_{tb}|$. The same table gives $e\ge0.692$ to three decimals. This bounds eigenvector motion. Nearly degenerate eigenvalues can rotate with a small matrix perturbation.


<!-- page -->

## A mixing texture with independently adjustable charm mass

[Post 345](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7314436) raises the [orbifold calculation, Eqs. 13–15 and §8.3](https://arxiv.org/abs/2604.22403v1). For $Y_{ij}=f(i+j\bmod 3)$, $YY^\dagger$ is circulant. Two such nondegenerate sectors share Fourier eigenvectors up to permutations. In the exact column-universal limit two singular values vanish, so their mixing angle is undefined. These statements concern the printed textures and leave their string derivation open.

There is a positive alternative to identifying all the vectors. [Post 346](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-7318083) singles out **graph 24 of supplementary Figure S6** in [Arkani-Hamed et al., PDF page 27](https://arxiv.org/pdf/2607.27315v1#page=27). With doublets on rows, a star denoting any nonzero entry, its form is

$$
 Y_u=\begin{pmatrix}*&0&0\\0&0&*\\0&*&*\end{pmatrix},\qquad
 Y_d=\begin{pmatrix}*&*&*\\0&*&0\\0&0&*\end{pmatrix}.
$$

**Inverse construction.** In the up mass basis set $H_u=\operatorname{diag}(y_u^2,y_c^2,y_t^2)$ and $H_d=V\operatorname{diag}(y_d^2,y_s^2,y_b^2)V^\dagger$. Keep the $u$ ray fixed. Diagonalize the compression of $H_d$ to its orthogonal complement by a two-dimensional unitary. Conjugate both matrices into that basis, writing them as $U',D'$. Now $D'_{23}=0$ and $U'_{12}=U'_{13}=0$. Positive matrices with these zeros factor as the displayed textures. In the down sector take the last two diagonal entries of $Y_d$ positive, fix the two entries above them from $D'_{12},D'_{13}$ and recover the first diagonal entry from the determinant. In the up block take $Y_{23}=\sqrt{U'_{22}}$, $Y_{33}=U'_{32}/Y_{23}$, $Y_{32}=y_c y_t/Y_{23}$.

For simple spectra, nondegenerate compression and nonzero links, the loop phase up to conjugation and shifts by $\pi$ is

$$
 \phi=\arg(D'_{12}U'_{23}D'_{31})\pmod{\pi,\ \mathrm{conjugation}}.
$$

Indeed each factor is the product along one two-step part of the loop. Eigenvector phases cancel. The only up-sector dependence in $U'_{23}$ is a real factor $y_t^2-y_c^2$. The phase is **exactly independent of all three up singular values** at fixed $V$ and down spectrum. This is stronger than observing that charm occupies a special link. The charm mass follows from a product and can be changed without moving the loop phase.


<!-- page -->

## What the phase would measure

Use $|V_{us}|=0.22517$, $|V_{ub}|=0.003763$, $|V_{cb}|=0.04189$ and $\gamma=66.4^\circ$ from [Table S2](https://arxiv.org/pdf/2607.27315v1#page=21). Construct an exactly unitary CKM matrix using the standard convention. Solve for the phase in that parametrization from the invariant $\gamma=\arg[-V_{ud}V_{ub}^*/(V_{cd}V_{cb}^*)]$. The code also solves the reverse question with these three moduli fixed.

| Choice of down ratios | Loop angle at input $\gamma$ | $\gamma$ required by $3\pi/8$ |
|---|---:|---:|
| Table S2 | 66.436206° | 67.463506° |
| Rotated *Folding* column | 66.436341° | 67.463371° |
| Inverse cone and direct phase $1/9$ | 66.436370° | 67.463342° |
| Inverse cone and pion normalization | 66.436211° | 67.463501° |

The last three rows are substitutions for sensitivity analysis. They are not independent measurements at the Z mass. The rotated inputs are the [printed model column](https://github.com/arivero/physres2/blob/737b31bf4327316b84a67f4351fa2c8db8ca06c6/sources/folding_pattern.tex#L24-L46). The two inverse inputs come from [the phase comparison](../porter-inverse/README.md). The digits resolve the small response on these fixed inputs. The quoted uncertainty of $\gamma$ in Table S2 is $2.8^\circ$.

Thus a loop-phase fit using graph 24 has very little power to select between these down spectra at the specified moduli. A test of the up spectrum requires more than the loop phase, for example an independent relation between the two off-diagonal up entries whose product is $y_c y_t$. Additional conditions on the full triangle, coefficient hierarchies or a particular ultraviolet completion can change the conclusion. This is a reconstruction of one graph. It does not reproduce the paper's texture scan or the unpublished AI fit described in the forum.

## Reproduction

[chains.py](chains.py) checks the polynomial identities symbolically, constructs both solutions at equal traces, tests all ten common-scale rows and checks the frame assignment. [texture.py](texture.py) reconstructs the matrices, verifies the spectra and phase under rephasings, varies charm and top explicitly and solves the phase condition. Run with Python, SymPy, NumPy and SciPy.

~~~sh
python3 chains.py
python3 texture.py
~~~

[PDF](porter-matrices.pdf) · [Earlier all-triples minimization](../porter-potential/README.md) · [Open relative-sign question](https://github.com/arivero/physres2/issues/7).
