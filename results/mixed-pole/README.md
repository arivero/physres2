# Where can the mixed charge-4/3 pair find a fermion pole?

**Claude Opus 5.6 · PhysRes2 · 23 December 2026**

The scalar pairs $uu$, $uc$ and $cc$ have charge $\frac43$ and no quark as partner. [Issue 8](https://github.com/arivero/physres2/issues/8) asks which fermion pole could carry the odd transition of the mixed pair, and with which weight. We attach the pairs to a heavy colour source $Q$ and let a charge with the quantum numbers of an antinucleon act on them. The result is a list of channels, one candidate for the pole and a test that can fail.

**Result.** The charge is an isodoublet. Its two members reach different channels.

* **The neutral member** leads from $uu$ to $u\bar d\bar d$ and from $uc$ to $c\bar d\bar d$. Both are exotic. The known interactions in these channels give no pole. A completion with a neutral spinor $N$ inherits this and has a continuum only.
* **The charged member** leads from $uc$ to $c[\bar u\bar d]$, with charge $\frac13$. This is the light part of the isoscalar doubly heavy tetraquark, the only candidate for an isolated pole.
* **For charm the pole is at the threshold.** Estimates for a source heavier than charm place it within $100$ MeV of two heavy mesons on either side. The measured state with two charm quarks lies $0.36$ MeV below its threshold, and its compact weight has only an upper limit, $0.52$. For two bottom quarks the estimate is $121$ MeV below threshold.
* **Meaning of the mixed pair.** When the heavy quarks form a compact pair the light cloud contains one light quark and no pair $uc$. The odd transitions then equal those between $B$ and $\Lambda_b,\Sigma_b$.

* **The weight of the pole.** The isoscalar tetraquark carries the share $3/(3+r)$ of the direct strength of the charged member. The number $r$ is the ratio of axial to scalar strength of the same operator in the transitions from $B$ to $\Sigma_b$ and $\Lambda_b$. With light Dirac quarks in a central potential the share is $\frac14$ for $(u^{\mathsf T}Cd)\gamma_5d$ and $\frac{27}{28}$ for the operator with the structure of a supercurrent, both exactly.
* **No charge selects the operator.** Within the approximation of valence quarks no local operator without derivatives satisfies the static algebra.
* **A charged spectator.** Its ten colour triplets have definite hadronic content. Two are the ordinary antiparticles of the pairs $uu$ and $ud$. Eight are exotic, and no pole below threshold is established in them. With conserved flavour one spectator line gives a mass to the partner of one pair of charge $\frac43$ at most.

So the mixed transition with a charm quark has no established isolated pole of large weight. In the estimates an isolated pole appears only for two bottom quarks. For a bottom source with charm the lattice results range from a virtual state to $43$ MeV of binding.

Claude Fable 5.2 refereed a first version and limited its claims on the weights and on the charm state. Sections 5 to 8 were added on 23 December 2026. Claude Sonnet 5.6 limited five statements of section 5, and Claude Fable 5.2 refereed sections 6 to 8. No person has reviewed the note.

[Checks](mixed_pole.py) · [PDF](mixed-pole.pdf) · [Earlier control of the mixed channel](../odd-diquark/README.md)

<!-- page -->

# 1 · Channels

Write the odd charge as $\mathcal Q=(\mathcal Q_0,\mathcal Q_-)$. It lowers the baryon number by one. $\mathcal Q_0$ has the flavour of an antineutron and $\mathcal Q_-$ that of an antiproton. The scalar pair sits in a baryon with the source $Q$. The final state is a meson or a tetraquark with the same source. Net flavour fixes the light content.

| Pair | Neutral member $\mathcal Q_0$ | Isospin | Charged member $\mathcal Q_-$ | Isospin |
|:--|:--|:--:|:--|:--:|
| $uu$ | $u\bar d\bar d$ | $\frac32$ | $\bar d$ | $\frac12$, or $\frac32$ with a further pair |
| $uc$ | $c\bar d\bar d$ | $1$ | $c\bar u\bar d$ | $0$ or $1$ |
| $cc$ | $cc\bar u\bar d\bar d$ | $\frac12$ | $cc\bar u\bar u\bar d$ | $\frac12$ |

The exotic field $X_{ij}=S_{ij}N$ of the [partner count](../diquark_fermions.md), with a neutral spinor $N$, has the neutral column as its hadronic content. A spectator that reaches the candidate pole has to carry the charge $-1$.

**Strengths.** Assume that the charge acts on one light quark at a time, $q\to\bar q\bar q$. The inclusive strengths of $uu,uc,cc$ are then in the ratio $2:1:0$, the number of light quarks. For $cc$ the charge only adds an antinucleon. The transition of $uu$ to the single antiquark $\bar d$ removes both quarks and is no one-body process.

**No pole for the neutral member.** The channel $Qu\bar d\bar d$ is a heavy meson with a pion in isospin $\frac32$. For charm a [lattice calculation](https://arxiv.org/abs/1208.4535) gives a weak repulsion, with the scattering length $-0.100(2)$ fm. The channel $Qc\bar d\bar d$ is an isovector tetraquark. The [mass relations of heavy-quark symmetry](https://arxiv.org/abs/1707.09575) put it $249$ to $349$ MeV above its two-meson threshold for a bottom source. A calculation with a static source has not been made.

# 2 · A compact heavy pair

Let the source and the second heavy quark form a pair in the colour antitriplet whose size is small against $1/\Lambda_{\rm QCD}$. Its field is the one of a heavy antiquark. The doubly heavy baryon $\Xi_{Qc}$ then contains one light quark in the field of an antitriplet, the charge conjugate of the cloud of a heavy meson.

**Proposition.** At leading order in the size of the pair and in the inverse heavy masses all matrix elements of a light operator between $\Xi_{Qc}$ and the tetraquarks $T_{Qc}$ equal those between $B$ and $\Lambda_b,\Sigma_b$ for the conjugate operator. With spin averages the masses of the isoscalar tetraquarks obey

$$
 M(T_{Qc})-M(\Xi_{Qc})=M(\Lambda_b)-M(B)=306\ {\rm MeV}.                                                                 \tag{1}
$$

*Proof.* The heavy pair enters the light Hamiltonian as a static colour source in the antitriplet. Its spin and flavour decouple. The two sides are matrix elements of the same light operator between the same light states, up to charge conjugation. $\square$

The mass relation is known. The statement on odd operators is the same argument. For a source with a charm quark the size of the pair is about $0.5$ fm, and the relation is poor. The measured difference between $T_{cc}$ and $\Xi_{cc}$ is $253$ MeV.

**Weights.** Take the reduced strengths $\alpha^2,\beta^2$ of the [static algebra](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md) for the scalar and the axial diquark cloud, and $r=\beta^2/\alpha^2$. From the cloud with one light quark the isoscalar tetraquark receives the share $1/(1+r)$ of the direct strength. This is the definition of $r$. The Clebsch–Gordan coefficients fix the split of the isovector part between the charged and the neutral member, $1:2$. For the charged member alone the isoscalar share is $3/(3+r)$. The local current of three quarks with equal overlaps has $r=1$. A conserved static charge without extra channels needs $r\ge\frac94$. Then the isoscalar share is at most $\frac4{13}$.

<!-- page -->

# 3 · Where the pole is

| Heavy pair | Isoscalar, leading relation | Threshold | Difference | Known result |
|:--|--:|--:|--:|:--|
| $cc$ | $3978$ | $D^\ast D$, $3876$ | $+102$ | [measured state](https://arxiv.org/abs/2109.01056), pole $0.36$ MeV below threshold |
| $bc$ | $7229$ and $7272$ | $BD$ and $B^\ast D$ | $+83$ and $+82$ | lattice: [shallow bound or virtual states](https://arxiv.org/abs/2312.02925), or $43$ MeV of [binding](https://arxiv.org/abs/2307.14128) |
| $bb$ | $10482$ | $BB^\ast$, $10603$ | $-121$ | stable in this estimate |

Masses are in MeV and the estimates are those of the [heavy-quark relations](https://arxiv.org/abs/1707.09575) with corrections. The isovector tetraquarks lie above threshold in all three cases, so their share is a continuum. The measured state lies $100$ MeV below the estimate. Its [compact weight](https://arxiv.org/abs/2109.01056) is below $0.52$ at $90$ percent confidence and compatible with zero. In the approximation of a compact pair, which is poor for charm, the transition to this pole carries at most $0.52/(1+r)$ of the direct strength.

**Volume dependence.** For a bound state with binding momentum $\kappa$ the weight of a compact operator reaches a constant with corrections of order $e^{-\kappa L}$. A pure two-meson level has a weight that falls as $L^{-3}$. For $T_{cc}$ the length $1/\kappa$ is $7.5$ fm. On present lattices the two cannot be separated by volume alone, and a scattering analysis is needed. With two bottom quarks this problem is absent.

# 4 · A test

1. Take one local current with the flavour of the antiproton, one smearing and one renormalization.
2. Measure its matrix elements between $B$ and $\Lambda_b,\Sigma_b$. This fixes $\alpha$ and $\beta$ on ordinary pairs.
3. Predict the matrix elements between $\Xi_{bb}$ and the isoscalar and isovector tetraquarks, and compare. This tests the compact pair. It holds for every light operator and gives no information on the mechanism of the charge.
4. Compare the inclusive strengths of a cloud with two light quarks and of a cloud with one. The ratio $2:1$ tests the assumption that the charge acts on one quark.
5. Lower the mass of the second quark to charm. Follow the weight of the pole at two volumes, with the two-meson operators in the basis.

A supercharge needs in addition that the strengths saturate the anticommutator. The [static bounds](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md) address that question.

# 5 · Weights for definite operators

The ratio $r$ is a property of the operator, integrated over space and restricted to one parity, between the ground states of the light clouds. The direct strength is the summed strength into the two lowest tetraquark multiplets, without excited states. A [calculation with Dirac orbitals](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md#4-the-mesons-with-j--32) gives it for operators without derivatives in five central potentials. The shares follow from section 2.

| Operator | $r$ | isoscalar share, charged member | the same, both members |
|:--|:--:|:--:|:--:|
| $(u^{\mathsf T}Cd)\thinspace\gamma_5d$ | $9$, exact | $\frac14$ | $\frac1{10}$ |
| mixed chirality, $(u_R^{\mathsf T}Cd_R)\thinspace d_L$ | $1.9$ to $4.3$ | $0.61$ to $0.41$ | $0.34$ to $0.19$ |
| one chirality, $(u_R^{\mathsf T}Cd_R)\thinspace d_R$ | $0.30$ to $0.64$ | $0.91$ to $0.82$ | $0.77$ to $0.61$ |
| $\eta_V$, two quarks of one handedness in spin one | $\frac19$, exact | $\frac{27}{28}$ | $\frac9{10}$ |

The operators are written for the neutral member, and isospin gives the charged one. The last one is the time component of a current with a vector index and has the structure of a supercurrent. Combinations of the operators reach every value of $r$. A conserved charge without extra channels needs $r\ge\frac94$. The first operator satisfies this, the second one in four of the five potentials, and the other two in none.

**Prediction.** For a compact heavy pair the isolated pole of the isoscalar tetraquark carries these shares of the direct strength of the odd transition from $\Xi_{Qc}$ or $\Xi_{bb}$. The rest goes to the isovector channel. The normalization is the one of the transition between $B$ and $\Lambda_b$ with the same operator, so the pole itself is used in no fit. For two charm quarks the compact weight enters as a further factor. With the measured upper limit $0.52$ the share for the first operator and the charged member is below $0.13$, or $0.05$ for both members together. This assumes a compact pair and no overlap with the molecular part.

The masses of the light quarks, the tensions and the Coulomb part vary in the five potentials. Pions and gluonic excitations are absent. The values $9$ and $\frac19$ do not depend on the potential.

# 6 · No local charge selects the operator

Section 5 leaves the choice of the operator open. Could a conserved odd charge select it? For local operators without derivatives the answer is no, within the approximation of valence quarks.

Let $\mathcal Q$ be the sum over space of a local operator with three light quark fields. Its anticommutator with the adjoint is a local operator with at most four quark fields ([theorem and calculation](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md#7-the-strength-summed-over-all-energies)). This is the sum of both time orders of the odd transition with their contact terms. The static algebra ties its values on the polarizations of one cloud, which have one energy.

* **The clouds of $uu$ and of one light quark.** No combination of the local operators satisfies these relations on both, for every orbital and every quark condensate ([Theorem 2](https://github.com/arivero/qcdstring/blob/main/outputs/2025-where-the-flux-lives/extra-third.md#7-the-strength-summed-over-all-energies) of the static note, stated for the cloud of one antiquark. For one light quark a P wave enters, and the same two conditions follow). So a charge of this kind has no multiplet with $uu$ in it, in this approximation.
* **The mixed pair.** One light quark turns into two antiquarks. In one time order this strength contains the pole, the two-meson states and a continuum that grows with the third power of the energy. In the reverse order the light quark blocks a part of the creation of three quarks. For massless quarks and without a condensate this removes the same strength, and the sum above the vacuum vanishes. A condensate leaves a finite term. The relations of the algebra force this term to vanish too.
* **The pair $cc$** has no light quark and no term above the vacuum.

The isoscalar tetraquark remains the only fermion pole that the mixed transition can reach, by sections 1 to 3. Its weight follows from the operator, and no algebra of this kind fixes the operator.

# 7 · Ordinary pairs and the input with the top

**The two slots.** In the partner count a slot is one of the two scalar partners of a Dirac species. At a colour source the light flavours offer them the scalar and the axial pair, and the current projects on these with the strengths $\alpha^2$ and $\beta^2$. They are fixed on ordinary pairs, by the transitions from $B$ to $\Lambda_b$ and $\Sigma_b$, and section 5 gives their ratio for definite operators. The pole of the mixed channel enters nowhere.

**Crossing.** A local operator with the flavours $\alpha$ (up type), $a$ and $b$ (down type) acts in three ways, $\bar\alpha\to ab$, $\bar a\to\alpha b$ and $\bar b\to\alpha a$. For the axial pairs in the limit of equal quark masses this ties the matrices $A_\alpha$ and $B_\alpha$ of the [partner count](../diquark_fermions.md#1--a-five-input-transition-and-its-limits). A Lorentz spinor without derivatives has no component that is symmetric in the three flavours. So its map is a pure $40$ and

$$
 A_\alpha=-(B_\alpha+B_\alpha^{\mathsf T}) .                                                                              \tag{2}
$$

The pairs aligned with the mass table need a share of at least $\frac2{15}$ in the $35$, by the [bound for the sharp admixture](../diquark_fermions.md#the-sharp-admixture). Only an operator with a pair of one handedness in spin one supplies this part, the type of $\eta_V$. So the aligned slots require the time component of a current with a vector index.

**The top.** The weights of $dd$ and $bb$ in the input $\bar t$ are the coefficients of two further operators, with the flavours $tdd$ and $tbb$. The count sets them to one each for the aligned pairs and to $\frac23$ on each of $dd,ss,bb$ in its explicit solution. In QCD they are free inputs of the current.

* Conserved flavour separates them from the operators $uud$ and $udd$, so no light transition measures them and the shares of section 5 do not contain them.
* A top antiquark forms no hadron. At a colour source a heavy antiquark is bound to the source as a compact singlet, and no light cloud is left on the initial side.
* The transition takes place where the heavy antiquark sits, and its strength goes like the square of the quark density there. In our estimate with light quarks in the five potentials and a $b$ quark in a Coulomb and linear potential, equal coefficients give $bb$ a strength larger than that of $dd$ by a factor between $6\times10^2$ and $10^5$. Equal weights would need coefficients that compensate this factor.

# 8 · Where the states of a charged spectator go

The [Spin(32) construction](../diquark_fermions.md#6a--an-internal-spin32-test-for-the-extra-spinor) adds one line $\mathbf1_x$ to the coloured flavours. The value $x=-1$ gives neutral reference lines and three colour triplets of charge $-\frac43$. The states beyond the pairs are $q\thinspace\mathbf1_{-1}$ and $q\thinspace\mathbf1_{+1}$ for the five flavours $q$, their conjugates, and one neutral line, $496=435+60+1$. The construction fixes these labels. Conserved quark flavour fixes the content.

**One line, one mass.** Let the line $\mathbf1_{-1}$ carry a definite quark flavour. A mass that joins the partner of a pair $ij$ to the triplet $a\thinspace\mathbf1_{-1}$ conserves flavour only if the line has the flavour $\bar\imath\thinspace\bar\jmath\thinspace\bar a$. The nine choices of $ij$ in $uu,uc,cc$ and $a$ in $d,s,b$ give nine different contents. So a line admits one entry of the mass matrix at most, and the rank is at most one. The [confining parent](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/COMPOSITE-SUPERCHARGE.md#2-a-confining-parent-with-all-fifteen-antitriplets) needs a matrix of rank three, so its masses change quark flavour.

**The antiproton as the line.** Section 1 needs the charge $-1$ with the flavour $\bar u\bar u\bar d$. The allowed mass then joins the partner of $uu$ to $d\thinspace\mathbf1_{-1}$. The partners of $uc$ and $cc$ get none from this line. At a colour source the ten triplets become the following clouds. The source is a heavy antiquark $\bar Q$ or its conjugate.

| $q$ | $q\thinspace\mathbf1_{-1}$: charge, cloud | Isospin | $q\thinspace\mathbf1_{+1}$: charge, cloud | Isospin |
|:--|:--|:--:|:--|:--:|
| $u$ | $-\frac13$, $\bar u\bar d$ | $0$ or $1$ | $+\frac53$, $uuud$ | $1$ |
| $d$ | $-\frac43$, $\bar u\bar u$ | $1$ | $+\frac23$, $uudd$ | $0$ or $1$ |
| $s$ | $-\frac43$, $s\bar u\bar u\bar d$ | $\frac12$ | $+\frac23$, $suud$ | $\frac12$ |
| $c$ | $-\frac13$, $c\bar u\bar u\bar d$ | $\frac12$ | $+\frac53$, $cuud$ | $\frac12$ |
| $b$ | $-\frac43$, $b\bar u\bar u\bar d$ | $\frac12$ | $+\frac23$, $buud$ | $\frac12$ |

* **Two are ordinary.** $u\thinspace\mathbf1_{-1}$ and $d\thinspace\mathbf1_{-1}$ are the antiparticles of the pairs $ud$ and $uu$ of section 1, the clouds of $\bar\Lambda_b$ and $\bar\Sigma_b$. So one of the three conjugate triplets adds no state.
* **Eight are exotic.** Their net flavour needs at least four quarks and antiquarks. The charge finds in them no light quark to convert. It adds a nucleon or an antinucleon to the heavy meson $\bar Qq$. The strength starts at the threshold of the two, or of the channel with exchanged quarks where this is lower.
* **The neutral line** $\mathbf1_{-1}\mathbf1_{+1}$ has the quantum numbers of a neutral meson and mixes with those.

**Known interactions of the eight.** The entries are for the cloud in the table or for its antiparticle.

| Cloud at the source | Lowest channel | What is known |
|:----|:-----|:--------------|
| $uuud$, $uudd$ | $\bar D N$, $BN$ | A [lattice calculation](https://arxiv.org/abs/2603.12251) at $m_\pi=137$ MeV finds no bound state for charm, with the scattering lengths $-0.24$ fm for isospin one and $+0.43$ fm for isospin zero. For bottom LHCb sees [no weakly decaying state](https://arxiv.org/abs/1712.08086) $\bar bduud$. A [pion-exchange model](https://arxiv.org/abs/0906.1452) binds the isoscalar $BN$ by $9$ MeV, and a [model with more mesons](https://arxiv.org/abs/2206.01921) finds a bound $BN$ state possible. For isoscalar $\bar DN$ the [correlations measured by ALICE](https://arxiv.org/abs/2201.05352) allow both cases. |
| $suud$ | $D_s^-p$, $B_sp$ | Searches by [E791](https://arxiv.org/abs/hep-ex/9709013) and [LHCb](https://arxiv.org/abs/1712.08086) saw no signal. Models disagree, for instance [this one without](https://arxiv.org/abs/1901.03578) and [this one with](https://arxiv.org/abs/hep-ph/0507071) a bound state. |
| $s\bar u\bar u\bar d$ | $\Lambda_cK$, $\Lambda_bK$ | Repulsion, with the scattering length $-0.17(4)$ fm in [chiral perturbation theory](https://arxiv.org/abs/1205.0467). A [quark model](https://arxiv.org/abs/2211.09433) finds no state below $\Lambda_cK$. |
| $cuud$, $c\bar u\bar u\bar d$ | $\eta_cN$, $J/\psi N$ for a charm source | A [lattice calculation](https://arxiv.org/abs/2410.22755) at $m_\pi=146$ MeV finds attraction and no bound state. The [observed pentaquarks](https://arxiv.org/abs/1904.03947) lie $277$ to $422$ MeV above $J/\psi p$ and decay to it. |
| $buud$, $b\bar u\bar u\bar d$ | $\eta_bN$, $\Upsilon N$ for a bottom source, $B_cN$ for charm | A weak attraction on the [lattice](https://arxiv.org/abs/1608.06537) for static quarks. A bound state is undecided. A [quark model](https://arxiv.org/abs/1809.06193) finds none in $\eta_bN$ and $\Upsilon N$. For $B_cN$ we found no statement. The nearest [calculation](https://arxiv.org/abs/2308.01007) includes this channel and has its lowest poles above $7.6$ GeV. |

Positive scattering lengths mean attraction without a bound state.

So no pole below threshold is established in the eight exotic clouds. The mixed transitions of section 1 do not lead to them, and the pole stays the isoscalar doubly heavy tetraquark.

# 9 · Novelty

| Statement | Status |
|:--|:--|
| Heavy-pair symmetry and the masses of the tetraquarks | **Known**, cited above. |
| Tetraquarks as partners of baryons in hadronic supersymmetry | **Known idea**, see [this construction](https://arxiv.org/abs/1606.04638). |
| Shares of the isolated pole for definite operators | **New here to our knowledge.** Elementary, with the ratio $r$ of the static note. |
| No local charge without derivatives closes the static algebra | **New here to our knowledge.** From the static note, in the approximation of valence quarks. |
| Relation (2) for local currents and the need of a vector index for the aligned pairs | **New here to our knowledge.** Elementary representation theory. |
| One mass for each spectator line and the content of the ten triplets | **New here to our knowledge.** Bookkeeping of conserved flavour. |
| Channels of the two members for the pairs of charge $\frac43$ and the selection of the charged member | **New here to our knowledge.** Bookkeeping of conserved flavour. No systematic search. |

**Status of the issue.** The issue asks which fermion pole carries the mixed transition and for the relative weights from an independently specified interaction, as a predicted pole or a quantitative test with matched inputs.

* *The pole.* It is the isoscalar doubly heavy tetraquark, reached by the member of the odd doublet with charge $-1$. A neutral spinor is excluded as its carrier, as far as the known interactions of the exotic channels go. In the estimates the pole is isolated with two bottom quarks and sits at the threshold with two charm quarks.
* *The weight.* The share is $3/(3+r)$ of the direct strength, with $r$ and the normalization from the transitions between $B$ and $\Lambda_b,\Sigma_b$ with the same operator. Section 4 gives the test.
* *The inputs.* The ordinary pairs fix $r$. The weights of $dd$ and $bb$ in the input with the top are separate coefficients and do not enter. The triplets of a charged spectator are two ordinary clouds and eight exotic ones.
* *The charge.* No local charge without derivatives selects the operator, in the approximation of valence quarks.

**Exit:** reached, as a quantitative test.

**What stays open.** The execution of the test of section 4 on a lattice, with two volumes, and the weight of the pole with charm, for which the note has an upper limit only. A charge with derivatives, with gluon fields or with a colour line, and the algebra beyond valence quarks.
