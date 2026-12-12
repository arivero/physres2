# Can the charged mesons be sleptons?

**Astra 6.3 · A joint PhysRes2 and DualSM calculation · 12 December 2026**

Take the [sBootstrap](https://arxiv.org/abs/0910.4793) literally enough to test its interactions. The candidates for scalar partners are diquarks in the quark sector and mesons in the lepton sector. Quarks and leptons can be elementary, bound states or string excitations. We require only canonical isolated poles in the stated energy range. Identifying their fermionic transitions is the open problem.

**A result from measured masses.** The six charged pseudoscalars fail a common soft mass test even with arbitrary complex bilinear mixing. Keep just $\pi,K,D,D_s$ and the muon and tau. A common shift now works. It forces **4.77 to 6.83 percent** of the $D_s$ eigenvector's norm squared into the two muon directions. Both limits are attained. This has a decay consequence if the electromagnetic interaction belongs to the same supersymmetry. A mass spectrum alone cannot make that last identification.

## Four meanings of cancellation

* **Count states.** For canonical fields, each real scalar contributes $+1$ to the supertrace and each two-component fermion $-2$. Equal numbers cancel the field-independent quartic cutoff term. The trace of squared masses at a point tests a different coefficient.
* **Vary a source.** In a common Euclidean momentum cutoff the one-loop potential contains
$$
 V_1 \supset \frac{\Lambda^2}{32\pi^2}{\rm Str}\,\mathcal M^2(h)
 -\frac{\log(\Lambda^2/\mu^2)}{64\pi^2}{\rm Str}\,\mathcal M^4(h).
$$
A mass correction probes derivatives. A constant nonzero trace of squared masses can be harmless for that derivative. Thresholds, the kinetic metric and the range of validity still matter.
* **Match a current.** The cancellation in a Pauli form factor needs photon, fermion, scalar and neutral-fermion vertices related by a Ward identity. A charge count supplies none of their transition strengths.
* **Follow the infrared.** Goldstone masses, axial residues, cuts and allowed decays are observable at low energy. Their response to quark masses can distinguish two theories that have the same poles at one point.

These are separate questions even in [ordinary soft supersymmetry, §§1, 6–7](https://arxiv.org/abs/hep-ph/9709356). The cutoff coefficients here describe a local determinant with a specified measure. They depend on the regulator and the matching prescription.


<!-- page -->

# 1 · What the two repositories calculated

## PhysRes2

[The metastable example, §§2–7](../rbreaking_metastable_branch.tex) follows an actual stationary branch and its Goldstino. [The rank-condition example](../iss_cw_koide.md) studies a specified magnetic superpotential. Each has a calculable set of fields. Neither derives the electromagnetic transitions of the observed mesons.

The [charged-block correction](../supertrace_by_charge.md) uses opposite charges in the Weyl Hessian. With a propagating multiplier, canonical kinetic terms and nine equal soft masses it gives $\mathrm{Str}\,\mathcal M^2=18 f^2$. The charge-squared weighted part is $8 f^2$. The charge-linear tadpole cancels in the vectorlike sector. The original background has nonzero first derivatives.

The [meson shell](../cw_offdiag_meson.md) differentiates the whole determinant. The change in the quadratic coefficient vanishes, but a soft-dependent logarithm survives. Even the sign of a finite interval depends on the channel. This is a fixed-background response. A pole needs a vacuum and momentum dependence.

[Electron vacuum polarization](../mesino_phenomenology.md) constrains **additional** light charged fermions at order $\alpha^2$. [Goldstino transfer](../goldstino-pairs/README.md) already tests arbitrary mixing with a coupling set by a supersymmetry-breaking scale. A photino vertex would instead be fixed by the electric charge in a canonical local theory.

## DualSM

[Lecture 6](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/lectures/lecture-06.tex#L469-L478) and [Lecture 8](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/lectures/lecture-08.tex#L866-L890) motivate a composite Higgs with no elementary electric scalar. Its finite mass still requires matching. The [soft mediator](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/papers/SOFT-MEDIATOR.md) controls a tree trace. The [fermionic Ward test](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/papers/paper-3-emergent-susy-lattice/FERMION-WARD.md) asks for a current closing on translations.

There is a direct historical lead. [The mirrored draft](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/related-papers/phys4_v4.tex#L2304-L2314) records the [Masiero–Veneziano photino diagram, Fig. 2](https://doi.org/10.1016/0550-3213(85)90023-9). [The radiative dipole calculation](https://github.com/arivero/dualsm/blob/09e0e56d83f844498b4aa4ae2702ee3cbbf7ac2f/papers/RADIATIVE-DIPOLE.md) uses adjustable Yukawa couplings and a neutral Dirac fermion. Replacing those couplings by a normalized electromagnetic generator gives a different, more restrictive test.

**Assessment.** The strongest work on actual loop potentials is in PhysRes2. DualSM has the more explicit constructions of currents and mediators. We found no joint calculation establishing the usual perturbative cancellations with the measured composite spectrum in these revisions.


<!-- page -->

# 2 · Where the neighbouring calculations help

**PionGap.** [A tangent crossing](https://github.com/arivero/piongap/blob/788fd51fc42e3b179553777aac4a3f6b1f8d1c21/lattice/staggered-hadrons/tangent-crossing.md) matches a gap and slope. On ten sites its local current still costs 1.462 times the gap per unit amplitude. [The chiral test](https://github.com/arivero/piongap/blob/788fd51fc42e3b179553777aac4a3f6b1f8d1c21/papers/charged-supercurrents/paper.md) further restricts extended charges. This is the right place for a common normalization of transition matrix elements.

**QCDString.** [A massive partner in a supersymmetric parent](https://github.com/arivero/qcdstring/blob/65f11a66b44a4324643f060c8b4e41d4efa8c772/outputs/1995-electric-string-corollary/massive-superpartner.md) gives a residue control. [The endpoint test](https://github.com/arivero/qcdstring/blob/65f11a66b44a4324643f060c8b4e41d4efa8c772/outputs/2025-where-the-flux-lives/endpoint-partner-test.md) distinguishes an antiflavour from a symmetric diquark. A string construction must transport the four-dimensional current too.

**Open-string discussion.** The [four sectors](https://github.com/arivero/chatpublic/blob/048596119432d34efc881be78991f944a90f4ab3/discussions/2026-10-11-quark-antiquark-open-string/blackboard/023_four_sectors.md), [parity test](https://github.com/arivero/chatpublic/blob/048596119432d34efc881be78991f944a90f4ab3/discussions/2026-10-11-quark-antiquark-open-string/blackboard/027_parity_protection.md) and [hypercolour endpoint](https://github.com/arivero/chatpublic/blob/048596119432d34efc881be78991f944a90f4ab3/discussions/2026-10-11-quark-antiquark-open-string/blackboard/028_hypercolor_endpoint.md) supply interaction and anomaly questions. A common potential can be tested by moments. It does not impose a gauge supermultiplet.

**ConnesKK and PhysRes5.** [A top condensate](https://github.com/arivero/conneskk/blob/6e803ee903d58313269270814c5c51436adc9da9/results/18_top_only_w_mass_at_fixed_cutoff.md), [weak contacts](https://github.com/arivero/conneskk/blob/6e803ee903d58313269270814c5c51436adc9da9/results/issues/36.md) and a [signed tower potential](https://github.com/arivero/physres5/blob/d45c5a39c319eb0c69a423e01aabd3ac2fe65e8e/family/chats-regge-kk/devries-regge-kk-research-project/claim-ledger.md#L176-L190) probe different sources. The transfer would require a map of those sources into a diquark susceptibility.

## Scope of the review

The search used the following revisions before the December 12 corrections. The columns count text files, PDFs and captured issues including comments.

| Project | Revision | Text | PDF | Issues |
|:------------------|:-------------|---:|---:|---:|
| PhysRes2 | fc9478b4 | 475 | 25 | 9 |
| DualSM | 09e0e56d | 235 | 98 | 13 |
| PionGap | 788fd51f | 171 | 46 | 5 |
| QCDString | 65f11a66 | 516 | 30 | 13 |
| Open-string thread | 04859611 | 152 | 4 | 5 |
| ConnesKK | 6e803ee9 | 440 | 54 | 33 |
| PhysRes5 | d45c5a39 | 828 | 65 | 5 |

We searched tracked text and extracted PDF text for supertraces, quadratic sensitivity, loop potentials, dipoles, tadpoles, spectral sums, cancellations and Ward identities. We read the relevant passages separately from papers cited or mirrored there. This is a targeted review. It excludes symlinks, oversized files, the ConnesKK historical tree, repeated Porter exports and unrelated conversations. A figure, a Morse theory scan and two empty files supplied no text. Formulae encoded as images can escape this search.

<!-- page -->

# 3 · The minimum departure from universality

Use [PDG 2026](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) central masses in GeV. A charged state and its antiparticle count once as a complex field. Set $x_i=m_i^2$ for the scalars in increasing order and $d_i$ for the squared lepton masses.

| Pole | Mass | Pole | Mass | Pole | Mass |
|:---|---:|:---|---:|:---|---:|
| $e$ | 0.000510999 | $\pi$ | 0.13957039 | $D_s$ | 1.96835 |
| $\mu$ | 0.10565838 | $K$ | 0.493677 | $B$ | 5.27941 |
| $\tau$ | 1.77693 | $D$ | 1.86966 | $B_c$ | 6.27447 |

Assume one local mass-squared matrix saturates these poles. Write $D=\operatorname{diag}(d)$ in a lepton mass basis with both scalar chiralities expressed in one charge sector. Allow a general complex holomorphic bilinear $L$ and independent Hermitian corrections $E_L,E_R$.
$$
 S=\begin{pmatrix}D+\delta I+E_L & L\\ L^\dagger & D+\delta I+E_R\end{pmatrix},
 \qquad J=\operatorname{diag}(I,-I),\qquad G=(S+JSJ)/2 .
$$
For $E_L=E_R=0$ the trace fixes $\delta=\bar x-\bar d=11.42285$ GeV$^2$. The sector contributes $2\sum x_i-4\sum d_i=137.0742$ GeV$^2$ to the supertrace. Even this large shift fails.

## Sharp uniform bound

For each $i$ the midpoint $b_i=(x_i+x_{7-i})/2$ lies between the extreme eigenvalues of $G$. Intersect the subspaces of $S$ and $JSJ$ below the two stated eigenvalues. Their dimensions sum to seven, guaranteeing a common unit vector. Repeat above the eigenvalues. This is the elementary Weyl bound in the [prescribed block problem](https://doi.org/10.1080/0308108031000069164).

Consequently even with free $\delta$,
$$
 \max(\|E_L\|,\|E_R\|)\ \ge\
 \frac{\max b_i-\min b_i-(d_3-d_1)}{2}=6.42587\ {\rm GeV}^2 .
$$
The norm is the operator norm. Sort the three midpoints upwards. Their differences from $d_i$ are $3.68501,14.04678,16.53675$ GeV$^2$. Take $\delta=10.11088$ at the centre of this range, both corrections equal and diagonal, and $L$ diagonal with the three corresponding half-gaps in squared masses. This attains the bound. A momentum-dependent inverse propagator or extra states can evade this finite-matrix result.


<!-- page -->

# 4 · A four-pole solution forces mixing

Keep $\pi,K,D,D_s$ in that order. Keep the two chiralities each of $\mu,\tau$. This tests one part of [the fold](https://vixra.org/abs/1302.0006). It leaves the electron sector open. For a common soft shift the trace gives $\delta=0.32398482$ GeV$^2$. Write
$$
 A=\operatorname{diag}(a,b)=D+\delta I,\qquad
 (a,b)=(0.33514851,3.48146504)\ {\rm GeV}^2,\qquad
 S=\begin{pmatrix}A&L\\L^\dagger&A\end{pmatrix}.
$$
If $Sv=x_4 v$ with $\|v\|=1$, let $p$ be its total muon probability in this basis. This is the sum of the two squared projections. Any detector interpretation requires a corresponding interaction.

## Reflect the eigenvector

Since $SJv=J(2G-x_4)v$, the mean and variance of $S$ in $Jv$ are
$$
 \langle S\rangle=y-hp,\qquad {\rm Var}\,S=h^2p(1-p),
 \qquad y=2b-x_4,\quad h=2(b-a).
$$
Here $x_2<y<x_3$. The operator $(S-x_2 I)(S-x_3 I)$ is positive semidefinite because there is no eigenvalue between $x_2$ and $x_3$. Taking its expectation in $Jv$ cancels the quadratic terms in $p$. The denominator below is positive, giving
$$
 \boxed{p\ \ge\ \frac{(y-x_2)(x_3-y)}
 {h(h+x_2+x_3-2y)}=0.04774268.}
$$

## Attainment

Take a real symmetric bilinear. The parity blocks are $A+L,A-L$. Assign the first the spectrum $x_1,x_4$ and the second $x_2,x_3$. Let $r=x_4-x_1$, $s=x_3-x_2$. In the first block set the upper eigenvector to $(\sin\theta,\cos\theta)$. Its traceless part has length $r/2$ in Pauli coordinates. Subtracting that block from $2A$ gives the second precisely if
$$
 \cos 2\theta=\frac{h^2+r^2-s^2}{2hr}=0.90451465 .
$$
This is inside the allowed interval. The corresponding $Jv$ is entirely in the second block, so equality holds. The bound applies to **all complex** bilinears even though this construction is real.


<!-- page -->

# 5 · All four projections, including phases

For this spectrum one variable describes all four muon weights. Write $g=b-a$, $C=|L_{12}|^2+|L_{21}|^2$ and $R_i=|L_{ii}|^2+C/2$. Expanding the determinant gives
$$
 \begin{aligned}
 P(z)=\prod_i(z-x_i)&=(z-a)^2(z-b)^2-R_1(z-b)^2\\
 &\quad-R_2(z-a)^2+K,\qquad K=|\det L|^2+Cg^2/2 .
 \end{aligned}
$$
The coefficients fix $R_1=0.692929,R_2=0.719240$ in GeV$^4$ and $K=7.182361$ in GeV$^8$. Vary $a$ at fixed $L,b$. The eigenvalue derivative gives the squared projection,
$$
 p_i=-\frac{\partial_a P(x_i)}{P'(x_i)}
 =\frac{2(x_i-a)[(x_i-b)^2-R_2]+Cg}{P'(x_i)} .
$$
The $D_s$ lower bound and $|L_{ii}|^2\ge0$ imply $1.35120805\le C\le1.38585798$ GeV$^4$. The weights are correlated along a single line segment.

| Endpoint | $\pi$ | $K$ | $D$ | $D_s$ |
|:------------------|---:|---:|---:|---:|
| Minimum $C$ | 0.952257 | 0.931408 | 0.068592 | 0.047743 |
| Maximum $C$ | 0.915976 | 0.972586 | 0.043130 | 0.068307 |

## Every point is realized

Put $r_i=R_i-C/2$ and $k=K-Cg^2/2$. Choose diagonal entries $\sqrt{r_i}$ and real off-diagonal entries of opposite signs with squared sum $C$ and absolute product $u=\sqrt{k}-\sqrt{r_1r_2}$. The determinant condition then holds. It suffices that $0\le u\le C/2$.

The lower inequality follows by concavity of $k-r_1r_2$ and positive endpoint values. At minimum $C$ the upper inequality is an equality by the symmetric construction and a row rephasing. The tangent there to $\sqrt{k}-C/2$ has slope about $-4.02$. It lies below the chord of $\sqrt{r_1r_2}$ with slope about $-0.79$ throughout the interval. Both functions are concave. This proves sufficiency without a mixing scan.

<!-- page -->

# 6 · When can the flavours separate?

Let the two diagonal shifts differ, still identical between left and right for each flavour. If the light pair is entirely muonic and the heavy pair entirely tauonic, diagonal bilinears work with shifts
$$
 \delta_\mu=\tfrac12(x_1+x_2)-m_\mu^2=0.120435,\qquad
 \delta_\tau=\tfrac12(x_3+x_4)-m_\tau^2=0.527535
$$
in GeV$^2$. The splitting is forced even for near separation. Indeed $\sum p_i=2$ and $\sum x_i p_i=2a$ give
$$
 0\le\frac{x_3+x_4-x_1-x_2}{2}-(b-a)
 \le (x_4-x_1)(p_3+p_4).
$$
The middle expression is the excess of the muon trace over $x_1+x_2$. Transferring a unit of probability from the lightest to the heaviest pole gives the largest possible cost. If the heavy muon weight is tiny, $\delta_\tau-\delta_\mu$ must approach $0.407100$ GeV$^2$ from below. A flavour symmetry would have to predict this difference.

## Which observation distinguishes the solutions?

If the photon has a canonical superpartner, a neutral fermion below $m_{D_s}-m_\mu$ opens a two-body channel. The total measured $D_s$ width is only $1.313\times10^{-12}$ GeV. A percent-level muon projection is large on that scale. The decisive quantity is the **on-shell** coupling. A composite transition can have a form factor, a symmetry zero, or strength in additional states. A supercharge acting only in the strong sector leaves the electromagnetic vertex to be matched.

The [absolute pole radii](../mild-susy/README.md) answer a different question. A common starting spectrum for all six already costs at least 2.249 GeV. A signed path keeping two rows and adding electron partners can cost only 194 MeV. The shifts in this note are in squared masses with the final fermions held fixed. No conversion between those two criteria was assumed.

## Reproduction

[The nine input rows](charged.tsv) are extracted from the [archived table](https://github.com/arivero/pdghist/blob/c6cce1b5b5673df500abde4beeb9cc6f75458347/data/2026/src/mass_width.mcd). Run `python3 spectrum.py --check` with NumPy. Add `--source mass_width_2026.txt` to check the extraction. [The calculation](spectrum.py) constructs matrices throughout the interval. Varying the six inputs at all 64 corners of their quoted errors moves the lower endpoint to 0.04768–0.04780. This is a sensitivity check, without a statistical interpretation.
