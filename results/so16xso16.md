# SO(16) × SO(16) from the adjoint to the first joint tensors

For the two embeddings below, test whether the symmetric representation (15, 3bar) of SU(5) x SU(3) can appear in representations of SO(16) x SO(16), compared with SO(32) and E8 x E8.

---

## 1. Embedding SU(5) x SU(3) into a Single SO(16)

### 1.1 Why (5,3) cannot fit in the vector 16

The vector 16 of SO(16) is a **real** representation. The tensor product (5,3) of SU(5) x SU(3) has dimension 15, which almost fits (15 + 1 = 16). But (5,3) is **complex**: the 5 of SU(5) and 3 of SU(3) are both complex representations. A real representation of SO(16) must contain complex conjugate pairs, requiring (5,3) + (5bar,3bar) = 30 real dimensions. Since 30 > 16, the tensor product embedding is impossible.

**Dimensional obstruction:**
- SO(32): dim(vector) = 32 >= 30 + 2. Can fit (5,3) + (5bar,3bar) + 2 singlets. CHECK.
- SO(16): dim(vector) = 16 < 30. Cannot fit (5,3) + (5bar,3bar). FAILS.

A direct sum is small enough, and has different tensor powers.

### 1.2 A single factor via SU(8)

The maximal SU(n) subgroup of SO(16) is SU(8), with 16 = 8 + 8bar.

Under SU(5) x SU(3) x U(1) in SU(8), the fundamental 8 decomposes as:

    8 = (5,1)_{+3} + (1,3)_{-5}

(U(1) charge chosen for tracelessness: 5(+3) + 3(-5) = 0.)

Therefore:

    16 = (5,1)_{+3} + (1,3)_{-5} + (5bar,1)_{-3} + (1,3bar)_{+5}

Dimension check: 5 + 3 + 5 + 3 = **16**. CHECK.

The 5 and 3 live in **separate direct summands** of the 8, not as a tensor product.

---

## 2. Task 1: Adjoint of a Single SO(16)

The adjoint is 120 = wedge^2(16). Label the four pieces of 16:

    A = (5,1),   B = (1,3),   Abar = (5bar,1),   Bbar = (1,3bar)

Then wedge^2(A + B + Abar + Bbar) = sum of wedge^2 and cross terms:

| Source | SU(5) x SU(3) | Dim | U(1) charge |
|--------|---------------|-----|-------------|
| wedge^2(A) | (10, 1) | 10 | +6 |
| wedge^2(B) | (1, 3bar) | 3 | -10 |
| wedge^2(Abar) | (10bar, 1) | 10 | -6 |
| wedge^2(Bbar) | (1, 3) | 3 | +10 |
| A tensor B | (5, 3) | 15 | -2 |
| A tensor Abar | (24, 1) + (1, 1) | 25 | 0 |
| A tensor Bbar | (5, 3bar) | 15 | +8 |
| B tensor Abar | (5bar, 3) | 15 | -8 |
| B tensor Bbar | (1, 8) + (1, 1) | 9 | 0 |
| Abar tensor Bbar | (5bar, 3bar) | 15 | +2 |
| **Total** | | **120** | |

Dimension check: 10 + 3 + 10 + 3 + 15 + 25 + 15 + 15 + 9 + 15 = **120** = C(16,2). CHECK.

### Result: (15, 3bar) is ABSENT from wedge^2(16) of SO(16).

The SU(5) representations appearing are: **10bar, 10, 24, 5, 5bar, 1**. Only antisymmetric tensors and their products. The symmetric tensor 15 = Sym^2(5) does not appear.

**Why**: The cross term A tensor B = (5,1) tensor (1,3) = (5,3), which is a rank-1 tensor product, not Sym^2(5) tensor anything. The identity wedge^2(V tensor W) = Sym^2(V) tensor wedge^2(W) + wedge^2(V) tensor Sym^2(W) requires V and W to be **factors of the same vector space**. Here 5 and 3 are separate summands of 8, not factors of a single 15-dimensional space.

---

## 3. Task 2: Split Embedding (SU(5) in first SO(16), SU(3) in second)

### 3.1 First factor: 120_1 under SU(5)

Embedding: SU(5) in SU(8) in SO(16)_1, with 8 = 5 + 1 + 1 + 1.

    16_1 = 5 + 5bar + 6 x (1)   [under SU(5)]

wedge^2(16_1) under SU(5):

| Source | SU(5) rep | Dim |
|--------|-----------|-----|
| wedge^2(5) | 10 | 10 |
| wedge^2(5bar) | 10bar | 10 |
| wedge^2(6 singlets) | 15 singlets | 15 |
| 5 tensor 5bar | 24 + 1 | 25 |
| 5 tensor 6 singlets | 6 copies of 5 | 30 |
| 5bar tensor 6 singlets | 6 copies of 5bar | 30 |
| **Total** | | **120** |

SU(5) reps appearing: **10bar, 10, 24, 1, 5, 5bar**. No 15.

### 3.2 Second factor: 120_2 under SU(3)

Embedding: SU(3) in SU(8) in SO(16)_2, with 8 = 3 + 1 + 1 + 1 + 1 + 1.

    16_2 = 3 + 3bar + 10 x (1)   [under SU(3)]

wedge^2(16_2) under SU(3):

| Source | SU(3) rep | Dim |
|--------|-----------|-----|
| wedge^2(3) | 3bar | 3 |
| wedge^2(3bar) | 3 | 3 |
| wedge^2(10 singlets) | 45 singlets | 45 |
| 3 tensor 3bar | 8 + 1 | 9 |
| 3 tensor 10 singlets | 10 copies of 3 | 30 |
| 3bar tensor 10 singlets | 10 copies of 3bar | 30 |
| **Total** | | **120** |

SU(3) reps appearing: **3bar, 3, 8, 1**. No 6.

### 3.3 The adjoint of SO(16) x SO(16)

    adj = (120_1, 1) + (1, 120_2)

Under SU(5) x SU(3):
- **(120_1, 1)** gives (R, 1) for each SU(5) rep R in 120_1: (10bar, 1), (10, 1), (24, 1), (5, 1), (5bar, 1), (1, 1)
- **(1, 120_2)** gives (1, R') for each SU(3) rep R' in 120_2: (1, 3bar), (1, 3), (1, 8), (1, 1)

**All representations are of the form (R, 1) or (1, R').**

This is a trivial consequence of the product structure: adj(G1 x G2) = adj(G1) + adj(G2), and each summand transforms nontrivially under only one factor. When SU(5) in G1 and SU(3) in G2, no mixed representation (R_SU5, R'_SU3) with both nontrivial can appear in the adjoint.

### Result: (15, 3bar) is ABSENT. All summands of this adjoint are trivial on one factor.

---

## 4. Task 3: Comparison Table

| Group | Contains (15, 3bar) in adjoint? | Mechanism | Key obstruction |
|-------|:-----:|-----------|-----------------|
| **SO(32)** | **YES** | 32 = (5,3) + (5bar,3bar) + 2 singlets. wedge^2(5 tensor 3) = (15, 3bar) + (10, 6) | None. The identity wedge^2(V tensor W) = Sym^2(V) tensor wedge^2(W) + ... generates 15 from 5 tensor 3. |
| **SO(16) x SO(16)** | **NO** | 5 and 3 live in separate factors (or separate summands within one factor). No single vector space has 5 tensor 3 structure. | **Dimensional**: (5,3) + (5bar,3bar) needs 30 real dimensions; the vector 16 has only 16. **Structural**: adjoint of product group is sum of adjoints, never mixed. |
| **E8 x E8** | **NO** | The two adjoints act separately. | [Level-one bound for the joint target](exceptional_lift.md) |

### The gradient from SO(32) to E8 x E8

The three cases form a hierarchy of obstructions:

1. **SO(32)**: flavor and color are **entangled** in the vector (5 tensor 3 = 15 states per slot). The exterior square identity does the rest.
2. **SO(16) x SO(16)**: flavor and color are **separated** (either in different factors, or in different summands of one factor). The tensor product structure 5 tensor 3 never appears in any vector representation, so the exterior square identity never fires.
3. **E8 x E8**. The joint target is absent in the uncompactified gauge adjoints. A higher representation or an enhanced circle changes this answer. [Proof and construction](exceptional_lift.md)

---

## 5. A joint tensor and its charge

**1 January 2027 · [Issue 35](https://github.com/arivero/physres2/issues/35).**
Let $A=(5,1)$, $B=(1,3)$, $U=A_3\oplus B_{-5}$ and $V=U\oplus U^*$.
The subscript is the traceless charge on the eight. Use $10=\wedge^2 5$.
The [original discussion](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/so16xso16.md#L147-L259)
confused two different exterior algebras.

| Horizontal representation of $D_8$ | Construction | Selected content |
|---|---|---|
| $128_s,128_c$ | even or odd exterior degrees of $U$, with the determinant twist trivial on this subgroup | only $\wedge^p5$ in flavour |
| 135 | $\mathrm{Sym}^2 V-1$ | $(15,1)_6$ |
| 560 | $\wedge^3 V$ | no joint target |
| 800 | $\mathrm{Sym}^3 V-V$ | $(15,\bar3)_{11}$ once |
| 1344 | $V\otimes\wedge^2 V-V-\wedge^3 V$ | $(15,\bar3)_{11}$ once |
| 4368 | $\wedge^5 V$ | $(15,1)_{-9}$ once |
| 8008 | $\wedge^6 V$ | $(15,\bar3)_{-4}$ once |

The spinors are representations of the double cover. For the symmetric
square $\mathrm{Sym}^2 U$ gives $(15,1)_6+(5,3)_{-2}+(1,6)_{-10}$,
the dual gives its conjugate, and $U\otimes U^*$ gives the four mixed
and diagonal blocks listed above. Removing the trace leaves 135.
For the symmetric cube the product $\mathrm{Sym}^2 A\otimes B^*$
has charge $2(3)+5=11$. Subtracting the trace vector leaves it intact.
For the hook use $A\otimes(A\wedge B^*)$ and subtract the vector and
three-form. Antisymmetry on the two $A$ slots of the three-form
excludes this particular 15.

For the exterior powers of $V$, both $A$ and $A^*$ are available.
Taking $A\otimes\wedge^4 A^*$ gives $5\otimes5=15+10$ at
$3-4(3)=-9$. Adding $B^*$ produces the target at $-4$, and
adding $\wedge^2 B$ instead gives it at $-19$. These flavour
degrees are forced. With $p$ copies from $A$ and $q$ from $A^*$,
replace the dual exterior factor by $\wedge^{5-q}5$. The two
columns can have at most two boxes in a row. A 15 with an added
determinant column would need three. Thus the two columns both have
length one, so $p=1,q=4$. To get anticolour with $r$ copies from $B$
and $s$ from $B^*$ one needs $r-s=-1$ or $2$. The pairs
$(0,1),(1,2),(2,3)$ give the former, $(2,0),(3,1)$ the latter.
Each contributes once. The joint target occurs in degrees
6 through 10 with alternating charges $-4,-19,-4,-19,-4$ before
splitting the middle degree.

### Minimum for the specified embedding

For highest weight $\lambda$ and $\rho=(7,6,\ldots,0)$ in orthogonal
coordinates the dimension is
$$
 \prod_{i<j}\frac{(\lambda_i+\rho_i)^2-(\lambda_j+\rho_j)^2}
 {\rho_i^2-\rho_j^2}.
$$
Every positive-root factor is nondecreasing in every Dynkin label.
Incrementing the labels in order and pruning dimensions above 800
therefore exhausts the possibilities. The
[exact character and dimension check](../calculations/so16_branching.py)
returns $1,16,120,128,128,135,560,800$. It extracts multiplicities
by multiplying the restricted character by the two Weyl denominators.
Only the last entry has the joint target. Its dimension is
$\binom{18}{3}-16=800$. This is a minimum for **one factor with this
embedding and no additional charge restriction**.

### Which electric charge?

The subscript alone does not specify electric charge. For example let
the five $A$ entries carry the [constituent charges](agent4_diophantine.md#which-states-are-counted)
$q_i$, with $\sum_i q_i=1/3$, and give every $B$ entry charge $q_B$.
The two block centres are available in the orthogonal algebra. The
symmetric cube has charges $q_i+q_j-q_B$. The six-form has
$q_i+q_j-1/3-q_B$ because the four dual indices omit $j$.
Thus the cube reproduces the pair charges for $q_B=0$, the six-form
for $q_B=-1/3$. With only the traceless centre of the eight one would
have $q_B=-1/9$ and neither assignment works. These Lie algebra
choices still need a massless photon and compatible quantization.

## 6. Split factors

The first vector restricts to $5+\bar5+6(1)$ and the second to
$3+\bar3+10(1)$. Their bifundamental has no flavour 15.
A tensor product has the target exactly when its first factor contains
15 and its second contains $\bar3$. The least dimensions separately
are 135 and 16. The product $(135,16)$ is consequently the minimal
finite-dimensional example, with 2,160 components. A 15 also occurs
in the first five-form. Squaring the bifundamental gives
$(1+120+135,1+120+135)$ in product notation, including
$(135,120)$ of dimension 16,200. The same-factor abelian labels of
section 5 do not assign a joint charge in this split construction.

## 7. A string spectrum requires a level and projection

In the [tachyon-free ten-dimensional heterotic theory, Table 1 and
section 3.1](https://arxiv.org/pdf/2307.13745#page=10), the massless
charged bosons are the two gauge adjoints. The two chiral gauge
spinors and the bifundamental are spacetime fermions of opposite
chirality between the two sets. The old tachyon assignment for
$(16,16)$ is withdrawn.

With long roots of norm squared two the highest root is $e_1+e_2$.
The cube $3\omega_1$ and six-form $\omega_6$ pair with it by 3
and 2. Both exceed the [level-one primary limit](https://arxiv.org/pdf/hep-th/9602045#page=22).
The distinction between an affine primary and a finite-dimensional
multiplet at higher oscillator level matters.

* The 800 has vector class $v$ and a highest momentum of squared
  length nine. The ten-dimensional charge lattice omits $(v,0)$,
  excluding $(800,1)$ even among massive perturbative states. The
  same class restriction excludes $(1344,1)$ and $(135,16)$.
* The six-form has even class. Six distinct gauge fermion modes at
  $-1/2$ produce $\wedge^6 V$ in the vacuum sector at left weight
  three. At zero internal momentum and winding the right NS level
  $5/2$ matches $3-1=5/2-1/2$. For instance the leading massive
  trajectory has a symmetric traceless spin-three polarization.
  Choosing all indices in the six internal directions and subtracting
  traces gives four-dimensional scalars in the simple toroidal
  reduction, with $\alpha' m^2=8$. Any further projection must
  preserve these polarizations as well as the gauge weights.
* A split $(135,120)$ is even in both factors but its first highest
  weight $2e_1$ already costs two units of conformal weight. With the
  second adjoint it also costs at least three. Neither the split nor
  the single-factor construction above gives the desired **massless**
  scalar in this spectrum.

For the different tensor-product vector embedding in the [orthogonal
comparison](so30_vs_so32.md) the real dimension needed is 30. Requiring
an extra singlet pair raises this to 32. The [exceptional
lift](exceptional_lift.md) treats the effect of winding and enhancement
on another branch.

## 8. Dimension Cross-Checks

### 8.1 Single SO(16) factor

    C(16, 2) = 120   [adjoint = wedge^2(16)]
    10 + 3 + 10 + 3 + 15 + 25 + 15 + 15 + 9 + 15 = 120  CHECK

### 8.2 Split embedding, first factor

    10 + 10 + 15 + 25 + 30 + 30 = 120  CHECK

### 8.3 Split embedding, second factor

    3 + 3 + 45 + 9 + 30 + 30 = 120  CHECK

### 8.4 Sym^2(16)

    16 x 17 / 2 = 136  CHECK

Split embedding (SU(5) only):

    15 + 15 + 21 + 25 + 30 + 30 = 136  CHECK

Same-factor embedding (SU(5) x SU(3) via SU(8)):

    Sym^2(8) = 36:   15 + 15 + 6 = 36  CHECK
    Sym^2(8bar) = 36: 15 + 15 + 6 = 36  CHECK
    8 x 8bar = 64:    25 + 15 + 15 + 9 = 64  CHECK
    Total: 36 + 36 + 64 = 136  CHECK

### 8.5 Bifundamental

    16 x 16 = 256  CHECK
    15 + 15 + 50 + 15 + 15 + 50 + 18 + 18 + 60 = 256  CHECK

### 8.6 Spinor 128_s

    sum over even k of C(8,k) = 1 + 28 + 70 + 28 + 1 = 128  CHECK
    Each C(8,k) decomposes correctly under SU(5):
      C(8,0) = 1, C(8,2) = 28, C(8,4) = 70, C(8,6) = 28, C(8,8) = 1
    Total under SU(5): all wedge^p(5) with multiplicities from C(3,q), sum = 128  CHECK
