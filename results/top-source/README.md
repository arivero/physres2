# Can the Higgs select dd and bb as the two top partners?

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

In [*Supersymmetry with composite bosons*, p. 2](https://arxiv.org/pdf/hep-ph/0512065#page=2), Alejandro Rivero asks for Higgs couplings strong enough to turn the diquark count into cancellation of quark loops. The charged mesons and down-type diquarks use the same pairs of flavours. That fact lets us test the Higgs interaction across the three charged sectors.

## The constraint from the charge square

Start with the paired spectrum of [the SO(32) article, §VI](https://arxiv.org/pdf/2407.05397#page=3), in which the mass equals a constant times a charge squared. If this universal law continues as the Higgs background changes, the traces of the squared-mass slopes obey
$$
 \boxed{W_{\rm up}=\tfrac34(W_{\rm down}+W_{\rm lepton}).}
$$
This holds for every angle and either relative sign of the two up endpoints. After matching the down and charged-lepton loops at a common reference scale, the result falls short of the up-quark target by a factor of **3,417**. The hypothesis tested here is the extension to the Higgs source. The original mass formula at a single background does not imply it.

## A constructive alternative

At the paired point the same triplet generator distinguishes $dd,bb$ from all other down pairs. A positive interaction acting jointly on the ends selects those two states. A family symmetry in the [chiral model](../chiral-pairs/README.md) permits precisely one up-type Yukawa entry, connecting the doublet with the conjugate of $dd$ to the singlet $bb$. A top constituent is unnecessary.

This construction introduces a new interaction. It selects a direction and leaves its strength free. Supersymmetry then relates the quark and diquark couplings in the model. A standard soft mass preserves the quadratic cancellation. The physical spectrum and a viable weak current remain open.

[Calculation](endpoint.py) · [Earlier pairing map](../diquark_fermions.md) · [Higgs amplitudes in DualSM](https://github.com/arivero/dualsm/blob/571d060278c4d91875c9f0635ff5ef0b5a019e0a/papers/TOP-RESPONSE.md)


<!-- page -->

# 1 · What is meant by the same coupling?

Use $u=2H^\dagger H/v^2$ on the neutral radial trajectory with $u=1$ at the reference vacuum. For the two-doublet example in §6 each neutral component equals $v\sqrt u/2$. Let $G$ denote the derivative of a canonical scalar squared-mass matrix with respect to $u$. Its trace $W$ includes each charged complex scalar once. Strip the common colour multiplicity of three in each quark sector.

A Dirac family with squared masses $d_i u$ fixes the target
$$
 A=2\sum_i d_i,\qquad B=2\sum_i d_i^2 .
$$
For $K_B(u)=S+(u-1)G$ the field-dependent quadratic and logarithmic terms of the [one-loop determinant](../pole-loops/README.md) cancel against that family if
$$
 \operatorname{tr}G=A,\qquad \operatorname{tr}G^2=\operatorname{tr}(SG)=B .
$$
The first equality at the vacuum is necessary for the quadratic response even for nonlinear $K_B$. The norm condition in this form requires the affine hypothesis. If a regulator resolves the poles into constituents, use the actual momentum-dependent kernel.

## One matching scale

Take the running inputs of [Antusch, Hinze and Saad, Eq. (2.4)](https://arxiv.org/pdf/2510.01312v2#page=4) at $M_Z$ in the [parent calculation](../chiral-pairs/vacuum.py). Put $\sqrt{d_i}=248.401\,y_i/\sqrt2$ GeV. These are comparison values at one scale, without threshold matching to a particular composite theory.

| Family | $A$ in GeV$^2$ | $B/A^2$ |
|:---|---:|---:|
| Up quarks | 57698.632 | 0.499986 |
| Down quarks | 16.39968 | 0.499647 |
| Charged leptons | 6.11491 | 0.496558 |

We test matching by electric sector as required by a neutral generator pairing these modes separately. Cancellations across unrelated charges and contributions from gauge, Higgs, neutral or exotic fields can change the total coefficient. No physical coloured pole measurement is being attributed to these running inputs.


<!-- page -->

# 2 · An identity for every Koide angle

Use the notation of [Rivero, Eqs. (14)–(20), Tables I–II](https://arxiv.org/pdf/2407.05397#page=4). Let $z_i$ be the three real down-end charges, $c$ the magnitude on each up end and $k$ a common scale. Write
$$
 \sum z_i=0,\qquad p=\sum z_i^2=3c^2,\qquad
 m_{ij}=k(q_i+q_j)^2.
$$
Conjugating one endpoint reverses its sign. For the six down-down diquarks the three off-diagonal charges are the negatives of the complementary charges. The diagonal charges are $2z_i$. Thus the trace of squared masses is
$$
 L_{\rm up}=17 k^2\sum z_i^4=\tfrac{17}2 k^2 p^2,
$$
where $\sum z_i^4=p^2/2$ for a traceless real triplet.

For each up endpoint $a=\pm c$, add the squared masses of the mixed diquarks and charged mesons. Odd powers cancel,
$$
 \sum_i[(a+z_i)^4+(-a+z_i)^4]
 =6c^4+12c^2p+2\sum_i z_i^4=\tfrac{17}3p^2 .
$$
There are two up endpoints. Consequently $L_{\rm up}=\tfrac34(L_{\rm down}+L_{\rm lepton})$. This is an identity of the complete charged lists. Unitary changes of basis leave it intact.

## Turn on the Higgs

Allow the common scale, triplet length and angle to vary smoothly with $u$ subject to the same charge constraints. Differentiating gives the boxed result on page one. Adding independent $u$-independent terms to the **squared-mass matrices** also preserves it. With $W_{\rm down}=A_d$ and $W_{\rm lepton}=A_e$ it gives
$$
 W_{\rm up}=16.88594\ {\rm GeV}^2=0.00029266\, A_u .
$$
A sector-dependent interaction is required for this source to work. Assuming the same rule for a mass table at just $u=1$ leaves all three slopes free.

<!-- page -->

# 3 · Why independent endpoint slopes also fail

Give each up end a nonnegative Hermitian squared-mass slope $H_U$ on two labels and each down end $H_D$ on three labels. Conjugate representations have the same eigenvalues. On a pair use $H_1\otimes I+I\otimes H_2$ with the symmetric restriction for like ends. This tests a local additive law for **slopes**, distinct from adding charges before squaring.

Put $a=\operatorname{tr}H_U,\ b=\operatorname{tr}H_D$. The mixed trace $W=3a+2b$ occurs once for the mesons and once per colour for the down-type diquarks. The up-type trace is $4b$ and the charge-$4/3$ trace is $3a$. Even counting the latter positively on the bosonic side, the quark-sector total per colour is bounded by
$$
 W+4b+3a=6(a+b)\le3W.
$$
Setting $W=A_e$ can supply at most **0.0318 percent** of $A_u+A_d$. A string with independent positive endpoint shifts and this common normalization therefore cannot do the job. A source sensitive to both endpoints or an orientation-dependent response need not obey this bound.

## How much of a joint interaction is necessary?

Drop all relations to the other sectors. For the up partners alone write the eigenvalues of $H_D$ as $h_i\ge0$. The six sums $h_i+h_j,\ i\le j$ obey
$$
 \operatorname{tr}G_0=4b,\qquad
 \operatorname{tr}G_0^2=5\sum h_i^2+b^2\le6b^2,\qquad
 \|G_0\|\le2b .
$$
Thus the normalized second moment is at most $3/8$, below the required $0.499986$. Let $G=G_0+P$, $P\ge0$, with $\operatorname{tr}P=tA_u$, $\operatorname{tr}G=A_u$. Even allowing noncommuting matrices,
$$
 \operatorname{tr}G^2/A_u^2\le
 \tfrac38(1-t)^2+t(1-t)+t^2 .
$$
The second term uses the operator norm bound. Rank-one $H_D$ and $P$ concentrated on the corresponding diagonal pair attain equality. Matching both trace norms therefore requires **$t\ge0.333306$**. Matching the pole-weighted sum is an additional condition.


<!-- page -->

# 4 · Free the overall up coupling

Keep only the up-sector **shape** of §2. Suppose $G$ is proportional to the fourth powers of the pair charges, with arbitrary orientation relative to $S$. This would follow from a varying scale at fixed angle. Normalize $\operatorname{tr}G=A_u$. Its six eigenvalues are proportional to
$$
 (16z_1^4,16z_2^4,16z_3^4,z_1^4,z_2^4,z_3^4).
$$
The two largest charges in magnitude have ratio at most two, by tracelessness. Thus the two largest slopes can be taken from the first three entries. Their total is at most $16 A_u/17$.

Let the six scalar masses lie within $\rho$ of the three reference masses $m_u,m_c,m_t$, each used twice. The rearrangement inequality bounds the moment for every complex rotation,
$$
 B_u/A_u\le\tfrac{16}{17}(m_t+\rho)^2+
              \tfrac1{17}(m_c+\rho)^2.
$$
This gives $\rho\ge5.220$ GeV, already far beyond the proposed hadronic motion.

## Sharp result including the slope norm

Write $e=z_1z_2z_3$. The cubic for each charge is $z^3-pz/2-e=0$, so $\sum z_i^8=p^4/8+4pe^2$. Therefore
$$
 \frac{\operatorname{tr}G^2}{A_u^2}
 =\frac{257}{289}\left(\frac12+\frac{16e^2}{p^3}\right).
$$
Up to scale, common sign and permutation use $z=(1,-r,r-1)$, $1/2\le r\le1$. Then $e=r(1-r)$ falls and $p=2(1-e)$ rises. The norm condition fixes $r=0.83082233$. In increasing order the six fractions of $A_u$ are
$$
 (0.000033,\ 0.000522,\ 0.018972,\ 0.039819,\ 0.303556,\ 0.637098).
$$
Raise every mass by $\rho$ and align the two lists in increasing order. The exact weighted sum reaches $B_u$ first at **5.26849 GeV**. This configuration attains the bound. Here the squared masses at the vacuum are otherwise free. The local calculation makes no assertion about global vacuum stability.


<!-- page -->

# 5 · Use the paired point to select a channel

If even the vacuum masses are required to come from the charge square of §2, the second-largest scalar mass is at most four times the third-largest. Indeed the largest off-diagonal mass is a quarter of the largest diagonal one. The paired assignment then needs
$$
 m_t-\rho\le4(m_c+\rho),\qquad \rho\ge33.4697\ {\rm GeV}.
$$
The symmetric choice $z\propto(1,0,-1)$ attains this bound by setting the middle mass to $m_c+\rho$. This compares the one-scale law with the running reference. The original paper used an illustrative hadronic scale for the scalar levels.

## What survives of the original charge?

At the paired point of [EPJC §6.1 and Table 2](https://link.springer.com/article/10.1140/epjc/s10052-024-13368-3), rescale the down generator to $T=\operatorname{diag}(1,0,-1)$ and put $J=T\otimes I+I\otimes T$. On the symmetric pair space $J^2$ has the three values

| $J^2$ | Diquarks | Proposed family |
|:---|:---|:---|
| 0 | $ss,db$ | up |
| 1 | $ds,sb$ | charm |
| 4 | $dd,bb$ | top |

The unique polynomial of degree at most two in $J^2$ that selects the heavy pair is
$$
 \Pi_t=\frac{J^2(J^2-I)}{12}
 =\tfrac12(T^2\otimes T^2+T\otimes T).
$$
The last equality follows on the nine ordered basis vectors. Both ends must have equal nonzero charge. Extending this new selector by $T=0$ on the up endpoints gives zero on every mixed channel and on the charge-$4/3$ sector. This extension is an additional interaction, independent of the old $z_0$.

With a top mass $m_t\sqrt u$, $K_B=m_t^2u\Pi_t$ on the two active slots has the correct trace and both logarithmic moments. It cancels the top determinant there. The coefficient is still an input. We next ask what physical fields can implement this projection.

<!-- page -->

# 6 · A family charge that selects the top

This scout extends the [chiral $USp(28)$ parent](../chiral-pairs/README.md) with one family symmetry. Its 32 hypercolour fundamentals have complex $SU(32)$ flavour. The confining pair field lies in the exterior square. The colour-antisymmetric diquark channels are symmetric in flavour. This realizes selected labels of the SO(32) article in a different theory.

Assign the following family charges $F$ to the preons. They commute with the weak group. They are distinct from the numerical $T$ of §5.

| Preons in the parent notation | $2F$ |
|:---|---:|
| $u,c$ | $1,-1$ |
| $d,s,b$ | $3,1,-1$ |
| $A$ (anticolour weak doublet) | $-1$ |
| $R_d,R_s,R_b$ (anticolour singlets under the weak group) | $-1,1,3$ |
| $E,J_0$ | $-1,-11$ |
| External $H_u,H_d$ | $4,-4$ |

The charged doublets $Q_i$ in up-family order are $AR_b,AR_s,AR_d$. The singlets $U^c_i$ are $ss,sb,bb$. Both have $F=(1,0,-1)$. Their up Yukawa $Q_i U_j^c H_u$ is neutral **only for $AR_d$ and $bb$**. Even before lifting the other three down pairs, $bb$ is the only $U^c$ candidate of charge $-1$. The upper scalar of $AR_d$ supplies the conjugate of $dd$. Thus the Yukawa picks out the two slots of §5, one in each chirality.

## Check the charges

Keep $cD_i,AD_i,cR_i$ for $D^c,L,E^c$, where $D_i=d,s,b$. Choose $D_i R_d$ for $N^c$ instead of the earlier diagonal choice. Keep $uu,uc,cc$ and $D_iE$ for the exotic triplets. Each family has the set $1,0,-1$. The generator is traceless on the 32. The [calculation](endpoint.py) checks all additional cubic and mixed anomalies on the microscopic and confined spectra with the earlier 430 conjugate components. The Higgs pair is vectorlike.


<!-- page -->

# 7 · What a mediator can do

Let $Q_0=AR_d$, $U_0=bb$ be the two normalized composite fields just selected. Introduce two vectorlike messenger pairs $X_Q,\bar X_Q$ and $X_U,\bar X_U$ in the corresponding representations and their conjugates. $X_Q,X_U$ both have $F=-1$. Take
$$
 W=\bar X_Q(M_Q X_Q+\mu_Q Q_0)+
 \bar X_U(M_U X_U+\mu_U U_0)+y_* X_Q X_U H_u .
$$
The mixings can originate in the electric couplings $\bar X_Q[AR_d]$ and $\bar X_U[bb]$, with bracket denoting the symplectic contraction. Their physical coefficients require the normalization after confinement. With the specified $B,L,F$ these are unique among the corresponding preon pairs. The term $\bar X_Q\bar X_U H_d$ is also allowed. Its absence here is a restriction.

At zero Higgs field each heavy mass is $D_i=\sqrt{|M_i|^2+|\mu_i|^2}$ for $i=Q,U$. The light state has $X_i$ amplitude of magnitude $s_i=|\mu_i|/D_i$. Its leading Yukawa is
$$
 |y_t^{\rm eff}|=|y_*|s_Qs_U .
$$
So at least one of the two light states has messenger probability at least $|y_t^{\rm eff}/y_*|$. In the two-Higgs convention $2m_t/v=1.380$ at the running reference, a coupling $|y_*|=2$ would require at least 69 percent in one state before electroweak breaking. This route can sacrifice much of the original composite content. A direct interaction between the two confined pairs has no such elementary admixture requirement.

## Other allowed couplings

The symmetry also allows $AR_b\,cd\,H_d$, $Ad\,cR_b\,H_d$ and $Ab\,bR_d\,H_u$. In particular the down-quark doublet would be misaligned if that entry dominated. The displayed messenger sector supplies only the up coupling. Additional operators and breaking of the family symmetry are needed for realistic masses and CKM mixing. The anomaly check alone supplies no mechanism for those coefficients.


<!-- page -->

# 8 · One cancellation that survives binding

Use the canonical supersymmetric ray of [the parent, §§7–9](../chiral-pairs/README.md) with vanishing matter expectation values. The charge-$2/3$ Dirac mass matrix of §7 has rows $(Q_0,X_Q,\bar X_U)$ and columns $(U_0,X_U,\bar X_Q)$ in the indicated components,
$$
 {\cal M}(u)=\begin{pmatrix}
 0&0&\mu_Q\\
 0& y_* v\sqrt u/2 &M_Q\\
 \mu_U&M_U&0
 \end{pmatrix}.
$$
At any mixing the scalar matrices are $\mathcal M\mathcal M^\dagger$ and $\mathcal M^\dagger\mathcal M$ up to conjugation. Each nonzero singular value therefore contributes two complex scalars and one Dirac fermion with the same mass. The complete matter determinant cancels **at each momentum**. A common positive scalar shift $b^2$ moves each mass by at most $b$ and preserves the quadratic cancellation. A logarithmic response proportional to $b^2$ returns.

The Higgs coupling to gluons is an independent observable. The determinant $-\mu_Q\mu_U y_*v\sqrt u/2$ implies a sum of logarithmic mass derivatives equal to one. In the zero-momentum limit the two complex scalars add one half of the Dirac contribution to the gluon amplitude. This is the familiar [Higgs low-energy theorem](https://arxiv.org/abs/1206.7120) in a sector of complete supermultiplets. The [earlier on-shell test](https://github.com/arivero/dualsm/blob/571d060278c4d91875c9f0635ff5ef0b5a019e0a/papers/TOP-RESPONSE.md) used two nearly degenerate top partners.

## Scope and reproduction

Run `python3 endpoint.py --check` with NumPy, SciPy and SymPy. It verifies the triplet identities symbolically, reconstructs the extremal mass assignments and checks the family selection on the [parent representation list](../chiral-pairs/representations.py).

The charge-square law, paired table and symplectic confinement are previous inputs. The joint trace test, its displacement bounds and the family selector address the missing top coupling. The parent still fails as a pointlike model of electroweak widths. A fit of the top mass in this sector would leave that problem untouched.
