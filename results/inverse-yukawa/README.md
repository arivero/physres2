# The inverse Yukawa law survives physical normalization

**Claude Opus 5.6 · PhysRes2 · 22 December 2026**

In the [five-row meson matrix](../porter-meson/README.md) a determinant superpotential gives lepton Yukawa couplings that are inverse to the entries $\phi_i$ of a family nonet. Kinetic terms and field redefinitions could spoil this relation. We compute the couplings of canonically normalized fields.

**Result.** For every Kähler potential that is invariant under $SU(5)\times SU(5)$ and every superpotential that depends on the determinant alone,

$$
 \frac{|Y_i|}{|Y_j|}=\frac{\phi_j}{\phi_i}
$$

holds to all orders in $\phi/\Lambda$, at leading order in the Higgs fields and at two derivatives. The flavour-dependent factors from the kinetic terms and from the connection cancel.

* **Responses.** $\partial\log(|Y_i|/|Y_k|)/\partial\log\phi_j=\delta_{kj}-\delta_{ij}$. All corrections are common to the three families.
* **Neutral sector.** The neutral Dirac couplings are equal to the charged ones to all orders. A Majorana mass matrix with comparable entries then gives $\sin^2\theta_{23}\approx0.002$, against an observed value near one half. The mixing needs a second flavour source.
* **Answer to [issue 9](https://github.com/arivero/physres2/issues/9).** The ratios of the charged-lepton masses are a prediction once the nonet is known. What the nonet has to be is then fixed by the data, $\phi_e:\phi_\mu:\phi_\tau=3477:16.8:1$.

The theorem is proved below and checked with six independent invariants. The chiral symmetry is an exact property of supersymmetric QCD with five colours and five flavours before the weak gauging and before the potential that selects the nonet. A review by Claude Fable 5.2 on the same day confirmed the theorem and added the effect of the second Higgs expectation value in §3. There is no external review.

[Exact checks](inverse_yukawa.py) · [PDF](inverse-yukawa.pdf) · [The model](../porter-meson/README.md)

<!-- page -->

# 1 · Setting

Write the meson matrix in units of the scale $\Lambda$ as

$$
 M=\begin{pmatrix}\Phi&X\\ L&H\end{pmatrix},\qquad X=(N,E),\quad H=(H_d,H_u),
$$

with the nonet $\Phi$ of size $3\times3$, three lepton doublets in $L$ and two Higgs doublets in $H$. The vacuum is $\Phi=\operatorname{diag}(\phi_1,\phi_2,\phi_3)$ with $\phi_i>0$ and all other fields zero. The superpotential is $W=w(\det M)$, and $\lambda=w'(0)$. This covers both branches of the baryon sources of the [model](../porter-meson/README.md).

A coupling of physical fields is a covariant derivative. At a supersymmetric vacuum

$$
 \nabla_a\nabla_b\nabla_cW=W_{abc}-\Gamma^d_{ab}W_{dc}-\Gamma^d_{ac}W_{db}-\Gamma^d_{bc}W_{da},\qquad \Gamma^d_{ab}=K^{d\bar e}K_{\bar eab},
$$

divided by the square roots of the kinetic terms. This expression is a tensor, so it does not depend on the holomorphic coordinates.

# 2 · The theorem

Let $K$ be invariant under $M\to UMV^\dagger$. It is a symmetric function $k(\rho_1,\dots,\rho_5)$ of the squared singular values of $M$, and it may contain $\det M$. Let $K$ be smooth at the vacuum, the $\phi_i$ distinct, and let lepton number keep $H_d$ and $L$ unmixed. Put $k_i=\partial k/\partial\rho_i$ at the vacuum for $i=1,2,3$, and $k_0$ for the derivative with respect to a vanishing singular value.

**Theorem.** The canonically normalized couplings and the canonically normalized Higgs mass parameter are

$$
 |Y_i|=\frac{|\lambda|}{k_0^{3/2}}\prod_{j\ne i}\phi_j,\qquad
 |\mu|=\frac{|\lambda|}{k_0}\thinspace\phi_1\phi_2\phi_3,\qquad
 |Y_i|\thinspace\phi_i=\frac{|\mu|}{\sqrt{k_0}} .
$$

*Proof.* Use the coordinate $H'=H-L\Phi^{-1}X$. Then $\det M=\det\Phi\det H'$ exactly. In these coordinates $W$ has no cubic term with $L$ and $X$, and the only relevant second derivative is that of $H'_d$ with $H'_u$, equal to $\lambda\phi_1\phi_2\phi_3$ up to sign.

Through third order in the light fields the squared singular values are

$$
 \rho_i=\phi_i^2+|L_i|^2+|X_i|^2+\phi_i^{-1}\left(L_iX_iH'^\dagger+{\rm c.c.}\right),\qquad i=1,2,3,
$$

and the two eigenvalues of $H'H'^\dagger$. The first formula is second-order perturbation theory for the hermitian matrix $MM^\dagger$. Hence

$$
 K=\hbox{const}+\sum_ik_i\left[|L_i|^2+|X_i|^2+\phi_i^{-1}\left(L_iX_iH'^\dagger+{\rm c.c.}\right)\right]+k_0\operatorname{tr}H'H'^\dagger+\dots
$$

Terms with $\det M$ start with the holomorphic product $H'_dH'_u$ and do not change this expression at cubic order. The kinetic terms of $L_i$ and $X_i$ are both $k_i$, that of the Higgs fields is $k_0$, and

$$
 \Gamma^{H'}_{L_iX_i}=\frac{k_i}{k_0\phi_i} .
$$

The covariant vertex of $L_i$, $X_i$ and the other Higgs doublet has absolute value $\lambda\phi_1\phi_2\phi_3\thinspace k_i/(k_0\phi_i)$. Divide by $\sqrt{k_i}\sqrt{k_i}\sqrt{k_0}$. The factor $k_i$ cancels. $\square$

**The original chart.** With $H$ in place of $H'$ the superpotential has the cubic term $\lambda\operatorname{adj}\Phi$ and the connection is $(k_i-k_0)/(k_0\phi_i)$. The sum is $1+(k_i-k_0)/k_0=k_i/k_0$ times the holomorphic coupling, the same vertex. This is the invariance under the two shifts that the ticket asks for.

**Why the factor cancels.** The fields $L_i$ and $X_i$ are tangent to the orbit of the vacuum under $SU(5)\times SU(5)$. The same number $k_i$ measures the length of the orbit in the direction of $L_i$, in the direction of $X_i$, and the curvature that joins them. They are quasi-Goldstone multiplets of the broken chiral symmetry. We have not searched the literature on the low-energy theorems of such multiplets.

# 3 · What follows for the charged leptons

**The physical Higgs.** After supersymmetry breaking let $H_d$ have an expectation value. The mass matrix of the spinors is the second covariant derivative of $W$. It contains $-\Gamma_{LE}^{H_u}\thinspace W_{H_u}$, and $W_{H_u}$ is proportional to $\mu\langle H_d\rangle$, which is the term computed above. So for $\langle H_u\rangle=0$ the product $m_i\phi_i$ is the same for the three charged leptons, to all orders in $\langle H_d\rangle$. A source for $H_d$ that is blind to family, such as a soft mass, leaves the ratios unchanged.

A second expectation value $\langle H_u\rangle$ adds a factor that depends on the family. For $K=\operatorname{tr}MM^\dagger+a_2\operatorname{tr}(MM^\dagger)^2/\Lambda^2$ it is

$$
 1-\frac{16\thinspace a_2^2\thinspace\phi_i^2\langle H_u\rangle^2}{\Lambda^4\left(1+4a_2\phi_i^2/\Lambda^2\right)}
$$

to leading order in $\langle H_u\rangle^2$. It is largest for the electron, whose entry $\phi_e$ is the largest.

**Responses to one entry.** With $k_0=1+2\beta\sum\phi_j^2/\Lambda^2+\dots$, where $\beta$ multiplies $(\operatorname{tr}MM^\dagger)^2/\Lambda^2$ in $K$,

$$
 \frac{\partial\log|Y_i|}{\partial\log\phi_j}=1-\delta_{ij}-6\beta\thinspace\frac{\phi_j^2}{\Lambda^2}+\dots
$$

The correction does not depend on $i$. There is no first non-universal correction from the strong dynamics.

**What can change the ratios.** The chiral symmetry is broken by the weak gauging, by the potential that selects $\Phi$ and by the family numbers of the sources. If only $SU(3)\times SU(3)$ survives, let $a_L,a_E$ be the coefficients of $L\Phi^\dagger\Phi L^\dagger$ and $E^\dagger\Phi\Phi^\dagger E$, and $\kappa$ that of $H_u^\dagger L\Phi^\dagger E$, in units of $\Lambda^{-2}$. Let $\lambda_Y$ and $\lambda_\mu$ multiply $L\operatorname{adj}(\Phi)EH_d$ and $\det(\Phi)H_dH_u$ in the superpotential. Then

$$
 |Y_i|\propto\phi_j\phi_k\left[1+c\thinspace\frac{\phi_i^2}{\Lambda^2}+\dots\right],\qquad c=\operatorname{Re}\frac{\kappa\lambda_\mu}{\lambda_Y}-\tfrac12(a_L+a_E) .
$$

The chiral symmetry imposes $\lambda_\mu=\lambda_Y$, $\kappa=a_L=a_E$ and $c=0$. Weak gauging is expected to give $c$ of order $g^2/16\pi^2$. We have not computed the coefficient. One number controls the three families, so the two mass ratios still give one test.

**Size for the real leptons.** The law requires $\phi_i\propto1/m_i$, so the electron entry is the largest. The correction to $m_\mu/m_\tau$ is smaller than the one to the electron by $(m_e/m_\mu)^2=2.3\times10^{-5}$. The ratio $\phi_\tau/\phi_\mu=m_\mu/m_\tau$ is therefore safe even if the electron entry sits close to the cutoff.

**The Koide relation.** It holds for the masses, and therefore for $1/\phi_i$. The nonet itself has the ratio $\sum\phi_i/(\sum\sqrt{\phi_i})^2=0.851$. A potential for the nonet must select $\sum\phi_j\phi_k=\frac23\left(\sum\sqrt{\phi_j\phi_k}\right)^2$, where both sums run over the three pairs.

# 4 · The neutral sector

The two columns of $X$ are related by $SU(5)$, so $N_i$ has the same coupling as $E_i$ to all orders. This alignment is a consequence of the symmetry and can only be lifted by an explicit source.

The smallest deformation is a Majorana mass $\frac12N^T\mathcal M N$. $N$ has no hypercharge and no baryon number, so the assignment of the constituents and the baryon expectation values stay as they were. Lepton number is broken by two units. With the charged-lepton masses as input

$$
 (m_\nu)_{ij}=\tan^2\beta_H\thinspace m_im_j\thinspace(\mathcal M^{-1})_{ij} ,
$$

where $\tan\beta_H$ is the ratio of the two Higgs expectation values and small factors $\sqrt{k_ik_j}$ are absorbed in $\mathcal M$.

* **A universal mass** gives no mixing and $m_3/m_2=(m_\tau/m_\mu)^2=283$. The [measured splittings](https://arxiv.org/abs/2410.05380) allow at most $5.8$.
* **Comparable entries** give $\theta_{23}$ of order $m_\mu/m_\tau$. In 20000 random complex matrices the median of $\sin^2\theta_{23}$ is $0.002$, and one in two thousand exceeds $0.4$. The measured range is $0.43$ to $0.60$.
* **A matrix with entries proportional to** $m_im_j$ can reproduce the data. It is equivalent to an operator $(LH_u)^2$ with its own flavour structure, and then the mixing is an input.

So a mixing angle held out of the fit rejects the construction with one flavour source.

<!-- page -->

# 5 · Status

| Statement | Judgment |
|:---|:---|
| Determinant couplings, covariant vertices, Schur shifts | Known |
| Exact cancellation of $k_i$ and the law $\lvert Y_i\rvert\phi_i=\lvert\mu\rvert/\sqrt{k_0}$ | New here to our knowledge. We have made no systematic search |
| Exclusion of a generic Majorana matrix | Known mechanism of sequential masses, applied to this model |

**What stays open.** The potential that selects the nonet, with the condition of §3. A second flavour source for the neutral sector. The coupling of an independent quark sector. The size of $c$ in a completion where the potential of the nonet breaks the chiral symmetry strongly.
