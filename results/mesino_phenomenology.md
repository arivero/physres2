# Off-diagonal mesinos, kinetic normalization and the electron anomaly

**1 January 2027 · [Issue 26](https://github.com/arivero/physres2/issues/26).**
Use the same $Z_0=1$ MeV reference metric as the
[charge-block example](supertrace_by_charge.md) for all quoted reference
masses. The dependence on a different choice is explicit. No physical
Kähler metric has been measured or derived here.

## Dirac blocks and units

In the three-flavour model write $M_{\rm hol}=Z_0\Phi$ and
$K=\operatorname{Tr}(M_{\rm hol}^\dagger M_{\rm hol})/Z_0^2$.
The holomorphic meson has dimension two, $\Phi$ and $Z_0$ have
dimension one. For diagonal $M_i=C/m_i$, zero baryons and no
Higgs-induced shift of the constraint,

$$
 C=\Lambda^2(m_um_dm_s)^{1/3},\quad
 X_0=-C/\Lambda^6,\quad
 m_{ij}^{(0)}=Z_0^2 |X_0 M_k|=Z_0^2 m_i m_j/C
$$

for three distinct indices. The cross derivative of the determinant
gives the minus sign in $W_{ij,ji}=-X_0 M_k$. With $\Lambda=300$ and
$(m_u,m_d,m_s)=(2.16,4.67,93.4)$ MeV, $C=882297.43$ MeV³ and
$X_0=-1.2103\times10^{-9}$ MeV$^{-3}$. Off-diagonal fluctuations
are tangent to the determinant constraint at first order. Their
bilinear also follows by restricting the mass term to that constraint
at the supersymmetric diagonal point. A propagating canonical $X$
adds other modes and need not give the same diagonal spectrum.

Each row represents one Dirac pair of oppositely oriented Weyl fields.
$Q_i-Q_j$ and strangeness refer to the first orientation. All three
pairs have baryon and lepton number zero in the constituent assignment.

| Pair | Charge | Strangeness | Reference (eV) | Alternate $Z_0=300$ MeV (MeV) |
|---|---:|---:|---:|---:|
| $u\bar d,d\bar u$ | +1 | 0 | 11.4329 | 1.02896 |
| $u\bar s,s\bar u$ | +1 | +1 | 228.658 | 20.5792 |
| $d\bar s,s\bar d$ | 0 | +1 | 494.366 | 44.4930 |

Changing the metric at fixed holomorphic inputs explains the factor
90,000 between the [alternative calculation](particle_spectrum.md)
and the [March reference calculation](particle_spectrum_opus.md).
A coordinate transformation of both $W$ and $K$ together leaves masses
invariant. These two choices represent different kinetic assumptions.

## A dimensionless factor on each leg

For $K\supset Z_{ij}|\Phi^i{}_j|^2+Z_{ji}|\Phi^j{}_i|^2$ divide the
bilinear by $\sqrt{Z_{ij} Z_{ji}}$. With a common factor on the two
legs $Z_M=(\Lambda/M_{\rm UV})^{2\gamma}$ this gives
$m=m^{(0)}/Z_M$, so

$$
 \gamma=\frac{\log(m/m^{(0)})}{2\log(M_{\rm UV}/\Lambda)} .
$$

At $M_{\rm UV}=2.4\times10^{21}$ MeV the reference exponents required
for the electron and muon are **0.123003** and **0.149836**. These
are effective integrated exponents, with no fixed point assumed.
A universal factor preserves the ratio 20.0 versus 206.8. The required
inverse factors are about $4.47\times10^4$ and $4.62\times10^5$.
Identifying the charged states with known leptons also requires the
observed currents, lepton number and the treatment of strangeness.
Only *additional* charged states contribute an extra loop below.
See the [scale discussion](mesino_anomdim.md).

## Vacuum polarization with finite mass

For an extra pointlike Dirac particle of unit charge and mass $m$,
insert its on-shell-subtracted polarization into the one-loop electron
vertex. The Euclidean photon virtuality is $m_e^2 x^2/(1-x)$.
The Feynman parameter $z$ combines the two propagators of the loop.

$$
 \Delta a_e=2(\alpha/\pi)^2\int_0^1 dx\,(1-x)
 \int_0^1 dz\,z(1-z)
 \log\!\left(1+\frac{m_e^2 x^2 z(1-z)}{m^2(1-x)}\right).
$$

The dimensionless coefficient at $m=m_e$ is $119/36-\pi^2/3$.
For $m\gg m_e$ it approaches $m_e^2/(45m^2)$, from integrating
$x^2$ and $z^2(1-z)^2$. For $m\ll m_e$ it approaches
$\log(m_e/m)/3-25/36$ up to terms vanishing with $m/m_e$.

The [numerical reproducer](../calculations/mesino_matching.py) uses
$m_e=0.51099895$ MeV and $\alpha^{-1}=137.035999$. Use the March
$2.8\times10^{-13}$ precision as an illustrative **budget** for a
positive contribution. This is a sensitivity test at fixed independent
$\alpha$, without cancellations or a global experimental fit.

| Pair | Reference $\Delta a_e$ | Budgets | Alternate $\Delta a_e$ | Budgets |
|---|---:|---:|---:|---:|
| ud | $1.5511\times10^{-5}$ | $5.54\times10^7$ | $2.5409\times10^{-8}$ | 90,745 |
| us | $1.0129\times10^{-5}$ | $3.62\times10^7$ | $7.3819\times10^{-11}$ | 263.6 |

The integrand is positive and strictly decreases with mass. For one
extra species the crossing is **334.39 MeV**. At the fixed ratio
$m_{us}/m_{ud}=20$ the sum requires $m_{ud}\ge334.80$ MeV and
$m_{us}\ge6.696$ GeV to the shown precision. Two equal masses
would each require 472.89 MeV. The neutral pair has no such minimal
electric coupling.

## What could evade this test?

* Additional pointlike charged particles must clear the joint bound
  and independent production searches. For illustration, raising both
  to at least 100 GeV via a common power requires $\gamma\ge0.26297$
  in the reference convention. This mass is a benchmark. Production
  rates and experimental limits depend on quantum numbers, lifetimes
  and decay channels. The invisible width of the Z does not count
  visible charged Dirac pairs.
* A composite channel with no extra asymptotic charged pole needs the
  actual electromagnetic spectral density in the polarization integral.
  The presence of a confined chiral coordinate alone does not establish
  its pole or its residue. If a pole is already counted in the observed
  spectrum, do not add it again.
* An independent fermion mass interaction, a changed vacuum or a
  different physical metric requires a new calculation of the spectrum.
  A scalar soft mass alone is insufficient. The
  [original phenomenology note](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/mesino_phenomenology.md)
  gives earlier estimates. In particular the leading high-momentum
  relative running is $\alpha[2\log(q/m)-5/3]/(3\pi)$, about 0.015
  for the reference ud state at $q=m_e$.
