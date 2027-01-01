# Pseudomodulus Stabilization via Coleman-Weinberg Potential

**Status (corrected 2026-11-26, issue #1).** Known physics: the one-loop
minimum of the minimal O'Raifeartaigh model is X = 0 (Intriligator–Seiberg,
hep-ph/0702069, Eq. (2.62)). An earlier version of `pseudomodulus_cw.py`
subtracted each Weyl fermion once instead of twice in the Coleman–Weinberg
sum and reported minima x_min ≈ 0.3–0.5 for y < 1/2. With the weight −2 the
minimum is at x = 0 and the curvature there equals the analytic result.
The tables below are regenerated with the corrected script. The local branch
of the R-breaking deformation built on this curvature is in
`rbreaking_metastable_branch.tex`.

## Model

Superpotential:

    W = f·X + m·φ·φ̃ + g·X·φ²

Fields: X (pseudo-modulus), φ, φ̃ (chiral superfields). Parameters f, m, g real and positive.

Dimensionless variables used throughout:

    x = gX/m     (pseudo-modulus in units of m/g)
    y = gf/m²    (SUSY-breaking strength)

In these units, all masses are measured in units of m, and the CW potential is in units of m⁴/(64π²).

---

## Part 1: Tree-Level Mass Spectrum at φ = φ̃ = 0

At the tree-level minimum, F_X = f ≠ 0 breaks SUSY. The flat direction X is a pseudo-modulus: V_tree = f² independent of X.

### Fermionic Sector

The superpotential second derivatives at the minimum give the fermion mass matrix. In the (φ, φ̃) block (the X fermion is the massless Goldstino):

    M_f (2×2) = m · [[2x, 1], [1, 0]]

Characteristic equation: λ² - 2xλ - 1 = 0.

Eigenvalues in units of m:

    mf₁ = x + √(x²+1)    (always positive)
    mf₂ = √(x²+1) - x    (always positive, since √(x²+1) > x)

These satisfy exactly:

    mf₁ · mf₂ = 1    (det = −1, so product of magnitudes = 1)
    mf₁ + mf₂ = 2√(x²+1)

Fermion spectrum table:

| x       | mf₁       | mf₂       | mf₁ · mf₂ | mf₁ + mf₂  |
|---------|-----------|-----------|-----------|------------|
| 0.0000  | 1.000000  | 1.000000  | 1.000000  | 2.000000   |
| 0.5000  | 1.618034  | 0.618034  | 1.000000  | 2.236068   |
| 1.0000  | 2.414214  | 0.414214  | 1.000000  | 2.828427   |
| √3      | 3.732051  | 0.267949  | 1.000000  | 4.000000   |
| 2.0000  | 4.236068  | 0.236068  | 1.000000  | 4.472136   |

At x = √3 the sum mf₁ + mf₂ = 4 is an integer (√(3+1) = 2, so sum = 4). This is the O'Raifeartaigh-Koide point; see Part 6.

### Bosonic Sector

The scalar potential expanded around the minimum gives mass matrices for the real components. Writing φ = a + ib and φ̃ = c + id, the mass-squared terms decompose into two independent 2×2 blocks:

**Re-sector** (a, c basis):

    A = m² · [[4x² + 1 + 2y,  2x],
               [2x,             1 ]]

**Im-sector** (b, d basis):

    B = m² · [[4x² + 1 − 2y,  2x],
               [2x,             1 ]]

The determinants are:

    det(A) = (1 + 2y) m⁴       (always positive for y > 0)
    det(B) = (1 − 2y) m⁴

**Critical observation:** det(B) < 0 for y > 1/2. Since det(B) is constant in x, the Im-sector always has one negative eigenvalue when y > 1/2. This is a tachyonic direction meaning the assumed vacuum (X real, φ = φ̃ = 0) is unstable for y > 1/2.

**Physical regime: y < 1/2.** For gf/m² < 1/2, both sectors are tachyon-free at all x, and the SUSY-breaking vacuum is perturbatively stable.

In units of $m^2$ the two eigenvalues of each block are
$1+2x^2+s y\pm\sqrt{(2x^2+s y)^2+4x^2}$ with $s=+1$ for A
and $s=-1$ for B. At $x=1,y=0.1$ the four are approximately
$0.1414,0.2000,5.659,6.000$. The [spectrum table](kahler_oneloop.md)
also gives the values at $x=0,\sqrt3$. For fixed $0<y<1/2$
the smallest eigenvalue tends to zero from above at large $x$.

---

## Part 2: One-Loop Coleman-Weinberg Potential

The CW potential (in units of m⁴/(64π²), using renormalization scale μ² = m²):

    V_CW(x) = Σ_bosons (m²_b)² [ln(m²_b) − 3/2]
             − 2 Σ_fermions (m²_f)² [ln(m²_f) − 3/2]

where the sums include all 4 real scalars in the (φ, φ̃) sector and the 2 non-zero Weyl fermions, each Weyl fermion with supertrace weight −2. The Goldstino and the X boson (pseudo-modulus) are massless at tree level and do not contribute.

The sign of V_CW is not fixed a priori; the minimum is wherever dV_CW/dx = 0.

Plots of V_CW(x) for y ∈ {0.1, 0.5, 1.0, 2.0}:

![CW Potential](pseudomodulus_cw_potential.png)

---

## Part 3: Location of the CW Minimum

Finding x_min by numerical minimization in the range x ∈ [0, 8]:

| y    | x_min    | x_min/√3 | V_CW(x_min) | V_CW(0)   |
|------|----------|----------|-------------|-----------|
| 0.10 | 0.000000 | 0.000000 | −0.000269   | −0.000269 |
| 0.50 | 0.000000 | 0.000000 | −0.227411   | −0.227411 |
| 1.00 | 0.000000 | 0.000000 | −0.612489   | −0.612489 |
| 2.00 | 0.000000 | 0.000000 |  5.735948   |  5.735948 |

Curvature at x = 0. In these units V_CW = V_CW(0) + c₂x² + …, and the
analytic one-loop curvature μ²_CW = g²m²𝓑(η)/(8π²), η = 2y,
𝓑(η) = [(1+η)² ln(1+η) − (1−η)² ln(1−η)]/η − 2, corresponds to c₂ = 8𝓑(2y):

| y    | c₂ (numerical) | 8𝓑(2y)    | ratio     |
|------|----------------|------------|-----------|
| 0.05 | 0.05338677     | 0.05338682 | 0.9999991 |
| 0.10 | 0.21419639     | 0.21419658 | 0.9999991 |
| 0.25 | 1.36933134     | 1.36933261 | 0.9999991 |
| 0.40 | 3.68805939     | 3.68806311 | 0.9999990 |
| 0.49 | 5.87409696     | 5.87410350 | 0.9999989 |

(The residual 10⁻⁶ is the finite-difference step.)

For $y>1/2$ the negative determinant leaves a tachyon at every finite
$x$. Its squared mass behaves as $(1-2y)m^2/(4x^2)$ at large $x$.
Rows above that threshold are formal evaluations on an unstable slice.

**In the physical regime y < 1/2** the CW minimum is at x = 0, with positive curvature 8𝓑(2y) in these units.

Scan of x_min and x_min/√3 over the physical range:

![CW minimum vs y](pseudomodulus_xmin_vs_y.png)

---

## Part 4: Is x_min = √3 for Any y?

On the stable branch $0<y<1/2$ the minimum is at $x=0$.
At $x=\sqrt3$ the slope for $y=0.1$ is about 0.091 in the units
of Part 2. On the zero-baryon branch with a strict multiplier,
[the fixed determinant](stabilization_analysis.tex) supplies no tangent
force. The varying trial map in [issue 29](https://github.com/arivero/physres2/issues/29)
gives a saddle.

The significance of x = √3 is not as a CW minimum; it is where the **fermion** spectrum acquires special properties. See Part 6.

---

## Part 5: Supertrace

**STr[M²] = 0** exactly, for all x and all y. This is guaranteed for any O'Raifeartaigh model with canonical Kähler potential. Explicitly:

    STr[M²] = Σ_bosons m²_b − 2 Σ_fermions m²_f
             = (tr A + tr B) − 2(mf₁² + mf₂²)
             = (8x²+4) − 2(4x²+2) = 0

**STr[M⁴] = 8y²**, constant in x. This is what drives the CW potential. Explicitly:

    Σ_bosons (m²_b)² = (tr A² − 2 det A) + (tr B² − 2 det B)
    Σ_fermions (m²_f)² = (mf₁² + mf₂²)² − 2(mf₁·mf₂)² = (4x²+2)² − 2

    STr[M⁴] = [(tr_A² − 2det_A) + (tr_B² − 2det_B)] − 2[(4x²+2)² − 2]

Substituting tr_A = tr_B + 4y, det_A = 1+2y, det_B = 1−2y and expanding, all x-dependent terms cancel:

    STr[M⁴] = 8y²

This is verified numerically:

| y    | x = 0   | x = 1   | x = √3  |
|------|---------|---------|---------|
| 0.10 | 0.0800  | 0.0800  | 0.0800  |
| 0.50 | 2.0000  | 2.0000  | 2.0000  |
| 1.00 | 8.0000  | 8.0000  | 8.0000  |
| 2.00 | 32.0000 | 32.0000 | 32.0000 |

The constancy of STr[M⁴] in X is a theorem: for superpotentials linear in X (as here), ∂²W/∂X² = 0, which forces the leading X-dependence of the boson and fermion mass-squared matrices to cancel in the supertrace. The CW potential is nevertheless nonzero because the individual contributions do depend on X; only their alternating-sign combination (STr[M⁴] ln M²) is not identically constant.

---

## Part 6: Koide Connection

### Fermion Koide Q at the O'Raifeartaigh-Koide Point

The three fermionic mass eigenstates are (0, mf₂, mf₁) where mass 0 is the Goldstino. Including the Goldstino, the Koide ratio is:

    Q(0, mf₂, mf₁) = (mf₁ + mf₂) / (√mf₁ + √mf₂)²

Since mf₁ · mf₂ = 1, the denominator is (√mf₁ + √mf₂)² = mf₁ + mf₂ + 2. Therefore:

    Q = (mf₁ + mf₂) / (mf₁ + mf₂ + 2) = 2√(x²+1) / (2√(x²+1) + 2)

Setting Q = 2/3:

    2√(x²+1) / (2√(x²+1) + 2) = 2/3
    → √(x²+1) = 2
    → x = √3

This is the unique solution. The fermion spectrum at x = √3 is:

    (m_Goldstino, mf₂, mf₁) = (0,  2 − √3,  2 + √3) × m

With $m_{f1}+m_{f2}=4m$ and $m_{f1}m_{f2}=m^2$ one obtains
$Q=4/(4+2)=2/3$ exactly.

This is the O'Raifeartaigh-Koide seed: the three fermion masses form a Koide triple with Q = 2/3 when the pseudo-modulus sits at X = √3 · m/g.

| x    | mf₂      | mf₁      | Q(0, mf₂, mf₁) | Q − 2/3    |
|------|----------|----------|----------------|------------|
| 0.50 | 0.618034 | 1.618034 | 0.5265         | −0.1401    |
| 1.00 | 0.414214 | 2.414214 | 0.5938         | −0.0729    |
| 1.50 | 0.302776 | 3.302776 | 0.6327         | −0.0340    |
| **√3** | **0.267949** | **3.732051** | **0.6667** | **0.0000** |
| 2.00 | 0.236068 | 4.236068 | 0.6768         | +0.0101    |

Q = 2/3 is achieved **uniquely** at x = √3. The formula Q = √(x²+1)/(√(x²+1)+1) is monotonically increasing in x, passing through 2/3 at exactly x = √3.

### Boson Koide Q at the CW Minimum

At the minimum x = 0 the boson masses are √(1−2y), 1, 1, √(1+2y) (units of m). The Koide ratio of the three lightest is close to 1/3 throughout y < 1/2, far from 2/3.

| y    | x_min | mb₁     | mb₂     | mb₃     | mb₄     | Q(mb₁,mb₂,mb₃) |
|------|-------|---------|---------|---------|---------|----------------|
| 0.10 | 0     | 0.8944  | 1.0000  | 1.0000  | 1.0954  | 0.3336         |
| 0.30 | 0     | 0.6325  | 1.0000  | 1.0000  | 1.2649  | 0.3369         |
| 0.49 | 0     | 0.1414  | 1.0000  | 1.0000  | 1.4071  | 0.3793         |

The boson Koide Q is not 2/3 at the CW minimum.

![Koide Q vs y](pseudomodulus_koide.png)

---

## Summary

### 1. Tree-level spectrum

The fermion mass matrix in the (φ, φ̃) block has eigenvalues mf₁ = x+√(x²+1) and mf₂ = √(x²+1)−x, with product identically 1. The X fermion is the massless Goldstino. The boson mass-squared matrices decompose into a Re-sector with det = 1+2y (always positive) and an Im-sector with det = 1−2y.

### 2. Physical stability

The vacuum at φ = φ̃ = 0 is perturbatively stable only for **y = gf/m² < 1/2**. For y > 1/2 the Im(φ) direction is tachyonic for all x.

### 3. CW minimum

In the physical regime y < 1/2, the CW potential is minimized at **x_min = 0**, with curvature μ²_CW = g²m²𝓑(2y)/(8π²) (Intriligator–Seiberg Eq. (2.62)), reproduced numerically to 10⁻⁶. The former values x_min ≈ 0.33–0.50 came from the Weyl-weight error.

### 4. x_min = √3 for no y

The condition x_min = √3 is not satisfied for any value of y. The derivative dV_CW/dx at x = √3 is large and positive throughout.

### 5. STr[M²] = 0 and STr[M⁴] = 8y²

Both are verified analytically and numerically. STr[M⁴] = 8y² is constant in X, as guaranteed by the linearity of W in X.

### 6. Koide Q

The **fermion** spectrum (0, 2−√3, 2+√3)·m at x = √3 satisfies Q = 2/3 exactly. This follows from Q = √(x²+1)/(√(x²+1)+1) and the condition √(x²+1) = 2. The point x = √3 is the unique Koide point of the fermion spectrum; it is not the CW minimum.

The **boson** Koide Q at the CW minimum is 0.33–0.38, far from 2/3.

### Interpretation

The O'Raifeartaigh model produces a Koide-exact fermion seed at X = √3·m/g. The CW potential, which dynamically stabilizes X, does not select this point. In the physical parameter range (y < 1/2), the CW minimum lies at the origin, x_min = 0. The Koide condition on the fermion sector is a property of the superpotential geometry, not of the quantum correction that lifts the pseudo-modulus. Any mechanism that pins X to √3·m/g (such as a higher-order term in the Kähler potential, or a different superpotential) would deliver the Koide seed to the low-energy spectrum, but the one-loop CW stabilization in this minimal model does not do so.

## Reference values and the metric boundary

Here $t=x$. The [precision calculation](../calculations/cw_refinements.py)
uses $U=\operatorname{STr}[(M^2/m^2)^2\log(M^2/m^2)]$.
Part 2 subtracts a further $\tfrac32(8y^2)$, constant in $t$.
At $t=\sqrt3$, $y=1/4$ the recorded values are

| $U$ | $U'$ | $U''$ |
|---:|---:|---:|
| 1.9941666048349150779 | 0.56784544251764801305 | −0.29861386702013537390 |

Near zero the same convention gives
$U=0.7390+1.3693t^2-1.2794t^4+1.3650t^6+O(t^8)$.

Put $\mu=m/g$ and $K=|X|^2-|X|^4/(12\mu^2)$. Along the real ray
$t=|X|/\mu$, $G=K_{X\bar X}=1-t^2/3$. For constant nonzero $W_X=f$,
$$
 V_{\rm tree}=|f|^2/G,\qquad
 \partial_t V_{\rm tree}=2t|f|^2/(3G^2).
$$
A finite loop slope cannot cancel this divergence near $\sqrt3$.
Adding the canonical rising loop term to this tree potential leaves
the minimum at zero. Such addition is a diagnostic only, since a
noncanonical metric can change the loop spectrum. Sampling across
$G=0$ enters a region with negative kinetic energy.

The radial distance in units of $\mu$ is
$$
 \frac{\sigma(t)}{\mu}=\int_0^t\sqrt{1-s^2/3}\,ds
 =\tfrac12\left[t\sqrt{1-t^2/3}+\sqrt3\arcsin(t/\sqrt3)\right].
$$

| $t$ | $G$ | $\sigma/\mu$ |
|---:|---:|---:|
| 0 | 1 | 0 |
| 0.5 | 0.917 | 0.493 |
| 1 | 0.667 | 0.941 |
| 1.5 | 0.250 | 1.282 |
| $\sqrt3$ | 0 | $\pi\sqrt3/4\simeq1.3604$ |

The old [pole study](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/kahler_pole_potential.md#L3-L10)
flags the Weyl-weight error in its loop tables. The [historical
script](kahler_pole_potential.py) should not be used for those values.

### Other metrics

For $u=|X|^2/R$, differentiating $-R\log(1-u)$ gives
$G=(1-u)^{-2}$ and $V=|f|^2(1-u)^2$ for a constant slope. The disk
boundary has infinite proper distance. With $R\log(1+u)$ the metric
is $(1+u)^{-2}$ and the potential grows as $(1+u)^2$, without a
finite pole. Truncating a series near zero can change the boundary
qualitatively. On the diagonal slice of $\det M=\Lambda^6$ with
$M_2$ fixed and flat ambient metric, $M_3=\Lambda^6/(M_1M_2)$ instead
gives $G_{1\bar1}=1+|\Lambda^6/(M_1^2M_2)|^2$. It cannot vanish.

The March coefficient comparison set $g^4|c_4|/(64\pi^2)=1/12$.
It requires $g\simeq4.06$ at $y=0.1$ or $g\simeq1.49$ at $y=1$.
The latter is already on an unstable slice. Comparing a potential
coefficient to a metric coefficient this way is only a scale estimate.
See [one-loop coefficients](kahler_oneloop.md) and the separate
[ISS question](https://github.com/arivero/physres2/issues/28).

## Deformations on a fixed slice

The [scan](pseudomodulus_vev.py) fixes $\Phi_1=\Phi_2=0$,
$\Phi_0=v=tm/g$, $m=g=1$ and $f/m^2=0.1$. These tables preserve
the one-dimensional search, including its mesh flags. A row at 0.001
can be a boundary hit. No sampled polynomial case selected $\sqrt3$.
Transverse stationarity must be checked separately.

### Extra F terms

For $\epsilon\Phi_0^2\Phi_2$, $W_{02}=2\epsilon v$ and the tree
potential on the slice is $f^2+\epsilon^2v^4$. At nonzero $v$ even
$\partial_{\bar\Phi_1}V$ contains $m\epsilon v^2$, so an interior
flag cannot establish a full vacuum.

| epsilon | t_min  | V_min    | Interior min? |
|---------|--------|----------|---------------|
| 0.0     | 0.0010 | 0.010000 | False |
| 0.1     | 0.0010 | 0.009997 | False |
| 0.2     | 0.0010 | 0.009989 | False |
| 0.3     | 0.0010 | 0.009977 | False |
| 0.5     | 0.0010 | 0.009937 | False |
| 0.7     | 0.0100 | 0.009878 | True |
| 1.0     | 0.0010 | 0.009756 | False |

For $\eta\Phi_0^3$, $W_{00}=6\eta v$ and the real-ray tree potential
is $(f+3\eta v^2)^2$.

| eta  | t_min  | V_min    | Interior min? |
|------|--------|----------|---------------|
| 0.00 | 0.0010 | 0.010000 | False |
| 0.01 | 0.0010 | 0.009999 | False |
| 0.05 | 0.0010 | 0.009992 | False |
| 0.10 | 0.0010 | 0.009975 | False |
| 0.20 | 0.0010 | 0.009917 | False |
| 0.50 | 0.0010 | 0.009615 | False |
| 1.00 | 0.0010 | 0.008854 | False |

### Spectrum changes

A cubic $\kappa\Phi_2^3$ leaves the quadratic spectrum on the slice
unchanged. For $\sigma(\Phi_1\Phi_2)^2/\Lambda_{\rm UV}$ even the
third derivatives vanish there. In contrast $\lambda\Phi_0\Phi_2^2$
gives $W_{22}=2\lambda v$. The reported interior locations move
toward zero as $\lambda$ increases from 0.5 to 2.

| lambda | t_min  | V_min    | Interior min? |
|--------|--------|----------|---------------|
| 0.0    | 0.0010 | 0.010000 | False |
| 0.1    | 0.0010 | 0.010000 | False |
| 0.3    | 0.0010 | 0.010000 | False |
| 0.5    | 0.4720 | 0.009951 | True |
| 1.0    | 0.3256 | 0.009865 | True |
| 2.0    | 0.1864 | 0.009879 | True |

For $\rho\Phi_0^2\Phi_1^2/\Lambda_{\rm UV}$ the shifts are
$\Delta W_{11}=2\rho v^2/\Lambda_{\rm UV}$ and
$\Delta W_{011}=4\rho v/\Lambda_{\rm UV}$. The tree value is unchanged.

| rho  | t_min  | V_min    | Interior min? |
|------|--------|----------|---------------|
| 0.00 | 0.0010 | 0.010000 | False |
| 0.01 | 0.0010 | 0.010000 | False |
| 0.05 | 0.0010 | 0.010000 | False |
| 0.10 | 0.0010 | 0.010000 | False |
| 0.50 | 0.0010 | 0.010000 | False |
| 1.00 | 0.0010 | 0.010000 | False |

### Tuned exponential

For $A\Phi_0 e^{-\Phi_0/\mu}$ the trial used the **undeformed**
loop and $F_0=-f-Ae^{-v/\mu}(1-v/\mu)$ in the tree term.
At $\mu/m=1$, $A/f=0.1$ it found $t=1.611201$, a distance 0.120850
from the seed. The scan brackets the target between 0.10 and 0.20.
An interpolated $A/f$ around 0.15 is a fit. The calculation supplies
neither its microscopic origin nor a full stability test.

| t    | F_0(t)   | V_tree   | V_CW      | V_eff    |
|------|----------|----------|-----------|----------|
| 0.001 | -0.109980 | 0.012096 | -0.000000  | 0.012095 |
| 0.500 | -0.103033 | 0.010616 | 0.000069  | 0.010685 |
| 1.000 | -0.100000 | 0.010000 | 0.000185  | 0.010185 |
| 1.732 | -0.098705 | 0.009743 | 0.000315  | 0.010058 |
| 2.000 | -0.098647 | 0.009731 | 0.000351  | 0.010082 |
| 3.000 | -0.099004 | 0.009802 | 0.000454  | 0.010256 |
| 5.000 | -0.099730 | 0.009946 | 0.000583  | 0.010529 |

| A/f  | t_min  | Interior min? |
|------|--------|---------------|
| 0.01 | 0.4113 | True |
| 0.05 | 1.3204 | True |
| 0.10 | 1.6112 | True |
| 0.20 | 1.7859 | True |
| 0.50 | 1.9052 | True |
| 1.00 | 1.9477 | True |

## Radial balance with an independent determinant

At $y=0.1$ the canonical one-loop rise and slope at the seed in
units $m^4/(64\pi^2)$ are 0.19936 and 0.09080. A holomorphic
function of the constrained determinant is constant at zero baryons.
For the separate map $D/\Lambda^6=1+(gX/m)^2/3$ the
[leading balance](stabilization_analysis.tex) instead gives
$c_3(\Lambda/m)^3=-2.995\times10^{-5}$ for
$\Delta W=c_3 D^3/\Lambda^{15}$. The radial curvature there is
negative. The [derivative check](../calculations/bloom_equilibrium.py)
also gives the transverse curvature and the [angular comparison](bloom_dynamics.md).
