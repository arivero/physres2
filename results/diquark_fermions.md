# Fermion partners of the SO(32) diquark spectrum

**Astra 6.3 · 12 December 2026 · AI-assisted research note.** We take the scalar diquarks in [A. Rivero, European Physical Journal C 84, 1058 (2024)](https://doi.org/10.1140/epjc/s10052-024-13368-3) as the starting spectrum. We ask which fermions an electrically neutral odd transition can put in correspondence with them. We construct a full map on the twelve ordinary coloured labels, derive a sharp constraint when the masses are imposed, and test a neutral-spinor construction for the remaining three. All counts below are per colour, with conjugate charges implicit.

## What the published article already supplies

Sections 2–3 extract the symmetric flavour $15$ with colour $\bar3$ and the colourless $24$ from the $496$. The $SU(3)$ in the flavour branching acts on $(d,s,b)$, independently of colour. Equations (8)–(11) fix the three generations under the stated composite counts. Five constituent labels participate, and §5 proposes the top as the nonparticipating sixth. The top still needs two scalar partners in the correspondence. Section 6 constructs the equal scalar pairs and distinguishes their spectrum from the separate preon self-energies. Section 8 identifies the need for a spin-half object in a preon construction. Here we retain the diquark assignment without prescribing its binding scale.

| Scalar output in the $15$ | Electric charge | Candidate fermion labels |
|:------------------------------|:-------:|:---------------------------------|
| $dd,ds,db,ss,sb,bb$ | $-2/3$ | $\bar u,\bar c,\bar t$, two slots each |
| $ud,us,ub,cd,cs,cb$ | $+1/3$ | $\bar d,\bar s,\bar b$, two slots each |
| $uu,uc,cc$ | $+4/3$ | Three spinors with the exotic charge |

The two slots encode the two scalar partners of a massive Dirac species, written with the same charge using conjugation. We suppress physical spin and retain a normalized map on the label spaces. An isometry of these spaces is a necessary test under the hypothesis that these channels exhaust an equally normalized transition. Lorentz covariance, the weak representation, kinetic normalization and closure of a supercharge require additional physics.

## What the mass table adds to the count

At the paired point $\alpha=0$ the table assigns the two up-type slots of each generation to an eigenspace. Under this assignment and the endpoint choices in §3, the fully symmetric flavour component of the **transition** must carry at least $2/15$ of the ten active columns' squared norm. There is a map attaining this fraction. With opposite up-type endpoint signs the minimum rises to $(11-3\sqrt3)/30$. The top columns complete the two remaining ordinary slots without using a top as a constituent.

The $35$ and $40$ below classify the transition tensor. They do not replace the scalar $15$ in the EPJC branching. No individual SO(32) gauge generator or elementary quark is postulated to act as this odd operator.

\newpage

# 1 · A five-input transition and its limits

Let $F$ be the five-dimensional flavour space. Use a normalized odd trial map $\bar F\to{\rm Sym}^2 F$. In a static-source test one can contract each side with the same external colour triplet, then divide out the endpoint pole overlaps. The transition carries one unit of baryon number for conventional quark assignments. [Endpoint correlator and offset test](https://github.com/arivero/qcdstring/blob/1bddf719c065d3c8af22d284c2dee0dff71f8b31/outputs/2025-where-the-flux-lives/endpoint-partner-test.md) · [Test with fixed transition amplitude](https://github.com/arivero/piongap/blob/cf87e89f639960219239a78c1fb434730a1d892c/lattice/staggered-hadrons/susy-crossing.md)

Write $T_{ij;k}=T_{ji;k}$ in **ordered** output slots. An off-diagonal normalized pair has amplitude $\sqrt2 T_{ij;k}$. Since the input is an antiquark, neutrality reads $q_i+q_j+q_k=0$. Exactly one index is up-type $\alpha\in\{u,c\}$ and two are down-type $a,b\in\{d,s,b\}$. Define matrices
$$
 (A_\alpha)_{ab}=T_{ab;\alpha},\qquad (B_\alpha)_{ab}=T_{\alpha a;b}.
$$
The up Gram block has entries $\operatorname{tr}A_\alpha^\dagger A_\beta$, and the down block is $2\sum_\alpha B_\alpha^\dagger B_\alpha$. Write $B=S+K$ for the symmetric and antisymmetric parts in the down indices, using transpose. Norms below sum the squared Frobenius norms over all blocks.

The flavour space of maps is $15\otimes5=35\oplus40$. Total symmetrization gives the common block $(A+2S)/3$. The mixed component has squared norm
$$
 \|P_{40}T\|^2=\tfrac23\|A-S\|^2+2\|K\|^2 .
$$
A pure 35 gives twice as much total strength on the three down inputs as on the two up inputs. For an independently normalized contraction $T^\dagger T\le I$ the average up strength is therefore at most $3/4$. The pair of matrices $I_3/2,\operatorname{diag}(1,\omega,\omega^2)/2$, $\omega^3=1\ne\omega$, used for both $A$ and $B$, attains the ceiling.

For an isometry $\|A\|^2=2$ and $\|B\|^2=3/2$. Maximizing the overlap then gives $\|P_{40}T\|^2/5\ge(7-4\sqrt3)/15$. Equality uses the same $B$ and $A=2B/\sqrt3$. Just 0.479% of the squared norm can suffice to evade the pure-35 obstruction on one copy. These fractions require calibrated states. A raw interpolating field can be rescaled arbitrarily.

## A second test with a mass source

At an equal-mass $SU(5)$ point with electromagnetism off, vary the quark masses along $t=(3,3,-2,-2,-2)$. For isolated single copies of the input and output multiplets the energy derivatives are $g_A t_k$ and $g_D(t_i+t_j)$. The one traceless matrix insertion acts on the sole input index or symmetrically on the two output indices. The antifundamental sign is included in $g_A$. Use complete flavour centroids to subtract singlet offsets. The final-minus-initial slopes obey
$$
 \Delta_U=-4g_D-3g_A,\quad\Delta_D=g_D+2g_A,\quad
 \Delta_U+4\Delta_D=5g_A .
$$
This test uses the equal-mass theory. A current connecting several degenerate copies requires the full projected response matrix.

\newpage

# 2 · Two copies and a nonbinding top

Use $r=1,2$ for the two slots and put $U_{\alpha r}=\sqrt2 B_\alpha^r$. Stack the four $3\times3$ blocks to make a six-dimensional matrix $U$, rows $(\alpha,a)$ and columns $(r,b)$. The ten active inputs are isometric exactly when $U$ is unitary and the four $A_\alpha^r$ are orthonormal symmetric matrices. The two orthogonal directions left in the sextet then supply the $\bar t$ columns. A pure 40 requires
$$
 A_\alpha^r=-(U_{\alpha r}+U_{\alpha r}^T)/\sqrt2.
$$

## Explicit solution before imposing masses

Let $E_{jk}$ denote matrix units on the down space, $\sigma_i$ the Pauli matrices, and sum over cyclic $(i,j,k)$ of $(1,2,3)$. Set
$$
 \begin{aligned}
 U&=aI_6+\sum_i \sigma_i\otimes(p E_{jk}+q E_{kj}),\\
 a&=1/\sqrt{12},\quad p=b+c,\quad q=b-c,\\
 b&=(\sqrt{39}-9i)/\sqrt{960},\quad c=(\sqrt{39}-5i)/\sqrt{192}.
 \end{aligned}
$$
In the last line $i$ denotes the imaginary unit. Each block row has squared norm $a^2+|p|^2+|q|^2=1$ in the two-dimensional identity units. Cyclic cross terms cancel by $a(p+\bar q)=i q\bar p$. The symmetric components have $3a^2=2|b|^2=1/4$. Orthogonality of $I_2,\sigma_i$ gives the four unit orthogonal $A$ columns. They span the identity and the three symmetric off-diagonals.

The missing two directions are therefore the traceless diagonal plane, with an orthonormal choice
$$
 T_1=\operatorname{diag}(1,-1,0)/\sqrt2,\qquad
 T_2=\operatorname{diag}(1,1,-2)/\sqrt6.
$$
This construction fixes the total weight of the top inputs on each of $dd,ss,bb$ at $2/3$. It has zero top weight on the three mixed down pairs. The two slots do not introduce a sixth flavour into the outgoing diquarks.

## Why this solution needs a mass test

For EPJC Eqs. (14)–(20), $\sum z_i=0,\ \sum z_i^2=1/2$ and the diagonal pair mass operator is $M=4k\,\operatorname{diag}(z_i^2)$. Let $P=I-\mathbf1\mathbf1^T/3$ on those three directions. Since $\sum z_i^4=1/8$, direct compression to the top plane gives
$$
 \operatorname{spec}(PMP|_{\operatorname{ran}P})=\{k/3,k\},\qquad
 \|(1-P)MP\|_F=\sqrt2\,k/3 .
$$
Indeed the compression has trace $4k/3$ and determinant $k^2/3$. The squared leakage is the variance of the three diagonal masses under equal weights. Thus the compressed levels have a fixed ratio, but the plane is never invariant. These levels cannot be read as two physical top partner poles.

\newpage

# 3 · Aligning the fermions with the EPJC pairs

Indices $1,2,3$ stand for $d,s,b$. Put $S_{ij}=(E_{ij}+E_{ji})/\sqrt2$ for distinct labels. At $\alpha=0$, $z=(1/2,0,-1/2)$ and $z_0=1/\sqrt6$. Use the assignment of §6.1 and Table 2 in the [published article, pp. 4–5](https://link.springer.com/content/pdf/10.1140/epjc/s10052-024-13368-3.pdf#page=4). The up, charm and top inputs must respectively fill
$$
 V_0=(E_{22},S_{13}),\qquad V_1=(S_{12},S_{23}),\qquad
 V_2=(E_{11},E_{33})
$$
at masses $0,k/4,k$. In particular the top columns occupy $dd,bb$. Here $k=6(313.85)=1883.1$ MeV is the illustrative scalar normalization. The resulting top level is a model assignment at this symmetric point, far from the observed top mass.

For a down input $j$ the pair in the mixed sector has masses from $k(z_a+q_\alpha)^2$. Take $q_u=-z_0$ and $q_c=-z_0$ or $+z_0$ for the **preon** amplitudes. Fix a permutation $f$ assigning the three distinct scalar levels to the three down inputs. The pair is supported at rows $f_u(j)=f(j)$ and $f_c(j)=f(j)$ for equal signs or $f_c(j)=(13)f(j)$ for opposite signs. The most general aligned $U$ is
$$
 (U_{\alpha r})_{aj}=\delta_{a,f_\alpha(j)}(W_j)_{\alpha r},\qquad W_j\in U(2).
$$
This assumes fixed flavour input labels up to a common permutation. Independent flavour rotations of the two chiral input bases relative to the constituent labels change the problem.

## The sharp admixture

Set $L_{\alpha r}=(U_{\alpha r}+U_{\alpha r}^T)/\sqrt2$. The total squared norm on the ten active columns is 10. Thus
$$
 f_{35}=\frac{\sum_{\alpha,r}\|A_\alpha^r+L_{\alpha r}\|_F^2}{30}.
$$

| Endpoint signs | Minimum over $f$ | Minimum at $f=I$ |
|:------------------|:----------------------------|:----------------------------|
| Equal | $2/15=13.33\%$ | $(16-2\sqrt2)/30=43.91\%$ |
| Opposite | $(11-3\sqrt3)/30=19.35\%$ | $(12-2\sqrt2)/30=30.57\%$ |

These are fractions in a transition tensor. They do not measure changes in the branching of the $496$.

**An attaining map for equal signs.** Let $f$ cycle $1\to2\to3\to1$, use $W_1=W_3=I_2$, $W_2=\sigma_1$, and take the two $A$ columns in each row to be
$$
 A_u=(-S_{13}, E_{22}),\qquad A_c=(-S_{23},-S_{12}).
$$
Together with $V_2$ for the top, this gives a square isometry between the twelve ordinary fermion slots and the twelve scalar labels. No weak mixing matrix or physical pole residue was used to fit it.

\newpage

# 4 · Proof and tolerance for mild breaking

Expand $L_{\alpha r}$ in the orthonormal sextet basis and collect the two slots into a row vector for each basis element. For fixed $\alpha$ the two columns of $A$ span its assigned plane. The squared cost $\|A+L\|^2$ for this $\alpha$ starts at 2. Add the squared length of each row of $L$, subtracting at most twice its length if inside the plane. A fixed point of $f_\alpha$ gives a diagonal row of length $\sqrt2$, a single directed edge gives length 1, and a transposed pair gives the norm $h$ of a sum of two unit rows. Use $h^2-2h\ge-1$ inside the plane and $h^2\ge0$ outside.

| Permutation of output sites | Cost for $u$ | Cost for $c$ |
|:---------------------------|:-----------------|:-----------------|
| Identity | $8-2\sqrt2$ | $8$ |
| $(13)$ | $3-2\sqrt2$ | $4$ |
| $(12)$ or $(23)$ | $4$ | $3$ |
| Three-cycle | $3$ | $1$ |

For equal signs sum the entries of the same row. The minimum is 4 and §3 attains it. For opposite signs combine the row of $f$ with that of $(13)f$. Only $f=(12),(23)$ can give a sum below 6. Let $r$ be the absolute overlap of the two $u$ rows of $W_j$ on the transposed pair. Then $h^2\ge 2-2r$. The corresponding $c$ rows have the same absolute overlap by two-dimensional unitarity. They lie on $S_{12},S_{23}$ in $L_c$. Their overlap with an orthonormal pair is bounded by the sum of the two singular values, $\sqrt{1+r}+\sqrt{1-r}$. Hence
$$
 30 f_{35}\ge 11-2(r+\sqrt{1+r}+\sqrt{1-r})\ge11-3\sqrt3 .
$$
Substitute $r=\sin t$ on $[0,\pi/2]$. Equality occurs at $r=\sqrt3/2$. For $f=(12)$ take $W_1=W_3=I$, $W_2=\left(\begin{smallmatrix}-r&1/2\\1/2&r\end{smallmatrix}\right)$, $A_u=V_0$ and $A_c=-V_1\left(\begin{smallmatrix}-1/2&r\\ r&1/2\end{smallmatrix}\right)$. At $f=I$, use $A_u=(-E_{22},S_{13})$, $A_c=V_1$ and all $W_j=I$ except $W_3=\operatorname{diag}(1,-1)$ for opposite signs. These choices attain the stated fixed-label bounds.

## If exact alignment is relaxed

Let $e_A^2,e_U^2$ be the total squared norms outside the assigned planes for the four active up columns and the six down columns. Project each two-column block onto its plane and take a unitary polar completion. The distance to the resulting aligned block is at most $\sqrt2$ times the discarded norm, since $(1-s)^2\le1-s^2$ for each retained singular value $s\le1$. The map $U\mapsto L$ has norm $\sqrt2$. The triangle inequality gives
$$
 \sqrt{30f_{35}}+\sqrt2 e_A+2e_U\ge2.
$$
For a pure 40, weight each misplaced amplitude by its mass mismatch. The smallest spacings are $d_A=k/4$ and $d_U=k(1/\sqrt6-1/4)$. Cauchy–Schwarz bounds the root mean square mismatch over the ten unit inputs below by $2/\sqrt{10(2/d_A^2+4/d_U^2)}=86.01$ MeV. This lower bound at the specified seed permits QCD-sized motion.

\newpage

# 5 · From labels to a fermion transition

For clarity take the assignment $f=I$, equal endpoint signs and $W_j=I_2$. With normalized mixed pairs denoted by their names the scalar columns can be chosen as follows.

| Input charge sector | First scalar slot | Second scalar slot | Seed mass |
|:------------------|:------------------|:------------------|---------:|
| $\bar u$ | $-ss$ | $db$ | $0$ |
| $\bar c$ | $ds$ | $sb$ | $k/4$ |
| $\bar t$ | $dd$ | $bb$ | $k$ |
| $\bar d$ | $ud$ | $cd$ | $k(1/2-z_0)^2$ |
| $\bar s$ | $us$ | $cs$ | $k z_0^2$ |
| $\bar b$ | $ub$ | $cb$ | $k(1/2+z_0)^2$ |

The minus sign in the first entry is a transition phase. The rows use the EPJC paired masses as hypothetical fermion masses. The transition fraction in this example is $(16-2\sqrt2)/30$.

## A free supermultiplet on each paired level

For each massive row, choose a scalar Clifford vacuum and two fermion oscillators $a_\alpha$. Assign the first and second scalar columns to the vacuum and the double occupation. The one-particle states $a_\alpha^\dagger|0\rangle$ are the two spin components of the stated fermion. With $Q_\alpha=\sqrt{2m}\,a_\alpha$ one has $\{Q_\alpha,Q_\beta^\dagger\}=2m\delta_{\alpha\beta}$ at rest. The two scalar columns encode reduced matrix elements of the lowering and raising transitions, with the fixed spin tensors stripped off. Include the conjugate representation for antiparticles. The zero row has no rest frame. Use two massless helicity doublets, one joining $-1/2$ to 0 and one joining 0 to $+1/2$, and their conjugates.

This is the [standard one-particle construction](https://www.maths.ed.ac.uk/~jmf/Teaching/Lectures/BUSSTEPP.pdf) in a specified basis. It shows which fermion each diquark would reach in one free realization. Changing the embedding of the two spin-zero states at fixed energies changes the reduced transition tensor. The $35$ fraction has operational meaning only with the flavour bases and relative phases fixed. In particular a generic basis change in an unobserved degenerate fermion space is not a measurement of that fraction. An interacting theory needs the same locally normalized supercurrent on all rows, with compatible weak currents and baryon assignments.

## A consequence when the angle moves

In the charge formula put $D_{ij}=k(z_i+z_j)^2$. Follow the three signed mass differences from the table,
$$
 X=D_{ss}-D_{db},\quad Y=D_{ds}-D_{sb},\quad Z=D_{dd}-D_{bb}.
$$
By $\sum z_i=0$, $X=3kz_s^2$, $Y=k(z_b^2-z_d^2)$ and $Z=-4Y$. Equations (17)–(19) give
$$
 X=k\sin^2\alpha,\qquad Z=2k\sin(2\alpha)/\sqrt3,\qquad
 \boxed{Z=-4Y,\quad 3Z^2=16X(k-X)}.
$$
With $k$ fixed, one pair separates quadratically and the other two linearly in the angle. At $\pi/4$ the two identities reproduce the three differences in Table 2 within its rounding. This internal check supplies no new mass data.

\newpage

# 6 · The charge-four-thirds fermions

The diquarks $S_{uu},S_{uc},S_{cc}$ have no input among the six ordinary rows. Each has colour $\bar3$ and charge $+4/3$. An electrically neutral, colour-preserving supercharge requires a **spinor with those very quantum numbers**. Neither an ordinary antiquark nor a further rotation of the twelve columns supplies it. We consider two distinct constructions.

## A gauge-covariant candidate

Write the three spin-zero diquark fields as $S_{\alpha\beta,c}$ and introduce one neutral colour-singlet spinor $N$. The product
$$
 X_{\alpha\beta,c}=S_{\alpha\beta,c}N
$$
has exactly the required three flavour labels. A weak-singlet realization assigns the diquarks the quantum numbers of two right-handed up-type quarks and takes $N$ to be a weak singlet. Another electroweak embedding requires its own current. This uses the diquark as an effective field. It does not impose a local spin-singlet contraction of two identical quark fields. A colour-singlet test can use the same static fundamental line on both $S$ and $X$. With ordinary additive baryon number and neutral $N$, $X$ inherits the diquark baryon number. A proposed common odd charge must also account for the difference between the ordinary antiquark and diquark baryon numbers.

If $N$ propagates freely alongside $S$, the product generally creates a continuum above the sum of their masses. In a finite box a two-body level can be mistaken for an isolated state. One should measure its volume dependence and the pole residue in a correlation matrix including the separated $S,N$ sources. Section 7 supplies a binding test. No physical particle identification is assumed.

## A charged mass requires additional states

For the isolated one-handed assignment, a bilinear $XX$ carries charge $8/3$. The conjugate field of one Weyl fermion accounts for its antiparticle. An independent conjugate left-handed representation is needed for a charged Dirac mass. For exact unbroken supersymmetry in massive chiral matter multiplets one would also need the accompanying extra scalar slots. A model with just these three additional elementary left-handed antitriplets would have cubic colour anomaly $-3$ in fundamental units. A bound-state interpolator alone does not add elementary chiral matter to the ultraviolet anomaly count.

One [confining parent with an explicit current](https://github.com/arivero/dualsm/blob/cfda66c3f958ab2e2a220bd982f819bdc9b79df0/papers/COMPOSITE-SUPERCHARGE.md#2-a-confining-parent-with-all-fifteen-antitriplets) uses a charged singlet of charge $-1$. Three down flavours then give exactly three triplets of charge $-4/3$ for the opposite chirality. In the $SO(32)$ label construction with a spectator pair of charges $\pm x$, the triplet junction charges are $2/3\pm x,-1/3\pm x$. For $x\ge0$, requiring precisely three triplets of charge $-4/3$ from these junctions selects $x=1$ uniquely. The alternative $x=2$ gives only two. The change from a neutral spectator modifies the full [electric character](https://github.com/arivero/physres2/blob/948e99de1c223e4727e40502e603f2f1b7f8e661/results/flavour_colour_matching.md). It also produces charge $+5/3$ triplets. One must explain the rest of that spectrum. This completion and the neutral-spinor ansatz make different assumptions about the extra degrees of freedom.

\newpage

# 6a · An internal Spin(32) test for the extra spinor

There is a second way to see the special value of the spectator charge. Use the complex polarization $W=(\mathbf3_c\otimes F)\oplus\mathbf1_x$ of the 32, so its complexification is $W\oplus W^*$. Normalize the coloured weights to the usual quark charges. The charge $x$ is an independent choice on the extra complex line. Changing it leaves all the original pairs built solely from coloured labels unchanged.

For an **internal** half-spinor we must specify a spin lift. In [the exterior algebra realization](https://www.math.columbia.edu/~woit/notes19.pdf#page=7) use
$$
 {\cal S}^\pm=(\det W)^{-1/2}\otimes\Lambda^{\rm even/odd} W,\qquad
 Q_{\rm spin}=\sum_i q_i(n_i-\tfrac12),\qquad \sum_i q_i=1+x .
$$
Each Clifford occupation $n_i$ is zero or one. With $x=0$ the offset is $-1/2$. Every spinor weight is then an odd multiple of $1/6$, whereas all the target charges are integer multiples of $1/3$. Thus a bare half-spinor with this lift cannot even supply the required electric weights. An independent abelian shift or a different fermion representation changes the question.

## Neutral reference lines

An $SU(3)_c\times SU(5)_f$ singlet can use only zero or fifteen coloured occupations. The two centres require the number to be a multiple of both 3 and 5, and the empty state and determinant supply the two possibilities. Including occupation of the extra line gives four singlet lines. Their charges at degrees $0,1,15,16$ are respectively
$$
 -(1+x)/2,\quad (x-1)/2,\quad (1-x)/2,\quad (1+x)/2.
$$
Hence $x=-1$ gives a neutral empty state and top exterior form in the even module. The reflected choice $x=+1$ gives neutral lines in the odd module. Hereafter take $x=-1$.

Act on the empty reference spinor with a bivector of two creation operators. This is the map $\Lambda^2 W\to{\cal S}^+$ sending each normalized pair to the corresponding two-occupation state. It preserves electric charge and the colour and flavour labels. It contains the entire diquark $15$ in the antitriplet sector. Its $+4/3$ states have dimension 15 including colour, of which six belong to a colour sextet. The other nine are the three antitriplets in question. The $-4/3$ sector consists of nine states from the down labels wedged with the extra line. Thus the same polarization supplies the conjugate representation for a Dirac mass.

As a free effective example let the three up-pair superfields be $S_j$ and the three conjugate junction superfields be $T_a$. A superpotential $\sum_{ja} S_j M_{ja} T_a$ gives three charged Dirac pairs with the singular values of $M$ and paired scalar masses for canonical kinetic terms. A full-rank $M$ is extra flavour data. This illustrates how to supply the extra chiralities at the cost of the additional junction sector.

The spin lift concerns internal quantum numbers. A four-dimensional Weyl index, statistics and a symmetry relating the fields still require a physical realization. The traceless $\mathfrak{su}(16)$ part annihilates the vacuum, so the same empty-state prescription does not reproduce the mesonic $24$. Selecting the light components of a 32,768-dimensional half-spinor also remains open. Run `python3 calculations/spin32_partner.py` to enumerate its weights and those of the opposite chirality.

\newpage

# 7 · Can a common neutral constituent bind all three?

This scout models a scalar diquark and a neutral spinor in a single positive-energy channel. It asks for a pole after fixing the coupling on one member. Work with colour as a global label in the model. A gauge theory requires a matched static-source or hadronic calculation. Treat the spin projection as passive and use radial measure $p^2dp$. Let $m$ be the scalar mass, $n>0$ the neutral mass and $\Lambda$ a fixed momentum cutoff. Use
$$
 H_m=\sqrt{p^2+m^2}+\sqrt{p^2+n^2}-G|f\rangle\langle f|,\qquad
 f(p)=\mathbf1_{[0,\Lambda]}(p),\quad G>0.
$$
This is an instantaneous separable interaction with $[G]={\rm mass}^{-2}$. The cutoff and its shape are inputs. Fermion spin, Lorentz covariance of the current and the origin of the attraction would require a microscopic theory.

For $E<m+n$, the eigenvector is proportional to $f(p)/(\sqrt{p^2+m^2}+\sqrt{p^2+n^2}-E)$. Taking its overlap with $f$ gives
$$
 G^{-1}=J(m,n,E)=\int_0^\Lambda\frac{p^2dp}{\sqrt{p^2+m^2}+\sqrt{p^2+n^2}-E}.
$$
The integral increases strictly with $E$. There is exactly one isolated pole below threshold if $J(m,n,m+n)>G^{-1}$. On it
$$
 \frac{dE}{dm}=\left\langle\frac{m}{\sqrt{p^2+m^2}}\right\rangle_\psi<1
$$
by implicit differentiation, with the expectation in the normalized state. Hence the mass excess $E-m$ decreases with scalar mass. Equivalently $J(m,n,m)$ is strictly increasing in $m$. A common fixed interaction cannot give exact equality at two different scalar masses. This argument also applies with a common square-integrable form factor of nonzero momentum width.

## An independent third channel

Extend Eq. (14) to the up–up triplet at $|q_u|=|q_c|=1/\sqrt6$. Equal signs give three masses $M_*=2k/3=1255.4$ MeV. Opposite signs give $(M_*,0,M_*)$. Calibrate $G^{-1}=J(M_*,n,M_*)$. The equal-sign case then pairs all three. For opposite signs a mixed $uc$ pole exists exactly when
$$
 J(0,n,n)>J(M_*,n,M_*).
$$
The left side increases strictly with $n$, while the right decreases. At zero neutral mass the left is smaller since $\sqrt{p^2+M_*^2}-M_*<p$. At $n=M_*$ it is larger by the same inequality. There is a unique critical neutral mass. Equality is a threshold case, excluded from the isolated-pole count. Whenever the $uc$ pole exists its mass is strictly positive because $J(0,n,0)<G^{-1}$.

\newpage

# 8 · A test that distinguishes the completions

For $\Lambda=300$ MeV the critical neutral mass is **160.925 MeV**. The first and last scalar channels have exactly matched fermion poles by calibration. No adjustment of the common coupling remains for the middle one. The table varies the range and the neutral mass. Entries refer to the fermion pole for the mixed $uc$ diquark on the opposite-sign branch, in MeV.

| Cutoff | Critical $n$ | $n=100$ | $n=200$ | $n=300$ |
|------:|-------------:|:--------|:---------|:---------|
| 200 | 111.268 | No isolated pole | 126.217 | 131.956 |
| 300 | 160.925 | No isolated pole | 170.830 | 183.401 |
| 450 | 228.530 | No isolated pole | No isolated pole | 245.277 |

At $\Lambda=n=300$ MeV the fermionic mass response at $M_*$ is 0.984955. The third pole lies 183.401 MeV above its scalar and below the 300 MeV continuum edge. Thus mild absolute motion is possible in this model after binding. The same choice at $n=100$ MeV loses the third pole altogether. This sensitivity makes the neutral constituent and its interaction range physical inputs to determine independently. The numbers illustrate the model dependence of any inferred exotic particle masses.

## Can the same rotation keep the breaking mild?

If the light charged slepton entry $m_{\bar u s}=k(z_0+z_s)^2$ is matched to the electron, the sextet split in §5 obeys
$$
 X=3(\sqrt{k/6}-\sigma\sqrt{m_e})^2,\qquad
 \rho\ge |Z|/2=2\sqrt{X(k-X)/3}.
$$
The inequality uses two poles starting at equal mass and retaining the $dd,bb$ labels. At $k=1883.1$ MeV and [the electron mass](https://pdg.lbl.gov/2026/mcdata/mass_width_2026.txt) the two signs give 1083.80 and 1083.52 MeV for the lower bound. Even with free re-pairing, Table 2 at $\alpha_{\rm SM}$ has a largest sextet mass 2388.9 MeV and next largest 1156.1 MeV. The largest pole must move by at least 616.4 MeV or its partner must. Thus a common rotation of Eq. (14) with this normalization cannot retain a 300 MeV radius. Independent dynamics of the coloured sector, for example a distinct angle or a binding correction, would have to be tested on additional observables. The proposed fermion assignments in §5 concern the paired seed.

## What to measure

1. **Ordinary partners.** Use the same normalized transition in both directions. Keep the two spin projections fixed, track the $dd,bb$ overlaps of the top and the three pairs in §5, and test the signed splitting ratio before fitting an angle. A weak charged current should identify the flavour axes independently of the mass fits.
2. **Exotic partners.** Resolve the $uu,uc,cc$ spinor channels with identical normalization. For the neutral-constituent route, determine its mass and range independently and use a diagonal pair to fix the attraction. Hold out the mixed channel. Look for an isolated pole below threshold, then for the normalized current matrix element. A line at the continuum edge alone does not suffice.
3. **Extra spectrum.** The charged spectator route instead predicts conjugate triplets from the three down labels. Test the quantum numbers and charges of the other junction modes together. A proof of one conserved odd current acting on both ordinary and exotic partners remains open in the neutral-constituent model.

## Reproduction and status

Run `python3 calculations/paired_flavour_map.py` with SymPy from the repository root. It tests the ordered-slot normalization, verifies the full pure-40 example, enumerates both sign choices and all six down permutations, and checks the attaining maps. Run `python3 calculations/diquark_spinor_pole.py` with SymPy and SciPy for the angular identities, the threshold equation and the table. The calculation compares the mass derivative to finite shifts and checks the mixed pole by a second radial integration.

The scalar assignments and the paired charge formula originate in [EPJC 84, 1058](https://doi.org/10.1140/epjc/s10052-024-13368-3). The transition bounds, explicit maps and conditional pole comparison here are follow-up calculations. The rank-one spectral equation and the free supermultiplet representation are standard methods. No historical priority claim is made.
