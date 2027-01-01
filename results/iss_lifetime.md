# A reduced bounce estimate at the four-flavour edge

**1 January 2027 · [Issue 28](https://github.com/arivero/physres2/issues/28).**
[ISS Eq. (7.4)](https://arxiv.org/pdf/hep-th/0602239#page=29) gives
$S\sim|\epsilon|^{-4(N_f-3N)/(N_f-N)}$ at small comparable masses,
$N=N_f-N_c$. For $N_f=4,N_c=3$ this is $|\epsilon|^{-4/3}$,
with $\epsilon=\mu/\Lambda$. Here the magnetic gauge group is
trivial. The [edge superpotential](https://arxiv.org/pdf/hep-th/0602239#page=17)
retains the determinant away from the origin.

## Specified path and normalization

Take canonical dimension-one coordinates, equal positive sources,
$W=h(q\Phi\tilde q-\mu^2\operatorname{tr}\Phi)+\kappa\det\Phi/\Lambda$
and $h,\kappa>0$. The rank-one false state has energy $3h^2\mu^4$.
On the outer path $\Phi=aI_4$, $q=\tilde q=0$ the supersymmetric
point has $a_0^3=h\mu^2\Lambda/\kappa$. Follow its positive real ray.
The real canonical field is $\sqrt8\,a$ from four complex diagonals.
Use $z=a/a_0$, $\rho=R h\mu^2/(\sqrt8 a_0)$ for Euclidean radius $R$.
For the reduced O(4) problem the dimensionless potential is
$U=4(1-z^3)^2$.

Near zero the baryon pair turns on. On the equal-diagonal slice,
minimizing over a real amplitude $b=q_0=\tilde q_0$ gives
$b^2=\max(0,\mu^2-a^2-\kappa a^3/(h\Lambda))$.
The transition layer has field width $O(\mu/a_0)$ in $z$.
In the small-$\epsilon$ limit replace it by a step from $U=4$ to
the false energy 3. Conservation of the mechanical energy
$z'^2/2-U$ through that thin layer requires $z'=-\sqrt2$ on the
outer side. This approximation neglects the finite width, kinetic
bending, and loop and metric corrections. In particular it fixes the
path through a region where less symmetric trajectories are possible.

Shoot from $z'(0)=0$ using
$$
 z''+\frac3\rho z'=-24z^2(1-z^3).
$$
Matching at the first zero gives $z(0)=0.9997269504$ and
$\rho_{\rm end}=1.743493667$. With the false energy subtracted,
$$
 J=\int_0^{\rho_{\rm end}}\rho^3
 \left[\frac12 z'^2+4(1-z^3)^2-3\right]\,d\rho
 =2.45873471-1.22936736=1.22936736 .
$$
The kinetic and potential terms satisfy $2K+4U_{\rm int}=0$
to numerical precision. Restoring the measure and kinetic normalization,
$$
 S_{\rm path}=128\pi^2 J h^{-2/3}\kappa^{-4/3}
                |\mu/\Lambda|^{-4/3}.
$$

The dimensionless geometric coefficient is about 1553 with the stated
normalization. This is a reduced-path estimate. It is neither a universal
coefficient nor the fluctuation prefactor in the decay rate. No
least-action or physical lifetime claim follows.

## Scales and controls

For the convention $h\mu^2=m\Lambda$ the mass-ratio power is $2/3$.
For $h=1$, $m=93$ MeV and $\Lambda=300$ MeV the bare power is 2.183.
If one instead sets $\mu=93$ MeV the power is 4.766. Neither example
has the scale separation used for the numerical coefficient. Using
the physical charm as a light flavour is even further outside the
regime. The [historical actions and critical masses](https://github.com/arivero/physres2/blob/d5e7ab0961dbd90fe513a094c49b87f4fb596831/results/iss_lifetime.md)
used a fourth power and are withdrawn, as is the exponent ten from
the [rank-condition note](fterm_breaking.md). The three-flavour
baryonic trajectory belongs to a different theory.

Run `python3 -B calculations/iss_lifetime.py --check` with SciPy to
repeat the shooting at two tolerances and check the virial identity.
Without the flag it writes under `tmp/reports/`.
