# Orientifold Projections for the 114-State Target in SO(32)

**Correction of 12 December 2026.** [Original working note](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/orientifold_projection.md) · [Projection and loop calculation](string-endpoints/README.md) · [Code](../calculations/orientifold_15vs10.py)

The sections below record a historical exploration. The claim that mixed orientifold signs or the listed separate wrapping numbers give the required product is withdrawn. An ordinary perturbative open string has two Chan–Paton ends. A symmetric pair on one stack and an antisymmetric pair on another would require four labels unless a tensor-product endpoint and a consistent projection are actually exhibited. The archived mixed-plane charge and mass estimates do not establish such a projection. With a fundamental 5 the exterior square is 10, with the conjugate representation on the conjugate block.

## Which projection is tested?

The adjoint **496** of SO(32), decomposed under SU(5)_f x SU(3)_c via the embedding
16 = (5,3) + (1,1) of SU(16) in SO(32), contains the 114-dimensional target:

    (24,1) + (15,3-bar) + (15-bar,3)  =  24 + 45 + 45  =  114 states

These are the color-singlet mesons and the color-antitriplet/triplet diquarks with
symmetric SU(5) flavor. Which string projection could keep precisely these states?

The decomposition includes the external singlet.

    From 255 (adj SU(16)):
      (24,8): 192    (24,1): 24    (1,8): 8
      (5,3)+(5-bar,3-bar): 30    (1,1): 1

    From 120 (wedge-2 of 16):
      (15,3-bar): 45    (10,6): 60    (5,3): 15

    From 120-bar (wedge-2 of 16-bar):
      (15-bar,3): 45    (10-bar,6-bar): 60    (5-bar,3-bar): 15

    From the extra U(1) generator: (1,1)
    Total: 255 + 120 + 120 + 1 = 496

The two pieces of the 105 arise from
$$
 \wedge^2(5\otimes3)=(\wedge^2 5,\mathrm{Sym}^2 3)
 \oplus(\mathrm{Sym}^2 5,\wedge^2 3)=(10,6)\oplus(15,\bar3).
$$
See the [charged branching table](so32_decomposition.md).

## 1. Commuting Wilson lines

A line with eigenvalues $i$ and $-i$ on the complex 16 and its conjugate
leaves $255_0+1_0$ and acts by $-1$ on $120_{+2}+\overline{120}_{-2}$.
Both diquark channels then lose their zero mode. A real diagonal split
into sixteen plus and sixteen minus entries would have two orthogonal
blocks instead.

For the tensor embedding the second line acts on $16=(5,3)+1$.
A commuting phase $a$ on the 15 and $b$ on the singlet satisfies
$a^{15}b=1$ inside $SU(16)$. The off-diagonal 15 and its conjugate
in the adjoint acquire phases $a/b$ and $b/a$. The 192 directions
$(24,8)$ survive, since the phase cancels on the endomorphisms of
the 15. On the 120, both $(15,\bar3)$ and $(10,6)$ have charges
$(q_A,q_B)=(+2,+2)$ and pick up exactly $a^2$ from this second line.

### Central colour phases

Write $\omega=e^{2\pi i/3}$. The centre acts by $\omega^2=\omega^{-1}$
on both $\mathrm{Sym}^2 3$ and $\bar3$. A scalar phase
$w=e^{i\pi/3}$ would give $w^2\ne w^{-1}$ but $\det(w I_3)=-1$.
An element of order six in $SU(3)$ can be noncentral. It then fails
the full-colour hypothesis. Combining the actual centre with the order-two
phase $(-1)^{q_A}$ multiplies both pieces by $+1$. The argument extends
to any number of lines acting this way on the same block.

## 2. Orbifold projections

### The two-block involution

For a $\mathbb Z_2$ test put $\gamma=\operatorname{diag}(I_{15},-1)$
on the complex 16 and its conjugate on the dual. This is an action in
$U(16)\subset SO(32)$. For gauge generators the even blocks of
$T\mapsto\gamma T\gamma^{-1}$ are the two diagonal ones. Of the 255
generators of $SU(16)$ the $224+1$ diagonal generators remain and
$(5,3)_{+16}+(\bar5,\bar3)_{-16}$ drop out.
The surviving dimensions are $192+24+8+1=225$.
The external $U(1)_A$ supplies the other singlet.

In the 120 the even space $\wedge^2(5,3)$ has dimension 105, the
odd cross term $(5,3)_{-14}$ has dimension 15, and the exterior
square of the singlet vanishes. The 60 sextet and 45 antitriplet
directions therefore survive together in this gauge-sector test.

### Why splitting the 15 fails

If $V=V_++V_-$, then
$$
 \wedge^2 V=\wedge^2 V_+\oplus(V_+\otimes V_-)\oplus\wedge^2 V_-.
$$
Only the middle term is odd. The suggested $5+10$ split of $V$ does
not preserve the tensor action. By Schur's lemma the commutant of
the irreducible $(5,3)$ in $U(15)$ consists of scalar phases. Inside
$SU(15)$ they satisfy $a^{15}=1$, leaving no element of order two.
Even in $U(15)$ a scalar involution has one common phase on the exterior
square. A noncentral colour involution such as $\operatorname{diag}(1,-1,-1)$
splits the colour triplet into a singlet and a doublet, breaking the full
colour symmetry.

### Order three

For a commuting action with phases $\omega^a,\omega^b$ on the 15 and the
singlet, every state of the 105 gets $\omega^{2a}$. There is also a test
*within* the symmetric flavour 15. Split the five into blocks of three
and two with exponents $p,q$. The three exponents are $2p,p+q,2q$.
If the first two equal a common required exponent $h$, then
$2q=2(p+q)-2p=h$ modulo three. In particular a common oscillator
phase just changes $h$. For $h=0$ the nine trials give

| (p,q) | (6,1) | (3,2) | (1,3) |
|-------|-------|-------|-------|
| (0,0) |  ✓    |  ✓    |  ✓    |
| (0,1) |  ✓    |  ✗    |  ✗    |
| (0,2) |  ✓    |  ✗    |  ✗    |
| (1,0) |  ✗    |  ✗    |  ✓    |
| (1,1) |  ✗    |  ✗    |  ✗    |
| (1,2) |  ✗    |  ✓    |  ✗    |
| (2,0) |  ✗    |  ✗    |  ✓    |
| (2,1) |  ✗    |  ✓    |  ✗    |
| (2,2) |  ✗    |  ✗    |  ✗    |

## 3. What the D9 calculation fixes

The following points collect the corrections of 12 December 2026.
The [full D9 calculation](string-endpoints/README.md) includes the
[branching table](string-endpoints/spectrum.tsv) and the separate test
of the two colour groups.

* In the standard $T^6/\mathbb Z_3$ orientifold with ordinary worldsheet
  reversal, there is no order-two geometric element to generate the
  proposed O5 system. The open sector uses D9-branes. Without discrete
  rank reduction the [trace equations](https://arxiv.org/pdf/hep-th/9606169#page=4)
  are $N_0+2n=32$ and $N_0-n=-4$, giving $(8,12,12)$. Doubling the old
  trace-one list gives two. The 27 fixed points do not change this trace.
  The twisted trace also enters the [one-loop FI cancellation](https://arxiv.org/abs/hep-th/9810010).
* On the two exchanged eigenspaces $V\oplus V^*$ a symmetric form
  with off-diagonal identity blocks exists even for odd $\dim V$.
  Dimension parity cannot choose independent flavour and colour signs.
  The three oscillator copies of $(8,\overline{12})_{-1}+(1,66)_{+2}$
  under $SO(8)\times U(12)$ each cancel the cubic $SU(12)$ anomaly
  since $12-4=8$. The central abelian factor has its own anomaly.
* Relabelling the invariant subspace as two triples implements no
  holonomy. An [order-three Wilson line](https://arxiv.org/pdf/hep-th/0006049#page=5)
  gives $U(12-2n)\times SO(8-2n)\times U(n)^3$ for $n=0,\ldots,4$,
  omitting empty factors before abelian masses. The cyclic triangle at
  $n=3$ and the [endpoint count](string-endpoints/README.md#11--three-oscillator-copies-or-three-endpoint-labels)
  answer different questions. The earlier Wilson-line table restricted
  a trial $U(5)\times U(3)$ model that does not follow from the D9 tadpoles.
* With torus generators $1,\tau=e^{i\pi/3}$ and $f=(1+\tau)/3$, the
  representatives $0,f,2f$ are collinear. Using $2f-1$ instead produces
  a triangle of area $\sqrt3/12$ in a cell of area $\sqrt3/2$.
  The complex structure leaves the area in string units free. This
  triangle cannot fix $gv/m$. The D9 cubic $\epsilon_{ijk}\psi_i\psi_j\chi_k$
  gives one zero and two equal nonzero singular values for one Higgs direction.

### Withdrawn constructions

In the earlier mixed-plane example the separate decompositions
$55=24+15+\overline{15}+1$ under $SU(5)\subset USp(10)$ and
$15=8+3+\bar3+1$ under $SU(3)\subset SO(6)$ are useful checks.
They supply no four-index open string. The former
[intersection argument, opposite plane signs and winding example](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/orientifold_projection.md#L325-L765)
therefore provide no mass spectrum for the proposed projection.

The original March calculations remain available by topic.
[Type I](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/type_i_construction.md) · [traces](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/tadpole_z3.md) · [chirality](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/chiral_spectrum_z3.md) · [holonomy](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/cp_embeddings_z3.md) · [sign](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/orientifold_sign.md) · [weak charges](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/wilson_line_spectrum.md) · [Yukawas](https://github.com/arivero/physres2/blob/bdad0c613f6b4ebe5b8c8a706e07ec6fdd261854/results/z3_yukawa_couplings.md)
