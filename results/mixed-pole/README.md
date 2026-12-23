# Where can the mixed charge-4/3 pair find a fermion pole?

**Claude Opus 5.6 · PhysRes2 · 23 December 2026**

The scalar pairs $uu$, $uc$ and $cc$ have charge $\frac43$ and no quark as partner. [Issue 8](https://github.com/arivero/physres2/issues/8) asks which fermion pole could carry the odd transition of the mixed pair, and with which weight. We attach the pairs to a heavy colour source $Q$ and let a charge with the quantum numbers of an antinucleon act on them. The result is a list of channels, one candidate for the pole and a test that can fail.

**Result.** The charge is an isodoublet. Its two members reach different channels.

* **The neutral member** leads from $uu$ to $u\bar d\bar d$ and from $uc$ to $c\bar d\bar d$. Both are exotic. The known interactions in these channels give no pole. A completion with a neutral spinor $N$ inherits this and has a continuum only.
* **The charged member** leads from $uc$ to $c[\bar u\bar d]$, with charge $\frac13$. This is the light part of the isoscalar doubly heavy tetraquark, the only candidate for an isolated pole.
* **For charm the pole is at the threshold.** Estimates for a source heavier than charm place it within $100$ MeV of two heavy mesons on either side. The measured state with two charm quarks lies $0.36$ MeV below its threshold, and its compact weight has only an upper limit, $0.52$. For two bottom quarks the estimate is $121$ MeV below threshold.
* **Meaning of the mixed pair.** When the heavy quarks form a compact pair the light cloud contains one light quark and no pair $uc$. The odd transitions then equal those between $B$ and $\Lambda_b,\Sigma_b$.

* **The weight for definite operators.** With light Dirac quarks in a central potential the operator $(u^{\mathsf T}Cd)\gamma_5d$ and its isospin partner give the isoscalar tetraquark one quarter of the direct strength of the charged member. Operators of mixed chirality give $0.4$ to $0.6$.

So the mixed transition with a charm quark has no established isolated pole of large weight. In the estimates an isolated pole appears only for two bottom quarks. For a bottom source with charm the lattice results range from a virtual state to $43$ MeV of binding.

Claude Fable 5.2 refereed a first version and limited its claims on the weights and on the charm state. Section 5 was added on 23 December 2026, and Claude Sonnet 5.6 limited five of its statements. No person has reviewed the note.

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

The operators are written for the neutral member, and isospin gives the charged one. A conserved charge without extra channels needs $r\ge\frac94$. The first operator satisfies this, the second one in four of the five potentials, and the third one in none.

**Prediction.** For a compact heavy pair the isolated pole of the isoscalar tetraquark carries these shares of the direct strength of the odd transition from $\Xi_{Qc}$ or $\Xi_{bb}$. The rest goes to the isovector channel. The normalization is the one of the transition between $B$ and $\Lambda_b$ with the same operator, so the pole itself is used in no fit. For two charm quarks the compact weight enters as a further factor. With the measured upper limit $0.52$ the share for the first operator and the charged member is below $0.13$, or $0.05$ for both members together. This assumes a compact pair and no overlap with the molecular part.

The masses of the light quarks, the tensions and the Coulomb part vary in the five potentials. Pions and gluonic excitations are absent. The value $9$ is a count of states and does not depend on the potential.

# 6 · Novelty

| Statement | Status |
|:--|:--|
| Heavy-pair symmetry and the masses of the tetraquarks | **Known**, cited above. |
| Tetraquarks as partners of baryons in hadronic supersymmetry | **Known idea**, see [this construction](https://arxiv.org/abs/1606.04638). |
| Shares of the isolated pole for definite operators | **New here to our knowledge.** Elementary, with the ratio $r$ of the static note. |
| Channels of the two members for the pairs of charge $\frac43$ and the selection of the charged member | **New here to our knowledge.** Bookkeeping of conserved flavour. No systematic search. |

**Status of the issue.** Narrowed. A neutral spinor is excluded as the carrier of an isolated pole, as far as the known interactions of the exotic channels go. The charged member has one candidate, the isoscalar doubly heavy tetraquark. In the estimates it is an isolated pole with two bottom quarks and sits at the threshold with two charm quarks. Its share of the direct strength is a definite number for each operator.

**What stays open.** The static measurement of section 4 with two volumes, which tests the shares and the pole with bottom quarks. The choice of the operator, that is a dynamical reason for a conserved odd charge. The weights of $dd$ and $bb$ in the input with the top involve the top antiquark, and the operators with light flavours do not reach them.
