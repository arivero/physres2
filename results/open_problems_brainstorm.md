# Open questions from the March sBootstrap calculations

This list collects the unresolved tests and the assumptions that matter
for them. The [original questions](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/open_problems_brainstorm.md) and
[simulated referee report](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/referee_report.md) date from 4 March 2026.
The [result index](README.md) points to the calculations and to issues
opened during the December review. Numerical examples here use the inputs
of the cited drafts.

## Can one metric describe both the seesaw and its charged excitations?

The holomorphic relation $M_i=C/m_i$ fixes coordinates on a branch.
Measurable masses, overlaps and currents also use a kinetic metric.
The [objection about the common effective action](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r14.md#L295-L321)
is strongest when one invokes a large wavefunction correction to lift
charged mesinos but reads physical mass ratios directly from the
diagonal entries. Compute both observables with **one** metric.
Identify the symmetry or matching calculation that allows the two
responses to differ. A change of field units alone cannot change a rate.
Compare [the charged spectrum](mesino_phenomenology.md) and
[the normalization question](https://github.com/arivero/physres2/issues/26).

* Specify the soft terms for $B,\tilde B$, the gauginos, the trilinears,
  and any propagating singlet. For a strict multiplier there is no
  independent kinetic or soft mass parameter for $X$. The March estimate
  $m_{3/2}\sim\pi f_\pi/\alpha_s\sim0.29\ {\rm GeV}/\alpha_s$
  follows **if** $m_{\rm soft}\sim(\alpha_s/\pi)m_{3/2}$ and
  $m_{\rm soft}=f_\pi$. The sign and size for composite fields require
  [confined matching](https://github.com/arivero/physres2/issues/25). The [initial estimate](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/round12_brainstorm.md#L194-L201)
  and the [later high-scale example](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r17.md#L183-L189)
  used different inputs. Neither determines the confined soft terms.
* Find a stationary point before computing a lifetime. On the [baryonic
  branch](offdiag_vacuum.md), separate nonzero $B$ and $\tilde B$
  expectation values would spontaneously break a global $U(1)_B$.
  Identify its massless mode or the explicit breaking that lifts it.
  The product $B\tilde B$ itself is neutral. A mass term proportional
  to it preserves the symmetry and can be absorbed by a shift of $X$
  in the [canonical example](baryon_stabilization.md).
* Compare the same physical masses with [the first and second Higgs
  responses](loop-window/README.md), keeping the spectral and
  positivity assumptions explicit. Test the sensitivity to additional
  modes and momentum-dependent form factors.

## Which interactions could reveal the extra states?

* Decide which off-diagonal mesons already represent ordinary hadrons
  before adding a new exchange to kaon mixing. With the numerical bound
  assumed in [issue 31](https://github.com/arivero/physres2/issues/31), $g^2/(2m_S^2)<9\times10^{-13}$
  GeV$^{-2}$ would require $m_S>745$ TeV for $g=1$. The old factor
  of eight used a reversed conversion. Matching a meson to a kaon
  requires computing the **additional** contribution of its partners.
  The [first loop guess](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r12.md#L59-L70)
  $\lambda^2y_c^2/(16\pi^2m_X^2m_{\rm mesino}^2)$ even has the wrong
  mass dimension for a dimension-six coefficient. The
  [second guess](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/round12_brainstorm.md#L77-L81) involved
  $\lambda^4 X^2/(m_{\rm mesino}^2m_H^2)$. Neither includes a
  derived operator matching in the [separate-singlet model](lambda_normalization.md).
* Calculate $a_e,a_\mu$, pion and kaon exotic widths, muon capture,
  $K_L\to\pi^0\nu\bar\nu$, $B\to X_s\gamma$ and neutral B mixing
  for one specified set of charges and couplings. Include the
  [pion and charm helicity tests](goldstino-pairs/README.md).
  Test the same couplings in $h\to\gamma\gamma$, $h\to ZZ$ and
  the oblique parameters $S,T,U$.
* **4 March 2026, conditional decay test.** The [heavy Higgs
  proposal](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r13.md#L139-L155) assumes type-II couplings,
  $\tan\beta=1$ and a pseudoscalar above the top-pair threshold.
  Away from threshold it predicts $\Gamma(A\to t\bar t)\gg
  \Gamma(A\to b\bar b)$. Include the velocity factors near threshold.
  The light-Higgs coupling ratio alone loses discrimination in the
  decoupling limit. The [same day's mass-ratio test](cabibbo_oakes.md#dated-test-and-trial-count)
  uses an independent lattice determination of $m_d/m_s$.
* At $\tan\beta=1$ the Higgs tadpoles require the two effective
  diagonal masses to coincide in the [two-doublet model](higgs_potential.md).
  If their shifts arise from bilinears with coefficients $Zy_c,Zy_b$,
  the required soft difference is $Z^2(|y_b|^2-|y_c|^2)$.
  Determine whether exchange symmetry broken by Yukawas generates
  this difference under running, or whether it must be adjusted at the
  weak scale. Test the sensitivity to the top coupling.

## How are light and heavy flavours separated?

The March ansatz used a canonical gauge kinetic function, no kinetic
mixing with flavour abelian factors and $y_{cu}=y_{cs}=0$
([assumptions](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/complete_lagrangian.md#L537-L563)). For $u,d,s$,
$\operatorname{Tr}(\hat m M)$ already includes the mass generated by
the Higgs expectation value when $m_u=y_u v_u$ and
$m_{d,s}=y_{d,s}v_d$. Promote the mass spurion to the field-dependent
one before computing Higgs vertices, avoiding a second insertion of the
same mass. [Original convention](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/yukawa_lagrangian.md#L36-L75)

* Could $y_t$ be the only fundamental Yukawa coupling? Derive a
  decoupling condition that also treats charm and bottom. The proposed
  window $300<\Lambda<1270$ MeV was illustrative. The mass hierarchy
  alone suggests $m_s<\Lambda<m_c$, and $92\sqrt{4\pi}\simeq326$ MeV.
  Match the charm-mediated vertex explicitly across this threshold.
  Explain how five labels reduce to three light dynamical flavours.
* Run the strong coupling and masses from $M_Z$ through the thresholds,
  specifying where perturbative evolution stops and which hadronic
  input replaces it. The [running calculation](../calculations/check_rg_running_qcd.py)
  tests the common-scale comparison in the root paper.
* Compare the [texture tests](ckm_perturbative.md) and [input counts](parameter_count.md)
  without treating an imposed eigenvalue ratio as a prediction of a
  mixing angle. Include the correlated effects of $m_s$ on the
  charm, bottom and top estimates.

## What selects the mass roots and the angular potential?

The signed variables $z_k$ need an operator, a symmetry and a mechanism
for the sign choice. A microscopic calculation should explain the
transition from a rank-two seed to three masses. It must also justify
why a metric written with $\sqrt{M^i_i}$, invariant under residual
vector rephasings but generally sensitive to the flavour basis, is
appropriate off the diagonal. The [metric zero](pseudomodulus_cw.md)
is a boundary. Higher powers of the field can be important there.

1. The proposed stabilizer
   $W=fX+m\phi\tilde\phi+gX\phi^2+\kappa S(gX-\sqrt3m)+\mu^2S$
   has a supersymmetric solution at $\phi=\tilde\phi=0$,
   $X=(\sqrt3m-\mu^2/\kappa)/g$, $S=-f/(\kappa g)$ for $\kappa g\ne0$.
   All derivatives vanish there. The proposed $\mu^4$ energy came
   from fixing $X$ before solving the last equation. A different
   mechanism would need a source of breaking that survives minimization.
2. On the diagonal $B=\tilde B=0$ branch the [determinant](cos9delta_derivation.md)
   imposes $v_0^6 f(\delta)^2=\Lambda^6$ for $M_k=z_k^2$ on the cone.
   A zero entry is impossible at finite scale on that branch. Can the
   [baryonic construction](nonet_baryon_branch.md) supply the initial
   zero and a definite $v_0(\delta)$ along a stable path?
3. Derive which harmonics survive, why the signs would freeze and
   whether a lattice calculation can resolve the ninth harmonic
   relative to the third. For leptons even a trial $-\cos(2\delta)$
   with minimum at $180^\circ$ would leave the observed $132.73^\circ$
   farther from it than the $135^\circ$ seed. The two quark potentials
   are compared in [issue 30](https://github.com/arivero/physres2/issues/30).
4. The [minimal spectrum](or_full_spectrum.md) has
   $\operatorname{STr}M^4=8g^2 f^2$. Find the full scalar spectrum
   after the rotation before testing this identity. Moving fermion
   roots alone does not determine it.
5. The seed $(0,2-\sqrt3,2+\sqrt3)$ has trace four, squared trace
   invariant $\operatorname{tr}(A^2)=14$ and zero determinant. Such
   diagonal examples exist in each rank-three Jordan algebra considered
   in [the proposal](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r21_sonnet.md#L20-L30).
   What would select the exceptional algebra or this spectrum?
6. Two [untested ideas](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r21_haiku.md#L45-L80)
   were a bounce in $(\delta,v_0)$ and three Lagrangian tori in a
   symplectic four-manifold. The former needs a final minimum and a
   controlled action. For the latter the symplectic form restricts to
   zero on a Lagrangian cycle. Specify another observable for a mass
   and explain how homologous cycles could give different charges.

## What would independent data test?

* Fix the candidate masses, powers, decay constants, signs and errors
  before estimating a chance probability for $m_\pi^2-m_\mu^2=f_\pi^2$.
  In the [March comparison](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/lepton_susy.md#L5-L32) the respective
  ratios to $8501$ MeV$^2$ were 0.98, 27.4, 39.8 and 3279 for
  pion–muon, kaon–muon, D–tau and B–electron. The common shift would
  give about 140.2, 1779 and 92.2 MeV for the pion, D and B.
  Include unsuccessful assignments in the trial set. The
  [four-pair question](https://github.com/arivero/physres2/issues/32) remains open.
* In each six-quark draw, test for **two triples sharing two members**
  both within 1.5% of $2/3$. Distinguish fixing $b,c$ in advance from
  selecting any shared pair. This is a proposed test. The [existing
  experiments](r2c_statistics.md) do not answer it. A separate
  lattice spectrum could test doubling and the meson comparisons.
* Test sensitivity to the denominator cutoff in the $2/9$ comparison.
  The quoted 3.1 standard deviations at 20 depend on the search
  window. The review estimates fall to about 2.5 at 50 and 2.0 at 100.
  State the tail convention. The 2.8 standard deviations of the
  nine-mass experiment fall below three. Propagate uncertainties into
  the ratio 2.0005. The descending and rescaled charm values of
  1357 and 1360 MeV were 7–8% high relative to 1270 MeV. Separate
  input choices, sign searches and the algebraic return of an earlier root.
* For [the Casimir comparison](casimir_analysis.md), derive $g_1=-f_1$
  and the normalization or count them as choices. A motivation based
  on physical polarizations would have to select an on-shell
  observable explicitly. A group branching alone does not select a
  renormalization scheme.

## Which scale controls the broken current?

An uncharged Goldstino cannot stand in for a charged Dirac muon.
A hadronic transition would need its own [operator and charge
algebra](flavour_colour_matching.md#partial-waves-and-two-uses-of-a-supercharge).
A neutrino assignment would need to account for the massless rigid
mode, universality of the broken current, the observed neutrino masses
and the invisible Z width. A neutral mode contributes to that width
only through its actual coupling. In supergravity the gravitino absorbs
the Goldstino.

The [weak-scale estimate](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/brainstorm_r17.md#L402-L444) used
$\sqrt F\sim290$ GeV and $m\sim345$ MeV, hence $F/m^2\sim7.1\times10^5$.
This conflicts with using $f_\pi$ for the same breaking scale.
The separate estimate $|\langle\bar q q\rangle|/f_\pi\sim
1.7\times10^5$ MeV$^2$ is about twenty times $8500$ MeV$^2$
with those numbers. Specify the current normalization, units and
matching before comparing either estimate with an observable.

For a concrete low-scale spectrum, evaluate thermal abundances, effects
on the neutron-to-proton ratio during nucleosynthesis, neutral relics,
axion-like states, reheating and the source of a baryon asymmetry.
Check proton decay operators and whether the chosen $SO(32)$ breaking
produces monopoles. The [junction example](junction-confinement/README.md)
tests proton decay within a specific completion.

## Manuscript checks

The [root-paper issue](https://github.com/arivero/physres2/issues/34) records the remaining GST classification,
inconsistent mass scales and the unused Frampton–Glashow entry.
Give the numerical tables consistent captions and labels. The
[draft attribution](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/paper_b_intro.md#L65-L68) of “unexplained
coincidence” and “tantalizing hint” points to M. Ratz, lecture notes
(2013), and F. Wilczek, *Nature* **439**, 547 (2006). Both remain
**unverified**. The [provisional bibliography](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/paper_b_intro.md#L244-L268)
also lists Sheppeard's 2007 thesis, Gatto, Sartori and Tonin (1968)
and Oakes (1969). Check the sources before attributing quotations.
