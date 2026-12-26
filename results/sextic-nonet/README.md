# What protects the inverse Yukawa mass relation?

**26 December 2026 · [PhysRes2 #17](https://github.com/arivero/physres2/issues/17)** · [PDF](sextic-nonet.pdf) · [Symbolic checks](check.py)

The proposed sextic has a stable minimum on the positive branch. There are two obstructions to using a single canonical Hermitian nonet to protect the mass relation. The polynomial enforcing the relation through the shape equation is unbounded on the unrestricted field space. Also, even a symmetry preserving only the kinetic norm allows a competing sextic. Integrating out a scalar momentum shell generates a nonzero shift for every admissible shape. Its sign can be calculated.

A larger scalar sector can enforce the relation through a complex null vector. The unsolved step there is the coupling of that vector to the physical family matrix. The count of independent charged-lepton ratios depends on this coupling.

## 1. Scope and minimum

Use running mass parameters proportional to canonically normalized Yukawa couplings at a common matching scale $\mu_*$ in a mass-independent scheme, for definiteness $\overline{\rm DR}$ for the supersymmetric matching. Work at leading Higgs order and two derivatives as in [the inverse Yukawa calculation](../inverse-yukawa/README.md). No evolution to the pole masses is included. The separate scalar shell calculation below uses a Wilson cutoff.

Take $\Phi=Z^2/F$ on a positive Hermitian vacuum slice, $F>0$ a mass, $Z$ of dimension one. This requires an identification of the left and right flavour spaces and a choice of positive square root. A positive square root exists mathematically. Having that root as a field with canonical kinetic term and polynomial potential is an extra physical assumption. A bifundamental with independent left and right actions has no equivariant square under those two actions alone.

Set $s=e_1,u=e_2,v=e_3$ for the elementary symmetric polynomials of the three eigenvalues $z_i$. At zero matching correction $m_i\propto z_i^{-2}$ and
$$
 K=\frac{\sum m_i}{(\sum\sqrt{m_i})^2}=1-\frac{2sv}{u^2},\qquad
 K-\frac23=\frac{u^2-6sv}{3u^2}.
$$
At distinct eigenvalues the Jacobian to $s,u,v$ is the Vandermonde up to sign. A scalar polynomial of degree at most five is affine in $v$ at fixed $s,u$, so a stationary point in the interior cannot be an isolated minimum there. This is the three-root version of [the degree argument](../porter-potential/README.md#why-the-extra-fields-matter).

For $a,b>0$ write $\xi=18a/b$. The proposed potential has the exact decomposition
$$
\begin{aligned}
 V&=a u^3/3-6asuv+bv^2+V_0(s)\\
  &= b(v-3asu/b)^2
    +\frac a3(u-\xi s^2)^2(u+\xi s^2/2)
    +V_0(s)-a\xi^3s^6/6 .
\end{aligned}
$$
In the interior this fixes $u=\xi s^2,v=\xi^2s^3/6$. The determinant of the $(u,v)$ Hessian is $36a^2s^2$ and its first diagonal entry is $2au>0$. The radial Schur complement is the second derivative of $V_0(s)-a\xi^3s^6/6$, which must be positive at a stationary radius. For example take this difference to be $\lambda(s^2-s_0^2)^2$, $\lambda,s_0>0$. The minimum is global on the positive cone modulo conjugation. The normalized roots solve
$$
 x^3-x^2+\xi x-\xi^2/6=0,\qquad
 {\rm disc}=\xi^2(4-12\xi-9\xi^2)/12.
$$
All three are distinct and positive for $0<\xi<2(\sqrt2-1)/3$ since the cubic is strictly negative on the negative axis. Conjugation directions stay flat. Neither a coincident pair nor a zero eigenvalue lies in the coordinate patch used here.

## 2. Which interactions move the relation?

With the trace variable free, the independent real invariants are $s^i u^j v^k$ with $i+2j+3k\le6$. There are 23 including the constant. Define protection by the shape equation to mean that $\partial_u V$ vanishes on the whole surface $u^2=6sv$ in the distinct-positive patch. This criterion tests a relation as the scale and the unknown shape vary. It does not cover identities requiring an extra constraint on $s$.

**Classification.** Through degree six the full space preserving that equation is
$$
 A(u^3/3-6suv)+P(s,v),
 \quad P(s,v)=\sum_{i+3k\le6}p_{ik}s^i v^k.
$$
Indeed, the derivative has weighted degree at most four. The irreducible polynomial $u^2-6sv$ divides it by substitution on the open patch, so the quotient is constant. Integration gives the result. The kernel has dimension 13. The ten independent moving directions can be represented by $s^i u$ for $0\le i\le4$, $s^i u^2$ for $0\le i\le2$, $uv$ and $suv$. A specific direction can have zero response at an isolated shape.

For positive transverse curvature one needs $A>0$. Along $Z=\operatorname{diag}(t,-t,0)$ both $s$ and $v$ vanish and $u=-t^2$. The potential goes to minus infinity as $-At^6/3$. Thus a globally bounded polynomial on an unconstrained Hermitian nonet in this class cannot yield the desired stable interior shape. A physical domain constraint, additional fields or higher powers change this conclusion.

Even on the positive patch an ordinary linear symmetry preserving the canonical real kinetic metric allows $p_2=\operatorname{tr}Z^2=s^2-2u$ and $p_2^3$. For a small added potential $W$, stationarity gives the local response
$$
 \delta K_{\rm vac}=-\frac{\partial_u W}{3a u^2}
$$
evaluated at the old minimum with $s,v$ fixed **in the differentiation**. The first-order changes of $s,u,v$ are already included by differentiating $u^2-6sv$. A mass perturbation $\delta m^2 p_2/2$ gives $\delta m^2/(3a u^2)$. Even forbidding lower powers by dimension leaves the sextic $\epsilon p_2^3$ with response $2\epsilon p_2^2/(a u^2)$. Changing the inserted 6 to $6+\delta$ gives $K=1-2/(6+\delta)$ whenever the distinct stationary branch persists.

## 3. A scalar loop tests the coefficient

Let $\Delta_Z$ be the Cartesian Laplacian for $\operatorname{tr}(dZ)^2$ on all nine real components. For the canonical scalar model a thin high-momentum shell gives the leading local term $\eta\Delta_Z V$ by expanding $\tfrac12\operatorname{Tr}\log(p^2+V'')$. Here $\eta=\tfrac12\int_{\rm shell}d^4p/[(2\pi)^4p^2]>0$. Assume the shell lies below the effective cutoff and above the curvature masses. This power sensitivity depends on the regulator and the particle content. No universal beta function for supersymmetric matter is inferred.

At diagonal $Z$, one off-diagonal coordinate $h$ of unit norm changes $u$ by $-h^2/2$ and $v$ by $-z_k h^2/2$ for complementary index $k$. There are two such coordinates per pair. Including the three diagonal derivatives gives
$$
 \Delta_Z V=3V_0''+4as^2u+(2b-22a)u^2+(48a-8b)sv.
$$
Consequently
$$
 \left.\partial_u\Delta_Z V\right|_* = 4as^2(19-11\xi),\qquad
 \delta K_{\rm shell}=-\frac{4\eta(19-11\xi)}{3s^2\xi^2}.
$$
This shift is strictly negative for every allowed shape. It cannot be absorbed by renormalizing the radial function or the shape parameter $b$ alone. The result is local around the positive branch and assumes the written potential there. Stabilizing interactions and other fields would contribute their own Hessians.

## 4. Physical normalization

Section 3 of [the inverse Yukawa result](../inverse-yukawa/README.md) gives
$$
 m_i=\frac{M}{z_i^2}\left(1+c\frac{z_i^4}{F^2\Lambda^2}+\cdots\right),
 \quad c=\operatorname{Re}\frac{\kappa\lambda_\mu}{\lambda_Y}
            -\tfrac12(a_L+a_E).
$$
Here $M$ is common. Put $x_i=z_i/s$ and $d=c s^4/(F^2\Lambda^2)$. On the undeformed branch $\sum x_i^{-1}=6/\xi$, $\sum x_i^{-2}=24/\xi^2$, $\sum x_i^2=1-2\xi$ and $\sum x_i^3=1-3\xi+\xi^2/2$. Expanding both numerator and denominator gives
$$
 K_{\rm phys}-\frac23 =
 -\frac{\partial_u W}{3a u^2}
 + d\,\frac{\xi(-4+13\xi-4\xi^2)}{36}
 +O(W^2,dW,d^2).
$$
The first term includes the shell if $W=\eta\Delta_Z V$. The second is negative for positive $c$ over the whole branch. Corrections of order $W$ denote powers of a small perturbation parameter, away from degenerate extrema. The expansion requires small fractional changes even for the largest $\phi_i$.

With $c=0$ and the vacuum relation imposed, one unknown shape leaves one relation between two mass ratios. A known $d$ leaves a calculable curve. An independent $d$ supplies the transverse direction because its coefficient never vanishes. The shape itself is reconstructed from the normalized inverse square roots. The map then has rank two locally and predicts no mass ratio relation. A new arbitrary moving invariant has the same cost. The full chiral limit fixes $c=0$ in the inverse Yukawa derivation, but a symmetry-breaking alignment potential must justify retaining that limit.

## 5. A larger scalar sector

A concrete escape separates the symmetry of the vacuum from its readout. Take a complex nine-vector $Y$ with compact $O(9)$ rotations and a common phase symmetry. For positive $\lambda,\gamma$ use
$$
 V_Y=\lambda(Y^\dagger Y-w^2)^2+\gamma|Y^TY|^2,\qquad w>0.
$$
At degree four these are the two independent quartic contractions. A real and imaginary part of equal length and perpendicular directions realizes the absolute minimum. On a real slice choose $Y=(i S,H_1,\ldots,H_8)$ with $H=\sum H_aT_a$ traceless Hermitian and $\operatorname{tr}T_aT_b=\delta_{ab}$. The null condition fixes $\operatorname{tr}H^2=S^2$. For $B=S I/\sqrt3+H$ on a positive branch one obtains $\operatorname{tr}B^2/(\operatorname{tr}B)^2=2/3$. One can set $BZ=\mu^2 I$ on that slice, so the inverse Yukawa mechanism measures the squares of the eigenvalues of $B$.

This construction explains what the extra fields would have to protect. Replacing $S$ in the readout by $rS$ gives $(1+r^{-2})/3$ at the same scalar minimum. The scalar potential alone fixes neither $r=1$ nor the map $BZ=\mu^2 I$. Interactions selecting the real slice and coupling to the leptons can break the larger symmetry. This is the same matching question that appears for the equal singlet and octet couplings in [the single-trace analysis](https://github.com/arivero/dualsm/blob/5d2d49d3a100b2e8ced3c28f9b23499093c9946a/papers/NONET-COUPLINGS.md). A decisive next calculation would derive that isometric readout and its threshold correction in a common messenger theory.

Run `python3 check.py` with SymPy to verify the minimum, discriminant, invariant count, Cartesian loop calculation and first-order mass response.
