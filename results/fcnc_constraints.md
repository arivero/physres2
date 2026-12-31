# Neutral-meson mixing and the flavour carried by the exchanged field

**Matching choice, 1 January 2027.** In the hadronic reading of the sBootstrap,
the pseudoscalar $d\bar s$ and $s\bar d$ channels interpolate the observed
neutral kaons. The measured poles belong in the hadronic states. Adding
another local exchange for those same poles would double count them.
This identification does not assign every component of a chiral multiplet
to an observed particle. A scalar of opposite parity and a mesino each
require their own spectrum and vertices.

## What contributes to the splitting

Use the approximate CP-conserving convention
$\Delta m_K\simeq 2\,\mathrm{Re}\,M_{12}$, up to the phase convention for
the kaon states. The dispersive amplitude contains a local $\Delta S=2$
matrix element and the principal-value part of two $\Delta S=1$ insertions.
QCD with diagonal quark masses conserves strangeness. Its matrix elements
dress the weak transitions. QCD alone cannot mix the two states.

At a diagonal background with unbroken vector flavour numbers,
$M^i{}_j\mapsto e^{i(\alpha_i-\alpha_j)}M^i{}_j$. The diagonal scalars,
their diagonal couplings to neutral Higgs fields, and a flavour singlet
all have zero weight. The off-diagonal fields and their fermionic partners
carry the difference of the endpoint weights. Any diagram built solely
from invariant vertices has zero net weight. The two external kaon
states differ by two units of strangeness, so the **extra mixing from
that sector alone vanishes**, including its mesino loops. This statement
assumes a symmetry-preserving vacuum and canonical normalization respecting
the symmetry. Equality of diagonal Yukawa products alone cannot ensure
alignment.

For example, a complex field $S$ carrying the compensating flavour
charge can couple as $gSJ+\mathrm{h.c.}$ with $J=\bar d_R s_L$.
The propagator connects $S$ to $S^\dagger$, giving $JJ^\dagger$.
Producing $J^2$ would require a charge-breaking propagator or vertex.
Two single-unit weak or misalignment spurions, or one two-unit spurion,
can supply the missing charge. Light new intermediate states then enter
the nonlocal amplitude. Computing their size needs matched vertices and
matrix elements. A box estimated solely as $g^4/(16\pi^2 m_\psi^2)$
cannot supply that matching for a light mesino.

## A separate heavy mediator

For a heavy real colour singlet with
$J=g_L\bar d_Rs_L+g_R\bar d_Ls_R+\mathrm{h.c.}$, integrating out the
field gives $J^2/(2m_S^2)$ in the effective Lagrangian. In magnitude
the same-chirality scalar coefficients are $|g_L|^2/(2m_S^2)$ and
$|g_R|^2/(2m_S^2)$ for $Q_2,\tilde Q_2$. The mixed scalar coefficient
is $|g_Lg_R|/m_S^2$ for $Q_4$. $Q_1$ is a vector operator. Operator
evolution, signs in the Hamiltonian and CP phases matter in an actual fit.

The first table audits the March convention $|C|=g^2/(2m_S^2)$
using its four historical limits as numerical inputs. NDA stands for
$4\pi/\sqrt3$. All scales are linear in $|g|$. Since
$1\ \mathrm{GeV}^{-2}=10^{-6}\ \mathrm{MeV}^{-2}$, the old K entry
gives **745 TeV** for $g=1$ and about 168 TeV for $g=0.225$.
Inserting 92 MeV formally gives $5.9074\times10^{-5}$ MeV$^{-2}$
or $59.074$ GeV$^{-2}$, a coefficient ratio of $6.56\times10^{13}$
and a mass ratio of $8.10\times10^6$. A contact expansion at 92 MeV
is invalid at kaon momenta. Its last column is a units check only.

<!-- fcnc-begin -->
| Channel | March limit (GeV⁻²) | Limit (MeV⁻²) | Scale (TeV), g=1 | Scale (TeV), NDA | Formal g at 92 MeV |
|---|---:|---:|---:|---:|---:|
| K | 9.00e-13 | 9.00e-19 | 745.356 | 5407.705 | 1.2343e-07 |
| D | 4.30e-13 | 4.30e-19 | 1078.328 | 7823.481 | 8.5317e-08 |
| B_d | 2.30e-11 | 2.30e-17 | 147.442 | 1069.721 | 6.2397e-07 |
| B_s | 1.00e-09 | 1.00e-15 | 22.361 | 162.231 | 4.1144e-06 |

### Historical operator comparison

| Channel | C₁ limit | C₂ limit | C₄ limit | Q₂ scale (TeV) | Q₄ scale (TeV) |
|---|---:|---:|---:|---:|---:|
| K | 9.60e-13 | 1.90e-14 | 3.60e-15 | 5129.89 | 16666.67 |
| D | 7.20e-13 | 1.60e-13 | 4.80e-14 | 1767.77 | 4564.35 |
| B_d | 2.30e-11 | 7.20e-13 | 2.10e-13 | 833.33 | 2182.18 |
| B_s | 1.10e-09 | 5.60e-11 | 1.60e-11 | 94.49 | 250.00 |
<!-- fcnc-end -->

The second table uses the [UTfit basis, equations (6)–(7)](https://arxiv.org/pdf/0707.0636#page=11)
and [2008 Table IV](https://arxiv.org/pdf/0707.0636#page=20). Coefficients
are in GeV$^{-2}$ at the new-physics scale, taking the positive real
endpoint for K and absolute limits for the other channels. For example
the real K interval for $C_2$ is $[-1.8,1.9]\times10^{-14}$.
The two scale columns use $|g_L|=1$ or $|g_Lg_R|=1$ respectively and
test one coefficient at a time. With both chiral couplings present a
joint fit is required. The table illustrates the operator dependence
of the old estimate without claiming a current global limit.

## Relation to the original calculation

The [March inputs and scan](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/fcnc_constraints.py)
and [original tables](https://github.com/arivero/physres2/blob/6d4c20f4ce72e8b162e09039a7deb6d5fa115a0e/results/fcnc_constraints.md)
include exploratory couplings, box estimates and a comparison of the
two scalar backgrounds. Neither the 92 MeV soft parameter nor the
130 MeV value from an unnormalized real Hessian is a measured pole.
See the [canonical curvatures](supertrace_by_charge.md) and
[mesino normalization](mesino_phenomenology.md). Raising the soft mass
or invoking confinement, flavour alignment, extra D terms or running
would each require an actual matching model.

Run `python3 -B results/fcnc_constraints.py` for a copy with regenerated
tables under `tmp/reports/` or add `--check` to check this note in place
without writing. [Resolution of issue 31](https://github.com/arivero/physres2/issues/31).
