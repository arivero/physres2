# Can measured mesons cancel lepton loops?

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

Yes, in a precise one-loop sense. Take the four charged mesons $\pi,K,D,D_s$ as scalar poles and the muon and tau as Dirac fermions. A local Higgs response can cancel the field-dependent quadratic and logarithmic terms of their combined determinant using the measured masses. A strictly positive **finite** response remains. We construct the coupling, minimize the finite term over all complex rotations and give two ways to test the price of the cancellation.

## Main results

* At the usual supersymmetric coupling strengths, at least **19.79 percent of the squared scalar coupling** must be off diagonal. The least possible finite contribution to the derivative with respect to $H^\dagger H$ is **0.4843 MeV$^2$**. The two minima are attained at different mixing angles.
* A conventional photino would see at least 0.27489 units of muon weight in $D,D_s$ together. Their lifetimes allow less than $2.46\times10^{-9}$ of the photino weight below 1 GeV. This is a separate, on-shell test.
* A flavour-diagonal alternative can cancel both divergent coefficients if the scalar coupling eigenvalues are allowed to change. Its largest nonnegative coupling must exceed the tau benchmark by at least 32.2 percent.
* The same calculation works with six charged mesons and three leptons. This is a statement about loop coefficients. The [measured mass displacements](../mild-susy/README.md) still make the full six-state identification difficult.

No microscopic origin of these mixings is assumed. The calculation distinguishes the response of the **whole** lepton sector from cancellation separately for each family. It tests a source in a local theory of poles. Compositeness can redistribute the source into a continuum, derivative vertices and contact terms. It must do so consistently in both the current and the effective potential.

[Input data](../cancellations/charged.tsv) · [Calculation](response.py) · [Figure](shell_plot.py) · [Previous cancellation review](../cancellations/README.md)


<!-- page -->

# 1 · What is actually being cancelled?

Use a real neutral Higgs background with $u=2H^\dagger H/v^2=(1+h/v)^2$. Work near $u=1$ in the broken phase. Let $S=\operatorname{diag}(x_i)$ contain one squared mass per charged complex scalar and $D$ one squared mass per lepton chirality. Each Dirac mass therefore occurs twice in $D$. Take
$$
 K_B(u)=S+(u-1)G,\qquad K_F(u)=uD .
$$
$G$ is Hermitian and has dimension two. The physical trilinear in the local model is $2G/v$. First take $G=U D U^\dagger$ for an arbitrary unitary $U$. This fixes the coupling spectrum to that of a supersymmetric Yukawa source. The pole positions and couplings are now distinct data.

Up to an overall convention for field-independent terms, the determinant of these fields is
$$
 V_1(u)=\frac{1}{16\pi^2}\int_0^{\Lambda^2}s\,ds\,
 \left[\operatorname{tr}\log(s+K_B)-\operatorname{tr}\log(s+K_F)\right] .
$$
Here $s=p_E^2$. The equal dimensions cancel the leading field-independent count. The field-dependent quadratic term cancels iff $\operatorname{tr}G=\operatorname{tr}D$. The field-dependent logarithm cancels iff
$$
 \operatorname{tr}G^2=\operatorname{tr}D^2,\qquad
 \operatorname{tr}(SG)=\operatorname{tr}G^2.
$$
This follows by expanding the traces of $K_B^2,K_F^2$ as polynomials in $u$. The first two trace equalities are automatic for the chosen unitary orbit. The remaining one is a single weighted mass sum. No cancellation of the cosmological constant is asserted.

## Two useful controls

If $S=G$, every momentum cancels in the whole potential. If $S=G+b^2 I$ only the field-dependent quadratic term cancels and the residual logarithm is proportional to $b^2\operatorname{tr}G$. The [explicit superfield construction](../chiral-pairs/README.md) realizes this second pattern with a common soft insertion. The following question is whether one can also remove the logarithm when the poles are the measured mesons.


<!-- page -->

# 2 · Allow a composite spectral distribution

Consider one elementary Dirac mass squared $d$ and two normalized scalar responses, averaged into a nonnegative spectral measure $\rho$ of unit total weight. This describes, for example, mixing of two canonical source directions with a tower. It assumes the source insertion is a positive, momentum-independent quadratic form in a complete mass basis. Take finite first and logarithmic moments. The two divergent coefficients in the first derivative cancel if
$$
 \int d\rho(t)=1,\qquad \int t\,d\rho(t)=d.
$$
Expanding the resolvent about $d$ with exact remainder then gives
$$
 \int\frac{d\rho(t)}{s+t}-\frac{1}{s+d}
 =\frac{1}{(s+d)^2}\int\frac{(t-d)^2}{s+t}\,d\rho(t)\ge0 .
$$
Integrating against $s\,ds$ gives $\int t\log(t/d)\,d\rho(t)$ for $d>0$. This is strictly positive unless the response is supported at $d$. Exact momentum-by-momentum cancellation is more restrictive than two moment conditions.

## How mildness helps

If $\sqrt t$ stays within $\rho_m<\sqrt d$ of $\sqrt d$, then
$$
 0\le \int t\log(t/d)\,d\rho
 \le \frac{{\rm Var}(t)}{d}\le4\rho_m^2 .
$$
The first upper bound uses $\log z\le z-1$. The last uses the variance bound by a quarter of the squared interval length. Thus a matched, narrow distribution can retain a small finite threshold even with a composite scalar.

There is an immediate problem with individual lepton cancellation. Every charged meson in the proposed list is heavier than both $e$ and $\mu$. No normalized positive measure on these poles can have either required mean. The same applies to the tau if it is restricted to $D,D_s$. One can instead let the full multiplet carry the source. Related form-factor sum rules are familiar in [composite Higgs models, §3](https://arxiv.org/abs/1205.0770), with different kernels. A general composite vertex need not satisfy the positivity assumption used here.

<!-- page -->

# 3 · An explicit collective solution

Use [PDG 2026](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) charged masses as fixed inputs, ignoring widths in the loop. The four rows are ordered $\pi,K,D,D_s$. Set $a=m_\mu^2,\ b=m_\tau^2$ and $D=\operatorname{diag}(a,a,b,b)$. If $w_i=G_{ii}$ the last condition of §1 is
$$
 x\cdot w=2(a^2+b^2).
$$
Start with $w=(a,a,b,b)$. The excess is 3.33405 GeV$^4$. Rotating only the $K,D_s$ directions reduces the weighted sum by $(b-a)(x_4-x_2)\sin^2\theta$. Thus
$$
 \sin^2\theta=0.2918645069,\qquad
 w=(0.011164,\ 0.929462,\ 3.157480,\ 2.239182)\ {\rm GeV}^2 .
$$
The only off-diagonal entries are the conjugate pair of magnitude $(b-a)\sin\theta\cos\theta$. This realizes the cancellation. No permutation alone works.

## What remains at each momentum?

At the vacuum the integrand before $s\,ds$ is
$$
 B(s)=\sum_i\frac{w_i}{s+x_i}-\sum_i\frac{d_i}{s+d_i},
 \qquad d_i=D_{ii}.
$$
With both moments matched,
$$
 \boxed{\frac{\partial V_1}{\partial (H^\dagger H)}=
 \frac{\sum w_i x_i\log(x_i/\mu^2)-\sum d_i^2\log(d_i/\mu^2)}
 {8\pi^2 v^2}.}
$$
This is scale independent within the specified integral. We use $v=246.220$ GeV from [the Fermi normalization](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-standard-model.pdf#page=18). It is a response of the potential. The physical Higgs mass also requires the vacuum, kinetic terms, counterterms and a momentum-dependent self-energy.

For four poles the example minimizes $B(s)$ at **every** $s>0$. Section 4 proves the minimum. Positivity can also be checked by multiplying by the positive denominator $(s+a)(s+b)\prod_i(s+x_i)$. The four coefficients in ascending order are positive for every vertex of the permitted section. The script checks their signs with exact rational inputs.


<!-- page -->

# 4 · Why the minimum is sharp

The Schur–Horn theorem says that the possible diagonals of $U D U^\dagger$ are the convex hull of permutations of $d$. For four poles $a\le w_i\le b$ and $\sum w_i=2a+2b$. The additional equation cuts that hull by a plane.

Let $w^*$ be the solution of §3. Given any convex function $f$ of the squared mass, subtract the line through its values at $x_K,x_{D_s}$. This leaves the comparison of $w\cdot f$ and $w^*\cdot f$ unchanged because both moments agree. The remainder is nonnegative at the pion and nonpositive at $D$. The pion weight in $w^*$ is already at its minimum $a$ and the $D$ weight at its maximum $b$. This proves the claim for $1/(s+x)$ and $x\log x$ simultaneously.

## Add the electron and two bottom mesons

Order the rows $\pi,K,D,D_s,B,B_c$. Repeat the construction with $m_e^2$ in the two bottom rows. Only the $K,D_s$ angle changes, to $\sin^2\theta=0.29186604$. For $x\log x$ the same secant leaves larger positive remainders on $B,B_c$ than on the pion. Any decrease in the pion weight below $a$ requires at least that much increase in the sum of the two bottom weights. Indeed the smallest three weights in aggregate are bounded below by $a+2m_e^2$. The new example therefore minimizes the **integrated** response. We do not extend the pointwise claim to six poles.

## Two different objectives

The observable off-diagonal fraction of the local source norm is
$$
 {\cal F}=1-\frac{\sum w_i^2}{\operatorname{tr}D^2}.
$$
It is concave in the diagonal. Its minimum occurs at a vertex of the cut. Every such vertex lies on an edge of the original polytope. The script tests all crossing segments between permutations, which include those edges. For four entries it checks 5 crossings of 6 permutations. For six it checks 1800 crossings of 90. The extremizers each exchange only two entries, so a real two-plane rotation realizes them. This procedure covers complex rotations without scanning phases.


<!-- page -->

# 5 · The part that stays finite

| Charged poles | Smallest response, MeV$^2$ | Least off-diagonal fraction | Rotation for least fraction |
|:---|---:|---:|:---|
| Four | 0.484287 | 19.7915% | $\pi,D_s$ |
| Six | 0.484295 | 4.73895% | $K,B_c$ |

The six-pole extension is a coupling test with no bound on the mass deformation. It does not repair the [minimum displacement of 2.249 GeV](../mild-susy/README.md) for all six. In the four-pole example minimizing the off-diagonal fraction gives a larger response of 0.594991 MeV$^2$.

![Contribution accumulated up to the indicated Euclidean momentum, with the masses fixed.](response.png)

The contribution from momenta below 300 MeV in the first example is only 0.00200 MeV$^2$. By 2 GeV it is 0.2296 MeV$^2$. The extension to arbitrarily high momenta defines this local model. A physical hadronic calculation must explain how the source continues through this range.

With a pointlike trilinear up to the Higgs pole, the off-diagonal rate is approximately $\mathcal F\operatorname{tr}D^2/(4\pi m_h v^2)$, neglecting the small final masses in phase space. For four states the minimum is about $4.14\times10^{-8}$ GeV. In ordinary QCD with only flavour-diagonal scalar sources, the mesons carry different conserved quark flavours. This off-diagonal vertex requires a new interaction. A low-momentum coupling by itself does not predict an on-shell decay.

<!-- page -->

# 6 · The diagonal escape and its cost

Allow the composite source to have different eigenvalues, while keeping $G=\operatorname{diag}(w_i)\ge0$. The exact conditions are
$$
 \sum w_i=\sum d_i,\qquad
 \sum w_i^2=\sum d_i^2,\qquad
 \sum x_i w_i=\sum d_i^2.
$$
At a trial upper limit $c$, intersect the box $0\le w_i\le c$ with the two linear equations. The greatest possible $\sum w_i^2$ occurs at a vertex. There at most two entries are not at an endpoint of the box. Enumerate these possibilities and raise $c$ to the first point where the maximum reaches $\sum d_i^2$. Below that value the target is impossible. At the reported value an explicit nonnegative vector attains it.

| Set | Smallest cap, GeV$^2$ | Ratio to $m_\tau^2$ |
|:---|---:|---:|
| Four | 4.174599 | 1.32213 |
| Six | 3.675159 | 1.16395 |

The four-pole example in row order is $(0.786621,0,4.174599,1.376068)$ GeV$^2$. It gives 0.5221 MeV$^2$ for the response. The coupling increase is a concrete price for keeping the vertex flavour diagonal. It is an adjusted model without a supersymmetric derivation of the new eigenvalues.

## Stability is a separate condition

If $G>0$ and $S-G\ge0$, vanishing $\operatorname{tr}[G(S-G)]$ forces $S=G$. Thus the nontrivial unitary examples have a negative scalar direction at zero Higgs background. This need not destabilize the physical minimum of the coupled potential. For a scalar vector $P$ take
$$
 {\cal V}=\frac{\lambda_H v^4}{4}(u-1)^2+
 P^\dagger[S+(u-1)G]P+\lambda_P(P^\dagger P)^2 .
$$
Completing the square proves the global minimum is at $u=1,P=0$ if $\lambda_H>0$ and $\lambda_P>\|G\|^2/(\lambda_H v^4)$. For the unitary example and $\lambda_H=m_h^2/(2v^2)$ this threshold is $2.11\times10^{-8}$ rounded up. This is a local-field potential with an added quartic. It need not preserve other supersymmetric relations or stability of the matching at higher orders.


<!-- page -->

# 7 · An independent current test

In the four-pole case let $p_i$ be the sum of the two muon projections. With the original coupling spectrum $w_i=b-(b-a)p_i$. The logarithmic cancellation fixes
$$
 \sum x_i p_i=\frac{b\sum x_i-2(a^2+b^2)}{b-a}.
$$
Since $\sum p_i=2$ and $0\le p_i\le1$, comparing with the two lightest states gives
$$
 p_D+p_{D_s}\ \ge\
 \frac{\sum x_i p_i-x_\pi-x_K}{x_{D_s}-x_\pi}
 =0.274887 .
$$
Equality is the rotation minimizing the off-diagonal fraction. If the photino vertex is tied to these directions, the [DualSM lifetime inequality](https://github.com/arivero/dualsm/blob/fa82db7410380d40f8a8030ed9496b2e9973aa4c/papers/COMPOSITE-PHOTINO.md) applies. For all neutral masses below 1 GeV either heavy row contributes at least $0.0028847$ GeV times its muon projection and the accessible photino weight. The sum of the two measured total widths is $1.950\times10^{-12}$ GeV. This gives the bound on page one. The required coupling normalization is a separate physical hypothesis.

## One more cancellation is algebraically possible

For the real examples, choose in each repeated eigenspace of $G$ the auxiliary charge matrix
$$
 J_i=\begin{pmatrix}0&-i\\ i&0\end{pmatrix}.
$$
Rotate it to the scalar basis by the same real orthogonal matrix as $G$. Then $J^2=1$, $[J,G]=0$ and $\operatorname{tr}[J(s+K_B)^{-1}]=0$ wherever defined, because a skew transpose contracts a symmetric matrix. This cancels the charge-linear tadpole at each momentum. $J$ records the two chiral signs after writing everything in one electric orientation. All these states have the same physical electric charge. An electroweak embedding must check the allowed mass mixings and any Higgs dependence of the off-diagonal soft terms anew.

Run `python3 response.py --check` with NumPy and SciPy. It verifies the extrema, constructs the matrices and compares direct radial integration with the finite formula. `python3 shell_plot.py` regenerates the figure. These results test one-loop coefficients. The origin of the composite source and a normalized supercharge remain open.
