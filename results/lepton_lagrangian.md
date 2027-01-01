# A neutral six-doublet sector and a charged-lepton Yukawa map

**1 January 2027 · [Issue 23](https://github.com/arivero/physres2/issues/23).**
A hidden $SU(2)_h$ with six doublets can supply the neutral
O'Raifeartaigh block. Twelve spectator couplings isolate three meson
coordinates. A separate pair of vectorlike messenger sectors transmits the
two nonzero singular values to charged leptons with a common tree-level
normalization. The radius, flavour alignment and lifting of the lightest
family remain inputs or open problems.

## Six doublets and fifteen mesons

Take $P_i$, $i=1,\ldots,6$, chiral doublets of the hidden group,
**all Standard Model singlets**. There are three flavours in SQCD
notation and an even number of Weyl doublets for the
[global anomaly test](https://doi.org/10.1016/0370-2693(82)90728-6).
The holomorphic coordinates $V_{ij}=P_i\cdot P_j=-V_{ji}$ have
dimension two. The exact confining superpotential, in a conventional
choice of scale, is

$$
 W_{\rm dyn}=-{\operatorname{Pf} V\over\Lambda_h^3},
 \qquad
 \operatorname{Pf} V={1\over 2^3\,3!}\epsilon^{ijklmn}V_{ij}V_{kl}V_{mn}.
$$

See [Seiberg, Eq. (5.4)](https://arxiv.org/pdf/hep-th/9402044#page=15)
and [Intriligator and Pouliot, Eq. (8)](https://arxiv.org/pdf/hep-th/9505006#page=7).
In dimension-one coordinates $\Phi\propto V/\Lambda_h$ the Pfaffian
has a dimensionless coefficient $-\kappa$. Its physical value depends
on the metric. Use a regular leading canonical metric near the origin.

Retain $A=\Phi_{12}, D=\Phi_{34}, B=\Phi_{56}$, also denoted
$L_1,L_2,L_3$. The twelve discarded coordinates are

| Between endpoint sets | Coordinates |
|---|---|
| 12 and 34 | 13, 14, 23, 24 |
| 12 and 56 | 15, 16, 25, 26 |
| 34 and 56 | 35, 36, 45, 46 |

For every entry $ij$ in this table introduce a singlet $S_{ij}$ and
$\lambda_{ij} S_{ij} P_i\cdot P_j$. Such spectator couplings have a
[confining-model precedent](https://arxiv.org/pdf/hep-ph/0311349#page=3).
At the origin every block has two Weyl fermions of mass
$|\mu_{ij}|$ with $\mu_{ij}\sim\lambda_{ij}\Lambda_h$. Use the
description below the smallest such mass. The spectator equations
set the twelve mesons to zero. A perfect matching of six labels cannot
use exactly one edge between distinct sets. Thus all twelve transverse
Pfaffian derivatives vanish on the retained subspace, and the other
equations set the spectators to zero. This argument retains the full
fifteen-term Pfaffian until the equations are imposed.

## Deformation and the spectator tadpole

Take $X=X_L$ to be a **dynamical neutral singlet**. Add $fX$,
$mV_{12}V_{56}/\Lambda_h^2$ and $gX V_{12}^2/\Lambda_h^2$, absorbing
matching constants into $m,g$. These are gauge-invariant UV effective
couplings. The two higher operators and their strengths are hypotheses.
In the reduced theory

$$
 W=fX+(m-\kappa D)AB+gXA^2 .
$$

Write $m_{\rm eff}=m-\kappa D$. At $A=B=0$, $W_X=f$ while the other
derivatives vanish. Both $X,D$ are flat at tree level. For nonzero
$f,g,\kappa$ the supersymmetric equations instead give

$$
 A^2=-f/g,\qquad B=X=0,\qquad D=m/\kappa .
$$

Indeed $W_D=0$ sets $B=0$ since $W_X=0$ requires $A\ne0$, then
$W_B=0$ fixes $D$ and $W_A=0$ fixes $X$. Whether this point is inside
the local metric regime depends on the scales. Calling it distant
requires an additional hierarchy.

At the historical trial $gv=\sqrt3 m$, $gf=0.1m^2$, $D=0$, varying
real $m_{\rm eff}$ at fixed $gv,gf$ and subtraction scale gives

$$
 {64\pi^2\over m^3}\,\partial_{m_{\rm eff}}V_{\rm CW}
 =0.00274792976.
$$

The [reproducer](../calculations/lepton_seed.py) differentiates the two
real scalar blocks and subtracts twice the Weyl trace. Thus a real
variation of $D$ has a nonzero slope for real nonzero $\kappa$.
A second derivative at the trial point cannot be used as a physical
neutrino mass. The old sixth-power argument used a dimensionful cubic
coefficient for three dimension-one fields. Even a prescribed small
dimensionless cubic enters a curvature quadratically and a mass linearly.

**A variant with the spectator lifted.** Introduce a neutral singlet $Y$
and $\mu YD$, equivalently a linear spectator coupling to $P_3\cdot P_4$.
For energies well below $|\mu|$, holomorphic elimination gives $D=0$
and $Y=\kappa AB/\mu$. The remaining superpotential is
$fX+mAB+gXA^2$. The leading induced metric term $|\kappa AB/\mu|^2$
leaves the quadratic fermion block unchanged at $A=B=0$. The old
supersymmetric solution with $D=m/\kappa$ is absent in this variant.
Threshold corrections and a finite-mass displacement of the heavy
fields must be controlled for a loop-level vacuum analysis.

## Conditional spectrum

At real $v=\langle X\rangle$, $D=0$, $m,g,f>0$, set $t=gv/m$ and
$y=gf/m^2$. The active fermion bilinear and two real scalar blocks are

$$
 T=\begin{pmatrix}2gv&m\\m&0\end{pmatrix},\qquad
 H_\pm=m^2\begin{pmatrix}1+4t^2\pm2y&2t\\2t&1\end{pmatrix}.
$$

The $X$ fermion is the Goldstino of this sector in rigid SUSY.
The unlifted variant also has a massless $D$ fermion at tree level.
The scalar determinants are $m^4(1\pm2y)$, so the active sector is
positive for $y<1/2$. The quadratic supertrace vanishes and
$\mathrm{STr}\,\mathcal M^4=8g^2f^2$. The two active singular values
$m_\pm=m(\sqrt{1+t^2}\pm t)$ obey $m_+m_-=m^2$. Consequently

$$
 K(0,m_-,m_+)={\sqrt{1+t^2}\over 1+\sqrt{1+t^2}} .
$$

The positive ray reaches $2/3$ only at $t=\sqrt3$. This is an algebraic
condition on the background. The isolated [canonical loop potential](pseudomodulus_cw.md)
has its minimum at zero. With
$K_X^{\rm pot}=|X|^2-|X|^4/(12\mu_K^2)$ the metric is
$1-|X|^2/(3\mu_K^2)$. For $\mu_K=m/g$ the desired point is a singular
wall. The alternative coefficient $1/(3\mu_K^2)$ puts that wall at
the same position for $\mu_K=2m/g$. A regular realization of the
radius is still needed. See the [spectrum derivation](su2_oraif_spectrum.tex)
and [one-loop coefficients](kahler_oneloop.md).

## A charged vertex with a common physical normalization

Hidden $L_1,L_3$ have $Y=0$. Giving them charged-lepton hypercharge
would forbid $mL_1L_3$ and $gXL_1^2$. Instead take two ordinary
families of weak doublets $\ell$ and singlets $E^c$ with
$Y=-1/2,+1$, respectively, and $H_d$ of $Y=-1/2$. Leave the first
family uncoupled, for instance by a chiral symmetry on $E^c_1$.
Introduce two sets $F,G$ of doublets, each with two family components
and hypercharge $-1/2$, and their conjugates $\bar F,\bar G$.
The new gauge representations are vectorlike. Specify the tree couplings

$$
 W_{\rm med}=M(\bar F^t F+\bar G^t G)
 +\bar F^t T(X)\ell+\bar G^t T^\#(X)\ell
 +h E^{c\,t}(H_d\cdot F),\qquad
 T^\#=\begin{pmatrix}0&-m\\-m&2gX\end{pmatrix}.
$$

Weak contractions are understood. The superscript $\#$ denotes the
holomorphic adjugate. Equal messenger masses, the two aligned tensors
and the absence of a direct Yukawa are model assumptions. In particular
the Pfaffian does not enforce this flavour choice. At a real background
$T^\dagger T+T^{\#\dagger}T^\#=(4g^2v^2+2m^2)I=\rho^2 I$.
The heavy equations set $F=-T\ell/M$ and $G=-T^\#\ell/M$.
The light doublet metric is $(1+\rho^2/M^2)I$ and $E^c$ is canonical
before electroweak breaking. Thus the two physical Yukawa singular
values at zero Higgs background are

$$
 y_\pm={|h|m_\pm\over\sqrt{M^2+\rho^2}} .
$$

The common denominator preserves the seed even at finite $m/M$.
With a complex background the off-diagonal entries need not cancel.
At nonzero $F_X$, mixed scalar bilinears also appear. Positive soft
squared masses exceeding $2|gf|$ on all messenger and lepton scalar
directions suffice to dominate the indefinite mixing at zero Higgs
background in this canonical example. This extra soft assumption
does not determine the $X$ potential.

**Finite Higgs background.** Set $u=h\langle H_d^0\rangle$.
Simultaneous orthogonal rotations give one block per signed eigenvalue
$a_i$ of $T$, with the other eigenvalue $b_i$ on the adjugate link,

$$
 \mathcal D_i=
 \begin{pmatrix}0&u&0\\a_i&M&0\\b_i&0&M\end{pmatrix}.
$$

The sum of squared singular values is $|u|^2+2M^2+\rho^2$ in either
block, while the product of the three masses is $|u M a_i|$. At
$t=\sqrt3$ the ratio of these two products is exactly $(2+\sqrt3)^2$.
This relation concerns the full charged spectra, including the heavy
partners. The same ratio for the two light masses alone holds to
leading order in $u$.

## Comparison with charged-lepton masses

The March pole inputs $(0.510999,105.6584,1776.86)$ MeV have
$K\simeq0.66666$. At the same total mass the ideal seed would require
the effective mass parameter $\sum m_i/4\simeq470.76$ MeV and
$(0,126.1,1756.9)$ MeV. The measured phase is about $132.73^\circ$,
a displacement of $-2.27^\circ$ from $135^\circ$. The
[March seed comparison](v0_doubling.md) depends on the convention for
removing one entry. No extra factor of two is needed in this example.
The charged map above still gives a zero electron Yukawa. A deformation
giving $m_e$ and preserving the quotient, radiative matching and the
neutrino spectrum are open. Fixing an overall scale and a phase is a
two-input description of a triple, not a count of the couplings of
the hidden sector and its messengers.

The [March treatment](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/lepton_lagrangian.md)
records the trial charge assignment, spectra, singlet coefficients,
couplings and parameter budget. A three-doublet hidden theory would
have the mod-two anomaly and a $3\times3$ antisymmetric matrix has no
cubic Pfaffian. The [USp(4) comparison](sp2_vacuum.md) is a different
rank and a different constraint. The [neutral scale bound](kahler_leptons.md)
does not exclude arbitrary charged messenger couplings.
