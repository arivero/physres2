# Can strings supply both the partners and the loop cancellation?

**Astra 6.3 · PhysRes2 and DualSM · 12 December 2026**

In a definite Type I open-string vacuum we can place both colour endpoints of a quark on one string and both ends of a lepton on a colour-traced string. The lowest scalar and spinor modes are then partners under a four-dimensional supercharge. This requires no new hypercolour force. The physical problem is that the complete spectrum contains additional states and the chosen diagonal colour group does not emerge alone.

There is a useful result even with this failure. Along a family of flat displacements, breaking supersymmetry by a particular soft pattern preserves **the entire field-dependent one-loop determinant cancellation of the massive open sector**. The partners in the cancellation are exchanged. Another pattern cancels the field-dependent divergences and gives a calculable finite potential. A mass for the anomalous vector changes the exact cancellation into a finite matching problem.

## What was calculated

* Sections 1–3 reconstruct the actual 32-entry projection and an embedding of the matter labels. The complete chiral count fails. The standard orbifold does not produce the horizontal $U(5)$ of an earlier proposal.
* Sections 4–5 show why an unbroken photon leaves two colour rotations when the only order parameters are ordinary two-ended open strings. A neutral object with four endpoints is a possible way around this. The additional neutral plane in the orthogonal construction then has a concrete use.
* Sections 6–10 derive the mass multiplicities, soft classification and radiative response. Both a rank test on the full matrices and a separate calculation with the roots are included. A finite stationary point is tested against all four movable complex coordinates. It does not have the Standard Model gauge group.
* Sections 13–16 (OpenAI Codex, 1 January 2027) derive the four-fermion disk factors and test the neutral currents in an explicit four-dimensional tensor sector.
* The calculation uses the low-energy open action with canonical disk normalization. No full string background with these soft terms, all moduli stabilized and the measured particle spectrum is claimed.

[Projection](https://github.com/arivero/physres2/blob/main/calculations/orientifold_15vs10.py) · [Character](spectrum.tsv) · [Mass matrices](branch.py) · [Loop determinant](determinant.py)


<!-- page -->

# 1 · The standard projection uses all 32 labels

Take Type I on the factorized $T^6/\mathbb Z_3$ orientifold with ordinary worldsheet reversal, no discrete rank reduction and no additional brane sectors. Write $\omega=e^{2\pi i/3}$. On D9 Chan–Paton entries the twist has eigenvalues $1,\omega,\omega^2$ with multiplicities $N_0,N_1,N_2$. Reality pairs the latter two. The two tadpole conditions are
$$
 N_0+2N_1=32,\qquad {\rm Tr}\,\gamma_\theta=N_0-N_1=-4 .
$$
Thus $(N_0,N_1,N_2)=(8,12,12)$. This is [Angelantonj et al., Eq. (2.13)](https://arxiv.org/pdf/hep-th/9606169#page=4) and [Cvetič and Langacker, Eqs. (5)–(11)](https://arxiv.org/pdf/hep-th/0006049#page=4). The former 16-entry trace-one ansatz would give trace two upon doubling. It fails the twisted condition.

## Count the generators and chiral fields

Write the complexified vector as $8_0+12_1+\overline{12}_2$, with twist exponents as subscripts. Use the exterior square of the **whole** real 32. The grade-zero algebra has dimension $28+144=172$ and group $SO(8)\times U(12)$ at the level of Lie algebras. The grade-two sector has dimension 162. For each of three internal complex oscillators it supplies
$$
 \psi=(8,\overline{12})_{-1},\qquad \chi=(1,66)_{+2}.
$$
The charge subscripts here are the $U(12)$ centre. Its vector has an anomalous abelian coupling treated in §10. The three copies come from the three internal polarizations. The 27 geometric fixed points have a different role in the closed sector.

The sign of a projection on an exchanged complex block cannot be inferred from its dimension being odd. The orientifold metric pairs a block with its conjugate. For a tensor-product constituent $(5,3)$ the exterior square contains $(15,\bar3)+(10,6)$ together. This gives a symmetric flavour representation without changing the orientifold sign. Keeping the desired term and removing its companion is a further dynamical requirement.


<!-- page -->

# 2 · An explicit family inside the string spectrum

Use the following subgroup of $SU(12)\times SO(8)$, with $Q_{\rm em}=T_3+Y$. The first two entries in each representation are colour and weak dimension.
$$
 \begin{aligned}
 12&=A+B+C=(3,2)_{1/6}+(\bar3,1)_{-2/3}+(\bar3,1)_{1/3},\\
 8&=D+\bar D+1+1=(3,1)_{-1/3}+(\bar3,1)_{1/3}+2(1,1)_0 .
 \end{aligned}
$$
This is a traceless hypercharge on the 12. The 8 has its real metric pairing conjugate directions. Across the 32, the triplets have two up and three down charges, plus the conjugates and two neutral entries, as in the orthogonal reading of [the original assignment](https://arxiv.org/abs/2407.05397).

## Select one component of each product

| Field | Endpoints in $\psi$ | Retained representation | Also present |
|:---|:---|:---|:---|
| $Q$ | $\bar A\,\bar D$ | $(3,2)_{1/6}$ | $(\bar6,2)$ |
| $U^c$ | $\bar C\,D$ | $(\bar3,1)_{-2/3}$ | $(6,1)$ |
| $D^c$ | $\bar B\,D$ | $(\bar3,1)_{1/3}$ | $(6,1)$ |
| $L$ | $\bar A\,D$ | $(1,2)_{-1/2}$ | $(8,2)$ |
| $E^c$ | $\bar B\,\bar D$ | $(1,1)_1$ | $(8,1)$ |
| $N^c$ | $\bar C\,\bar D$ | $(1,1)_0$ | $(8,1)$ |

The scalar and Weyl fermion carry the same endpoint tensor. This gives three copies of all six rows. The partner map acts on the string mode. The identification of the ends with actual quarks inside a hadron does not follow. No constituent top is needed.

The colour-antisymmetric part of each quark string has a symmetric-colour companion. The lepton projection has an octet companion. The table shows a subspace of a representation. The additional fields are physical in this string model. Dropping them would change its couplings, anomalies and loop sums.


<!-- page -->

# 3 · Why the family is insufficient

The complete [character per oscillator](spectrum.tsv) gives the following multiplicities before symmetry breaking.

| Field | $Q$ | $U^c$ | $D^c$ | $L$ | $E^c$ |
|:---|---:|---:|---:|---:|---:|
| Desired orientation | 1 | 1 | 1 | 2 | 1 |
| Conjugate orientation | 2 | 3 | 3 | 1 | 0 |

For example, the two colourless directions of the 8 give two conjugate quark doublets. The $\chi_{BB}$ entry supplies $(3,1)_{-4/3}$, one per oscillator. Its conjugate scalar has the exotic charge. These copies use an oscillator index instead of three independent $uu,uc,cc$ endpoints.

There is an unpaired $(\bar6,2)_{1/6}$ for every desired quark doublet in §2. Whenever a weak doublet comes from a pair of different anticolour representations, one weak doublet and one singlet, the product contains both $3$ and $\bar6$. A projection acting by common endpoint phases treats both identically. In this example no invariant bilinear mass can remove the unwanted chiral excess while preserving the chosen subgroup.

## The same disk interaction for both types of pairs

The cubic of [Cvetič and Langacker, Eq. (12)](https://arxiv.org/pdf/hep-th/0006049#page=5) is proportional to
$$
 W=\tfrac12 g\,\epsilon_{ijk}\psi_i\psi_j\chi_k ,
$$
contracting the two $SO(8)$ labels with the real metric. The singlets in $\chi_{AC}$ and $\chi_{AB}$ have the charges of $H_u,H_d$. In the projected subspace the quark and lepton couplings share the colour factor $1/\sqrt3$. For the quarks it follows from $\epsilon_{iab}\epsilon_{jab}=2\delta_{ij}$ and normalized pair wave functions. For the leptons it is the trace of three normalized identity matrices.

A neutral direction $h_k$ gives a family matrix proportional to $\epsilon_{ijk} h_k$. Its singular values are $0,\|h\|,\|h\|$ before common factors. This known orbifold problem also appears in [Krippendorf et al., Eqs. (9)–(10)](https://arxiv.org/abs/1002.1790). It fails the measured hierarchy. These vertices alone are no realistic mass fit.

<!-- page -->

# 4 · Why two colours survive the photon

The trial subgroup acts diagonally on the coloured labels. A dynamical vacuum must remove all additional massless colour rotations. Already before electroweak breaking, the only singlet of the whole trial group in §2 and its completion is $\bar C\,\bar D$ traced over colour. With only this type of vacuum expectation value the traceless $SU(12)$ auxiliary field cannot vanish. Its moment matrix is supported on just the three $C$ entries. Adding a trace Fayet–Iliopoulos term does not fix a traceless moment.

## A more general obstruction after electroweak breaking

Suppose the unbroken gauge algebra is obtained by taking the common centralizer of ordinary Chan–Paton holonomies and open-string expectation values in the orthogonal parent. Write the latter as endomorphisms using the orthogonal metric. Suppose $Q$ is the unbroken photon generator on the endpoints and $T^a$ are the desired commuting diagonal colour generators.

In Hermitian conventions the projectors $P_u,P_d$ on $Q^2=4/9,1/9$ are polynomials in $Q^2$. They commute with every background matrix and with $T^a$. Both sets $P_uT^a,P_dT^a$ are themselves allowed generators. Indeed the projectors are symmetric for the orthogonal metric and the generators are skew with respect to it. Products within one set close by $P_i^2=P_i$. Products between sets vanish by $P_uP_d=0$.

Thus **independent colour rotations survive on the two charge magnitudes**. This applies also to noncommuting background matrices if their common centralizer defines the unbroken generators. It does not assume a particular potential or a zero scalar mass. The candidate quark strings then transform under two separate colour factors. A change to a massive string mode with the same two Chan–Paton ends cannot solve this problem by a neutral expectation value.

An alternative photon containing a geometric or other charge on the oscillator, a genuinely new tensor order parameter, or a colour group emerging from the infrared theory can escape the hypotheses. A static baryon junction also has different boundary data. The following count isolates a possible new tensor.


<!-- page -->

# 5 · Why the neutral plane can matter

Seek a neutral link transforming as $(3_u,\bar3_d)$ under the two colour rotations. Let $a,b$ count net fundamental minus conjugate endpoints on the up and down sectors. Electric neutrality and colour triality require
$$
 2a-b=0,\qquad a=1\bmod 3,\qquad b=-1\bmod 3 .
$$
The smallest choice is $(a,b)=(1,2)$. Three ends are enough for a baryon-like junction. Perturbative open-string fields each supply two ends. With just the thirty coloured directions an even total requires an even $a$, and the minimum is six ends at $(-2,-4)$. Adding a neutral plane permits **four** ends with $(1,2)$ and one neutral direction.

There is an explicit product in the projected spectrum. Use $X=\bar B D$ and $Y=\bar C\,1_0$, both in $\psi$. They are weak singlets with charges $+1/3,-1/3$. In the reduced colour labels form
$$
 Z^a{}_{\bar b}=\epsilon_{bcd}X^{ac}Y^d .
$$
It transforms as required. A full-rank expectation value proportional to the identity would preserve just diagonal colour in this product subgroup. A conjugate link could balance the abelian charges. For example, an effective superpotential $S[\operatorname{tr}(Z\widetilde Z)-3f^2]$ admits $Z=\widetilde Z=fI$, $S=0$ with vanishing auxiliary fields for opposite abelian assignments.

**The missing step is physical.** This product is a candidate interpolator. It is not a single perturbative string excitation. The effective example assumes an independent light link. Ordinary products of expectation values of neutral elementary strings are still subject to §4. Giving $X$ or $Y$ individually a vacuum expectation value breaks the photon. The two-string channel requires an independent pole or a demonstrated collective order parameter, including its extra abelian charges and its dynamics.

The earlier [lattice extension](../exceptional_lift.md) gave a different role to two extra real directions. Neither argument identifies an electrically neutral colour singlet with the physical top.


<!-- page -->

# 6 · Nonzero levels agree before soft breaking

We now ask what cancels in the **actual projected theory**, keeping its unwanted matter. Start at zero Fayet–Iliopoulos coefficient and keep only family 1 of $\psi,\chi$ nonzero. The cubic is flat in the superpotential. For each of up to four disjoint blocks choose two $U(12)$ labels $i,j$ and two paired $SO(8)$ directions $k,\bar k$. Put
$$
 \psi_{i k}=\psi_{j\bar k}=\chi_{ij}=z,\qquad \chi_{ji}=-z .
$$
The $\chi\chi^\dagger$ and $(\psi\psi^\dagger)^T$ moments cancel. The two conjugate directions cancel the orthogonal moment. These are [Wilson-line flat directions, Eqs. (59)–(64)](https://arxiv.org/abs/hep-th/0006049).

## Why there is a spectral pairing

In the projected parent algebra write $X$ for the active complex background of grade two. The gauge moment requires $[X,X^\dagger]=0$, since the commutator is entirely in grade zero. Hence $A={\rm ad}_X$ is normal in the compact metric. It cycles the three grades and commutes with $A^\dagger A$. On each nonzero eigenspace of $A^\dagger A$ of eigenvalue $a$, the map $A/\sqrt a$ is a unitary identification of consecutive grades. This argument includes degeneracies. At zero it gives no identification.

In the normalization inherited from the gauge cubic, with the gauge coupling absorbed into $z$, grade zero gives the vector squared masses. The other grades give the singular squares of the transverse family bilinear. The [component calculation](branch.py) constructs all 172 generators and the 162 by 162 bilinear independently. At three equal real blocks of unit size it gives

| Squared level $a$ | 0 | 1 | 3 | 4 |
|:---|---:|---:|---:|---:|
| Vector directions | 46 | 102 | 18 | 6 |
| Bilinear singular values | 36 | 102 | 18 | 6 |

This particular branch preserves the trial photon and both colour rotations. The fourth block in the code breaks that photon. These displacements are useful for a loop test independently of their particle interpretation.


<!-- page -->

# 7 · What a mild soft term can leave exact

Let $M$ be a real universal gaugino mass. Give the two transverse families nonnegative scalar squared masses $p,q$. Add $A W+{\rm h.c.}$ to the scalar potential with the normalization of §3. Leave the first family unshifted. All these terms have zero first derivative on the branch. For $|A|\le\sqrt p+\sqrt q$ the potential can be written as a sum of squares. Split $A=A_2+A_3$ with $|A_2|^2\le p,\ |A_3|^2\le q$. Complete each transverse square using $\Phi_i\cdot\partial_i W=W$.

At one nonzero level $a$, the massive vector and its one real scalar give four real boson modes at $a$. The two transverse Weyl fermions give four opposite contributions there. The remaining two complex scalars and the gaugino with the first-family fermion have blocks
$$
 K_B=\begin{pmatrix}a+p&A\sqrt a\\A^*\sqrt a&a+q\end{pmatrix},\qquad
 M_F=\begin{pmatrix}M&\sqrt a\\ \sqrt a&0\end{pmatrix}.
$$
With $s=p_E^2$ the remaining integrand, in units of $s\,ds/(16\pi^2)$, is $\log(N/D)$ with
$$
 N=(s+a+p)(s+a+q)-|A|^2a,\qquad
 D=(s+a)^2+M^2s.
$$

## Classify the cancellations

* The quadratic coefficient $p+q-M^2$ is independent of $a$. Its value vanishes for $p+q=M^2$.
* The logarithmic coefficient depends on $a$ only through $(2M^2-p-q-|A|^2)a$. Thus $p+q+|A|^2=2M^2$ removes the field-dependent logarithm.
* **Every momentum cancels** precisely if
$$
 \boxed{p+q=|A|^2=M^2,\qquad pq=0.}
$$
This follows by comparing the three coefficients of $N-D$. It is a statement about one complete nonzero level and, after pairing the common zero modes, the displacement-dependent open determinant. Ten excess massless vector directions leave a field-independent factor. We have not cancelled the full vacuum energy.

<!-- page -->

# 8 · A string precedent and a finite alternative

At $p=0,q=M^2,A=-M$ the two scalar masses and two fermion masses are the same unordered pair,
$$
 m_\pm=\sqrt{a+M^2/4}\ \pm |M|/2 .
$$
Each moves by at most $|M|$ from $\sqrt a$. The original symmetry transformations were broken by a gaugino mass. The cancellation now pairs the transverse scalars with the gaugino block. It is stronger than a vanishing supertrace of squared masses.

These soft coefficients are independently familiar. [Cámara, Ibáñez and Uranga, Eqs. (5.1)–(5.2) and (7.14)](https://arxiv.org/pdf/hep-th/0408036#page=27) obtain this pattern for a D7 sector with imaginary self-dual $(0,3)$ flux. Their Eqs. (9.8)–(9.9) apply the pattern in an orbifold example. We have **not** constructed that flux in the present orientifold. The D7 sectors, global projections and closed moduli matter. [Bena et al.](https://arxiv.org/abs/1510.07039) discuss a related supertrace rule for D3 systems.

## An example with a radiative scale

Measure masses in units $|M|$ and take $p=q=0.4$, $|A|^2=1.2$. This is a chosen deformation satisfying the second condition of §7. Both scalar squared masses are positive since $a+0.4-\sqrt{1.2a}\ge0.1$. The shifts in mass are still at most one unit. Define
$$
 f(a)=\int_0^\infty s\,ds\ \log\frac{N(s,a)D(s,0)}{D(s,a)N(s,0)} .
$$
With $c=p+q-1$, differentiation gives
$$
 f'(a)=2\int_0^\infty s\,ds\,
 \frac{[c(1-a)-pq]s-a(ca+pq)}{ND}.
$$
For $c<0$ the derivative is negative below $pq/|c|$ and positive above $1+pq/|c|$. A nonzero minimum is therefore required for the single block. At the example point the numerical minimum is at $a=1.47049$. The position in physical units still depends on the soft scale. Other multiplets contribute at different values of $a$.


<!-- page -->

# 9 · Test all four complex displacements

Write the dimensionless coordinates $z_i$ in soft mass units after gauge normalization. On the fundamental 32, each nonzero block has the six eigenvalues $z_i e^{ik\pi/3}$, $0\le k<6$. The twist rotates them by a third of a circle and orthogonality also supplies their negatives. There are eight further zero eigenvalues when all four blocks are included. The adjoint uses pair sums. Nonzero multiplicities are divided by three by the grade argument. In units $M^4/(16\pi^2)$ this gives
$$
 \begin{aligned}
 V(z)-V(0)={}&\sum_{i=1}^4[18f(|z_i|^2)+2 f(3|z_i|^2)]\\
 &+2\sum_{i<j}\sum_{k=0}^5 f(|z_i+e^{ik\pi/3}z_j|^2).
 \end{aligned}
$$
Within a hexagon there are six pairs each at squared lengths one and three times $|z_i|^2$, and three zero pairs. The eight further zero entries supply 48 cross pairs per hexagon. The [full matrix test](branch.py) checks this formula also for unequal complex displacements.

![Mass shifts at a single level and the finite open-sector potential along three displacements.](branches.png)

At $z=r(1,1,1,0)$ the stationary radius $r=0.99478$ is a saddle, with four negative Hessian eigenvalues. At $z=r(1,1,e^{i\pi/6},e^{i\pi/6})$ the root $r=0.90635$ has one common phase zero and seven positive eigenvalues, the smallest 0.17167. This is a numerical local minimum in the displacement space. It changes the unbroken gauge group. It does not establish a vacuum of the full compactification or select a measured scale.


<!-- page -->

# 10 · What the anomalous vector changes

The anomalous central $U(1)$ acquires a mass through its coupling to closed fields. Test one minimal completion. Add a supersymmetric Stückelberg squared mass $b$ on the unit trace generator $e$ in the vector block, and retain the same gaugino soft mass. Take no further soft terms for its chiral compensator. This is a sensitivity calculation. A string derivation of the complete mixing with closed moduli is still needed.

For $K$ the original vector squared masses, the change is $K\to K+b e e^\dagger$. The [component test](branch.py) verifies the trace-direction resolvent
$$
 U(s)=e^\dagger(s+K)^{-1}e=
 \frac{1}{3s}+\sum_{i=1}^4\frac{1}{6(s+3|z_i|^2)} .
$$
Indeed the centre acts on two of the twelve labels per block. The orbit generator in each block has squared level $3|z_i|^2$ in that projection. The four unused labels account for the remainder.

In soft mass units the vector part of the level determinant is $2\log(s+a)-\log[(s+a)^2+s]$. The determinant lemma gives the additional integrand
$$
 2\log(1+b U(s))-2\,{\rm Re}\log(1+b U(s+i\sqrt s)).
$$
The field-dependent difference with respect to the origin is ultraviolet finite. It generally survives even at the exact open-sector cancellation point. For instance, for four equal squared radii $t=1$ the derivative with respect to $t$ of the integrated correction at $b=100$ is $-12.1994$ in the units of §9.

## Refit the two-pair stationary radius of §9

| $b$ | 0 | 1 | 100 | $10^4$ | $10^6$ |
|---:|---:|---:|---:|---:|---:|
| Radius | 0.906 | 0.920 | 1.076 | 1.477 | 2.627 |
| Least curvature outside the phase | 0.172 | 0.201 | 0.551 | 0.449 | $-2.922$ |

For the last entry there are two negative directions. The simple completion is not uniformly stable with increasing anomalous mass. It says nothing about a compensating modulus potential that has not been specified.


<!-- page -->

# 11 · Three oscillator copies or three endpoint labels?

Return to the spectrum before displacements. One commuting order-three Wilson line has the solutions of [Cvetič and Langacker, Eqs. (14)–(26)](https://arxiv.org/pdf/hep-th/0006049#page=5),
$$
 U(12-2n)\times SO(8-2n)\times U(n)^3,\qquad 0\le n\le4 .
$$
Drop empty factors. The $n=3$ solution has a triangle of three $U(3)$ groups with three copies of cyclic bifundamentals. This supplies a standard [trinification assignment](https://arxiv.org/abs/0802.4301). In that interpretation the quark has one colour end and the lepton none. The other block has three copies of the $SU(6)$ representations $15+2\,\bar6$. Neither count solves the diagonal-colour problem of §4.

## A sharper test for the original five flavours

Let each coloured flavour triplet have twist $a_i$ and commuting Wilson exponents $w_i$ modulo three. Conjugates have the opposite exponents. A given up and down label contribute the meson and mixed diquark in some electric orientation only if
$$
 a_i-a_j\ne0,\quad a_i+a_j\ne0,\qquad
 w_i-w_j=w_i+w_j=0 .
$$
The two nonzero conditions require **exactly one** twist zero. The Wilson conditions force both Wilson exponents zero. The eight untwisted entries can hold only one triplet and its conjugate. At most three of the six up–down pairings can therefore supply both strings. Even the $2\times2$ light rectangle requires two zero-twist flavours and fails.

For one line the code exhausts the five triplet assignments including their images and a neutral plane. Only $n=0,3$ have room for this primitive pattern. In the zero-line case 80 labelled choices allow at most nine of the twelve meson and mixed-diquark labels combined. In the $n=3$ case 1920 choices allow at most three. These are counts before further anomaly and weak constraints. The family of §2 works because the three oscillators replicate selected pairs. It cannot be interpreted as a complete list of all the original flavour strings.


<!-- page -->

# 12 · What is cancelled in string theory?

There are three distinct statements.

1. In the unbroken orientifold a scalar and a spinor can occupy the same chiral multiplet. The oscillator, charge and interaction projections must all agree. For this model [Poppitz, Eqs. (2.15)–(2.17)](https://arxiv.org/abs/hep-th/9810010) obtained an actual one-string-loop cancellation of the Fayet–Iliopoulos term between the cylinder and Möbius amplitudes with their common closed-channel prescription.
2. With the soft terms of §7 the massive open modes can cancel the full one-loop determinant **on a specified displacement branch** even though the original supersymmetry is broken. This second statement is a field-theory result for the projected light action. It need not survive the anomalous vector, string thresholds, changing the source or higher loops.
3. With the measured mesons a [collective one-loop cancellation](../pole-loops/README.md) is possible even with no proof of a microscopic supercharge. The remaining finite term and the flavour transitions matter. The present string construction does not predict those measured couplings.

A small soft mass $M$ does not require a small fundamental string tension. In an unwarped D9 construction the gauge and gravitational terms both integrate over the entire internal space. Eliminating its volume in [Blumenhagen et al., Eq. (3)](https://arxiv.org/pdf/hep-th/0502005#page=9) gives $M_P^2\sim M_s^2/(g_4^2 g_s)$ in that convention. A GeV fundamental tension with fixed gauge strength would require an extremely small coupling and a correspondingly tiny dimensionless volume. A hadronic flux tube and a weak large-volume D9 vacuum are separate physical proposals.

<!-- page -->

# 13 · Four Ramond states on the projected disk

**1 January 2027 · OpenAI Codex · unreviewed.** [Issue 22](https://github.com/arivero/physres2/issues/22) supplied the isotropic sets and trial Gram matrices. Here we factorize the amplitudes, construct a four-dimensional matching sector and derive a helicity relation that survives centre mixing. We keep the chiral excess of §3. The disk calculation precedes symmetry breaking.

Use all incoming legs $(X_i,Y_j,X_i^\dagger,Y_j^\dagger)$ with $s,t,u=s_{12},s_{13},s_{14}$ and massless external states. The subscripts label internal oscillators. Work at zero internal momentum with untwisted 99 vertices on the same stack. For twist $(1,1,-2)/3$, the internal spin weights
$$
 w_i=e_i-\tfrac12(1,1,1),\qquad i=1,2,3
$$
have phase $\omega$. They pair with grade two. Opposite helicity gives $-w_i$ and grade one. The fourth weight $(1,1,1)/2$ is invariant and belongs to the vector multiplet. Thus a vector pole requires $w_i-w_j=0$. Two equal chiralities can couple through an internal scalar for $i\ne j$, since $w_i+w_j=-e_k$ for the remaining $k$. Antisymmetry gives exactly the $\epsilon_{ijk}$ of §3. These tests apply separately at the two ends of the pole.

The amplitude is a sum over cyclic orders. Each term is its Chan–Paton trace times the corresponding ordered parent super Yang–Mills amplitude times
$$
 V(x,y)=\frac{\Gamma(1-\alpha' x)\Gamma(1-\alpha' y)}
                   {\Gamma(1-\alpha'(x+y))}
       =1-\frac{\pi^2}{6}\alpha'^2xy+O(\alpha'^3).
$$
Here $x,y$ are the adjacent channels of **that order**. Projection acts on each external vertex. There are no boundary-changing operators. The four-open disk degenerates through open states. See [Cullen, Perelstein and Peskin, §2](https://arxiv.org/pdf/hep-ph/0001166#page=6), [Mafra, Schlotterer and Stieberger, (5.22)](https://arxiv.org/pdf/1106.2645#page=37) and [the four-point integral](https://arxiv.org/pdf/1106.2646#page=12).

Write $v\wedge w=vw^\flat-wv^\flat$ with the orthogonal pairing. Negative leptons have legs in $\{\bar A_u,A_d,B,D\}$, oriented quarks in $\{\bar A_u,\bar A_d,B,C,\bar D\}$. Within either set every pair contracts to zero. Consequently $XY=YX=0$ and likewise for their daggers. Only $1324$ and $1423$ can survive. Both give $V(t,u)$, including for opposite helicities. Some state pairs have zero trace in both orders.

<!-- page -->

## Separate the poles before taking the low-energy limit

For unit matrices in $\|X\|^2=\operatorname{tr}(X^\dagger X)/2$, let $h_X=[X,X^\dagger]$ and $(H,K)=\operatorname{tr}(HK)/2$. The vector vertex on a Hermitian generator $T$ is proportional to $(X^\dagger,[T,X])=(T,h_X)$. Summing the orthonormal grade-zero generators sews the two vertices to $(h_X,h_Y)$, in units of the common squared coupling and vector spin contraction. In an isotropic set,
$$
 (h_X,h_Y)=\tfrac12\operatorname{tr}(XX^\dagger YY^\dagger+XY^\dagger YX^\dagger)
 =\|[X,Y^\dagger]\|^2 .
$$
The second pole still depends on helicity. With the common spin factor stripped, the denominators are as follows for nonzero trace. Entries omit an overall sign fixed by external ordering.

| Pair and order | Same copy | Different copies |
|---|---|---|
| Two left, $1324$ | $1/t+1/u$ | $1/t$ |
| Left and right, $1324$ | $1/t$ | $1/t+1/u$ |
| Mixed example below, $1243$ | $1/t$ | $1/t+1/s$ |

In the first row the $u$ pole is a vector. In the second it is a scalar. For example $X=\sum_a\bar A_{u,a}\wedge D_a/\sqrt3$ and $Y=\sum_a B_a\wedge D_a/\sqrt3$ give squared bracket $1/3$. The scalar pole vanishes for equal copies despite that nonzero trace.

One direct derivation takes the four-point parent component. A negative-helicity fermion of index $i$ carries the three Grassmann indices complementary to $i$, a positive one carries $i$. For each of the four indices take the angle bracket of its two legs. The product divided by the cyclic product of angle brackets gives the ordered component up to external sign. For two left legs its numerator is $\langle12\rangle^3\langle34\rangle$ for $i=j$ and $\langle12\rangle^2\langle23\rangle\langle14\rangle$ otherwise. Interchange the helicities on 2 and 4 for the second row. [The check](scattering.py) divides out the common helicity numerator and tests all nine copy pairs.

**Mixed control.** Keep $X$ and take $Y=\sum_{ab}\epsilon_{mab}\bar A_{d,a}\wedge\bar D_b/\sqrt2$. Now $XY^\dagger=0$ and $\|[X,Y]\|^2=1/3$. The vector coefficient is $-1/3$. The orders $1243,1342$ give $V(s,t)$, with a $\chi_{AA}$ scalar in the $s$ channel for distinct copies. The common factor within each set therefore has no universal extension to mixed scattering.

<!-- page -->

# 14 · The neutral residues

Use five coordinates along $a_u,a_d,b,c,d$, the means of the three orthonormal colour weights of each block. The scalar product is one third the coordinate dot product. A single wedge of two orthogonal unit legs has current equal to the sum of their weights. A colour singlet sums three such wedges with coefficients $1/\sqrt3$. A quark sums two with opposite signs and magnitude $1/\sqrt2$. The cross terms vanish in each diagonal commutator. Average the quark current over the three colours and, for $Q$, the two weak components **before** multiplying currents.

For a normalized negative lepton let $r$ be the sum of probabilities on $\chi_{AB}$ over its three copies. The copies are orthogonal at the vector vertex, and the two doublet representations have zero cross commutator there. In the notation below $R,D_R,U_R$ denote the conjugates of $E^c,D^c,U^c$.
$$
\begin{aligned}
 h_L&=(1-r)(d-a_u)+r(a_d+b), &h_R&=b+d,\\
 h_Q&=-(a_u+a_d)/2-d, & h_{D_R}&=b-d,\qquad h_{U_R}=c-d .
\end{aligned}
$$
Remove the mutually orthogonal directions
$$
 a=a_u+a_d+b+c,\quad e=a_u-a_d,\quad y=a_u+a_d-4b+2c-2d.
$$
They span the centre, $T_3$ and hypercharge, respectively. With $P=I-\sum_{v=a,e,y}v(v,\cdot)/(v,v)$ the projected Gram matrix on $(R,Q,L)$ is
$$
 G=\frac1{156}\begin{pmatrix}
 19&-27&29-39r\\
 -27&63&39r-33\\
 29-39r&39r-33&91r^2-130r+47
 \end{pmatrix}.
$$
Hence $\|P(h_L-h_R)\|^2=7(r-2/7)^2/12+1/273$, $\det G_{LR}=(2r-1)^2/468$ and $\det G_{RQ}=1/52$. At $r=1/2$ the first two lepton currents are proportional. Adding the doublet quark keeps rank two throughout.

The centre subtraction defines a comparison. Its physical vector couples to twisted RR axions and has a Stückelberg mass, as in [Antoniadis, Kiritsis and Rizos, (4.3)–(4.8)](https://arxiv.org/pdf/hep-th/0204153#page=15). Its tree residue fixes a coupling. It must enter the massive propagator when matching. At the original point even after removing the measured gauge directions, the additional nonabelian gauge fields give light poles. The analytic first oscillator correction to the massless amplitude starts at dimension eight.

<!-- page -->

# 15 · A tensor sector with one colour group

Here is an explicit four-dimensional matching assumption below the string scale. Take a nonlinear sigma model on the common $U(12)\times SO(8)$ orbit of the tensors below. Keep the disk currents as minimally coupled spectators, with canonical gauge kinetic terms and common coupling $g$. Take a sum of positive squared covariant derivatives of the normalized tensors. This realizes independent higher representations. A compactification producing this sector is unknown.

A Hermitian adjoint with three distinct eigenvalues on $A,B,C$ fixes the blocks. Fix an ordered orthonormal pair of real vectors in the neutral plane and an orthogonal complex structure on the other six real directions of the 8. The stabilizer is $U(6)_A\times U(3)_B\times U(3)_C\times U(3)_D$. Use the following three directions, normalized to unit norm, with $n$ one of the neutral vectors. Repeated indices are summed. Tensor slots are ordered.
$$
\begin{aligned}
 T_0&\propto\epsilon_{\alpha\beta} A_{i\alpha}\otimes A_{j\beta}\otimes B_i\otimes C_j,\\
 T_1&\propto C_i\otimes D_i,\\
 T_2&\propto\epsilon_{ijk} B_i\otimes C_j\otimes\bar D_k\otimes n .
\end{aligned}
$$
The hypercharges in sixths sum to $1+1-4+2$, $2-2$ and $-4+2+2+0$. Each vanishes. The support on the first $A,B$ slots of $T_0$ is the two-dimensional span of $\sum_i A_{i\alpha}\otimes B_i$. Invariance of this support forces $g_A=\bar g_B\otimes V$ with $V$ unitary on the weak index. The second pair then gives $g_C=(\det V)^{-1}g_B$. The second tensor requires $g_D=\bar g_C$. The third preserves the common special unitary colour and fixes the last relative phase.

Indeed the three phase covectors are
$$
 k_0=a,\qquad k_1=c+d,\qquad k_2=b+c-d .
$$
On the four block phases they have rank three and common kernel hypercharge. Thus the connected stabilizer has exactly one colour octet, the weak triplet and one abelian generator. The [tangent calculation](scattering.py) has real rank 51 on the 63 block generators. The RR mass leaves hypercharge intact. Ordinary two-ended expectation values would still obey §4. In particular the factorized product in §5 has zero determinant for a single $Y$, as shown in [the junction calculation](../junction-confinement/README.md#1--why-expectation-values-fail). Here $T_0$ and $T_2$ are independent order parameters.

<!-- page -->

## A prediction from three calibrated channels

Use $\tfrac12 f_i^2\|D_\mu T_i\|^2$ for the orbit terms. In the singlet block orthogonal to the measured poles the mass operator is
$$
 M^2=\sum_{i=0}^2\lambda_i k_i\otimes k_i,\qquad
 \lambda_i=g^2 f_i^2+\delta_{i0}M_A^2/\|a\|^2,
$$
where $M_A$ is the Stückelberg mass on a unit centre and the outer product uses the physical scalar product. Other broken generators carry nontrivial subgroup labels, apart from the neutral-plane rotation. It rotates $n$ to an orthogonal vector with zero cross term. No measured current above couples to that plane. The three $k_i$ are independent and generally nonorthogonal, so the centre mixes.

Define $C$ by the local term $-J^t C J/2$ for these vector currents, below all three masses. Use vector pole residues before crossing and expanding the amplitudes. Crossed scalar exchange can Fierz into a local vector structure and must be separated by its pole or calibrated independently. Strip spin factors and work before electroweak breaking.

Expand the five currents modulo $e,y$ in the basis $k_i$. The coefficient matrix $n$ with columns $R,Q,L,D_R,U_R$ obeys
$$
 13 n=\begin{pmatrix}
 3&-7&13r-5&1&-2\\
 5&-3&9-13r&-7&1\\
 -2&9&-1&8&10
 \end{pmatrix}.
$$
Inverting the mass map cancels both basis matrices against the two vertices. With $d_i=g^2/\lambda_i$,
$$
 C=n^t\operatorname{diag}(d_i)n,\qquad
 \det C_{RQ}=(9d_1d_2+4d_0d_1+d_0d_2)/169 .
$$
In particular $-9/2<C_{RQ}^{\rm cross}/C_{RR}<-3/5$ for finite positive coefficients, since the ratio averages $-7/3,-3/5,-9/2$ with positive weights. Here $C_{RQ}^{\rm cross}$ means the single off-diagonal entry.

Three channels determine all three inverse scales. Write $A=C_{RR}, B=C_{RQ}^{\rm cross}, D=C_{R D_R}$. Then
$$
 (d_0,d_1,d_2)=\frac{13}{2}
 (A-2B/3+D,\ A+2B/5-D/5,\ -2A-B-D).
$$
Each must be positive. In particular the first combination measures the inverse centre coefficient even in the presence of the other two tensors. Its vanishing is the decoupling limit. These tests depend on the specified orbit metric.

<!-- page -->

# 16 · A helicity relation independent of the heavy masses

A more general test uses a current identity before removing the centre,
$$
 h_L-\tfrac12 h_R=(1-2r)(\tfrac12 h_R+h_Q-h_{D_R})-\tfrac12 e .
$$
For any common symmetric heavy exchange kernel annihilating the weak direction $e$, put
$$
 D_j=C_{Lj}-C_{Rj}/2,\qquad F_j=C_{Rj}/2+C_{Qj}-C_{D_R j}.
$$
It follows that $D_j=(1-2r)F_j$. Eliminating the unknown probability gives the observable
$$
 \boxed{ D_R F_L-D_L F_R=0,\qquad |D_j|\le |F_j| . }
$$
Here subscripts $R,L$ label the two lepton helicities. This uses only leptonic and semileptonic entries, including the weak average for $Q$. It needs no division at $r=1/2$ or a zero of a calibration channel. Every nonzero $F_j$ independently gives $r=(1-D_j/F_j)/2$. The relation survives arbitrary mixing with the anomalous vector and subtraction of additional measured poles provided every entry uses the same kernel and the external rows retain their current assignments.

If the centre contribution really is absent, $Ph_L=(2-3r)Ph_R+(1-2r)Ph_Q/3$. The same test then uses $F_j=3C_{Rj}/2+C_{Qj}/3$, dropping the right-handed down input. Also $\det C_{LR}=(1-2r)^2\det C_{RQ}/9$ for the two principal minors.

**Rank and scales.** Let $\mathcal H$ project onto the included canonical heavy eigenvectors. If their masses are bounded above by $M_{\max}$, positivity gives
$$
 \det C_{RQ}\ \ge\ \frac{g^4}{M_{\max}^4}
 \det\operatorname{Gram}(\mathcal H h_R,\mathcal H h_Q).
$$
Indeed the inverse propagator weights in the exchange sum are at least $1/M_{\max}^2$, and the determinant is monotone on positive matrices. If the entire two-dimensional $P$ plane is included, the Gram determinant is at least $1/52$. With the centre also included it is $4/117$. An extra light combination removed from the heavy sum can lower the rank to one. In that case retain its pole explicitly. Noncanonical vertices require the Gram test on the matched couplings.

A symmetry projection preserving these external states and the parent cubic also preserves their vector currents. The commutator summed over the contracted oscillator index is equivariant, even under a unitary rotation of copies. Keeping the same $R,Q$ currents and the measured and centre directions therefore retains their two independent projections. A change of external states or of the disk vertex requires recomputing the test. Giving the extra vectors finite masses instead produces dimension-six exchange.


<!-- page -->

## Reproduction

For §§13–16 run `python3 -B scattering.py` with NumPy and SymPy. It reads the tracked character, constructs the external matrices, tests the helicity components and checks the tensor stabilizer and neutral mass inverse.

From this directory run `python3 ../../calculations/orientifold_15vs10.py --check`, `python3 branch.py --check` and `python3 determinant.py --check`. They use NumPy and SciPy. [The plot](branches.py) also uses Matplotlib. The determinant test compares a direct Euclidean integral with the Coleman–Weinberg eigenvalue sum and checks the stationary points and the abelian correction independently.

The main unfinished task for the string interpretation is a photon-preserving interaction that produces a single colour group, the chiral spectrum and the measured fermionic transitions in the same vacuum.
