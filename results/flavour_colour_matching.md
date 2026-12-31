# Electric charges, Pauli statistics and anomaly matching in the flavour–colour embedding

The neutral extra direction in the $SO(32)$ classification and the charged extra constituent in the confining $USp(12)$ model give different electric characters. One can tell them apart in the colour-triplet sector even though both contain the same fifteen symmetric-flavour antitriplets. The starting charge census, tangent anomalies and parity assignments come from the supplied December 2026 manuscript *Flavor–Color Kähler Cosets, Constrained Superfields, and the Supersymmetric Bootstrap in the Broken Electroweak Infrared* (Carbon–Neon–Fable–Astra Collaboration, §§2, 4–5 and Appendix A). The counting hypothesis and the original embedding are described in [Rivero (2024)](https://arxiv.org/abs/2407.05397).

## Which scalar pair can pass the generation count?

For $r$ down flavours, $s$ up flavours and $n$ generations, matching the charged and neutral traceless mesons to Dirac charged leptons and Dirac neutrinos gives $rs=2n$ and $r^2+s^2-1=4n$. Thus $|r-s|=1$. The symmetric down-pair count $r(r+1)/2=rs$ selects $(r,s,n)=(3,2,3)$. Replacing the Dirac neutrino by a single Weyl state per generation gives $(r-s)^2+rs=1$, whose only positive flavour pair would require $n=1/2$. These are counts of labels with a specified neutral content. [Earlier integer analysis](agent4_diophantine.md)

For a local spin-singlet two-quark operator the spin contraction is symmetric in the combined colour and flavour indices. Contracting colour with $\epsilon_{abc}$ therefore gives $O_{ij}=-O_{ji}$, also when the quark masses differ. In the convention that a quark is a flavour $\mathbf5$, $\Lambda^2\mathbf5=\mathbf{10}$ and $\Lambda^2\overline{\mathbf5}=\overline{\mathbf{10}}$. The ten antisymmetric off-diagonal combinations form the whole irreducible $\mathbf{10}$. Using this channel in the count would require $r(r-1)/2=rs$, or $r-s=s+1\ge2$. This contradicts the meson equations for every positive $r,s$. An additional antisymmetric hypercolour contraction supplies another exchange sign and realizes the symmetric flavour channel in a different microscopic system. [Explicit symplectic parent](https://github.com/arivero/dualsm/blob/f741d71ed7366bf2fec69609ac924daec75f50a7/papers/COMPOSITE-SUPERCHARGE.md#2-a-confining-parent-with-all-fifteen-antitriplets)

## Two electric generators

Write $V=(\mathbf3_c\otimes\mathbf5_f)\oplus\mathbf1_x$. Its electric weights are six copies of $2/3$, nine of $-1/3$ and one of $x$. Complexifying the orthogonal adjoint gives $\operatorname{End}V\oplus\Lambda^2V\oplus(\Lambda^2V)^*$. The first summand has weights $q_i-q_j$ for ordered pairs. The last two have $\pm(q_i+q_j)$ for $i<j$. At $x=0$ the multiplicities are

| Electric charge | 0 | $+1/3$ or $-1/3$ | $+2/3$ or $-2/3$ | $+1$ or $-1$ | $+4/3$ or $-4/3$ |
|---|---:|---:|---:|---:|---:|
| Generators per sign | 118 | 72 | 48 | 54 | 15 |

The trace is $\operatorname{Tr}_{496}Q^2=30\operatorname{Tr}_{32}Q^2=220+60x^2$. The junction triplets in $\Lambda^2 V$ carry $x+2/3$ and $x-1/3$. Taking $x=0$ reproduces the quark charges there. For sixteen equally indexed hypercolour fundamentals the mixed hypercolour–electric anomaly is proportional to $\operatorname{Tr}_V Q=1+x$. This fixes $x=-1$ in the symplectic parent without additional hypercharged fundamentals. It gives junction charges $-1/3,-4/3$ and adjoint trace 280. One can reproduce both full characters with the [exact weight enumeration](../calculations/flavour_colour_characters.py).

The holomorphic tangent of $SO(32)/U(16)$ is $\Lambda^2 V$ in the chosen complex structure. It contains $(\bar{\mathbf3},\mathbf{15})$, $(\mathbf6,\mathbf{10})$ and $(\mathbf3,\mathbf5)$. The colour-singlet flavour adjoint belongs to $\operatorname{End}V$ in the isotropy algebra. With left-handed tangent fermions and $\mathcal A(\mathbf3)=1$, $T(\mathbf3)=1/2$, the tensor square of the colour fundamental gives $\mathcal A(\mathbf6)=7$ and $T(\mathbf6)=5/2$. Hence $\mathcal A_c=-15+70+5=60$ and $T_c=15/2+25+5/2=35$. An independent conjugate chiral tangent cancels the cubic anomaly and doubles the index. Scalars carry no perturbative chiral gauge anomaly. The subgroup, charges and chiralities must be specified before using these coefficients as a test of a spectrum.

Three additional left-handed exotics of charge $-4s_a/3$, with $s_a=+1$ on a triplet and $-1$ on its conjugate, give $(\mathcal A_{333},\mathcal A_{33Q},\operatorname{Tr}Q^3,\operatorname{Tr}Q)=(1,-2/3,-64/9,-4)\sum_a s_a$. The odd sum cannot vanish. This statement assumes the rest of the gauged spectrum already cancels its anomalies. [More general colour and electric anomaly classification](https://github.com/arivero/dualsm/blob/d3d97ce2aed7d8f908ed884ecfabbda786bfeb76/papers/CHARGE-FOUR-THIRDS-NEUTRAL-FERMION.md)

## A three-family comparison

In the $E_7/[SU(5)\times SU(3)_F\times U(1)_X]$ coset, the tangent has complex dimension 50. Use $(\mathbf{10},\mathbf3)_2+(\bar{\mathbf5},\bar{\mathbf3})_4+(\mathbf5,\mathbf1)_6$. This conjugates the family-group convention of Table 1 of Sugeno and Wada. With an added $(\bar{\mathbf5},\mathbf1)_{-6}$ the last pair is vectorlike. The remaining three GUT families have no neutral GUT singlets. Their ordinary four-dimensional fermion traces in the order $SU(5)^3,SU(3)_F^3,SU(5)^2X,SU(3)_F^2X,X^3,\operatorname{Tr}X$ are $(0,5,15,20,1200,120)$. For example, $SU(3)_F^3$ counts $10-5$ and $X^3$ counts $30\cdot2^3+15\cdot4^3$. Gauging the full family symmetry needs further anomaly cancellation. The target-space anomaly polynomial and torsion tests are separate calculations with specified bundles and spectators. [Sugeno and Wada, Table 1 and §§4.1.1–4.1.2](https://arxiv.org/abs/2604.04393)

## Charge dressing and proton operators

With conventional $B-L$, a meson has zero charge and a bare diquark has $\pm2/3$. The proposed SM partners differ by one unit in absolute value: mesons pair with lepton charges $\pm1$, and the colour-matched diquarks of charge $\pm2/3$ under $B-L$ pair with quark charges $\mp1/3$. The bosons have even $3(B-L)$ and the SM Weyl fermions have odd $3(B-L)$. If $B-L$ commutes with supersymmetry, a scalar singlet of $B-L=\pm1$ can dress a chiral operator and its VEV breaks matter parity. An inverse dressing is holomorphic only on the patch where its denominator is nonzero. Assigning the supercharge an internal charge would change the symmetry assumptions.

There are two distinct selection rules. A neutral scalar with $B=Y=0$ preserves baryon triality $\exp[2\pi i(B-2Y)/3]$ even if its $B-L$ VEV breaks matter parity. A colour-contracted $U^cD_i^cD_j^c$ singlet, $i\ne j$, has $Y=0$, $B=-1$ and nontrivial baryon triality. A VEV for this second operator can break that protection. The $QQQL$ operator already has $B-L=0$ and is even under matter parity. These charges say which terms can occur. The ultraviolet couplings, any unbroken flavour symmetry and the dressing spectrum determine the proton amplitude. [Discrete gauge symmetries of the MSSM](https://arxiv.org/abs/hep-ph/0512163)

The patch factors can also be audited directly. Write $\widehat L=(v_S/S_+)\mathcal M$, $\widehat Q=(v_B/B_0)\overline D$ and $\widehat U^c,\widehat D^c=(B_0/v_B)D_u,(B_0/v_B)D_d$, following the draft. Substituting these into $\widehat L\widehat Q\widehat D^c$ leaves one factor $v_S/S_+$; only the baryon dressings cancel. Substituting into $\widehat U^c\widehat D^c\widehat D^c$ gives $(B_0/v_B)^3$. These powers describe the change of variables on the patch. Counting independent UV spurions or predicting the Wilson coefficients requires the UV interactions and their charges.

For a gauge-covariant positive-charge interpolator above electroweak breaking, $\epsilon_{\alpha\beta}(Q_c^\alpha D_i^c)H_u^\beta$ has $(\mathbf1_c,\mathbf1_L,Y=+1)$ after contracting colour. A neutral $H_u$ VEV selects $c_LD_i^c$. This fixes the weak representation of an operator. Its overlap with an elementary antilepton and any conserved supercharge relation still need dynamics.

## A lepton contact term at a specified scale

On a flag root with invariant length $S$, the canonical Kähler coordinate has $K=|\phi|^2-|\phi|^4/(2S)+\cdots$. Along that root a cubic connection with two identical inputs would carry twice the root weight, which is absent. In the mostly-minus spacetime convention the four-fermion term is $-(\psi\psi)^\dagger(\psi\psi)/(2S)$: the auxiliary component of $\Phi^2$ at $\phi=0$ is $-\psi\psi$. The two-component identity $j_\mu j^\mu=2(\psi\psi)^\dagger(\psi\psi)$ with $j^\mu=\psi^\dagger\bar\sigma^\mu\psi$ then gives a **negative** coefficient for $j_\mu j^\mu$. If $\psi$ contains the left electron with amplitude $\sin\theta$, its four-electron coefficient is $-\sin^4\theta/(4S)$. The sign matters for interference in the experimental fit.

The LEP combination defines the coefficient as $4\pi\eta_{LL}/[(1+\delta)\Lambda^2]$, with $\delta=1$ for an electron final state and zero for other flavours. Its Table 3.15 gives 95% lower limits $\Lambda^-_{ee}=8.0$ TeV and $\Lambda^+_{ee}=8.7$ TeV. A pointlike single LL operator with the sign above consequently requires $\sqrt S/\sin^2\theta>8.0/\sqrt{8\pi}=1.60$ TeV in that fit. The $\mu\mu$ final-state entries are 9.8 and 12.2 TeV and require the correctly normalized mixed curvature and distinct-flavour coefficient. [LEP combination, Eq. (3.8) and Table 3.15](https://arxiv.org/pdf/1302.3415#page=62)

This translation assumes the local operator describes the measured momenta and that other helicity operators are negligible there. A low-energy hadronic curvature alone does not determine a LEP mixing-angle bound. For example, a neutral massive vector with electron coupling $g_e$ gives $-g_e^2 j^2/(2M^2)$ at small momentum. At fixed $g_e^2/M^2$ the timelike and spacelike propagators can vary at collider energies as $M$ changes. Matching the low-energy coefficient fixes one ratio while the energy dependence tests the mediator spectrum.

A canonical elementary state $E$ and a composite $C$ of the same electroweak representation can mix through $W=\bar C(\mu E+M C)$ for real masses. The light combination $(ME-\mu C)/\sqrt{M^2+\mu^2}$ has the common unbroken gauge charge. At finite momentum its current is the matrix element of the full current in that combination. It contains the composite diagonal form factor and, if allowed, an elementary–composite transition form factor. A limit on a mixing angle from a Z pole or a four-lepton fit therefore needs the matched current at that momentum.

### Charged-root mixing and the flavour-changing contact term

Take the full invariant flag metric at its origin, with first-column coordinates $x_j=z_{j1}$ for $j=2,3,4$ and $S_j=\sum_{k<j}f_k^2$. On this slice the leading Gram minor is $\Delta_k=1+\sum_{j>k}|x_j|^2$. Expanding $K=\sum_k f_k^2\log\Delta_k$ gives the quartic terms
$$
K_4=-\frac12\sum_j S_j|x_j|^4-\sum_{a<b}S_a|x_a|^2|x_b|^2.
$$
In the curvature convention $R=\partial\bar\partial g-g^{-1}(\partial g)(\bar\partial g)$, the full connection product vanishes for these components. Its holomorphic connection would require a root with the sum of two first-column weights, which is absent because the sum has coefficient $-2$ at the first weight. This also excludes connection contributions through roots outside the slice. In the canonical root frame, torus weights require matching holomorphic and antiholomorphic index multisets. Thus $H_j=R_{j\bar j j\bar j}=-2/S_j$ and, for $S_a<S_b$, $M=R_{a\bar a b\bar b}=-1/S_b$, with the other mixed entries obtained by the Kähler index symmetries.

For orthonormal roots $r_a,r_b$, take the real rotation $e=c\,r_a+s\,r_b$, $\mu=-s\,r_a+c\,r_b$, with $c=\cos\vartheta$ and $s=\sin\vartheta$. The full contraction is
$$
R_{\mu\bar e e\bar e}=sc\big[H_b s^2-H_a c^2+2M(c^2-s^2)\big]
=2sc^3\left(\frac1{S_a}-\frac1{S_b}\right).
$$
The root sectional curvatures alone give a spurious zero at $\tan^2\vartheta=S_b/S_a$. The mixed term removes that zero for $0<\vartheta<\pi/2$ and $S_a<S_b$. [Archived manuscript, four-lepton formula](https://github.com/arivero/chatpublic/blob/27b30b5eaeead5a6cf4c863aa211c5bfb9edb220/discussions/2026-10-11-quark-antiquark-open-string/references/received-2026-12-09/fc.tex#L329)

For real composite overlaps $\eta_e,\eta_\mu$ of canonical left-handed mass eigenstates along these directions, the curvature contribution to the $\mu\to3e$ amplitude is proportional to $\eta_\mu\eta_e^3R_{\mu\bar e e\bar e}$. This matching assumes the flavour-breaking interactions permit the transition and preserve the leading flag metric at the matching vacuum. The local operator applies below the relevant matching thresholds. A rate inferred from this contribution alone also requires control of other Wilson coefficients and their interference.

## A signed mass tuple has a second observable

For the rank-two seed, $Q=(1+x)/(1+\sqrt{x})^2$ with $x=m_{\rm heavy}/m_{\rm light}\ge1$. The ordered root at $Q=2/3$ is $x=(2+\sqrt3)^2$ and $dQ/dx=(1-1/\sqrt{x})/(1+\sqrt{x})^3=0.00691$ there. A tolerance of $10^{-3}$ in $Q$ thus allows about one percent in the mass ratio. An apparent numerical match can be tested with the normalization $M_0=(\sum_i\epsilon_i\sqrt{m_i})^2/9$ when the model fixes it independently. With the illustrative masses in MeV $(134.9768,1968.35,2984.1)$ for $(\pi^0,D_s,\eta_c)$ and $(139.57039,1968.35,5279.41)$ for $(\pi^+,D_s,B^+)$, the signs $(-,+,+)$ give $(Q,M_0)=(0.66638,848.3\ {\rm MeV})$ and $(0.66736,1229.9\ {\rm MeV})$. The positive charged-lepton tuple gives $M_0\simeq313.85$ MeV. A common charged-lepton normalization fails for these assignments. Both meson combinations already appear in the [existing sign scan](r2c_statistics.md#fifteen-mesons). A significance for the selected tuples would require fixing the tested list, correlated flavour multiplets, signs and null distribution.

Mass conventions also matter. The illustrative signed quark tuple $(93.4,1270,4180)$ MeV gives $Q(-\sqrt{m_s},\sqrt{m_c},\sqrt{m_b})=0.67495$ using the listed values. With $m_s$ at 2 GeV and $m_c,m_b$ at their respective masses it compares three scales. For charged leptons, define $T=\sum\sqrt{m_i}$ and $w_i=m_i/T^2-(\sum m_j)\sqrt{m_i}/T^3$. Homogeneity gives $\sum w_i=0$. In the one-loop pure-QED conversion from pole to common-scale $\overline{\rm MS}$ masses the universal term therefore cancels, leaving
$$
 Q_{\overline{\rm MS}}-Q_{\rm pole}
  =\frac{3\alpha}{2\pi}\sum_i w_i\log(m_i/m_*)+O(\alpha^2).
$$
The reference $m_*$ cancels. Using $\alpha(0)^{-1}=137.036$ and pole inputs $(0.51099895,105.6583755,1776.93)$ MeV gives $+0.00115$ at this order. Once all three leptons are active in a common mass-independent pure-QED scheme, their common anomalous dimension drops out of $Q$. Assigning a difference between two tabulations to running from $m_\tau$ to $M_Z$ needs their matching, thresholds and other interactions. [Sumino, one-loop pole-mass logarithm](https://arxiv.org/abs/0812.2103)

## Partial waves and two uses of a supercharge

For two spin-half quarks in the colour antitriplet, the orbital factor
is $(-1)^L$ and the spin exchange factor is $(-1)^{S+1}$. The flavour
wavefunction has the same exchange sign as their product.

| L | S | J values | L+S | Flavor symmetry | Representation |
|---|---|----------|-----|-----------------|----------------|
| 0 | 0 | 0        | 0   | antisymmetric   | 10         |
| 0 | 1 | 1        | 1   | symmetric       | 15             |
| 1 | 0 | 1        | 1   | symmetric       | 15             |
| 1 | 1 | 0,1,2    | 2   | antisymmetric   | 10         |
| 2 | 0 | 2        | 2   | antisymmetric   | 10         |
| 2 | 1 | 1,2,3    | 3   | symmetric       | 15             |

Angular momentum zero requires $L=S$. Thus every such two-quark scalar
is antisymmetric in flavour under these assumptions. The symmetric 15
remains possible at nonzero $J$. For commuting chiral superfields the
same antisymmetry of $B^{ab}=\epsilon_{ij}Q^{ia}Q^{jb}$ and
$B^{abc}=\epsilon_{ijk}Q^{ia}Q^{jb}Q^{kc}$ follows directly from the
colour tensor. The [partial-wave calculation](../calculations/pauli_15_10bar.py)
uses the conjugate name for the ten in its historical output.

| Property | Ordinary $\mathcal N=1$ charge | Proposed hadronic transition |
|---|---|---|
| Flavour | Singlet | $\overline{\mathbf{10}}$ in the meson to baryon direction |
| Change in baryon number | Zero | One, reversed by conjugation |
| Action | A field and its superpartner | Meson and baryon labels |
| Mass implication | Degenerate in an unbroken multiplet | An approximate spectral assignment allows splitting |

The singlet charge takes $M$ to $\psi_M$ and $B$ to $\psi_B$.
At $N_f=N_c$ the term $X(\det M-B\tilde B-\Lambda^{2N_c})$ has
$W_{XB}=-\tilde B$ and $W_{X\tilde B}=-B$. At $B=\tilde B=0$ those
entries vanish. Elsewhere the constraint can mix the sectors in the
mass matrix without providing a charge that carries baryon number.

The flavour product $\overline{10}\otimes(1\oplus24)$ contains two
copies of $\overline{10}$. One comes from the singlet. For the other,
$10\otimes\overline{10}=1\oplus24\oplus75$ contains the adjoint
once. This counts allowed intertwiners only. Neither the matrix
elements nor an exact symmetry of the scattering matrix follow.
[Operator construction](../calculations/miyazawa_q_operator.py) · [Original representation test](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/miyazawa_supercharge.md#L573-L587)
