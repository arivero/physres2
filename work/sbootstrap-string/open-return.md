# The same quark modes in two open-string transitions

**Working calculation, 29 December 2026.** The system is a weakly coupled Type I orientifold. The proposed test uses one Chan–Paton projection and one flat connection throughout. The three-string gauge vertex gives a calculable interaction and a superpartner pole. It remains a different question whether the pole becomes a composite of physical quarks in the infrared.

## 1. Start with a known string

[Antoniadis, D’Appollonio, Dudas and Sagnotti, §4, Eqs. (4.9)–(4.11)](https://arxiv.org/pdf/hep-th/9812118#page=16) give a freely acting example. The extra involution reflects four torus directions and translates by half a period on a spectator circle. Worldsheet orientation reversal gives an O9 plane. There is no fixed O5 plane. The tadpoles require 32 D9 labels. With reflection signs $P=(+1)^{12}(-1)^{20}$, the integer levels have $\mathcal N=2$ vectors of $SO(12)\times SO(20)$ and a bifundamental hypermultiplet. The other momentum levels have a different projection. Work below them.

This choice changes the compactification from the fixed-point $U(16)$ example. In the present theory all vertices used below are in the 99 sector. No 59 fields, composite postulate or flavour-dependent contact terms enter the calculation. See [the projection and its alternatives](odd-type-i.md).

### The first additional input

Select ten real directions of each sign and put a constant gauge field on one reflected circle. At the equal point take its generator proportional to
$$
J=\begin{pmatrix}0&I_{10}\\-I_{10}&0\end{pmatrix},\qquad PJP^{-1}=-J.
$$
This is compatible with reflection because the coordinate also reverses. For a generic nonzero angle the invariant active matrices commuting with $J$ have the form
$$
\begin{pmatrix}A&B\\-B&A\end{pmatrix},\qquad A^t=-A,\quad B^t=B.
$$
The reflection keeps $A$ in the vector sector and $B$ in the hypermultiplet sector. Thus the active adjoint has dimension 45, and the matter has 55 real gauge directions. The latter split as a trace singlet and a traceless symmetric **54** of the diagonal $SO(10)$. Each gauge direction carries the corresponding supersymmetric polarizations. The twelve remaining real endpoint directions are spectators with their own gauge fields.

Choosing a complex five $F$ in the real ten gives
$$
54_{\mathbb C}=\mathrm{Sym}^2F\oplus\mathrm{Sym}^2F^*\oplus\mathrm{End}_0F
=15+\overline{15}+24 .
$$
Here the 54 follows from the equal blocks and their parities. The [Clifford calculation](boundary-fermions.md) explains why the number of boundary fermions alone does not enforce that choice.

## 2. Two readings of the five

Put colour on the first three labels and let $Q_A$ on $F$ have eigenvalues $(1/6,1/6,1/6,1/2,1/2)$. In the 16 complex directions of the full 32 use $3Q_A=(1/2)^6,(3/2)^{10}$, with colour acting on the two triples. This gives a valid colour–electric quotient. In particular
$$
15=6_{1/3}+2\cdot3_{2/3}+3\cdot1_{1},\qquad
24=8_0+4\cdot1_0+2\cdot3_{-1/3}+2\cdot\bar3_{1/3}.
$$
The antisymmetric vector sector includes the other down-type colour orientation.

A different Cartan action is $Q_F=3Q_A-\tfrac56 I_F$ on $F$. Its five eigenvalues are $(-1/3,-1/3,-1/3,2/3,2/3)$. Extend it by sums on pairs and differences on mesons. This is the [flavour count in the 2024 letter](https://arxiv.org/html/2407.05397v3#S2). It puts charges $-2/3,+1/3,+4/3$ on the same three blocks of the $15$, and splits the $24$ into twelve neutrals and six states of each unit charge.

The three positions carrying $+4/3$ in the second reading are precisely the three charged singlet positions in the first. Keeping the same colour action would give fractionally charged singlets and violate the colour–electric quotient. A change of physical subgroup or additional colour degrees of freedom is essential. The present vacuum gives a concrete link between the two assignments and leaves the original coloured $(15,\bar3_c)$ unaccounted for as a whole.

## 3. Turn on the splittings

Measure the Wilson phases in momentum units on the two orthogonal circles, taking the branches connected to zero momentum. On the reflected circle replace the common magnitude $m$ in the five complex planes by $(m,m,m,k_1,k_2)$. In the diagonal covering basis denote the two colour triples by $c_\pm$ and the two pairs of singlets by $H_{i\pm}$. Their reflected momenta are $\pm m$ and $\pm k_i$. Reflection exchanges signs. On the translated circle choose equal shifts $a$ for all ten active complex labels. These two background matrices commute. Define
$$
d_i=m-k_i>0,\quad d_1\ne d_2,\qquad s=2a>0,\qquad u_i^2=d_i^2+s^2.
$$
Keep $d_i,s$ small compared with $m$, itself below the first nonzero compactification and oscillator thresholds. Keep the unneeded spectator states away from the selected channels. A complete choice of inert holonomies must also implement the global charge lift in the heterotic description.

Each entry denotes a representative before including the image and the conjugate. The letter $S$ below denotes the lighter down-type channel $S_0$ in [the three-field calculation](odd-physical.md).

| Label | Representative | $Q_A$ | Mass squared |
|---|---|---:|---:|
| $U_i$ | $c_++H_{i-}$ | $+2/3$ | $u_i^2$ |
| $D_i$ | $c_- - H_{i-}$ | $-1/3$ | $d_i^2$ |
| $S$ | $-c_+-c_-$, antisymmetric colour | $-1/3$ | $s^2$ |
| $L_{ij}$ | $H_{i-}+H_{j+}$, symmetric projection | $+1$ | $(d_i-d_j)^2+s^2$ |
| $N_{ij}$ | difference of two same-sign singlet labels | $0$ | $(d_i-d_j)^2$ |

There are two up labels and three down labels in these selected channels. Adding $U_i$ to $D_i$ cancels the shared $H_{i-}$ and gives the conjugate of $S$. Combining $U_i$ with the charge conjugate of the reflected $D_j$ cancels the colour label and gives $L_{ij}$. The diagonal pair and its image select a single symmetric direction, and the two cross orientations share a third. The projection signs distinguish these paths from the colour sextet and the antisymmetric lepton tensor.

### An observable held out of the three masses

Fix $M_{D_1}, M_{D_2}, M_S$. The gauge action then gives
$$
M_{U_i}^2-M_{D_i}^2=M_{L_{ii}}^2=M_S^2,\qquad
M_{L_{12}}^2-M_S^2=M_{N_{12}}^2=(M_{D_1}-M_{D_2})^2 .
$$
No charged-lepton mass was used to set these three inputs. This test assumes equal active spectator shifts. The more general [two-circle spectrum](four-h-geometry.md) identifies precisely how it changes if the two singlet shifts are freed. In particular the equal diagonal lepton masses prevent a direct fit to observed charged leptons.

## 4. A common normalized fermion test

Use one unbroken supersymmetry subalgebra and the physical chiral fields of the 99 gauge action. The gauge vertex and the cubic superpotential have strengths fixed by the same $g$. Take $\mathrm{tr}_{32}(T^\dagger T)/2=1$ for each probe generator. The coefficients below refer to the imaginary scalar polarization orthogonal to the eaten mode. Strip the two independent spinor contractions before comparing pole residues.

Let $p_i=s/u_i$ and $r_i=d_i/u_i$. In the convention of the [spinor calculation](four-h-poles.md), the two rows specify the two degenerate up-fermion preparations $U_i,U'_i$. The columns are the two chiral couplings. Apart from an external phase the same matrix occurs in both vertices:
$$
A_i=\begin{pmatrix}0&-p_i\\1&-r_i\end{pmatrix},\qquad
C_{S,i}=\frac{g}{\sqrt2}A_i,\qquad
C_{L,ij}=-g\sqrt{\frac{1+\delta_{ij}}{2}}\,A_i .
$$
These are the fixed-colour coefficients. The $S$ vertex uses a colour alternating tensor, while $L$ uses the identity. Contracting with normalized colour tensors gives factors $\sqrt2$ and $\sqrt3$. **For the same up-fermion preparation**, the ratio of matching nonzero reduced lepton to down-channel residues is therefore
$$
\frac{\mathcal R_{L,ij}}{\mathcal R_{S,i}}
=\frac{3}{2}(1+\delta_{ij}).
$$
The diagonal prediction is 3 and the cross prediction is $3/2$. This cancellation survives a common unitary change of the two up-fermion preparations. It does not survive selecting different unobserved rotations for each experiment.

The crossed charged-lepton orientations have a further test. For the first up preparation the reduced right-chiral matrix is proportional to $(p_1,p_2)^t(p_1,p_2)$. It has rank one and its ratio of nonzero components is fixed by $p_2/p_1=u_1/u_2$. Each cross channel has an invertible analytically continued spin Gram matrix for $s d_j\ne0$. Some spin sums vanish by cancellation. The prediction is a polarized amplitude factorization and gives no real decay width. The poles lie below the indicated two-body thresholds.

The other two quark vertices also survive. With $U_i=\psi_3(U_i^+)$, $D_i=\psi_2(D_i^-)$ and $S=\lambda(S^+)$, the scalar partners are selected through the same fermion mass matrices. In units $g/\sqrt2$ at fixed distinct colours the left and right coefficients for $SD_i$, $SU_i$, $U_iD_i$ are $(1,0)$, $(1,-p_i)$, $(0,p_i)$ up to phase conventions. The first return scalar has squared overlap $r_i^2$ with the selected conjugate up fermion, with its remaining strength in the other degenerate spinor. Thus $r_i^2+p_i^2=1$ also relates a partner projection to a measured chiral amplitude. The interactions are gauge and supersymmetry vertices. A dynamical bound-state interpretation requires additional evidence.

## 5. Which states wind?

The [circle construction for the freely acting model](four-h-lift.md) uses the heterotic shift $V$ equal to $1/2$ on the ten negative complex planes and zero elsewhere. The reflected oscillators and the translated circle keep the chosen projections. In an exceptional frame with signed weights $\beta=(1,-1,0)$ on colour and $\sigma=(1,-1)$ on the singlet pairs, the selected winding numbers are
$$
w(U_i^a)=\beta_a+\sigma_i,\quad
w(D_i^a)=\beta_a-\sigma_i,\quad
w(S_c)=\beta_c,\quad
w(L_{ij})=\sigma_i+\sigma_j .
$$
A quark vertex with distinct colours conserves winding since $\sum_a\beta_a=0$. The three lepton modes $L_{11}, L_{12}, L_{22}$ have windings $2,0,-2$ respectively. The lattice lift also transports momentum, the reflection and cocycles. Omitting winding would lose both diagonal channels. These numbers depend on the choice of circle coordinates. Only the full vertex with the transported probes is compared. The weakly coupled Type I calculation and the heterotic construction agree on the specified gauge action. Finite-coupling equivalence of the backgrounds and massive towers is an independent question.

## 6. What remains to identify

* The construction supplies a common set of interacting string modes. The $54$ counts gauge directions. Extra spin polarizations, neutral currents, an off-diagonal charged vector and a sextet at the down-channel mass remain. The theory is vectorlike.
* A third, unpaired singlet direction can give a heavy up channel of order $m$. It also gives a nearby heavy down channel. No dynamics here singles out the observed top quark. The choice of two active singlet pairs was imposed.
* With $Q_A$ the three symmetric singlet labels carry unit charge. The [full pairing-map test](cp-pair-map.md) explains why this differs from realizing a threefold coloured $+4/3$ sector. The earlier [$+4/3$ string pole](heterotic.md) belongs to its own charge assignment.
* The same quark fields now enter both an alternating colour vertex and a singlet vertex. The isolated states are perturbative string excitations. A demonstration of physical compositeness would require a normalized two-body overlap, gauge-invariant external probes, suppression of the unwanted exchange channels, and a hierarchy stable against the other allowed terms in the same vacuum.

A concrete discrimination is to measure the off-diagonal lepton pole and its residue before any fit to the lepton spectrum. A charge relabelling alone fixes neither. A later model must explain which of the relations persist when the degeneracies are lifted.

## 7. A hierarchy test independent of the Wilson angles

The three roots in each quark vertex conserve the full internal momentum. Before imposing equal shifts, write the momentum vectors of the three legs in the two active directions as
$$
k_U=(d_i,a+b_i),\qquad k_D=(-d_i,a-b_i),\qquad k_S=(0,-2a).
$$
They sum to zero. At the gauge level the masses are their lengths. Every nonzero cubic of this kind therefore obeys all three mass triangle inequalities. With compact directions one may also minimize the lengths over the period lattice. The quotient distance obeys the same inequalities. Independently chosen excited levels need a new test.

Assign the two up rows to $u,c$ and the three down rows to $d,s,b$ in any order. One of the triangles contains the bottom. Its other two sides are at most the charm and the strange masses. Direct matching at a common scale would require $m_b\le m_c+m_s$, contrary to the [full Standard Model row at the Z mass](https://arxiv.org/pdf/2009.04851#page=10). Similarly a top row fed by two ordinary down endpoints would require $m_t\le2m_b$. This uses common running masses as a proposed matching prescription, without equating a confined quark to an asymptotic string pole.

If a later matching mechanism changes each assigned mass by at most a fraction $\epsilon$ of its reference value, the bottom triangle alone requires
$$
\epsilon \ge \frac{m_b-m_c-m_s}{m_b+m_c+m_s}.
$$
The new mechanism must alter the identification at leading order. Retuning only the flat holonomies cannot accomplish this. The target is a dynamical breaking or binding contribution that changes the masses while preserving a calculable projection of the two vertices.
