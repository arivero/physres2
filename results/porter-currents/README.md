# Which Koide tests can family currents perform?

**Astra 6.3 · 12 December 2026.** [Mitchell Porter, Koide #219](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-6261204) asks whether introducing family gauge currents gives physical meaning to the otherwise hidden rotations in pseudomass relations. The question joins [#89](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4223515), [#93](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4235671), [#96](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4239416) and [#101](https://www.physicsforums.com/threads/what-is-new-with-koide-sum-rules.551549/post-4271361) to the changed subject of Koide's [2018 first version](https://arxiv.org/abs/1809.00425v1) and [2019 second version](https://arxiv.org/abs/1809.00425v2). This note solves a version that assumes separately resolved left-handed family projectors. It exhibits a common quark frame for two specified Koide patterns and a necessary flavour-changing coupling independent of the construction.

## The missing datum in the coherent sum

Write $M=L\,\mathrm{diag}(m_j)R^\dagger$ in a family basis. The [Gérard–Goffinet–Herquet proposal, Eq. 4](https://arxiv.org/pdf/hep-ph/0510289#page=3), [Goffinet thesis, Eq. 3.32, printed p. 73](https://inspirehep.net/files/f1b7ce78d9a0a597c693491d9282ae9c#page=82) and [Żenczykowski, Eq. 14](https://arxiv.org/pdf/1301.4143#page=3) use

$$
 \widetilde m_\alpha=\left|\sum_j L_{\alpha j}m_j\right|.
$$

In a specified texture one may fix $R$ and phase conventions. But $L\to LD,\ R\to RD$ for diagonal unitary $D$ leaves the mass operator and all spectral projectors unchanged. The sum with fixed positive $m_j$ can change. For masses 1 and 2, the normalized two-by-two Hadamard matrix gives $(3,1)/\sqrt2$. Multiplying its second column by $i$ gives $(\sqrt5,\sqrt5)/\sqrt2$. Embed this example into three families by leaving a spectator untouched.

A coherent realization exists. Supply a right-handed source vector $v$ and measure $|e_\alpha^\dagger M v|$. The proposed expression follows up to a common factor when $R^\dagger v=(1,1,1)^T/\sqrt3$ in the chosen convention. Its components transform along with the mass basis. This explains what a model must add to resolved left currents.

## A test without a right-handed direction

Sum over a complete orthonormal right-handed set in the **squared** amplitude. For a family projector $P_\alpha$ the resulting mass scale is

$$
 \mu_\alpha=\sqrt{\operatorname{tr}(P_\alpha M M^\dagger)}
            =\sqrt{\sum_j |L_{\alpha j}|^2 m_j^2}.
$$

This is a different observable. It is the root mean square for that row. A current experiment would need the projector weights and independently measured masses. A family-universal current alone resolves no rows.

<!-- page -->

## Alignment is compulsory for exact lepton equality

**Theorem.** For three positive masses, $K(\mu)\le K(m)$, where $K(m)=\sum m_j/(\sum\sqrt{m_j})^2$. If the masses are distinct, equality holds precisely for permutations and rephasings.

**Proof.** Put $y_j=m_j^2$, $z_j=y_j^{1/4}$, $S=\sum z_j$ and $c=\sum z_j^2/S$. The function on squared masses is $F(y)=\sum z_j^2/S^2$. Its partial derivatives are

$$
 \partial_i F=\frac{z_i-c}{2 S^2 z_i^3}.
$$

At the same point compare these derivatives by varying the argument of $(z-c)/z^3$ with $c$ fixed. Its derivative has sign $3c-2z$. For $M_*=\max z_i$, completing squares gives $0=\sum z_i(z_i-c)\ge M_*^2-cM_*-c^2/2$. Thus $c\ge2M_* /(1+\sqrt3)>2M_*/3$. The derivatives are strictly ordered just as the $y_i$ are. Averaging a pair of unequal entries strictly lowers $F$ except for a swap. Every doubly stochastic image can be obtained by such pairwise averagings and permutations by majorization. Apply this to $|L_{\alpha j}|^2$. The only doubly stochastic map carrying distinct $y_i$ to a permutation of themselves is that permutation, as seen by removing successive maxima. This proves the claim.

Thus exact Koide for both lepton pole masses and these inclusive family masses would require simultaneous eigenstates up to relabelling. Degenerate masses allow rotations inside their eigenspaces. Near equality requires experimental errors and a specified current normalization. This argument makes no assertion about the coherent sum.

## Two quark triples in one frame

Use the central $M_Z$ Yukawa inputs and four CKM inputs of [Table S2, Arkani-Hamed et al.](https://arxiv.org/pdf/2607.27315v1#page=21), with the exactly unitary reconstruction in [texture.py](../porter-matrices/texture.py). Let $p,q$ be the up and down squared Yukawa singular values, each normalized to unit sum. For the proposed angles take

$$
 P(\delta)=\operatorname{sort}\left(\frac{z_j^4}{\sum z_i^4}\right),\qquad
 z_j=1+\sqrt2\cos(\delta+2\pi j/3),\quad
 a=P(2/27),\quad b=P(4/27).
$$

All these roots are positive. The fourth power converts the desired mass roots to squared masses. Seek $U,D$ with $U^\dagger D=V_{\rm CKM}$ and $|U|^2 p=a,\ |D|^2 q=b$, with entrywise squared moduli. Neither angle has been inferred from the current data. They are hypotheses to test.

<!-- page -->

## Explicit construction

Set $D=R_{23}R_{12}\operatorname{diag}(1,z,w)$ with $|z|=|w|=1$ and the real rotations having positive upper off-diagonal entries. This **example** takes $D_{1b}=0$. Put $U=DV^\dagger$. Choose

$$
 f=\sin^2\theta_{12}=\frac{b_1-q_d}{q_s-q_d},\quad
 c=f q_d+(1-f)q_s,\quad
 \sin^2\theta_{23}=\frac{b_2-c}{q_b-c}.
$$

The two squared sines are 0.01517124 and 0.00127375. The down diagonal is fixed. With $H=V^\dagger\operatorname{diag}(p)V$, the first diagonal entry of $DHD^\dagger$ is $u+2\operatorname{Re}(z v)$ with $u=(1-f)H_{11}+fH_{22}$ and $v=\sqrt{f(1-f)}H_{21}$. Solve this cosine for $a_1$. With either solution the second row has form $x+w y$. Its diagonal is $xHx^\dagger+yHy^\dagger+2\operatorname{Re}(w yHx^\dagger)$. Solve again for $a_2$. Trace fixes the third row. Both cosine arguments are interior at the benchmark, giving four solutions in this construction. Input perturbations small enough to preserve these strict inequalities also have solutions.

| $\arg z$ | $\arg w$ | $\lvert D_{1d}D_{1s}\rvert$ | $\lvert U_{1u}U_{1c}\rvert$ |
|---:|---:|---:|---:|
| 1.39568 | 2.00841 or 0.70262 | 0.12223 | 0.22788 |
| −0.56708 | 0.08819 or −1.21723 | 0.12223 | 0.13673 |

## An unavoidable transition

Drop the zero in $D$ and the up target. For the row carrying $b_1$ alone,

$$
 |D_{1s}|^2+R|D_{1b}|^2=f,\qquad R=(q_b-q_d)/(q_s-q_d).
$$

Using $U=DV^\dagger$ and Cauchy–Schwarz, for any up label $i$,

$$
 |U_{1i}|\ge\sqrt{1-f}|V_{id}|-\sqrt{f(|V_{is}|^2+|V_{ib}|^2/R)}.
$$

Here $R=2844.68$. The two lower bounds for $u,c$ give **$|U_{1u}^*U_{1c}|>0.09712$**. This is the magnitude of the off-diagonal matrix element of the unit-normalized rank-one family current. It survives row relabelling. A decay rate would also require a mediator, coupling strength, running and possible interference with other currents. Degenerate exchange can cancel the effect. The bound is specific to the inclusive definition, a common left-handed frame and the stated inputs.

[Reproduce with Python, NumPy and SciPy](currents.py) · [PDF](porter-currents.pdf). The calculation checks both triples, unitarity, phase ambiguities and the current bound. No claim is made that the assumed family projectors have been observed.
