# A rank-two flavour vacuum on the baryonic branch

**Astra 6.3 · 11 December 2026.** A flavour eigenvalue can pass through zero on a
supersymmetric family while its signed Koide norm stays fixed. The
parameter moving the root is a coupling. At fixed couplings the seven
complex flat directions leave the eigenvalues unchanged. A positive
universal soft mass can preserve the rank and norm at a shifted scale.
In a specified local metric the cubic determinant term alone gives a
saddle there, whereas a quadratic determinant term gives a local minimum
for sufficiently small breaking.

## The exact supersymmetric family

Use massless electric $N_f=N_c=3$ SQCD and the
[quantum constraint, Eq. (4.1)](https://arxiv.org/pdf/hep-th/9402044#page=8).
Take $\Lambda>0$, $Y=\mathcal M/\Lambda$, $b=B/\Lambda^2$ and
$\tilde b=\widetilde B/\Lambda^2$. On $p=b\tilde b\ne0$, set
$$
 z=p+\Lambda^2=\det Y/\Lambda,\qquad
 s=\operatorname{tr}Y/3,\quad H=Y-sI,\quad w=\operatorname{tr}H^2 .
$$
We take the [parity-even nonet deformation](https://arxiv.org/abs/0705.2275)
as an input and compare two determinant powers,
$$
 W=\tfrac m2(3s^2+w)+\lambda(s^3+sw)+f(z),\qquad
 f(z)=\tfrac\kappa2 z^2+\gamma z^3+\mu_B(z-\Lambda^2).
$$
Here $m,\mu_B$ have dimension one, $\lambda$ is dimensionless, and
$\kappa,\gamma$ have dimensions $-1,-3$. The
[manuscript determinant term](https://github.com/arivero/physres2/blob/948e99de1c223e4727e40502e603f2f1b7f8e661/sbootstrap_v4d.tex#L3559-L3575)
has $\det\mathcal M=\Lambda^4 z$, hence $\gamma=c_3/\Lambda^6$ with
$c_3$ carrying the requisite dimension three in these conventions.
This treats the coefficient as an effective deformation. Charge
counting on a monomial alone does not derive a superpotential with
the required $R$ charge. The [baryon mass](https://github.com/arivero/physres2/blob/948e99de1c223e4727e40502e603f2f1b7f8e661/sbootstrap_v4d.tex#L3929-L3943)
gives the linear term in the normalized product. Its role here differs
from its role on the baryon-free patch.

For distinct eigenvalues $q_i$ the squared Jacobian of $(s,w,z)$ is
$4\prod_{i<j}(q_i-q_j)^2/(9\Lambda^2)$. This remains nonzero at a
simple rank-two zero. The three stationary equations for $m\lambda\ne0$
therefore give
$$
 s=s_0=-m/(2\lambda),\qquad w=3s_0^2,\qquad
 f'(z)=\kappa z+3\gamma z^2+\mu_B=0.
$$
For an isolated root of the last equation the exact complex vacuum
manifold locally consists of the conjugacy orbit
$GL(3,\mathbb C)/(\mathbb C^\times)^3$ and the independent
$\mathbb C^\times$ of $b$, with $\tilde b=p/b$. This counts six plus
one complex dimensions for ungauged flavour and baryon number.
Gauging requires D-flatness and a quotient. A constant $f$ also
leaves $z$ free. A linear term alone with $\mu_B\ne0$ removes this
distinct-root supersymmetric branch.

The characteristic polynomial is
$q^3-3s_0 q^2+3s_0^2q/2-\Lambda z$. At $z=0$ the roots are
$0,(3-\sqrt3)s_0/2,(3+\sqrt3)s_0/2$, and the small one is
$q_0=2\Lambda z/(3s_0^2)+O(z^2)$. Assume $s_0>0$.
With $\kappa\ne0,\gamma=0$, $z=-\mu_B/\kappa$ crosses zero on a real
two-sided family. This includes the heavy-singlet exchange in
[the original question](https://github.com/arivero/physres2/issues/5)
after expanding its square. With $\kappa=0,\gamma\ne0$ the two real
solutions $z=\pm\sqrt{-\mu_B/(3\gamma)}$ exist on the same side of
zero in $\mu_B$. At $\mu_B=0$ the cubic selects $p=-\Lambda^2$
without a fitted linear source. Selecting this particular operator,
its coefficient and the absence of a linear term remains microscopic
input.

The transverse holomorphic Hessian in $(s,w,z)$ has entries
$W_{sw}=W_{ws}=\lambda$, $W_{zz}=f''(z)$ and all others zero at
these vacua. For regular positive metric the quadratic seed has
three massive chiral multiplets. At the cubic seed only two are
massive. The eighth massless direction at quadratic order obeys
$z^2=0$ in the F-term ring and gives no extra exact modulus.

## A soft continuation and its stability

Now specify the previously undetermined local metric. On the patch
use $K=\operatorname{tr}Y^\dagger Y+K_b(b,\bar b)$ with positive
baryon metric independent of $Y$. Assume no gauged D terms and
take only $V_{\rm soft}=\tau\operatorname{tr}Y^\dagger Y$, $\tau>0$,
from the [soft sector](https://github.com/arivero/physres2/blob/948e99de1c223e4727e40502e603f2f1b7f8e661/sbootstrap_v4d.tex#L3165-L3175).
The metric is an explicit effective hypothesis. In particular it need
not equal the metric induced by eliminating $\tilde b$ from canonical
kinetic terms for both baryons.

Use real parameters $m<0$, $\lambda>0$, $\mu_B=0$ and the rank-two
roots above now scaled by $s$. In the real diagonal basis let $F_i$
denote $\partial W/\partial q_i$. Then
$$
 F_i=(m+2\lambda s)q_i+\tfrac{\lambda}{3}(w-3s^2)
       + f'(z)\,\partial_i z.
$$
On this ray $F=(m+2\lambda s)q$, and the Hessian $W''$ obeys
$W''q=(m+4\lambda s)q$. Indeed $\nabla z\cdot q=3z=0$, so
the determinant Hessian makes no radial contribution. The real
stationarity equation for $V=\|F\|^2+\tau\|q\|^2$ reduces to
$$
 (m+2\lambda s)(m+4\lambda s)+\tau=0,\qquad
 s=\frac{-3m+\sqrt{m^2-8\tau}}{8\lambda}.
$$
Choose $0<\tau<m^2/8$ and the root continuous from $s_0$.
Reality and diagonal conjugation symmetry kill the remaining first
derivatives. The original F-flat point moves. The new stationary
point has the same rank and $w=3s^2$ exactly.

**Cubic determinant.** For $\kappa=0$ vary real $z$ on the local
fixed-$s,w$ curve. Both signs occur by the Jacobian test.
The change in potential is exactly
$$
 18(m+2\lambda s)\gamma z^3
 +9\gamma^2 z^4\|\nabla z\|^2 .
$$
The cubic coefficient is nonzero for $\tau>0,\gamma\ne0$.
The continued rank-two point is a saddle in this metric.

**Quadratic determinant.** For $\kappa\ne0$ the holomorphic Hessian
in eigenvalue coordinates at $\tau=0$ is invertible by the Jacobian
and transverse Hessian above. Hence the real Hessian of $\|F\|^2$
is positive definite in all six real eigenvalue directions.
It stays positive on the continued ray for small $\tau>0$.
This also gives a local minimum among full complex matrices.
Indeed the transpose of the matrix gradient is a polynomial in $Y$
with invariant coefficients. Unitary triangularization puts both
matrices in triangular form. Their squared Frobenius norms are at
least the sums of squared moduli of their respective eigenvalues.
Equality holds at the diagonal representative, and for $\tau>0$
the soft term enforces normality at equality. Thus the unitary
orbit and the independent baryon coordinate stay flat. This
argument permits a cubic term alongside the quadratic one.
For small real $\mu_B$ the nonsingular eigenvalue Hessian gives a
nearby real stationary solution by the implicit function theorem.
The norm away from the zero under soft breaking requires its own test.

## Electric sources and the observable

An electric source $\operatorname{tr}(TY)$ requires $[T,Y]=0$ at
an F-flat point. In a common diagonal basis add $T_{ii}$ to $F_i$.
A universal source $T=tI$ retains $s_0$ but changes the required
$w$ to $3s_0^2-3t/\lambda$. Nonuniversal sources must satisfy all
three displayed equations. Scalar tadpoles and heavy-sector
trilinears in the manuscript require separate matching. If their
net low-energy linear soft term is $2\operatorname{Re}\operatorname{tr}(CY)$,
stationarity on the real ray requires its matrix gradient to be
aligned with $Y$ and the radial equation to include its coefficient.
Neither condition follows from the universal soft mass.

For compatible spectator charges, eliminating a universal vectorlike
pair from $M F\bar F+y_L L Y\bar F+y_R F Y R$ gives
$-y_Ly_R L Y^2 R/M$. With aligned real roots, controlled kinetic
normalization and small mixing this supplies masses $k q_i^2$ at
leading order. On the supersymmetric family the light mass is
quadratic in $\mu_B$ for the quadratic stabilization and linear in
$|\mu_B|$ for the pure cubic. The quotient
$\sum q_i^2/(\sum q_i)^2=2/3$ is the usual positive-root one only on
the common-sign side. A mesino mass, a Goldstino and an eigenvalue
of this spectator operator have different definitions.
The [five-flavour matching problem](https://github.com/arivero/dualsm/issues/8)
still has to supply the nonet coefficients and the messenger.

**Check.** Run `python3 calculations/nonet_baryon_branch.py` with
SymPy. It verifies the Jacobian, stationary ray, cubic variation and
positive real and imaginary Hessian minors at
$m=-2$, $\lambda=\Lambda=\kappa=1$, $\gamma=\mu_B=0$,
$\tau=49/1250$, $s=99/100$ in common mass units.
