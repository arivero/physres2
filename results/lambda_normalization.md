# Lambda Normalization and the Higgs Mass in Seiberg-Confined SQCD

## Part (a): Dimensions of lambda_0

The superpotential has dimension [W] = mass^3. The term in question is:

    W superset lambda_0 X H_u . H_d

We know:
- [X] = mass^{-3} (Lagrange multiplier enforcing a dimension-6 constraint)
- [H_u . H_d] = mass^2 (product of two canonical scalars)

Therefore:

    [lambda_0] = [W] / ([X][H_u . H_d]) = mass^3 / (mass^{-3} . mass^2) = mass^4

Writing lambda_0 = lambda_hat . Lambda^n with [lambda_hat] = mass^0:

    **n = 4, so lambda_0 = lambda_hat . Lambda^4**

This makes physical sense: the coupling carries four powers of the confinement scale because X is a highly composite operator (dimension -3), and the coupling must compensate to make the superpotential dimension 3.


## Part (b): Canonical field X_c

We want X_c = X . Lambda^p with [X_c] = mass (canonical scalar dimension).

Since [X] = mass^{-3}:

    [X_c] = [X] . [Lambda^p] = mass^{-3} . mass^p = mass^{p-3}

Setting this equal to mass^1:

    **p = 4, so X_c = X . Lambda^4**

Equivalently, X = X_c / Lambda^4. Substituting into the superpotential:

    W = sum_i m_i M^i_i + (X_c / Lambda^4)(det M - BB_tilde - Lambda^6) + lambda_0 (X_c / Lambda^4) H_u . H_d + m_B BB_tilde

The constraint term becomes:

    (X_c / Lambda^4)(det M - BB_tilde - Lambda^6)

And the Higgs coupling term becomes:

    lambda_0 / Lambda^4 . X_c H_u . H_d = (lambda_hat . Lambda^4 / Lambda^4) X_c H_u . H_d = lambda_hat . X_c H_u . H_d

**The coupling of the canonical singlet X_c to H_u H_d is simply lambda_hat (dimensionless).**


## Part (c): The NMSSM Higgs mass

In the NMSSM, the superpotential contains:

    W superset lambda_NMSSM S H_u . H_d

where S is a canonical singlet ([S] = mass) and lambda_NMSSM is dimensionless.

From Part (b), when we identify S = X_c, the superpotential term is:

    lambda_hat . X_c H_u . H_d

Comparing directly:

    **lambda_NMSSM = lambda_hat = lambda_0 / Lambda^4**

## Part (d). Size of the discrepancy

With $v=246220$ MeV and $\tan\beta=1$ the tree relation used in the
[Higgs calculation](higgs_potential.md) is $m_h^2=\lambda_S^2v^2/2$.
Thus $m_h=125400$ MeV requires $\lambda_S\simeq0.72$.
The [positive diagonal branch](combined_vacuum.md) instead requires
$\hat\lambda<2\Lambda^2/v^2=2.97\times10^{-6}$ for a positive coupling
and the stated sign of the Higgs product. Identifying the two needs a
factor $2.4\times10^5$. The [manuscript corrections](https://github.com/arivero/physres2/issues/34#issuecomment-8268326596)
use the same Higgs normalization.

### Independent check from the effective μ term

On the unshifted branch $C=\Lambda^2(m_um_dm_s)^{1/3}$,
$X_0=-C/\Lambda^6$ and
$$
 X_c=\Lambda^4 X_0=-C/\Lambda^2=-(m_um_dm_s)^{1/3}=-9.803305\ {\rm MeV}.
$$
With $\Lambda=300$ MeV the linear term in $W$ is $-90000 X_c$ in
MeV units. Coupling this value to the Higgs with strength 0.72
would give $\mu_{\rm eff}=-7.058379$ MeV, about four orders of
magnitude below 100 GeV. This [size check](mu_term_analysis.py)
does not assume that the unshifted point solves the coupled system.

Possible changes are a very large coupling, a separate source of $\mu$,
an independent singlet or a different SQCD phase. Even allowing the
hypothetical $|F_{X_c}|=\lambda v^2/2=2.18\times10^{10}$ MeV$^2$ as
the sole source in a Giudice–Masiero estimate, $|\mu|=\kappa|F_{X_c}|/M$
at $M=1.22\times10^{22}$ MeV requires $\kappa\simeq5.6\times10^{16}$
for 100 GeV. The multiplier has no such independent auxiliary source.

## Part (e). Alternatives

### Option 1: X is not the NMSSM singlet

Use $W_S=\lambda_S S H_u\cdot H_d+\kappa S^3/3$ and keep the
constraint multiplier separate. Then $\mu=\lambda_S\langle S\rangle$
depends on the singlet potential. With canonical kinetic terms the
March count introduces $\lambda_S,\kappa,m_S^2,A_\lambda,A_\kappa$
and removes $\lambda_0$, a net four in that bookkeeping. Fixing
$\lambda_S$ from the Higgs mass uses a measured input.

### Option 2: X acquires a kinetic term

Radiative corrections or Kahler potential terms (e.g., K superset c X^dagger X with a coefficient determined by strong dynamics) could give X a propagating degree of freedom. If the kinetic normalization is Z_X, the physical canonical field is X_c = sqrt(Z_X) . X, and the effective coupling becomes:

    lambda_eff = lambda_0 / sqrt(Z_X)

For $K=Z_X|X|^2$ write $Z_X=\Lambda^8 z_X$. Then
$\lambda_{\rm eff}=\hat\lambda/\sqrt{z_X}$. Natural $z_X$ of order
one reproduces the same problem. At fixed small $\hat\lambda$,
enhancement would require **small** $z_X$. The [earlier estimate](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r15.md#L180-L190)
of $1.2\times10^4$ from $(408471/300)^2/(16\pi^2)$ mixed a meson
of dimension two with a scale of dimension one. It gives no reliable
wavefunction factor. Promoting the multiplier to a field also changes
the constraint, as in Part (f).

### Option 3: Higgs mass from radiative corrections (MSSM-like)

In the MSSM without any singlet coupling, the Higgs mass at tree level at tan beta = 1 is:

    m_h^{tree} = m_Z |cos(2 beta)| = 0

The full 125 GeV must come from radiative corrections, primarily the top-stop loop:

    Delta m_h^2 ~ (3 y_t^4 v^2) / (8 pi^2) ln(m_stop^2 / m_t^2)

A stop-mass inference requires consistent Yukawa conventions and
running. The leading log alone supplies no precise threshold here.
In this option the Higgs mass is independent of the confined sector.

### Summary

The conflict is genuine and severe. The most economic resolution is **Option 1**: X is not the NMSSM singlet. The Seiberg-confined sector and the electroweak Higgs sector require separate singlets operating at vastly different scales (Lambda ~ 300 MeV versus v ~ 246 GeV). Attempting to unify them into a single field creates an irreconcilable tension of five orders of magnitude.


## Part (f): F-term with and without kinetic term

### Case 1: X has no kinetic term (Lagrange multiplier)

The equation of motion for X (varying the action with respect to X) gives:

    dW/dX = det M - BB_tilde - Lambda^6 + lambda_0 H_u . H_d = 0

This is an algebraic constraint, not a dynamical equation. It enforces:

    det M = Lambda^6 + BB_tilde - lambda_0 H_u . H_d

Now, F_X is defined as:

    F_X^* = -dW/dX

But since X has no kinetic term, the scalar potential does not contain |F_X|^2. The standard formula V = sum |F_i|^2 sums only over fields with kinetic terms. Since X is not dynamical:

    **F_X does not contribute to the potential. The constraint is enforced exactly, and there is no F_X^2 energy cost.**

More precisely: for a non-dynamical field, the "F-term" is not an independent degree of freedom. The equation dW/dX = 0 is a constraint, not an energy contribution. We can say F_X = 0 in the sense that the constraint ensures dW/dX = 0.

If lambda_0 = 0 (or is negligible), the constraint reduces to:

    det M = Lambda^6 + BB_tilde

At $B=\tilde B=0$ the diagonal F-flat solution is $M_i=C/m_i$.
Only the equal-mass case has all three entries equal to $\Lambda^2$
on the positive branch.

If lambda_0 != 0, the constraint becomes det M = Lambda^6 - lambda_0 <H_u . H_d> (setting B = 0). With <H_u . H_d> = v^2/2, this shifts the meson VEVs. For the meson VEVs to remain positive, we need:

    lambda_0 v^2/2 < Lambda^6, i.e., lambda_hat < 2 Lambda^2 / v^2 ~ 3 x 10^{-6}

which is precisely the bound stated in the problem.

### Case 2. A propagating field with kinetic coefficient $Z_X$

The contribution for a dynamical $X$ is $|W_X|^2/Z_X$ in the
diagonal metric convention. At $B=\tilde B=0$,
$$
 W_X=\det M-\Lambda^6+\lambda_0 v^2/2.
$$
This expression tests a proposed background. With $\hat\lambda=0.72$
the shift exceeds $\Lambda^6$ by the factor in Part (d). Whether the
full system has a different stationary point requires the other field
equations. Evaluating $W_X$ on an unshifted background cannot establish
spontaneous breaking.
