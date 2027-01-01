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

## Rational amplitudes and integral matrices

The following classification and witnesses are due to Dot in [issue 21](https://github.com/arivero/physres2/issues/21). Let $S=\sum q_i\ne0$, $Q=\sum q_i^2/S^2$ for three real signed amplitudes. Take $x=(q_1-q_2)/S$, $y=(q_1+q_2-2q_3)/S$. Then
$$
 6Q-2=y^2+3x^2,\qquad
 (q_1,q_2,q_3)/S=((2+y+3x)/6,(2+y-3x)/6,(1-y)/3).
$$
For rational $Q>1/3$ rational amplitudes exist exactly when every prime $p\equiv2\bmod3$ has even valuation in $6Q-2$, counting denominators. Indeed this quadratic is the norm of $y+x\sqrt{-3}$. In the Euclidean Eisenstein ring inert primes occur to even order in a norm, split primes are norms of prime elements and $3$ is a norm. Even inert powers are norms of rationals. Products and inverses give sufficiency. At $Q=1/3$ all amplitudes coincide. Smaller values are impossible. Strict positivity requires also $Q<1$. This suffices since the positive arc is nonempty by continuity from equal amplitudes towards a vertex, and lines of rational slope through one rational point yield a dense set on the conic.

In particular $Q=2/3$ would require the inert norm factor 2 to odd order. Alternatively clear denominators in $3\sum q_i^2=2S^2$. The sum $S$ is even, so the three squares sum to zero modulo four and all three are even, giving descent. For $\sum a_i=0,\ \sum a_i^2=nz^2$ this singles out three among $n\ge2$. Use $(1,-1)$ at $z=1$ and $(3,1,0,-1,-3)$ at $z=2$, then append cancelling pairs $(z,-z)$. The arithmetic does not select a physical generation count.

**Mass ratios.** Suppose a common rescaling makes $m_i=q_i^2$ rational and $1/3\le Q<1$ is rational. Write $A=\sum m_i$ and $c=(Q^{-1}-1)A/2=\sum_{i<j}q_iq_j>0$. Squaring $c-q_1q_2=q_3(q_1+q_2)$ gives
$$
 2(c+m_3)q_1q_2=c^2+m_1m_2-m_3(m_1+m_2).
$$
The coefficient is positive. Cycling and dividing by a nonzero $m_j$ gives rational amplitude ratios. The converse follows by squaring rational amplitudes. Thus the same criterion applies in this range, excluding exact direct and inverse Koide for three positive rational mass ratios.

**Integral couplings.** A positive symmetric integer amplitude matrix can still have algebraic eigenvalues. The matrix
$$
 M=\begin{pmatrix}2&1&2\\1&5&4\\2&4&5\end{pmatrix}
$$
has leading minors $2,9,9$, trace 12, squared trace norm 96 and irreducible characteristic polynomial $t^3-12t^2+24t-9$ by the rational root test. Its trace is minimal in the positive definite symmetric integer class. The trace identity implies divisibility by three, and $\operatorname{tr}M^2\equiv\operatorname{tr}M\bmod2$ forces even trace. At trace six the diagonal partitions $(2,2,2),(1,2,3),(1,1,4)$ require the three off-diagonal squares to sum to $6,5,3$ respectively. In the first and last a principal minor vanishes. In the middle the magnitudes are $2,1,0$. Only the $(2,3)$ diagonal pair can take the 2, leaving determinant zero or negative. This is a witness for the trace, with no mass fit or scale choice.

## Endpoint multiplicities and the physical metric

A rank-two Gram amplitude on the Koide cone fixes the **reflected mass ratios**. Those ratios alone leave the row multiplicities and the current couplings undetermined. This test extends [the integral matrix question](https://github.com/arivero/physres2/issues/21). Work in units of one common amplitude and assume masses proportional to squared eigenvalues.

Write $a=e_1-e_2$, $b=e_2-e_3$. Restrict the rows to the six shortest vectors of $A_2$. Their three unoriented lines have representatives $a,b,a+b$. In orthonormal coordinates let $x,y,z$ count the rows on those lines with unit weight. More generally they give their total weights for a diagonal row metric. Set $S=x+y+z>0$, $P=xy+yz+zx$ and
$$
 L=xaa^T+ybb^T+z(a+b)(a+b)^T,\qquad
 R=\frac{2\operatorname{tr}L}{3}I-L .
$$
Each row has squared length two and any two different lines have squared inner product one. Thus $L\mathbf1=0$, $\operatorname{tr}L=2S$ and $\operatorname{tr}(L^2)=4S^2-6P$. Reflection preserves both traces. Consequently
$$
 \det(\lambda I-L)=\lambda(\lambda^2-2S\lambda+3P),\qquad
 \frac{\operatorname{tr}(L^2)}{(\operatorname{tr}L)^2}=\frac23
 \quad\Longleftrightarrow\quad 9P=2S^2 .
$$
On this locus the two nonzero eigenvalues are $S(3\pm\sqrt3)/3$. This part needs only rank two, positive trace and the trace relation. The same quadratic follows from the first two traces of any such real symmetric matrix.

**Integer multiplicities.** With $z=0$ the condition factors as $(2x-y)(x-2y)=0$. With exactly three equally weighted root rows, $S=3$ and $P=2$ force $(2,1,0)$ up to permutation. With all three lines present, $(15,4,2)$ gives $S=21$, $P=98$ and $9P=882=2S^2$. Dividing this second $L$ by seven gives the first spectrum and the same reflected spectrum.

In fact 21 is the **smallest** row count with all three lines present. For integer counts $3\mid S$. Put $n=S/3$, $X=x-n$, $Y=y-n$. The equation becomes $X^2+XY+Y^2=n^2$. If $2$ or $5$ divides $n$, reduction modulo that prime forces both $X,Y$ to vanish modulo it, since $t^2+t+1$ has no root there. If $3\mid n$, first $X\equiv Y\bmod 3$, then substitution modulo nine gives $3\mid Y$. In each case all three counts have a common divisor. Every $1<n<7$ reduces to $n=1$. At $n=7$ order $x\ge y\ge z>0$. Then $yz=(x-7)(x-14)$ forces $x\ge15$, and $x\ge16$ would give $yz\ge18$ with $y+z\le5$. Hence $x=15$ and $\{y,z\}=\{4,2\}$.

### A metric test on the tree

Take neutral endpoint coordinates $q_i$ and differences $q_i-q_j$ on $us,cs,ub$. Four independent coordinates give the incidence matrix of the path $c,s,u,b$, of rank three. **One way to get the repeated row** is to constrain $q_u=q_c=h$. In coordinates $(q_s,h,q_b)$, $us,cs$ now give $-a$ and $ub$ gives $b$. Up to row order and orientations this is
$$
 B=\begin{pmatrix}0&1&-1\\1&-1&0\\1&-1&0\end{pmatrix},\qquad
 L=B^TB=\begin{pmatrix}2&-2&0\\-2&3&-1\\0&-1&1\end{pmatrix}.
$$
This identifies collective coordinates only. The quark fields remain distinct. Identifying $q_s=q_b$ instead repeats $us,ub$. Neither identification follows from the electric charges. In particular, assigning the rows of $B$ in the order $us,cs,ub$ would repeat two disjoint edges, which neither identification does. Including $cb$ as a fourth equally weighted row in the first construction would give $(2,2,0)$ and quotient $5/8$ in the unit metric. Below it serves as an independent current probe.

For family kinetic metric $G$ and row inner product $W$ the normalized map is $W^{1/2}BG^{-1/2}$. Its Gram amplitude is
$$
 L_{\mathrm{can}}=G^{-1/2}B^T W B G^{-1/2}.
$$
Even with $W=I$, equal kinetic terms for the **four** original coordinates restrict to $G=\operatorname{diag}(1,2,1)$ because both derivatives of $h$ contribute. More generally $G=\operatorname{diag}(1,g,1)$, $g>0$, respects the interchange of $u,c$. The trace is $3(1+1/g)$ and the sum of principal minors of order two is $2(1+2/g)$. Hence
$$
 Q(L_{\mathrm{can}})=\frac59+\frac{4}{9(g+1)^2}.
$$
The inherited value is $49/81$. Only $g=1$ gives $2/3$ in this family. Rescaling to trace six cannot repair the discrepancy. One can instead keep $g=2$ and vary the two total row weights $x,y$. The trace becomes $3(x+y)/2$ and the product of nonzero eigenvalues becomes $2xy$. Koide then requires $16xy=3(x+y)^2$, or a **three-to-one** weight ratio in either order. For $x=3y$ each repeated row must carry $3/2$ times the single row's weight.

Even at fixed trace and quotient there is freedom if the rows can mix. In the displayed orientation of $B$ take $0\le t\le1/5$ and
$$
 (x,y,z)=\frac{(2-t,(1-t)(1-2t),t(1+t))}{1-t+t^2},\qquad
 W=\operatorname{diag}(y,x/2,x/2)+zdd^T,\quad d=(1,1/2,1/2)^T .
$$
Here $W>0$ preserves the swap of the two copies and $B^Td=a+b$. With $G=I$ the resulting $B^TWB$ has $S=3,P=2$ throughout, from the unit metric to $(15,4,2)/7$. For instance $L_{13}=-z$ moves from zero to $-2/7$. This deformation applies to rows with compatible quantum numbers. The diagonal kinetic example works even when distinct row charges forbid mixing.

### The exchange branch and the negative mode

The [exchange equations (1)–(3)](exchange-readout/README.md#2-a-holomorphic-reflection) give $Y_-^T=Y_+-2\operatorname{tr}(Y_+)I/3$. Thus $Y_+=L$ would give $Y_-^T=-R$. On the inverse branch $P_\pm^T Z_\pm=M_Z\tau I$ with $M_Z\tau\ne0$ makes both links invertible. Putting $R$ first would make the other link singular too. The physical branch also requires $Y_+>0$. At trace six its allowed eigenvalues include
$$
 2+2\sqrt2\cos(\theta+2\pi k/3),\qquad k=0,1,2,\qquad 0<\theta<\pi/12 .
$$
Their sum of squares is 24. They approach the spectrum of $L$ at $\theta=\pi/12$, precisely where the inverse fails. The signed reflection therefore needs a separate mass coupling. The [finite two-column alternative](exchange-readout/README.md#9-a-finite-mass-interaction-at-rank-two) supplies it and predicts a source overlap. Its two field columns have no assumed identification with quark edges.

For the proposed rows with $G=W=I$,
$$
 \operatorname{spec}(4I-L)=(4,1+\sqrt3,1-\sqrt3),\qquad
 \operatorname{spec}((4I-L)^2)=2(8,2+\sqrt3,2-\sqrt3).
$$
The [original fold](../sources/folding_pattern.tex#L24-L72) assigns a minus sign to the strange root on the $b,c,s$ link. The spectral connection to that assignment is exact. In a common eigenbasis the ordered entries of $L/\sqrt3$ are $(0,\sqrt3-1,\sqrt3+1)$, while those of $R$ in the **same directions** are $(4,1+\sqrt3,1-\sqrt3)$. Matching the two nonzero magnitudes across the windows requires exchanging their directions and choosing the relative normalization. The fold groups $ud,us$ together, $cd,cs$ together and $ub,cb$ together. It supplies no choice between the two currents within a pair.

With trace positive the negative eigenvalue is on the lightest squared mode. Its unit vector and its projection onto the rows are
$$
 v_-=\frac{(2,-1-\sqrt3,\sqrt3-1)^T}{\sqrt{12}},\qquad
 Bv_-=\left(-1,\frac{1+\sqrt3}{2},\frac{1+\sqrt3}{2}\right)^T .
$$
An independently normalized source $j$ coupled directly in family space measures weight $|j^\dagger v_-|^2$. The three coordinate weights are $(1/3,(2+\sqrt3)/6,(2-\sqrt3)/6)$. All are nonzero. A single such measurement can distinguish the two count patterns in a fixed frame. Along the fixed-spectrum deformation the projector is
$$
 P_-=\frac{L-(3-\sqrt3)(I-\mathbf1\mathbf1^T/3)}{2\sqrt3},\qquad
 (P_-)_{11}=\frac13+\frac{x+z-2}{2\sqrt3}.
$$
The first weight increases from $1/3$ to $1/3+\sqrt3/14$ at $t=1/5$. Row order and individual row reversals leave $B^TB$ unchanged. Even the displayed $(-,+,+)$ of $Bv_-$ therefore supplies no flavour assignment. Attaching the negative root to $us$ requires a matched source or an independently identified mass eigenstate. Turning its sign into a current sign requires an interaction linear in the signed amplitude.

## Closing the charged-current rectangle

The three edges $us,cs,ub$ form a tree. For a single matrix of couplings all three phases can be absorbed into the four endpoint phases modulo their common phase. Adding $cb$ leaves one cycle. Take a second charged-current coefficient $C_{ij}$ with the same quark rephasing law as the CKM matrix $V$, so both matrices transform as $A_{ij}\mapsto e^{i(\phi_i-\psi_j)}A_{ij}$. Use nonzero coefficients in one convention after matching the hadronic factors and any final-state phases. Define
$$
 F(A)=A_{us}A_{cb}A_{ub}^*A_{cs}^*,\qquad
 \mathcal W=\frac{F(C)F(V)^*}{|F(C)F(V)|}
 =\frac{F(r)}{|F(r)|},\qquad r_{ij}=C_{ij}/V_{ij}.
$$
Every row and column phase cancels. In this orientation $\operatorname{Im} F(V)=+J$ by the [PDG definition of the Jarlskog invariant](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf#page=2). Removing the full CKM phase is necessary. A relative phase between the two currents on one edge already has meaning once both amplitudes interfere.

**Common endpoint signs.** Suppose $r_{ij}=\rho_{ij}\eta_{ij}$ with $\rho_{ij}>0$ and $\eta_{ij}=\alpha_i\beta_j$, $\alpha_i,\beta_j\in\{\pm1\}$. Then $\mathcal W=+1$. Conversely a positive product of the four signs is sufficient, since one can choose $\alpha_u=1$, determine both $\beta$'s and then $\alpha_c$ on the tree. Thus
$$
 (\eta_{us},\eta_{cs},\eta_{ub})=(-,+,+)
 \quad\Longrightarrow\quad \eta_{cb}=-1 .
$$
Reality alone allows either sign. In particular, if the **reduced coefficients themselves** are real additive differences $r_{ij}=p_i-q_j$ on four independent endpoints, they obey $r_{cb}=r_{cs}+r_{ub}-r_{us}>0$ for the same three signs. This predicts $\mathcal W=-1$. For example, assigning the oriented rows $(b,a,a)$ to $(us,cs,ub)$ would complete the additive rectangle by $2a-b=(2,-3,1)$, of squared length 14, outside the three root lines. Its projection on $v_-$ is $2+\sqrt3$. The two laws for the current can thus be distinguished without predicting its magnitude. The [neutral two-probe quartet](porter-sign/README.md) involves different operators.

**Interference test.** For calibrated coherent sources with amplitudes $A_W,A_X$ on the same final state, the intensity difference for $A_W\pm e^{i\phi}A_X$ is $4\operatorname{Re}(e^{i\phi}A_X A_W^*)$. Two phases $0,\pi/2$ recover the complex mixed product. The common external-state phase drops out. Four such products, with the same current definitions and known matrix elements, give the phase above. Masses and separate squared moduli cannot supply it.

For a concrete weak-decay test, assume the only additional operator is a **right-handed quark current** with coefficient $C_{ij}$ and the same left-handed lepton current as the Standard Model. The vector and axial strengths after division by phase space, form factors or decay constants and radiative factors are $D_V=|V_{ij}+C_{ij}|^2$ and $D_A=|V_{ij}-C_{ij}|^2$. Hence
$$
 \mathcal A_{ij}=\frac{D_V-D_A}{D_V+D_A}
 =\frac{2\operatorname{Re}r_{ij}}{1+|r_{ij}|^2}.
$$
For real ratios the sign of $\mathcal A_{us}\mathcal A_{cb}\mathcal A_{ub}\mathcal A_{cs}$ tests the common sector. With the three stipulated signs it predicts **$\mathcal A_{cb}<0$**. Use $B\to D\ell\nu$ for the vector and the longitudinal $B\to D^*\ell\nu$ angular coefficient $J_{1c}$ for the axial strength in the light-lepton limit [Huang et al., Eq. (41)](https://arxiv.org/pdf/2106.13855#page=6). The other vector and axial pairs can be obtained from $K\to\pi$ and $K_{\ell2}$, $D\to K$ and $D_s\to\ell\nu$, $B\to\pi$ and $B\to\ell\nu$, with semileptonic vector transitions and independently calibrated hadronic inputs [kaon example, §3](https://arxiv.org/pdf/2208.11707#page=4). Other operators can change the inference. Complex ratios need phase information beyond this asymmetry. Neither the endpoint counts nor the exchange equations supply the second current.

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
