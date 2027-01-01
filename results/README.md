# PhysRes2 results

Start with the [research guide](../README.md) for the programme or the
[open questions](open_problems_brainstorm.md) for proposed tests. This
index identifies the source to edit for each result. A reference note can
describe a failed route. March examples use their original mass inputs
unless a later comparison says otherwise.

[Mass relations](#mass-relations) · [Multiplets and symmetry breaking](#multiplets-and-symmetry-breaking) · [Flavour and electroweak tests](#flavour-and-electroweak-tests) · [Colour and strings](#colour-and-strings) · [Porter](#porter-review) · [Closed routes](#closed-routes) · [Pending questions](#pending-questions) · [Builds](#reproduction)

## Mass relations

| Question | Reference and companion material |
|---|---|
| Which triples stand out? | [Electroweak and nine-fermion scans](ew_koide_scan.md), [trial sets, errors and meson scans](r2c_statistics.md), [30-mass comparison](meson_koide_scan.md) with reproduced ranks in [#32](https://github.com/arivero/physres2/issues/32). |
| How does the iteration end? | [Branches, echoes and failed second rescaling](r2b_extended_chain.md), [eight simultaneous triples and displacement bounds](mild-susy/README.md). |
| What changes on inversion? | [Inversion identity](dual_koide.md), [registered down-quark test](inverse-down-registration/README.md), [half-angle test](porter-inverse/README.md). |
| Which pair defines the seed? | [Charge doubling](v0_doubling.md), [Cartan rotation and sign choices](bloom_dynamics.md), [determinant harmonics](cos9delta_derivation.md). The [angular fit](https://github.com/arivero/physres2/issues/30) needs an independent source. |
| What do the numerical comparisons establish? | [Audit of the March numbers](numerical_audit.md), [Casimir equation and 582 cases](casimir_analysis.md), [cone and Casimir comparison](#closed-routes). Two quartics also meet the one-percent cut. |
| Can a symmetry protect the relation? | [Sextic potential](sextic-nonet/README.md), [exchange symmetry and threshold sign](exchange-readout/README.md), [scalar frame and weak-current moment](null-frame/README.md), [spectral resolution](null-frame/spectral-resolution.md). |
| What distinguishes equal reflected spectra? | [Integer root counts, kinetic normalization and light-mode weight](flavour_colour_matching.md#endpoint-multiplicities-and-the-physical-metric), [charged-current interference after removing the CKM phase](flavour_colour_matching.md#closing-the-charged-current-rectangle). The [two-column interaction](exchange-readout/README.md#9-a-finite-mass-interaction-at-rank-two) fixes a source in its own frame. Quark assignments remain open. |
| Which shifts preserve the spectrum? | [Soft breaking and signed exceptions](koide-review/README.md), [rank-two baryonic vacuum](nonet_baryon_branch.md), [local operators in a fold](fold-response/paper.md). |
| Which assumptions came from the original proposal? | [Unfolding input](unfolding_input.md), [coordination notes](../coordination2.md), [March authorship and decisions](../notes.md#origin-of-the-march-sections). |

## Multiplets and symmetry breaking

| Question | Reference and companion material |
|---|---|
| What does the minimal O’Raifeartaigh spectrum fix? | [Tree spectrum and splittings](or_full_spectrum.md), [determinant theorem](oraifeartaigh_detM.tex), [conditional mass chain](or_mass_relations.md). |
| What fixes the pseudomodulus? | [Coleman–Weinberg minimum, metric boundary and deformations](pseudomodulus_cw.md), [one-loop coefficients](kahler_oneloop.md), [bion coefficient](bion_kahler.md), [metric and doubling ansatz](complete_kahler.md). |
| Which R-breaking branch is stationary? | [Metastable branch](rbreaking_metastable_branch.tex). The [earlier instability calculation](bloom_instability.tex) is retained with its withdrawal. |
| What does the SQCD constraint imply? | [Seesaw, mass blocks and chiral limit](sqcd_spectrum.md), [multiplier and dynamical cases](combined_vacuum.md), [free-Higgs search](offdiag_vacuum.md), [baryon deformation](baryon_stabilization.md). A trajectory estimate alone cannot establish a lifetime. |
| What survives canonical normalization? | [Charge-resolved supertrace](supertrace_by_charge.md), [off-diagonal curvature](cw_offdiag_meson.md), [mesino bounds](mesino_phenomenology.md), [anomalous dimensions](mesino_anomdim.md). [Issue 26](https://github.com/arivero/physres2/issues/26) specifies the reference metric. The physical matching remains open. |
| Can the lepton sector be realized? | [Six hidden doublets, twelve spectators and a charged Yukawa map](lepton_lagrangian.md) and the [neutral scale bound](kahler_leptons.md). See also the [historical transcriptions](pdf_scan_round16.md). |
| Which meson partners are possible? | [Charged-mass inverse problem](cancellations/README.md), [cofactor mechanism](charged-mesons/README.md) and its [prior comparison](charged-mesons/comparison.md), [fixed neutral meson](fixed-meson/README.md) and its [prior comparison](fixed-meson/comparison.md), [chiral families](chiral-pairs/README.md). |
| What do currents and decays measure? | [One and two Goldstino sectors](goldstino-pairs/README.md) with the [original protocol](goldstino-pairs/test.md), [screened transition](screened/README.md), [level crossing](current-crossing/README.md), [continuum](current-continuum/README.md), [two-weight chain](two-weight-chain/README.md). |
| Which loop cancellations are physical? | [Four-pole construction](pole-loops/README.md), [charm slope test](charm-response/README.md), [updated hadronic curvature](hadron-curvature/README.md), [missing response window](loop-window/README.md), [axial vacuum](axial-vacuum/README.md). |

## Flavour and electroweak tests

| Question | Reference and companion material |
|---|---|
| Which inputs remain free? | [Conditional parameter counts and charge fits](parameter_count.md), [Higgs potential](higgs_potential.md), [normalization of the multiplier, singlet and μ term](lambda_normalization.md). |
| What can give CKM mixing? | [Diagonal obstruction and retired mechanisms](ckm_perturbative.md), [Cabibbo comparisons](cabibbo_oakes.md), [Fritzsch texture and inversion](fritzsch_seesaw.md), [Cartan overlap](#closed-routes). |
| Where do Yukawa couplings come from? | [Top source](top-source/README.md), [inverse Yukawa law](inverse-yukawa/README.md), [two quark to lepton maps](quark-lepton-maps/README.md). |
| How can family currents be tested? | [Gauge vacuum and endpoint test](family-current/README.md), [two portals](two-portal/README.md), [shared quark portal](common-quark/README.md), [rare lepton decays](family-decays/README.md). |
| What distinguishes the scalar bands? | [Charge-four-thirds messengers](exotic-messengers/README.md) and [three-scalar weak currents](weak-three/README.md). |

## Colour and strings

| Question | Reference and companion material |
|---|---|
| Which pair counts give three generations? | [Integer system](agent4_diophantine.md), [flavour and colour, Pauli and Miyazawa](flavour_colour_matching.md), [charge conventions](../sources/bootstrap_charges.md). |
| Which groups carry the representations? | [SO(32) branching and six-flavour tables](so32_decomposition.md), [SO(30) comparison](so30_vs_so32.md), [exceptional representations](exceptional_lift.md). [Two orthogonal factors, higher tensors and string levels](so16xso16.md). |
| What can a projection remove? | [Wilson lines and orbifolds](orientifold_projection.md), [D9 character](string-endpoints/README.md), [heterotic reflection](scalar-projection/README.md) and [manuscript](scalar-projection/scalar-projection.tex), [K3 fluxes](k3-photon/README.md) and [manuscript](k3-photon/k3-photon.tex), [four-dimensional projector](projection-twenty/README.md). |
| Can the two colours reduce to one? | [Confinement and local quiver](junction-confinement/README.md), [parallel orientifold planes](five-stacks/README.md), [four orbits](four-orbits/README.md), [mass and soft terms for the extra pair](fifth-flavour/README.md). |
| How do the two colour responses differ? | [Static source experiment and reproduction](colour-probe/README.md), [paper](colour-probe/colour-probe.tex), [protocol](colour-probe/protocol.md), [table macros](colour-probe/numbers.tex). |
| Which spinor carries the charge? | [Diquark map](diquark_fermions.md), [soft pion weights](odd-diquark/README.md), [mixed-pair pole](mixed-pole/README.md), [thermal pole tests](thermal-spinor/README.md). |
| What changes when the endpoints move? | [Mobile defect](mobile-string/README.md), [gauge string](gauge-string/paper.md), [adjoint recoil](adjoint-recoil/README.md), [pion continuum](adjoint-recoil/pion-channel.md). |

## Porter review

The [forum review](porter-review/README.md) indexes the 24 thread pages.
The [method](porter-review/method.md) and [source register](porter-review/references/README.md)
document the evidence. Edit the [data](porter-review/data/) or
[overview input](porter-review/overview.md.in) for generated material.
The four checks cover [pairing](porter-review/checks/pairing.md),
[flavour](porter-review/checks/flavour.md), [scales](porter-review/checks/scales.md)
and [strings](porter-review/checks/strings.md).

* For masses and family currents see [the potential](porter-potential/README.md),
  [two matrices](porter-matrices/README.md), [inclusive currents](porter-currents/README.md),
  [gap residues](porter-gaps/README.md) and [the inverse phase](porter-inverse/README.md).
* For composite models see [five meson rows](porter-meson/README.md),
  [resolved colour](porter-colour/README.md), [prebaryons](porter-prebaryons/README.md),
  [the signed strange root](porter-sign/README.md) and
  [the two strange channels](porter-strange/README.md).

## Closed routes

| Route | What closes it | Proof |
|---|---|---|
| CKM angles from the rotation between the Koide triples (−s,c,b) and (c,b,t) | With the March masses the rotation is 33.28° and gives \|V_us\| = \|V_cb\| = 0.262 and \|V_ub\| = 0.371, against 0.224, 0.042 and 0.0039. The roots √(m_s/m_b) = 0.149 and √(m_d/m_b) = 0.033 also miss. | [koide_ckm.md](https://github.com/arivero/physres2/blob/cee6c0c2f8be3c098d5b985accf89460e85ba373/results/koide_ckm.md#L80-L153) |
| A common geometry for the Koide cone and the Casimir equation | The roots at s = 1/2, 1, 3/2 are 0.5687, 0.7321 and 0.8205. They miss 2/3 for every choice of signs, taken as masses or as square roots. The fields are Q(√3) and Q(√3,√19). | [r3e_geometric.md](https://github.com/arivero/physres2/blob/cee6c0c2f8be3c098d5b985accf89460e85ba373/results/r3e_geometric.md) |
| Obtaining the three-row Gram pair directly from the endpoint tree or the inverse exchange branch | Identifying the u and c coordinates with four equal kinetic terms and unit edge weights gives metric diag(1,2,1) and quotient 49/81. The rank-two link is singular, while nonzero inverse matching requires both exchange links invertible. | [Metric and branch calculation](https://github.com/arivero/physres2/blob/04aa1c1cde48d23e3b8505b84aed1ff632656adf/results/flavour_colour_matching.md#L98-L130) |

## Pending questions

The December triage tracks the following outstanding checks. Preserve the
underlying calculations while the corresponding physical question remains
open. Earlier notes can contain inconsistent numbers or conventions.

| Issue | What to check | Files retained for that comparison |
|---|---|---|
| [#25](https://github.com/arivero/physres2/issues/25) | Determine the confined kinetic metric at finite breaking. The [small-breaking branch](https://github.com/arivero/physres2/issues/25#issuecomment-8269106251) and the [hierarchical Higgs vacuum](https://github.com/arivero/physres2/issues/25#issuecomment-8269543725) are controlled limits. | [Historical soft spectrum](amsb_spectrum.md), [vacuum and curvature checks](../calculations/amsb_higgs.py). The corrected positive ultraviolet sign holds per squark. |

The [historical PDF transcriptions](pdf_scan_round16.md) have no tracked
copies of the three source articles. Preserve them until the equations
can be checked.

### Resolved checks

* [#21](https://github.com/arivero/physres2/issues/21) · [Rational quotients and integral couplings](flavour_colour_matching.md#rational-amplitudes-and-integral-matrices), [finite tree matching and source weights](exchange-readout/README.md#9-a-finite-mass-interaction-at-rank-two), [charge and kinetic checks](exchange-readout/finite.py).
* [#22](https://github.com/arivero/physres2/issues/22) · [Projected disk, tensor matching and neutral-current test](string-endpoints/README.md#13--four-ramond-states-on-the-projected-disk), [residue and stabilizer checks](string-endpoints/scattering.py). The breaking sector is a four-dimensional assumption.
* [#23](https://github.com/arivero/physres2/issues/23) · [Six-doublet construction and charged messenger test](lepton_lagrangian.md), [symbolic checks](../calculations/lepton_seed.py), [spectrum](su2_oraif_spectrum.tex), [other rank](sp2_vacuum.md), [scales](lepton_sector.md) and [alternatives](lepton_alternatives.md).
* [#24](https://github.com/arivero/physres2/issues/24) · [Three-pair scan](kahler_leptons.md) and [full neutral block](lepton_yukawa.md). The trial reaches 2/3 but its middle mass stays below 3.133 MeV.
* [#26](https://github.com/arivero/physres2/issues/26) · [Reference masses and electron anomaly](mesino_phenomenology.md), [reproduction](../calculations/mesino_matching.py), [two-leg exponents](mesino_anomdim.md). The [alternate metric](particle_spectrum.md) and [projected example](particle_spectrum_opus.md) remain available. The [single-Yukawa scan](sqcd_yukawa_spectrum.md) still needs a stable diagonalization.
* [#27](https://github.com/arivero/physres2/issues/27) · The [flavour charge](agent4_diophantine.md#which-states-are-counted) includes a central term. The unification table is a comparison.
* [#28](https://github.com/arivero/physres2/issues/28) · [Unequal-mass ISS block](iss_cw_koide.md), [equal-source quartic](iss_kahler_oneloop.md), [rank condition](fterm_breaking.md) and [symmetric bounce path](iss_lifetime.md). The action gives no lifetime for the historical charm input.
* [#29](https://github.com/arivero/physres2/issues/29) · [Radial balance](stabilization_analysis.tex). The fixed determinant has zero tangent force. The varying trial map gives a saddle.
* [#30](https://github.com/arivero/physres2/issues/30) · [Angular stability](bloom_dynamics.md#angular-stability-with-all-determinant-harmonics), [harmonics](cos9delta_derivation.md) and [holonomy coefficient](bion_kahler.md). The fitted potential does not predict the phase.
* [#31](https://github.com/arivero/physres2/issues/31) · [Kaon identification and scalar operator table](fcnc_constraints.md). The old 745 MeV comparison in the [AMSB note](amsb_spectrum.md) is superseded. The formal scale is 745 TeV for the historical vector coefficient.
* [#32](https://github.com/arivero/physres2/issues/32) · [Four-pair and overlap trials](r2c_statistics.md#pion-muon-splitting-under-fixed-trial-choices), [30-mass ranks](meson_koide_scan.md), [quadratic family](r2f_quartic_uniqueness.md) and [FI convention](dterm_fi.md).
* [#33](https://github.com/arivero/physres2/issues/33) · [Charged partner of the portal](porter-review/checks/scales.md#the-coloured-portal) and [radial copies](porter-review/checks/strings.md#the-strange-comparison).
* [#34](https://github.com/arivero/physres2/issues/34) · The [manuscript corrections](open_problems_brainstorm.md#manuscript-checks) separate measured and propagated masses, the GST input and the source of the quotations.
* [#35](https://github.com/arivero/physres2/issues/35) · [SO(16) representations](so16xso16.md) and [exact character check](../calculations/so16_branching.py). The 800 and 8008 have different charges and string projections.
* [#36](https://github.com/arivero/physres2/issues/36) · The [eight passages](https://github.com/arivero/physres2/issues/36#issuecomment-8268223578) are preserved with their calculations.

### Older names in preserved calculations

Some working notes still cite March filenames in prose. The links on the
left recover the exact material these notes were discussing.

| Earlier reference at [48b66af747](https://github.com/arivero/physres2/tree/48b66af7476a767111dc94cddc6423a1d4a95d18/results) | Current reading |
|---|---|
| [Koide phases](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/koide_phases.md) and [unified superpotential](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/unified_superpotential.md) in the ISS comparison | [Angles](bloom_dynamics.md#cartan-angle-seeds-and-sign-choices), [D terms](dterm_fi.md), [chiral limit](sqcd_spectrum.md) |
| [Full spectrum](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/full_spectrum.md) in the projected spectrum | [Fixed-background comparison](combined_vacuum.md#comparing-the-earlier-numerical-spectra) and [charge blocks](supertrace_by_charge.md) |
| [O’Raifeartaigh seed](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/oraifeartaigh_koide.md), [bloom](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/bloom_mechanism.md) and [Lagrangian](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/complete_lagrangian.md) in the lepton notes | [Spectrum](or_full_spectrum.md), [seed choices](v0_doubling.md), [stationary branch](rbreaking_metastable_branch.tex) and [light Yukawa assumptions](open_problems_brainstorm.md#how-are-light-and-heavy-flavours-separated) |

## Reproduction

Run a note's `bash build.sh` from its directory with Pandoc and XeLaTeX.
The 40 wrappers read the local Markdown and the shared
[layout](layout.tex) through [build-note.sh](build-note.sh). The research
note style uses TeX Gyre Pagella, Lato and DejaVu Sans Mono. The Koide
review also uses `pdftotext`. To inspect standalone TeX without changing
the PDF, run `bash build.sh --tex > /tmp/note.tex`. For the Porter review
run `python3 -B render.py --check` and `python3 -B verify.py` from
`porter-review/`.

The March report generators write Markdown under `tmp/reports/` in
the checkout that contains the script. In particular [the small meson
scan](../calculations/meson_koide_scan.py) has its own report, separate
from the 30-mass table. Legacy plots go to `tmp/figures/<script stem>/`
so that different calculations using the same plot name stay separate.
Git ignores both directories. Historical outputs can differ from corrected
notes. Check the following calculations before using their numbers.

| Issue | Generator | Generated report |
|---|---|---|
| [#26](https://github.com/arivero/physres2/issues/26) | [Particle spectrum](particle_spectrum.py) | `particle_spectrum.md` |
| [#28](https://github.com/arivero/physres2/issues/28) | [ISS lifetime](../calculations/iss_lifetime.py) | `iss_lifetime.md` |
| [#31](https://github.com/arivero/physres2/issues/31) | [FCNC](fcnc_constraints.py) | `fcnc_constraints.md` |
| [#32](https://github.com/arivero/physres2/issues/32) | [Casimir](../calculations/casimir_eigenvalue_analysis.py) | `casimir_analysis.md` |

The [ISS one-loop check](iss_kahler_oneloop.py) replaces the old scans
in `iss_cw_computation.py` and `iss_cw_refined.py`. Both run the corrected
calculation unless explicitly invoked with `--historical`.

The [charge-block generator](../calculations/supertrace_by_charge.py)
writes its tracked file only with `--write`.

### Where the earlier calculations belong

The scripts remain at their original paths. A link identifies the
calculation behind a note. Use the note for corrections and limitations.

| Result | Calculations |
|---|---|
| [Mass scans](ew_koide_scan.md) and [sampling](r2c_statistics.md) | [Signs](../sources/koide_scan.py), [electroweak list](../calculations/ew_koide_scan.py), [mass errors](../sources/r2a_errorprop.py), [fractions](../sources/r2c_statistics_v2.py), [pseudoscalars](../calculations/meson_koide_scan.py) |
| [Iteration and grid](r2b_extended_chain.md) | [Chain](../sources/r2b_extended_chain.py), [reflection search](../sources/triplet_final.py), [grid catalogue](../sources/triplet_catalog.py) |
| [Inversion](dual_koide.md) and [doubling](v0_doubling.md) | [Inverse fit](seesaw_mechanism.py), [staged seeds](staged_koide.py), [algebra](../calculations/v0_doubling_derivation.py) |
| [Angle](bloom_dynamics.md) and [harmonics](cos9delta_derivation.md) | [Rotations](bloom_delta.py), [Yukawa coordinates](yukawa_koide.py), [Cartan](../calculations/cartan_koide_verification.py), [frozen signs](bloom_bion_potential.py), [equilibrium](../calculations/bloom_equilibrium.py), [determinant](../calculations/cos9delta_derivation.py), [phase residual](../calculations/z9_analysis_v2.py) |
| [Pair labels](flavour_colour_matching.md) and [branching](so32_decomposition.md) | [Pauli test](../calculations/pauli_15_10bar.py), [Miyazawa](../calculations/miyazawa_q_operator.py), [six flavours](su6_branching.py), [orientifold](../calculations/orientifold_15vs10.py) |
| [Pseudomodulus](pseudomodulus_cw.md) and [Kähler metric](complete_kahler.md) | [Corrected loop](pseudomodulus_cw.py), [precision values](../calculations/cw_refinements.py), [fixed-slice scan](pseudomodulus_vev.py), [earlier pole calculation](kahler_pole_potential.py), [monopoles](../calculations/monopole_kahler.py), [metric](../calculations/complete_kahler.py) |
| [Mass chain](or_mass_relations.md) and [count](parameter_count.md) | [Charge table](layered_spectrum.py), [Cartan basis](../calculations/cartan_charge_fit.py) |
| [Vacua and old spectra](combined_vacuum.md) | [Seesaw](vacuum_structure.py), [dynamical case](vacuum_stabilization.py), [fixed Yukawas](full_spectrum.py), [shifted point](nmssm_spectrum.py), [μ term](mu_term_analysis.py) |
| [Mixing](ckm_perturbative.md) and [textures](cabibbo_oakes.md) | [Hessian](ckm_perturbative.py), [condensates](ckm_analytic.py), [fixed Higgs](ckm_full_min.py), [overlap](koide_ckm.py), [Cabibbo](cabibbo_oakes.py), [Fritzsch](../calculations/fritzsch_final.py) |
| [Historical lepton and mesino comparisons](#pending-questions) | [Lepton sector](../calculations/lepton_sector_calc.py), [central block](../calculations/lepton_yukawa_calc.py), [single Yukawa](sqcd_yukawa_spectrum.py) |
| [Pion-to-charm transfer](goldstino-pairs/README.md#one-sector-helicity-test) | [Single sector](../calculations/goldstino_width_transfer.py), [two sectors](goldstino-pairs/widths.py) |
