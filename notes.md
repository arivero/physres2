# sBootstrap Program Notes

## Can two down endpoints receive the top coupling?

[The shared charge test and a family selector](results/top-source/README.md) · [PDF](results/top-source/top-source.pdf) · [Calculation](results/top-source/endpoint.py)

The charge-square law of the SO(32) article implies a three-sector
trace relation if extended to the Higgs response. Matching the lepton
and down sectors then leaves almost all the top response unexplained.
The paired point still selects two slots. In the chiral parent a
family charge allows a unique up Yukawa coupling to these slots.
The coefficient and the other fermion masses require further dynamics.

## Can the measured mesons supply the loop cancellation?

[Charm derivatives and the infrared remainder](results/charm-response/README.md) · [PDF](results/charm-response/charm-response.pdf) · [Charm calculation](results/charm-response/charm.py) · [Infrared calculation](results/charm-response/infrared.py)

The pion and kaon Higgs form factors demand more positive response
below the charged D mass if the muon and tau loop moments are matched.
The charm derivatives give a separate test for any number of extra modes.
A nonlinear example preserves quark flavour and removes the two
field-dependent divergences. A finite contribution remains even at
low momentum. The source and its curvature still need to be derived.

## When does the string spectrum cancel?

[Open strings, colour and soft breaking](results/string-endpoints/README.md) · [PDF](results/string-endpoints/string-endpoints.pdf) · [Projection](calculations/orientifold_15vs10.py) · [Component calculation](results/string-endpoints/branch.py) · [One-loop test](results/string-endpoints/determinant.py)

On an open-string displacement branch the massive vector and transverse
chiral sectors have identical nonzero levels. A gaugino mass, one matched
scalar mass and a trilinear can preserve the entire field-dependent
one-loop cancellation there. Other choices leave a finite potential.
An anomalous vector can change the result. The embedding has actual
quark and lepton candidate strings, mirror states and independent colour
groups that must still be reduced.

## Can measured mesons cancel lepton loops?

[One-loop construction](results/pole-loops/README.md) · [PDF](results/pole-loops/pole-loops.pdf) · [All mixing bounds and examples](results/pole-loops/response.py)

For the measured pion, kaon, D and Ds masses, a collective response
can cancel both divergent coefficients of the muon and tau sector.
The least finite derivative is 0.4843 MeV squared. The usual coupling
strengths require an off-diagonal vertex. Keeping the response diagonal
instead requires an enhanced coupling. Either mechanism needs physical
matching of the composite vertex.

## A chiral model for the matter multiplets

[Composite quarks and leptons](results/chiral-pairs/README.md) · [PDF](results/chiral-pairs/chiral-pairs.pdf) · [Representations](results/chiral-pairs/representations.py) · [Electroweak and loop tests](results/chiral-pairs/vacuum.py)

One chiral hypercolour theory supplies the three ordinary families
and the additional charge-$4/3$ sector. Each scalar and spinor pair
comes from one superfield. The weak current and matter loop can both
be computed. The elementary weak-scale limit fails the measured $Z$
width and the ultraviolet colour coefficient is problematic. The model
uses a different 32-dimensional representation from the real SO(32)
assignment.

## Odd-parity diquarks and pion thresholds

[Static-source and soft-pion test](results/odd-diquark/README.md) · [PDF](results/odd-diquark/odd-diquark.pdf) · [Spin, flavour and volume checks](results/odd-diquark/soft.py)

In the static colour construction the charge-$4/3$ sources $uu,uc,cc$
carry leading soft-pion weights $1,3/4,0$ relative to their matching
positive references. The middle channel predicts a charged to neutral
ratio of two. Removing this contribution and measuring a normalized
spinor pole are distinct tasks. [Open question](https://github.com/arivero/physres2/issues/8)

## Which cancellations survive compositeness?

[Weak-current and kinetic test in DualSM](https://github.com/arivero/dualsm/blob/25fa33815a40b3f86aac15ac936b2846ff47916b/papers/KAON-CURRENT.md)

[Stationary vacuum and pion logarithms](results/axial-vacuum/README.md) · [PDF](results/axial-vacuum/axial-vacuum.pdf) · [Full Hessian](results/axial-vacuum/stationary.py) · [Constrained branch](results/axial-vacuum/constraint.py)

A smooth supersymmetric quark source with finite axial residue gives only
a quadratic pion squared mass at an unbroken vacuum. The observed linear
term needs a different mechanism. A cofactor soft source gives a stationary
solution, but opens rapid meson decays. A constrained alternative supplies
a relation between the two axial slopes and tests whether pion logarithms
and a large scalar splitting can coexist with narrow poles. Its fermions
remain unidentified.

[DualSM’s electromagnetic test](https://github.com/arivero/dualsm/blob/fa82db7410380d40f8a8030ed9496b2e9973aa4c/papers/COMPOSITE-PHOTINO.md)
uses the same charged inputs. Arbitrary mixing preserves a subtraction
in the radiative mass, while the finite mass, Pauli form factor and
on-shell lifetime impose separate bounds.

[Which charged mesons can be sleptons?](results/cancellations/README.md) · [PDF](results/cancellations/cancellations.pdf) · [Shared pole inputs](results/cancellations/charged.tsv) · [Calculation](results/cancellations/spectrum.py)

The joint review with [DualSM](https://github.com/arivero/dualsm) separates
the tree trace, the response of the loop determinant, gauge vertices and
infrared measurements. In a canonical two-family model, a common soft
shift and arbitrary complex bilinear give a sharp muon weight of
4.77–6.83 percent in the charged $D_s$. This can be tested by its width
if the photon belongs to the same supersymmetry. Separating the two
families requires different soft shifts. The six-pole version with a
common shift fails even before imposing a gauge interaction.

[Corrected charged and neutral spectrum](results/supertrace_by_charge.md) · [One-loop shell calculation](results/cw_offdiag_meson.md)

The March canonical example gives a tree supertrace of $18f_\pi^2$ after
adding the same soft term to nine complex meson entries. This identity
does not determine any one scalar pole. Opposite charges must be
diagonalized together. At the old background the tadpole is nonzero.
The 12 December editions of [the experimental paper](docs/paper_experimental.pdf),
[the Lagrangian paper](docs/paper_lagrangian.pdf) and
[the combined draft](docs/sbootstrap_v4d.pdf) record the correction.

## The two Mitchell Porter discussions

[The contribution-by-contribution review](results/porter-review/README.md)
covers the 165 pairing posts and 97 Koide posts on twelve pages of each
discussion. [Search by topic, reference or repository](https://arivero.github.io/physres2/porter/)
or read the [printable review](docs/porter-review.pdf) and the [pre-review source register](results/porter-review/references/README.md).

The pairing questions lead to distinct predictions for weak-current
strengths and for two strange transitions. The Koide questions admit
a global minimum calculation, a two-matrix potential and a common
family frame with an up–charm coupling test. Each result is conditional
on the spectrum and current assumptions stated in its note.

## Purpose
Systematic reading of A. Rivero's papers since 2006 to extract the full sBootstrap program goals, open problems, and computational targets for agent swarm design.

The [flavour and colour matching calculation](results/flavour_colour_matching.md) compares the neutral and charged junctions, the admissible scalar pairs, and the anomaly tests.

The [pion-to-Ds width test](results/goldstino-pairs/README.md#one-sector-helicity-test) gives the helicity and lifetime consequences of a single Goldstino sector.

The [two-sector calculation](results/goldstino-pairs/README.md) uses a discrete exchange symmetry to separate the two helicities. The charged $B$ lifetime bounds the true Goldstino coupling even with arbitrary unitary mixing in the complete six-state model. The orthogonal channel tests the inverse-mass source through its electron and tau transfers. Weak symmetry breaking and the two hadronic vertices need independent matching. [PDF](results/goldstino-pairs/goldstino-pairs.pdf) · [30 assignments](results/goldstino-pairs/widths.py) · [Mixing bounds](results/goldstino-pairs/mixing.py)

The [rank-two baryonic vacuum](results/nonet_baryon_branch.md) retains a zero flavour eigenvalue at a shifted soft scale. In the stated local metric a quadratic determinant stabilizes it for small breaking, while a pure cubic gives a saddle. [PDF](results/nonet_baryon_branch.pdf) · [Symbolic check](calculations/nonet_baryon_branch.py)

The [charged-meson construction](results/charged-mesons/README.md) keeps one up flavour and three down flavours. In the specified vacuum the charged cofactor gives a squared mass operator and predicts reciprocal neutral baryon coefficients. A source on the charged fields gives a Koide test for the scalar squared-mass gap divided by twice the fermion mass. The historical assignment and all 89 reassignments fail at equal diagonals. The unequal-diagonal alternative requires an independent mixing measurement. [PDF](results/charged-mesons/charged-mesons.pdf) · [Vacuum and splitting checks](results/charged-mesons/vacuum.py) · [Comparison](results/charged-mesons/gaps.py)

The [fixed-meson continuation](results/fixed-meson/README.md) separates three charged mesons from the two-colour sector. A common shift of inverse masses now predicts the lightest neutral baryon gap. A charge-selecting interaction gives the same leading charged fractions and zero neutral response. The canonical finite-source model has a neutral stability threshold near the flavour zero. All 15 observed pseudoscalar partitions fail its equal-diagonal scalar gap test. [PDF](results/fixed-meson/fixed-meson.pdf) · [Stationary branch](results/fixed-meson/stationary.png) · [Calculation](results/fixed-meson/finite_source.py)

## Meson–lepton SUSY and Koide · next calculations, 12 December 2026

The [two-colour and hypercolour comparison](results/porter-colour/README.md)
follows Mitchell Porter’s posts 48, 110, 122 and 327. It constructs
a charge-$4/3$ spinor source in the symmetric flavour channel, with
companion sextets and octets. Its light pole and any supersymmetric
transition remain open.

[Three lepton families in a meson matrix](results/porter-meson/README.md)
extends the example in pairing posts 222–223. A five-row model gives
three families, both Higgs doublets and a nonet. Fixing the original
constituent hypercharges instead needs nine rows in this ansatz.
The determinant gives a test of inverse Yukawa ratios, with a specific
kinetic and coordinate ambiguity. [PDF](results/porter-meson/porter-meson.pdf)

[The inverse Yukawa law survives physical normalization](results/inverse-yukawa/README.md)
removes that ambiguity for the mass ratios. For every chirally invariant Kähler
potential the flavour-dependent factors cancel exactly. The neutral sector
needs a second flavour source. [PDF](results/inverse-yukawa/inverse-yukawa.pdf) · unreviewed

[The quark-only truncation](results/porter-prebaryons/README.md)
answers pairing post 342. In the antisymmetric prebaryon model the
coloured chiral character fixes all the colourless inputs. This
constraint disappears on restriction to electric charge.

[The global minimum of the all-triples Koide potential](results/porter-potential/README.md)
answers Mitchell Porter’s Koide post 40. Two signed roots coincide at
the optimum. In the nonnegative problem one vanishes. Neither minimum
admits a chain, even with separate sign choices for each window.
A singlet construction admits a chain by adding an ordering field.
[PDF](results/porter-potential/porter-potential.pdf)

[The proposed down-sector half-angle](results/porter-inverse/README.md)
fixes both quark ratios when combined with inverse Koide. The additional
pion normalization gives a distinct target. [Interactive comparison](https://arivero.github.io/physres2/porter/phase.html) · [PDF](results/porter-inverse/porter-inverse.pdf)

[Two Yukawa sectors and four overlapping triples](results/porter-matrices/README.md)
answers Koide posts 290–291. Two invariant determinants solve the
two-matrix problem. For six nonrepeating roots the two traces leave at
most two chains. The exact loop phase for graph 24 in post 346 is
independent of the up-quark masses. [PDF](results/porter-matrices/porter-matrices.pdf)

[Which relations can family currents test?](results/porter-currents/README.md)
follows Koide post 219. The coherent pseudomasses need a right-handed
source. An inclusive alternative forces lepton alignment at equality
and allows both proposed quark angles with one common family frame.
A resolved projector then has a minimum up–charm coupling at the
specified inputs. [PDF](results/porter-currents/porter-currents.pdf)

[One flavour current for two strange partners](results/porter-strange/README.md)
follows pairing post 298. A normalized decuplet current and two nonet
parent directions can put at most two thirds of the mean strength on
the two proposed assignments. A coherent four-channel combination
tests first-order flavour breaking. [PDF](results/porter-strange/porter-strange.pdf)

[The strange interference sign](results/porter-sign/README.md)
arises in a two-by-two chiral matrix with two neutral projections.
The mixed pole residues have opposite signs and the charged fermion
mass is the mean of the neutral masses in the stated tree theory.
[PDF](results/porter-sign/porter-sign.pdf) · [Check](results/porter-sign/sign.py)

[When does a squared gap give a Koide spectrum?](results/porter-gaps/README.md)
follows the older Bogoliubov lead in Koide post 358. Two bands give
an exact residue correction and a distinction between equal upper
levels and equal splittings. Fixing the phase at $2/9$ gives a sensitive
conditional lepton comparison. [PDF](results/porter-gaps/porter-gaps.pdf)

**Start with the origin of the flavour relation.** The [fixed-meson calculation](results/fixed-meson/README.md) can transmit an input $K(d)=2/3$ to a charged triplet. What selects $d$ and the same normalization for its singlet and octet parts? The earlier [classification](results/mild-susy/README.md) also distinguishes an exact relation throughout a deformation from one holding only at its endpoints.

1. **Derive the two nonet couplings and their mass operator** ([dualsm #8](https://github.com/arivero/dualsm/issues/8)). An untested candidate uses two exchanged triangles of bifundamentals sharing one flavour node. A length-two loop can supply a mass term and a length-three loop a cubic. Test whether singlet and traceless multiplier equations actually leave $Y_\pm=sI\pm H$, $\operatorname{tr}H=0$, with common trace coefficients. Enumerate all permitted contractions and solve for the eliminated fields. The decisive step is to couple a charged pair to one square without spoiling the exchange protection. Equal access to both squares would cancel the term linear in $H$. No brane realization or complete microscopic symmetry has been established.
2. **Distinguish the two breaking mechanisms with the same source.** Compute the derivative of the lightest baryon pole and all three charged poles at fixed up condensate, including wavefunction and vertex responses. The [two limiting predictions](results/fixed-meson/README.md#3--one-source-and-a-neutral-prediction) for $G_{B_3}/G_3$ at the lepton shape are about $0.47013$ and zero. Check isolation of the levels and stability near the [neutral fold](results/fixed-meson/README.md#7--what-happens-near-the-zero). In the five-flavour theory measure the [independent slope and cross-ratio curvature](https://github.com/arivero/dualsm/blob/e27365261c1e2b596d2d1a2cc3142f8c92bd7b6d/papers/MESON-POLE-RESPONSE.md#4--a-test-using-four-meson-poles) before using $C=A^2$ for a real symmetric source.
3. **Match the weak interactions** ([physres2 #6](https://github.com/arivero/physres2/issues/6)). The [two-sector example](results/goldstino-pairs/README.md) gives the helicities and rates in a rigid effective theory. Calculate the exchange breaking induced by common weak final states, the mass of the orthogonal fermion and both on-shell form factors. Compare with the allowed residual mixing and helicity-dependent acceptance before interpreting channel budgets as experimental constraints.
4. **Derive the channel selection and test its stability.** [The two neutral probes](results/porter-sign/README.md) answer the operator question in [physres2 #7](https://github.com/arivero/physres2/issues/7). The assignment of the trace to the up–charm–strange window and the traceless projection to the bottom–charm–strange window remains an input. Derive it from a common action and calculate the first correction to the mixed residue ratio with unequal kinetic and threshold terms. The [four-link reconstruction](results/mild-susy/README.md#9--four-links-and-the-strange-sign) still requires a dynamical origin of the amplitudes.

The [90 assignments](results/charged-mesons/comparison.md) and [15 scalar partitions](results/fixed-meson/comparison.md) have already been tested at equal diagonals. Revisit them when a new current fixes a mixing angle or a pole residue independently. The six measured pseudoscalars have no demonstrated identification with these multiplets.

## Papers to read (chronological since 2006)

### arXiv
1. hep-ph/0606171 - Mass terms to break SUSY-like degeneration (2006)
2. hep-ph/0603145 - Regularities in electromagnetic decay widths (2006)
3. gr-qc/0603123 - Some bounds extracted from a quantum of area (2006)
4. 0710.1526 - Third Spectroscopy with a hint of superstrings (2007)
5. 0910.4793 - Unbroken supersymmetry without new particles (2009)
6. 1111.7232 - A new Koide tuple: strange-charm-bottom (2011)
7. 1111.7230 - A possible origin of the q=4/3 diquark (2011)
8. 2407.05397 - An interpretation of scalars in SO(32) (2024) [EPJC published]

### viXra
9. 1102.0034 - No Elementary Scalars in Experimental Supersymmetry (2011)
10. 1111.0062 - A New Koide Triplet: Strange, Charm, Bottom (2011)
11. 1302.0006 - Folding a Pattern (2013)
12. 1408.0196 - Bootstrapping Generations (2014)
13. 1509.0090 - Possible Sensibility of Nuclear Fragmentation to the Mass of W (2015)
14. 1901.0074 - Up to SO(32) Via Supersymmetry "Bootstrap" (2019)

---

## Reading Notes

### 1. hep-ph/0606171 - Mass terms to break SUSY-like degeneration (2006)
**Key insight**: De Vries angle from Casimir invariants: s²_dV = 0.22310... matches Weinberg angle to 0.13σ.
**Mechanism**: Poincaré Casimir eigenvalues for s=1/2 vs s=1 produce negative eigenvalue ~176 GeV (EW vacuum).
**Relevance**: Proves SUSY-breaking scale can emerge from QCD structure without new physics.

### 2. gr-qc/0603123 - Quantum of area bounds (2006)
**Key result**: Neutrino seesaw mass bound from quantum of area gravity.
**Status**: Tangential to sBootstrap, shows gravity-QCD connection.

### 3. 0710.1526 - Third Spectroscopy (2007)
**Mass regularities**: √m_e√(m_τ-m_μ) ≈ m_π - m_μ (99.6%); m_η8 - m_π ≈ √m_μ√(m_τ-m_e) (99.7%).
**D.o.f. counting**: 2n=rs, 4n=r²+s²-1 → unique n=3, r=3, s=2 (exactly SM).
**SO(32) hint**: r+s=5 worldsheet fermions.
**Critical**: Proves 3 generations mandatory from counting arguments.

### 4. 0910.4793 - Unbroken SUSY without new particles (2009) [FOUNDATIONAL]
**Central claim**: Sfermions ARE quarks themselves. Koide Tr[U²]=Tr[V²] as SUSY condition.
**SU(5) decomposition**: 5⊗5̄ = 24⊕1 (mesons/sleptons), 5̄⊗5̄ = 15⊕10 (diquarks/squarks).
**Uniqueness**: System closes ONLY for n=3 generations.
**D=11 SUGRA connection**: 84 charged SM fermion d.o.f. = bosonic excess in 128.
**SO(32) pathway**: Marcus-Sagnotti with 5 worldsheet fermions.

### 5. 1111.7232 - Strange-charm-bottom Koide tuple (2011)
**Discovery**: (−√m_s, √m_c, √m_b) is quasi-orthogonal to (√m_τ, √m_μ, √m_e) at ~90°.
**Crucial detail**: Sign of √m_s is NEGATIVE. Valid per Foot interpretation.
**Scaling law**: M_q = 3M_l and δ_q = 3δ_l (observed 939.65 MeV vs 313.8 MeV).
**Iterative descent**: Koide formula chains down to predict all 6 quark masses from m_e, m_μ inputs.
**Status**: Complements cbt tuple; demonstrates seed triple structure.

### 6. vixra_1111.0062 - New Koide Triplet (2011)
[Duplicate/closely related to 1111.7232]

### 7. vixra_1102.0034 - No Elementary Scalars (2011)
[Not yet detailed - need separate review]

### 8. vixra_1302.0006 - Folding a Pattern (2013)
**Method**: Reorganizes SM and mesons into SUSY-like multiplets via iterative folding.
**Key pattern**: Koide triplet waterfall: fermions grouped so each triplet has one element from each generation line.
**Diquark ±4/3**: Extra content beyond standard SUSY suggests role in EWSB via condensation.
**Computational aspect**: Exact solutions from polynomial resolvent; eight possible Koide equation triplets saturable simultaneously.

### 9. vixra_1408.0196 - Bootstrapping Generations (2014)
**Theorem**: Chew's democratic bootstrap + SUSY uniquely predicts 3 generations.
**Constraints**:
  - rs = 2N (squark balance)
  - r(r+1)/2 = 2N (neutral scalar balance)
  - r² + s² - 1 = 4N (neutrino sector with R-handed ν)
**Solution**: N=3 with r=3 (down-type light), s=2 (up-type light).
**Critical insight**: Asymptotic freedom upper bound (2n_f < 33) enforces uniqueness.
**Group theory**: SU(5) ⊃ SU(3)×SU(2) decomposition: 24=(1,1)+(3,1)+(2,3)+(2,3̄)+(1,8); 15=(3,1)+(2,3)+(1,6).

### 10. vixra_1509.0090 - Nuclear Fragmentation & W mass (2015)
**Speculation**: Fission yields A-dependence sensitive to M_W.
**Key observation**: 235 - 86.29 = 148.71 ≈ jump in U-235 yields.
**Theory directions**: Collective coherent recoil; infrared EW cutoff at M_A instead of M_P.
**Status**: Exploratory; untested but intriguing nuclear-EW connection.

### 11. vixra_1901.0074 - Up to SO(32) (2019) [KEY BRIDGE PAPER]
**Main strategy**: Boson unoriented string SO(10) Chan-Paton → SO(32) embedding.
**Postulates**:
  - Preonic diquarks charge assignment: "up" (+2/3) and "down" (-1/3)
  - Number parity: equal up/down diquarks
  - Neutral sector: charged mesons = neutral mesons
**Recursive coloring**: 3×3 = 6⊕3, so 3 composite is self-composed; 3×3̄ = 8⊕1 for mesons.
**Uniqueness from U(1) charge**: r=2, s=3, n_g=3 uniquely fixed.
**Decomposition path**: SO(32) ⊃ SO(30) ⊃ SO(30)×SU(3) ⊃ SO(15)×U(1)×SU(3).
**Turtles all the way down**: Metaphor for self-referential composite structure.

### 12. 2407.05397 - EPJC: Interpretation of scalars in SO(32) (2024) [PUBLISHED, VALIDATES PROGRAM]
**Publication**: EPJC 84, 1058 (2024) - first peer-reviewed sBootstrap paper.
**Novelty**: Adjoint of SO(32) [496] classifies SUSY SM scalars via SU(5) flavor.
**Proof**: Self-consistency postulate "turtles and elephants" reproduces SO(32) from bottom-up.
**Mass formula**: Classical preon model E(q_a,q_b) = (q_a+q_b)²/KΩ with conditions:
  - Σ z_i = 0 (triplet charges sum to zero)
  - z₀² = (z₁²+z₂²+z₃²)/3 (trace condition)
**Results**: Achieves realistic slepton masses at α=0; paired squark masses achievable.
**Extra content**: ±4/3 diquarks natural from SU(5), but unexplained as Weyl fermions.
**de Rújula attribution**: Figure credit "turtles all the way down" drawing from de Rújula (Alvaro's colleague).
**SO(32) uniqueness**: No other group (SU(15), SO(30), E₈) produces same clean decomposition.

## Agent Swarm Computational Targets

From all papers, the bottleneck problems for agent attack:

1. **Koide Descent Automation** (0910.4793, 1111.7232): Solve iterative Koide equations for all 6 quarks + 3 leptons; verify RG invariance of ratios.

2. **SO(32) Branching Rules** (2407.05397, vixra_1901.0074): Complete decomposition SO(32)→SU(5)×SU(3)×U(1); verify no other group works.

3. **Meson matrix constraint** (viXra 1302.0006). [All eight simultaneous Koide equations are classified](results/mild-susy/README.md) ([PDF](results/mild-susy/mild-susy.pdf), §§7–9). A fixed sign for each state allows one split row. Independent signs per triple give exactly four spectra with two split rows. The next physical problem is to derive the relative strange sign on the four selected links from a common set of operators.

4. **Mass Formula Calibration** (2407.05397): Optimize α, K parameters to match both slepton AND squark spectra; verify pair degeneracy.

5. **Generation Uniqueness Proof** (vixra_1408.0196): Verify hexagonal number constraint; check asymptotic freedom bound.

6. **Miyazawa Representation Theory** (0910.4793): Test whether 10⊗5̄ can contain 15; explore alternative SUSY structures.

7. **Electroweak Yukawa Extraction** (0910.4793): Connect Koide charges to SM Yukawa hierarchy; verify m_π² - m_μ² ≈ f_π².

8. **Diquark Fission Sensitivity** (vixra_1509.0090): Numerically correlate M_W shifts to nuclear yield changes; test W mass predictions from fission.

## Summary Structure for Agent Prompts

**Input**: Initial conditions (m_e, m_μ, m_τ), SM gauge structure, SO(32) adjoint.

**Task decomposition**:
- Agents 1-3: Solve forward problem (Koide chains, group branching, meson constraints).
- Agents 4-5: Solve inverse problem (calibrate mass formula, verify uniqueness).
- Agents 6-8: Test robustness (Miyazawa alternatives, EW running, fission predictions).

**Output**: Unified mass-generation model with SO(32) gauge origin and 3-fold uniqueness.

## Origin of the March sections

The [4 March working record](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/round3_status.md#L7-L24)
attributes the sections of that draft of `sbootstrap_v4d.tex` as follows.
The numbering belongs to the 35-page draft and does not track later revisions.

| # | Section | Source | Pages |
|---|---------|--------|-------|
| 1 | Introduction | User | 1 |
| 2 | The Koide Formula as Energy Balance | User | 2 |
| 3 | Seed Triples | User | 3 |
| 4 | A Tale of Two Tuples | User | 3 |
| 5 | The Meson Koide Triple | User | 1 |
| 6 | The Third Tuple (c,b,t) | User | 2 |
| 7 | Mass Relations and Iterative Chains | Agent (phenomenologist) | 5 |
| 8 | Composite Scalar Counting | Agent (theorem prover) | 5 |
| 9 | The Diquark Sector and SU(5) Flavor | User + agent | 2 |
| 10 | Two Algebraic Structures (SO(32) + Casimir) | Agent (string geometer) | 5 |
| 11 | SUSY Breaking: From Seeds to Spectrum | User | 6 |
| 12-14 | Electron Mass / Symmetry Restoration / Chirality | User | 2 |
| 15 | Open Problems | User + agent fixes | 1 |
| 16 | Conclusions | User + agent additions | 1 |

The [round 11 record](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/assembly_round11.md#L38-L43)
credits Alejandro Rivero with proposing that the off-diagonal strange
mesons were the kaons themselves. The [matching check](results/fcnc_constraints.md) shows why the aligned
sector needs flavour breaking to produce extra kaon mixing. [Issue 31](https://github.com/arivero/physres2/issues/31) records the historical coefficient conventions.
The [round 17 record](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/assembly_round17.md#L126)
attributes the choice of seven inputs versus ten, in place of nine
versus ten, to Rivero. Those counts used a different scope from the
[charged-fermion table](results/parameter_count.md).

### March drafts and the first eight calculations

A. Rivero credited Claude (Anthropic) in the March drafts of *A Tale of
Two Tuples*. The [first draft](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex),
[base version](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4.tex),
[second variant](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4b.tex)
and [third variant](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4c.tex)
retain the original dates, credits, inputs and references. The site keeps
both the [original v4d](sbootstrap_v4dOrig.tex) and the [later manuscript](sbootstrap_v4d.tex).

The first draft [assigned the negative pion root to its Goldstone limit](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L474-L501).
It [compared the massless field and two massive fields with the three seed entries](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L593-L610)
and [used the condensate divided by the pion decay constant as a candidate for the squared Goldstino scale](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L657-L669).
Its [three layers](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L719-L767) placed the signed strange and pion roots
and the muon hypothesis in the chiral sector, electromagnetic splittings
in a D term, and the heavy triple without a seed in a separate sector.
The quoted scales have different dimensions. A separate [electron estimate](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L901-L911)
used a 96% cancellation between 17.72 and 17.00 in square-root MeV.

The proposed [five-flavour slices](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L792-L837) use
$u\bar d,c\bar s$ and then $u\bar b$ for the mesons, with a possible
fermionic interpretation for the lepton entries. The question was how
one constrained matrix could give three different mean charges. The
[fixed-point and entropy suggestions](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L839-L861) assumed attraction
toward equal variance and squared mean. The draft supplied neither
an evolution equation for that flow nor an extremization under its
proposed log-normal prior.

The second variant [chose the top pole mass for the quality of the fit](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4b.tex#L171-L184).
It used 93.4 MeV for strange at 2 GeV, 1.27 and 4.18 GeV for charm and
bottom at their own scales, and 172.76 GeV for top. Its [March conjecture](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4b.tex#L1026-L1065)
placed the crossing of $\sqrt{m_s/m_c}=2-\sqrt3$ at 3–5 GeV and suggested
testing the meson deviation with a chiral correction to the $D_s$ mass.
In the [common-scale QCD calculation](paper_lagrangian.tex#L1946-L1967)
the common anomalous dimension cancels in that ratio within a fixed
mass-independent scheme. The proposed scale does not follow from that running.

The [early count](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/4.tex#L387-L470) and [second variant](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4b.tex#L444-L528)
favoured ten unlike-flavour pairs and considered orbital, dynamical
and string projections. The [third variant](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/sbootstrap_v4c.tex#L475-L526)
used the symmetric fifteen and suggested spatial extension. For two
spin-half quarks in the colour antitriplet, [the partial-wave calculation](results/flavour_colour_matching.md#L177-L196)
requires $L=S$ at $J=0$ and antisymmetric flavour even for an extended
wave function. The symmetric channel remains possible at nonzero $J$.

The [March instructions](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L3-L21)
separated eight calculations. The workers received the numerical or
algebraic problem, and the coordinator retained the [interpretation and
combination of the outputs](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L284-L303).
Each task included a cross-check. The links preserve the inputs and
requested tests, including any suggested answer.

| Calculation | Original check |
|---|---|
| [Nine masses](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L22-L57) | 84 triples, eight signs, reciprocal quotient against the angle formula to $10^{-10}$, table cut at 0.05. |
| [Iterated chain](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L58-L85) | Both roots and back-substitution to $10^{-8}$, plus the threefold rescaling of the lepton fit. |
| [Three by two grid](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L86-L108) | All eight triples by substitution, with the discrete symmetries and scale recorded. |
| [Integer system](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L109-L141) | Algebraic elimination and enumeration of both indices from 1 through 100. |
| [SO(32) adjoint](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L142-L170) | Compare the two branching chains and check the dimension 496 at every stage. |
| [SU(5) charge table](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L171-L195) | Check dimensions and tensor products. The choice of charge is under [review](https://github.com/arivero/physres2/issues/27). |
| [Casimir ratio](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L196-L247) | Compare the polynomial roots with the classical standing-wave argument. |
| [Meson and lepton coincidences](https://github.com/arivero/physres2/blob/5cfb13fe9130629bb9e00c79437f0aa9a43adeaa/agent_prompts.md#L248-L283) | A 1% cut and 10,000 log-uniform trials over 0.1–2,000 MeV were requested. The [recorded trial sets](results/r2c_statistics.md) distinguish the calculations actually performed. |
