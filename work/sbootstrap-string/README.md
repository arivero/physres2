# Can the endpoints provide the fermions?

**30 December 2026 · [Two compact couplings](paired-cubics.md) and [the simultaneous rank locus](twin-locus.md).** Two endpoint lines give a rank-two quark matrix and a charged-lepton vertex on the same internal modes. The fixed-channel tree residue ratio is $3/2$. One lepton direction and additional gauge currents survive. This is a separate bundle choice from the [29 December prerelease](https://github.com/arivero/physres2/releases/tag/sbootstrap-2026-12-29).

**29 December 2026 · Public working record.** OpenAI Codex with the repository specialists. The derivations are provisional and have not undergone independent human review. They extend questions in [A. Rivero, European Physical Journal C 84, 1058 (2024)](https://doi.org/10.1140/epjc/s10052-024-13368-3). The original paper and the later model calculations have different assumptions.

Read [Fermions at the ends of the sBootstrap string (PDF)](boundary-fermions.pdf) for the open-string vertices and [The sBootstrap string candidates (PDF)](string-goals.pdf) for the classification. The Markdown files in this directory contain the derivations and the sources behind each comparison.

The [source and build instructions](BUILD.md) cover the [open-string TeX](boundary-fermions.tex), [classification TeX](string-goals.tex), [initial research plan](rivero-plan.pdf) and [representation and lattice checks](verify_probes.py). The plan records the questions before the later calculations. The script tests the stated algebraic data and does not compute a worldsheet amplitude.

## What changed when we tried to generate the masses?

The [mass and current comparison](mass-and-current.md) derives an extra-pole bound that does not depend on fitting Wilson angles. The [broken-phase amplitudes](broken-poles.md) and [matching calculation](broken-matching.md) give the pole weights and unwanted states. The [alternative mass tensor](resonant-spectrum.md) can isolate a light quark on each selected row. Its [return amplitudes](resonant-poles.md) and [vacuum assumptions](broken-geometry.md) provide independent tests.

Two other mechanisms move the problem from internal momenta to wavefunctions. The [nonfactorized disk](magnetic-cubic.md) gives two independent quark couplings locally. The [compact bundle candidate](magnetic-global.md) gives a rank-two holomorphic coupling on a different geometry. The missing charged-lepton vertex and physical normalization remain open.

## The original open-string calculation

The open-string return vertices give ratios of 3 and 3/2 for specified polarizations. These ratios concern analytically factorized amplitudes at tree level. Extra states remain, and the simplest mass assignment contradicts the measured quark hierarchy. No single vacuum here explains the observed chiral families and their masses.

Start with the [classification and charge-counting identities](classification.md) for a comparison of the constructions. The technical notes below supply the inputs for the comparison.

The [new open-string calculation](open-return.md) tests whether the **same** selected fermions can couple to each other's scalar partners and to all three charged-lepton directions. Read it alongside [the two historical approaches](boundary-fermions.md), [the explicit Clifford realization](clifford-check.md), [the physical residues](four-h-poles.md), [the full multiplets](four-h-geometry.md) and [the exceptional frame](four-h-lift.md). The tree-level return works in this branch. Its bare mass triangle requires a leading change of physical interpretation or dynamics.

Other tested alternatives are the [odd lattice deformation](odd-lattice.md), [its physical multiplets](odd-physical.md), [the free Type I lift](odd-type-i.md), [the rank of the constituent map](cp-pair-map.md), [D5 Higgs geometry](higgs-geometry.md), [confinement after Higgsing](higgs-recursion.md), [the physical two-stack couplings](endpoint-poles.md) and [the string recoil calculation](recoil-poles.md). The Higgs vacua and the free orientifold have different open sectors.

**Working notes for the sBootstrap programme · 29 December 2026 · OpenAI Codex with the repository specialists.** These are analytical calculations and model comparisons. The full physical identification remains open.

The [early proposal](https://arxiv.org/abs/0710.1526) asks for elementary fermions in the same supersymmetry representations as composite strings. [The later letter](https://arxiv.org/abs/2407.05397) organizes scalar charges in the orthogonal adjoint. The question separating the two proposals is whether an endpoint fermion has a normalized overlap with the actual partner of a two-end scalar.

## Read the gauge weights before naming the particles

The [ConnesKK nine-dimensional endpoint](https://github.com/arivero/conneskk/blob/13a635e/STRATEGY.md#L43-L49) means four spacetime dimensions and **five** internal directions with a vectorlike colour and electromagnetic sector. In the [round-sphere construction](https://github.com/arivero/conneskk/blob/13a635e/results/issues/01.md#L300-L314) a twisted Dirac kernel is the exterior algebra of $K=\mathbf3_{-1/3}\oplus\mathbf1_{+1}$. Its degree-two part pairs two down colours with the remaining colour tensored by the determinant line. The charge assignment can follow a reduction of the symmetry. A label used as flavour in the reduced theory may have participated in a larger gauge group.

The heterotic construction first reduces ten dimensions on a circle. Five further directions are available for the reduction to four. The orbifold in these notes has a gauge bundle and discrete identifications. It does not derive the round five-sphere metric, the spinor twist or its Kaluza–Klein dynamics. The two constructions have a common representation test.

## Three checks

1. **Is the proposed pole a spacetime fermion?** [Heterotic sphere](heterotic.md), [lattice phases](lattice-vertices.md), [Type I disk](type-i.md) and [boundary vertices](junction.md). At the original reflected point the Ramond partner and the scalar have identical left gauge labels. The two paths into the exotic channel agree at the massless pole. With a fixed colour-singlet flavour probe, let $B$ denote the symmetric-flavour antitriplet and $D$ the antisymmetric-flavour sextet. At the first massive level the ratio of their elastic amplitude residues at a right angle is $2/3$ on the heterotic sphere and zero on the disk. These statements compare tree approximations at their respective string scales. They do not compare exact amplitudes at dual couplings. The single-trace relation uses the [established single-valued map](https://arxiv.org/abs/1401.1218). The heterotic double-trace term matters for the individual residues.
2. **Which charges actually survive?** Read [the reduction](reduction.md) first, then [exceptional coordinates](junction-lattice.md), [root transitions](junction-pole.md), [the geometric comparison](nine-dim.md) and [the free shift](free-shift.md). A circle enhancement puts the junction inside the first $E_8$. A different choice of colour places an entire vectorlike family in the projected matter, and distinguishes current assignments that have identical light charges. The perturbative vacuum has additional gauge currents.
3. **Which objects are the constituents?** [Type I brane geometry](brane-check.md) and [confinement](endpoint-dynamics.md) use different vacua from the pole comparison. In one rigid-curve model the 32 endpoint fields give 496 meson coordinates before the 99 couplings. Multiplication on the curve removes 360 directions by pairing them with other fields. This is a concrete impediment to keeping the full meson spectrum. The [moving string calculation](worldsheet.md) tests transport of a bound fermion in a separate auxiliary system. A static zero mode alone cannot determine a moving string’s current.

## A second way to obtain colour and a single photon

The [smooth K3 alternative](visible-current.md) takes the same electric generator into a conventional subgroup by an explicit Weyl reflection. Flux makes the other visible Abelian currents massive. This gains the required current rank at a substantial price. The six-dimensional charged matter includes 10 up, 20 down and 60 charged-lepton hypermultiplets, with no exotic charged representations in that sector. The anomaly equations explain these numbers and delimit what must change for a physical spectrum. The bundle vacuum is different from the one-family orbifold. Combining their successful properties remains a research goal.

## Two independent measurements

Measure the spin-one exchange between a down triplet averaged over its colours and a charged lepton, with both currents normalized on the same states. Under a single photon the electric residue matrix has rank one. In the proposed free shift its tree-level rank is two. This tests the physical content of the five-dimensional internal reduction even when the light charge labels agree exactly.

Separately, fix the gauge and lepton currents before locating the fermions. A pole in the product of two endpoint operators must have the normalization and supercharge Ward identities of the single-fermion pole. [DualSM](https://github.com/arivero/dualsm/blob/c3f800a/papers/ONE-CURRENT-TWO-PROBES.md#L89-L129) exhibits a case in which very little of the strength reaches the light state. [QCDString](https://github.com/arivero/qcdstring/blob/e44416c/outputs/2025-where-the-flux-lives/endpoint-rows.md#L24-L52) shows why the location of the ends matters. The exact string pole has yet to meet this test with ordinary quarks and leptons.

## Status

The immediate target is to remove the other long-range currents while preserving the matter and a measurable matrix element between the two descriptions of a partner. A complete model must also produce three families, explain the top and the fate of the exotics, and predict a quantity left out of the construction. The sketches in this folder are working material for those questions. They have been compared among the project agents and have not undergone external review.
