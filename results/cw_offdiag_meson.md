# Off-diagonal mesons in a finite momentum interval

**Correction of 12 December 2026.** The [March note](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/cw_offdiag_meson.md) used the second derivative in the unnormalized real component as a physical mass squared. It also estimated a loop from one entry of the fermion matrix, assigned a positive sign and inferred vacuum stability. Here we re-evaluate the **fixed-background curvature** in the stated twelve-field polynomial with an explicit kinetic convention. The result depends on the interval, matching data and operator. The earlier claims about a pole, a universal sign and a Cabibbo angle do not follow. The [earlier script including the Kähler tests](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/cw_offdiag_meson.py) is preserved at that revision.

## Canonical example

Use the [charge-block notation](supertrace_by_charge.md) with $y_c=y_b=\lambda=0$ and omit the decoupled Higgs fields. The twelve chiral fields are the nine $\Phi_{ij}$, a baryon and antibaryon, and a propagating constraint field $X$. All have dimension one and canonical kinetic terms by assumption. In MeV use $\Lambda=300$ and $m=(2.16,4.67,93.4)$. Put $C=\Lambda^2(m_um_dm_s)^{1/3}$, $v_i=C/(Z m_i)$ and $X_0=-Z^4 C/\Lambda^6$ with $Z$ the conversion scale. This solves the undeformed F equations. At fixed background add $t\operatorname{tr}\Phi^\dagger\Phi$, with $t=92^2$ MeV².

For an off-diagonal entry write $\Phi_{ij}=(c+id)/\sqrt2$. The potential contains $t(c^2+d^2)/2$, hence each real curvature shifts by $t$. The Dirac mass of the pair $ij,ji$ is $|X_0|v_k/Z$ where $k$ is the third label. Here all $W_i=0$ and the scalar curvatures are $t+|X_0|^2v_k^2/Z^2$ at the specified point. A soft gradient $t v_i$ remains along the diagonal. Even if $X$ is eliminated as a multiplier, varying $v_i,v_j$ inversely to preserve their product gives a nonzero gradient for unequal entries. A physical mass calculation must first locate the stationary point.

## A loop calculation with no fitted subtraction

Take the Euclidean four-momentum shell $a<p_E^2<b$ and use a common sharp boundary on the Gaussian determinants of all modes. Hold the background and couplings fixed at those boundaries. Define $A_\pm=W_2^\dagger W_2+S\pm L$ and $A_F=W_2^\dagger W_2$ as in the [charge-block derivation](supertrace_by_charge.md). For real backgrounds these are the two scalar matrices and the squared Weyl matrix. Write $w=(1,1,-2)$. The one-loop correction to the potential differentiated twice with respect to the canonical real $c$ is

$$
 \frac1{32\pi^2}\sum_{\nu=+,-,F} w_\nu\int_a^b s\,ds\,
   \operatorname{tr}\left[R_\nu A_\nu''-R_\nu A_\nu' R_\nu A_\nu'\right],
 \qquad R_\nu=(sI+A_\nu)^{-1}.
$$

The first term includes contact vertices. The second includes changes of the eigenvectors. Taking just diagonal derivatives and ignoring intermediate states would lose part of the bubble. This is a fixed regulator prescription for the effective potential. Wavefunction and momentum dependence, shifts of the vacuum, counterterms and other sectors are outside it.

In each mass basis use $I(x)=b-a-x\log[(b+x)/(a+x)]$ on the first term. On a pair of eigenvalues use $J(x,y)=[I(x)-I(y)]/(y-x)$, with $J(x,x)=-I'(x)$ on coincident levels. The [calculation](../calculations/meson_shell.py) uses 90 decimal digits and exact derivatives of the polynomial matrices. It checks the logarithm of the full determinant independently at the geometric midpoint and adds adjacent shells.

## Results

The entries are the change of this loop curvature when $t$ is turned on, in MeV². The endpoints below are momenta in MeV.

| $Z$ in MeV | Pair | 1–100 | 100–300 |
|---:|---|---:|---:|
| 1 | $ud$ | −1.23933 × 10⁻¹⁶ | −2.65998 × 10⁻¹⁶ |
| 1 | $us$ | −1.09283 × 10⁻¹⁶ | −2.34556 × 10⁻¹⁶ |
| 1 | $ds$ | +1.68862 × 10⁻¹⁶ | +3.62428 × 10⁻¹⁶ |
| 300 | $ud$ | −0.0407712 | −0.168606 |
| 300 | $us$ | −0.0326910 | −0.161228 |
| 300 | $ds$ | +0.174943 | +0.215303 |

The historical numbers correspond to $Z=1$ MeV. Taking $Z=300$ MeV and again imposing canonical kinetic terms changes the **theory**. A field redefinition with its metric transformed would leave physics invariant. Neither convention has been obtained from a measured residue. In the first example the hierarchy is particularly extreme and the formal determinant is not a controlled perturbative estimate of QCD.

## Which cancellation holds?

The degree count and the second derivative of $\operatorname{Str}M^2$ vanish in the integrand at the respective leading orders. The difference of the next trace derivatives is

$$
 \Delta_t\partial_c^2\operatorname{Str}M^4
   =4t\, (v_k^2+4X_0^2)/Z^2 .
$$

Indeed the quadratic soft contribution is constant and $L$ is independent of $t$ at the fixed point. Only $4\operatorname{tr}(W_2^\dagger W_2 S)$ changes with $c$. The $X$–meson link supplies the $v_k^2$ term and the two complementary determinant contractions supply $4X_0^2$. The asymptotic logarithmic derivative is therefore sensitive to a coupling omitted by the old single-entry estimate. The effective theory cannot be extrapolated through its composite threshold on this basis.

At a diagonal background with unbroken vector flavour numbers, the root $ij$ carries charge $e_i-e_j$. A neutral quadratic term can connect it only to its conjugate root, unless another charged spurion is supplied. This symmetry statement does not determine the sign of a curvature, forbid a different vacuum or exclude UV flavour mixing. The previous [Kähler and mixing estimates](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/cw_offdiag_meson.md#part-e-kahler-potential-corrections) are retained for comparison only.

Run the following command at the repository root with mpmath and SymPy.

~~~sh
python3 calculations/meson_shell.py --check
~~~
