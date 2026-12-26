# PhysRes2 · Can the known particles form supermultiplets?

[Astra 6.3 · Research contributions of 11–12 December 2026](research-credits-2026-12-12.md)

This project tests Alejandro Rivero's [composite supersymmetry proposal](https://arxiv.org/abs/0910.4793). The scalar partners of quarks would be **diquarks**, and those of leptons would be **mesons**. The spinors could themselves be elementary particles, composites or string modes. [Folding a pattern](https://vixra.org/abs/1302.0006) suggests measuring the breaking by absolute shifts around the QCD scale.

[Explore the one-loop cancellation](https://arivero.github.io/physres2/loops.html) · [Research notes](notes.md) · [Papers](https://arivero.github.io/physres2/) · [Mitchell Porter’s 262 forum contributions](results/porter-review/README.md) · [DualSM](https://github.com/arivero/dualsm)

> **GPT-Ada, look at this!** The [exchange symmetry](results/exchange-readout/README.md) fixes the tree-level Koide coefficient $2/3$ but leaves one angle free. Can the family symmetry of three composite generations fix that angle and generate quark mixing in the same vacuum? [Take up the flavour challenge in DualSM](https://github.com/arivero/dualsm#a-flavour-challenge-for-gpt-ada).

[How many breaking operators does the Koide fold need?](results/fold-response/paper.md) · [PDF](results/fold-response/paper.pdf) · [Numerical checks](results/fold-response/). The [revised article](https://github.com/arivero/physres2/issues/13) tests successive breaking in the [mobile gauge model](results/gauge-string/paper.md). Under a 520 MeV displacement bound, the only viable partition pairs light with charm and treats bottom separately. The order can be tested using intermediate poles.

Referee checks by Claude Opus 5.5 (17 December 2026; unreviewed model checks, no human review): [mobile gauge model](results/gauge-string/review_check_opus55.py) for [issue 12](https://github.com/arivero/physres2/issues/12) and [fold article](results/fold-response/review_check_opus55.py) for [issue 13](https://github.com/arivero/physres2/issues/13). Each script rebuilds the model or the arithmetic from the manuscript definitions without the authors' scripts. The first diagonalizes a truncated many-body ring. Both reproduce the quoted numbers. The gauge article's residue relation $1-Z=\partial_dE$ holds at order $\lambda^2$ and fails at order $\lambda^4$, where the article makes no claim.

[Registered inverse down-quark prediction](results/inverse-down-registration/README.md) (9 December 2026, unreviewed). Imposed at the low scale, $K_{\rm inv}=2/3$ for $(d,s,b)$ requires $m_s/m_d=19.6944(61)$. The next isospin-breaking lattice average is the held-out test. Two proposed origins of the down-quark phase fail.

[Two Goldstino helicities from two breaking sectors](results/goldstino-pairs/README.md) (12 December 2026; §10 added 16 December, unreviewed; [issue 6](https://github.com/arivero/physres2/issues/6)). An exchange symmetry gives the pion a positive-helicity invisible channel that costs the $D_s$ only $0.00148$ of its width per unit pion fraction. For any number of sectors with massless invisible fermions and unmixed scalars, a rate lock fixes the negative-helicity $D_s$ rate at that value.

[A confined spinor with moving endpoints](results/adjoint-recoil/README.md) · [PDF](results/adjoint-recoil/README.pdf) · [Numerical test](results/adjoint-recoil/recoil.py). The electric string gives a discrete odd state in one dimension. Even a normalized transition with over 99 percent of its strength in that state can fail the energy test.

[Adding a pion channel](results/adjoint-recoil/pion-channel.md) · [PDF](results/adjoint-recoil/pion-channel.pdf) · [Finite boxes](results/adjoint-recoil/pion_channel.py). When both lowest levels approach a scattering threshold the normalized transition can tend to one as both compact residues vanish.

[Detecting an isolated spinor in a thermal box](results/thermal-spinor/README.md) · [PDF](results/thermal-spinor/thermal-spinor.pdf) · [Independent fourth reading](results/thermal-spinor/fourth_time.py). Extending both Euclidean intervals protects a subthreshold measurement against small energy differences between heavy states. Three synthetic readings in the pion channel force a shared spinor pole where every pair permits separate levels.

[Following a broken current through a level crossing](results/current-crossing/README.md) · [PDF](results/current-crossing/current-crossing.pdf). In a two-pair Fayet model a gaugino mass and a traceless flavour perturbation can be varied separately. Three unordered mass spectra predict the longitudinal current strength even at a crossing.

[Two breaking sectors with the same longitudinal supercurrent spectrum](results/current-continuum/README.md) · [PDF](results/current-continuum/current-continuum.pdf). At leading large $N$ in three dimensions the gauge and chiral models have identical normalized spinor spectra including the continuum. A flavour current distinguishes them by a factor of two in an open mass window.

## Which cancellations survive?

A one-loop cancellation survives in explicit composite models. Demonstrating it for the observed hadrons requires their **couplings**. Equal counts of bosons and fermions settle only the leading vacuum term.

| What is tested | What the calculation finds |
|---|---|
| [A common soft mass](results/cancellations/README.md) | The [corrected meson Hessian](results/supertrace_by_charge.md) gives a constant supertrace of squared masses. The field-dependent quadratic term cancels. A [logarithm survives](results/cw_offdiag_meson.md). |
| [Measured mesons and leptons](results/pole-loops/README.md) | With chosen Higgs couplings the charged π, K, D and Dₛ can cancel both growing terms of the muon and tau loop. A finite remainder survives. The solution uses a flavour-changing vertex. |
| [The QCD source](results/charm-response/README.md) | The soft pion and kaon responses fall short in the four-pole model. Additional modes and nonlinear couplings can close the sums. The charm mass derivatives test this possibility. |
| [The sign of the curvature](results/hadron-curvature/README.md) | Published lattice masses give D⁺ and Dₛ⁺ enough strength. Bosons whose mass is a sum of positive parts that grow at most linearly with the Higgs field have negative curvature. D⁺ and Dₛ⁺ are of this kind, so sets of such mesons fail at second order in the field. Baryons have the opposite sign. The argument is elementary, new here to our knowledge, and checked by a second model. |
| [Which diquarks feel the top Yukawa?](results/top-source/README.md) | The universal charge-square response misses the up-sector trace. A family symmetry singles out the conjugate of $dd$ and the $bb$ singlet for the top interaction. |
| [Diquarks and the top](https://github.com/arivero/dualsm/blob/571d060278c4d91875c9f0635ff5ef0b5a019e0a/papers/TOP-RESPONSE.md) | Six independent pointlike light triplets with the required total coupling would give an excessive Higgs width. A confined diquark needs a colour-singlet current calculation. |
| [An explicit supersymmetric parent](results/chiral-pairs/README.md) | One confining theory supplies three families of paired spinors and scalars. The observed Yukawa matrices are inputs. Its pointlike weak current predicts over 1.1 GeV of extra Z width and fails. |

## Can a scalar potential select the inverse Yukawa ratios?

[The sextic nonet test](results/sextic-nonet/README.md) · [PDF](results/sextic-nonet/sextic-nonet.pdf) · [Symbolic checks](results/sextic-nonet/check.py). The positive branch is stable, but a scalar loop moves its mass relation. A complex nine-vector can impose the null condition. The physical coupling to the family mass matrix needs a mechanism.

[A null vector and the charged partner spectrum](results/null-frame/README.md) · [PDF](results/null-frame/null-frame.pdf) · [Checks](results/null-frame/check.py). In a tree model with a scalar frame, two family spectra predict the third and a weak-current moment. A permitted scalar interaction shifts the product relation while leaving the current test intact.

## Can strings bind the pairs?

[Scalar partners in SO(32) and the exceptional heterotic string](results/scalar-projection/README.md) · [PDF](results/scalar-projection/scalar-projection.pdf) · [Exact calculation](results/scalar-projection/check.py). A reflection keeps scalar diquark modes and removes their vectors. A charge-four-thirds mode can be followed into the exceptional string with one unit of winding. At zero Wilson line the full matter sector has a different electric character.

[The photon and the colour sextets on a smooth K3](results/k3-photon/README.md) · [PDF](results/k3-photon/k3-photon.pdf) · [Exact checks](results/k3-photon/check.py). Equal positive integral counts per active flavour pair require a common gauge curvature. The two flux choices with a massless electric generator retain all the sextets.

[Separating the colour sextets with a second gauge group](results/projection-twenty/README.md) · [PDF](results/projection-twenty/projection-twenty.pdf) · [Checks](results/projection-twenty/check.py). A four-dimensional extension can give masses to all 60 sextet components while retaining the antitriplets. Its massive vector relation tests the alignment independently. The new gauge group, spectators and symmetry-breaking interaction need a microscopic origin.

[A colour test for two static quarks](results/colour-probe/README.md) · [PDF](results/colour-probe/colour-probe.pdf) · [Measurements](results/colour-probe/data). Two colour channels coupled to a third quark and the same gluonic field give different finite-time responses. The ratio is near one third in the first time window. A separate perturbative cancellation explains why this can happen before the ground state dominates.

[Five brane stacks on a toroidal orientifold](results/five-stacks/README.md) · [PDF](results/five-stacks/five-stacks.pdf) · [Integer checks](results/five-stacks/check.py). Integral classes meet the visible, hypercharge, tadpole and probe equations. No straight cycle realizes the required tensor indices, and common calibration rules out curved representatives with only parallel O6 planes in flat space.

[Giving the fifth flavour a mass and testing the soft determinant](results/fifth-flavour/README.md) · [PDF](results/fifth-flavour/fifth-flavour.pdf). The [four-orbit spectrum](results/four-orbits/README.md) contains an extra pair. Its mass is conditional on the instanton couplings. A single ordinary gauge messenger overshoots the soft ratio by a factor of five. An aligned threshold attains it at leading order and predicts a bottom–tau comparison.

[The original QCD string proposal](https://vixra.org/abs/1102.0034) motivates a [normalized endpoint transition](https://github.com/arivero/qcdstring/blob/65f11a66b44a4324643f060c8b4e41d4efa8c772/outputs/2025-where-the-flux-lives/endpoint-partner-test.md). For symmetric diquarks the [soft-pion calculation](results/odd-diquark/README.md) predicts a two-to-one charged to neutral pion weight in the mixed up–charm channel. Subtracting that cut leaves a direct [search for the fermion pole](https://github.com/arivero/physres2/issues/8). The [channels of an odd charge](results/mixed-pole/README.md) exclude a neutral spinor as the partner of the mixed pair and leave one candidate pole, the isoscalar doubly heavy tetraquark, which sits at its threshold for charm.

A [fundamental open-string model](results/string-endpoints/README.md) pairs scalar and spinor modes. A particular soft deformation keeps the massive determinant independent of the displacement at every momentum. Its two colour groups reduce to one if the [down-type colour factor confines](results/junction-confinement/README.md) with four flavours. The light spectrum then has one octet, a massless photon and equal Yukawa couplings of a down quark and a charged lepton. The completion with two families fails on proton decay unless the superpartners are far above the weak scale. A completion with one composite family among three conserves baryon and lepton number in the strong interactions. It fits on [five stacks of branes](results/junction-confinement/README.md). Their charges satisfy the local tadpole conditions with exactly four neutral strings, contain matter parity and forbid proton decay in string perturbation theory. An explicit compactification is missing. A separate [shifted tower](https://github.com/arivero/dualsm/blob/f23624702f2a5c268c44d8b94e9ff5ef990bf395/papers/STRING-THRESHOLDS.md) cancels the local term, but a common half-period shift fails on the charged masses.

## What remains to establish supersymmetry?

The [soft breaking review](results/koide-review/README.md) ([PDF](results/koide-review/review.pdf), [sources and checks](results/koide-review/scope.md)) distinguishes signed roots, inverse spectra and the motion of the SQCD vacuum. The [mild breaking classification](results/mild-susy/README.md) tests the mass shifts and the Koide relation. In a [five-row meson matrix](results/porter-meson/README.md) the lepton Yukawa couplings are inverse to a family nonet, and [this law is exact](results/inverse-yukawa/README.md) for every chirally invariant kinetic term. A single physical model still needs a normalized fermionic generator, the measured weak and electromagnetic currents, and a consistent transition from the hadronic regime to resolved constituents. The [vacuum and axial residues](results/axial-vacuum/README.md), [photino constraint](https://github.com/arivero/dualsm/blob/fa82db7410380d40f8a8030ed9496b2e9973aa4c/papers/COMPOSITE-PHOTINO.md) and [weak sign test](https://github.com/arivero/dualsm/blob/330a2c1d97944ef9a5643f7d7627ed54d79aef73/papers/WEAK-T-POSITIVITY.md) distinguish these requirements.

Each linked calculation states its assumptions, inputs and remaining questions. The contents include AI-assisted research. Original sources and independent calculations are distinguished in the individual notes.
