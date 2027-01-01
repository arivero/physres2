# Sp(2) SQCD with N_f = 3: Complete Vacuum Analysis

## Convention

Sp(2) denotes the rank-2 symplectic group, equivalent to Sp(4) in the matrix convention (4x4 antisymmetric symplectic form). The fundamental representation is 4-dimensional. With N_f = 3 flavors of quarks Q^i (i = 1,...,6) in the fundamental, the meson matrix M^{ij} = Q^i J Q^j carries 2N_f = 6 flavor indices (from the pseudo-real doubling). The antisymmetric 6x6 matrix M has 15 independent components.

This is the **quantum-modified** case, $N_f=N_c+1$ in the rank
convention. It has six fundamentals. The [six-doublet construction](lepton_lagrangian.md)
uses rank one with $N_f=N_c+2$ and a dynamical Pfaffian instead.
Compare [Intriligator and Pouliot, sections 3–4](https://arxiv.org/abs/hep-th/9505006).


## 1. Confined Spectrum

**Mesons:** M^{ij} = Q^i_a J^{ab} Q^j_b, contracted over color (a,b = 1,...,4). Since the symplectic form J is antisymmetric, M^{ij} = -M^{ji}.

**Independent components:** C(6,2) = **15**.

**Quantum-modified constraint (Pfaffian):**

    Pf(M) = Lambda^{2(N_c + 1)} = Lambda^6

where Pf(M) is the Pfaffian of the antisymmetric 6x6 matrix. For any 2n x 2n antisymmetric matrix, Pf(M)^2 = det(M). Here 2n = 6, so Pf(M) is a degree-3 polynomial in the M^{ij}. This is the Sp analogue of the quantum-modified constraint det(M) = Lambda^{2N_f} for SU(N_c).

**Confined superpotential:**

    W_conf = X (Pf(M) - Lambda^6)

where X is a Lagrange multiplier superfield enforcing the quantum constraint. This is the exact low-energy description of the s-confining Sp(2) theory with N_f = 3 (Intriligator-Pouliot 1995).

**One-loop beta coefficient:** b_0 = 3(N_c + 1) - N_f = 9 - 3 = 6 (asymptotically free).


## 2. O'Raifeartaigh Vacuum

### Naive deformation (SUSY preserved)

Use an antisymmetric source A = diag(a_1 J_2, a_2 J_2, a_3 J_2) and absorb the block trace factor into the coefficients g and m. The superpotential is

    W = X(Pf(M) - Lambda^6) - (g/2) Tr(M A) - (m/2) Tr(M J)

F-term equations in the Pfaffian-eigenvalue basis:

    F_X = lambda_1 lambda_2 lambda_3 - Lambda^6 = 0
    F_{lambda_k} = X Lambda^6 / lambda_k + g a_k + m = 0

From the second equation: lambda_k = -X Lambda^6 / (g a_k + m). Substituting into the first:

    X^3 = -Prod_k(g a_k + m) / Lambda^{12}

For all three skew masses nonzero, this has three complex solutions counted with multiplicity. **Supersymmetric vacua exist.** The naive construction fails because the Pfaffian structure is too accommodating -- unlike the ISS mechanism, there is no rank condition (no magnetic quarks in the s-confining theory).

### Why the trial origin must be replaced

For the proposed background with all mesons zero, $\operatorname{Pf}M=0$
violates the constraint. A single vanishing skew eigenvalue is already
impossible at a finite point with nonzero $\Lambda$. Adding a multiple
of the Pfaffian alone shifts the multiplier plus a constant. The
[March model](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/sp2_vacuum.md#L50-L126)
dropped this equation when substituting the unconstrained
O'Raifeartaigh block. The independent [block calculation](or_full_spectrum.md)
still gives the spectrum at the assumed radius.

## 3. Historical kinematic comparison

These are kinematic trial inputs. They do not follow from a vacuum of USp(4).

### 5a. Q-preserving rotation

The Koide parametrization z_k = 1 + sqrt(2) cos(delta + 2 pi k/3) with m_k = M_0 z_k^2 satisfies **Q = 2/3 identically for all delta** (when z_k > 0 or signed roots are used consistently).

Proof: Sum(z_k) = 3 (cosines cancel), Sum(z_k^2) = 6 (from cos^2 sum = 3/2), so Q = 6/9 = 2/3.

**Result:** ANY pure delta-rotation at fixed M_0 preserves Q = 2/3 exactly. The bloom is a Q-preserving delta-rotation.

### 5b. Delta for lepton hierarchy

The seed is at delta_0 = 3 pi/4 = 135 deg (where z_0 = 0, giving mass = 0 for the first eigenvalue).

Fitting (m_e, m_mu, m_tau) = (0.511, 105.658, 1776.86) MeV to the Koide parametrization:

| Parameter | Value |
|---|---|
| M_0 | 313.84 MeV |
| delta | 132.73 deg |
| Bloom (delta - delta_0) | -2.27 deg |

The physical lepton hierarchy is achieved by rotating delta by only **2.27 degrees** from the seed. The small rotation reflects the extreme hierarchy m_e << m_mu << m_tau.

Bloom parameters for all three Koide triples:

| Triple | M_0 (MeV) | delta (deg) | Bloom (deg) | Q |
|---|---|---|---|---|
| (e, mu, tau) | 313.84 | 132.73 | -2.27 | 0.66666 |
| (-s, c, b) | 912.56 | 157.21 | +22.21 | 0.4585 |
| (c, b, t) | 29576.44 | 123.93 | -11.07 | 0.6695 |

Note: Q values differ from 2/3 for the quark triples because the physical masses do not sit exactly on the Koide manifold. The lepton triple is within 0.001% of Q = 2/3.

### 5c. M_0 for the lepton sector

    M_0 = (sum sqrt(m_k) / 3)^2 = 313.84 MeV

The seed spectrum at delta = 3 pi/4:

    (0, (2-sqrt(3)) M_0, (2+sqrt(3)) M_0) = (0, 84.09, 1171.27) MeV


## 4. Bion Corrections: Sp(2) vs SU(3)

### Root structure comparison

**SU(3) (A_2):**
- Extended Dynkin diagram: triangle (all 3 pairs of nodes adjacent)
- Center symmetry: Z_3
- Magnetic bion types: 3 (related by Z_3)
- A trial cos(3 delta) also requires a phase assignment.

**Sp(2) = USp(4) (C_2):**
- Simple roots: alpha_1 = e_1 - e_2 (short), alpha_2 = 2 e_2 (long)
- Affine root: alpha_0 = -2 e_1
- Extended Dynkin diagram: **chain** (alpha_0 =>= alpha_1 =<= alpha_2), NOT a cycle
- Center symmetry: Z_2
- Magnetic bion types: **2** (only adjacent pairs: B_{01} and B_{12}; alpha_0 and alpha_2 are NOT adjacent)
- The old cos(2 delta) ansatz needs an additional identification of the phase. The Dynkin diagram fixes adjacency alone.
- Dual Coxeter number: h^v = 3 (comarks all equal to 1)

### v_0-doubling ratio

The v_0-doubling is defined through the quark triple (-s, c, b):

    v_0(seed) = (sqrt(m_s) + sqrt(m_c)) / 3 = 15.10 MeV^{1/2}
    v_0(full) = (-sqrt(m_s) + sqrt(m_c) + sqrt(m_b)) / 3 = 30.21 MeV^{1/2}
    Ratio = 2.0005

**This ratio is a kinematic result, independent of the gauge group.**

The factor of 2 arises from the Koide algebra: when the bloom converts (s, c, 0) to (-s, c, b) by flipping the sign of sqrt(m_s) and adding sqrt(m_b), the sum doubles when sqrt(m_b) = 3 sqrt(m_s) + sqrt(m_c). This is a relation among the physical masses, not a property of the gauge dynamics.

**Prediction:** sqrt(m_b) = 3 sqrt(m_s) + sqrt(m_c) gives m_b = 4177 MeV (PDG: 4180 +/- 30, deviation 0.07%).

**Result: v_0(full)/v_0(seed) = 2.0005 for BOTH SU(3) and Sp(2).**

The gauge group affects the dynamical mechanism of the bloom (which potential V(delta) selects the physical angle) but not the kinematic v_0 ratio:

- SU(3): cos(3 delta) potential from Z_3 center, 3 minima per period. Seed at delta = 135 deg is 75 deg from the nearest minimum at 120 deg.
- Sp(2): cos(2 delta) potential from Z_2 center, 2 minima per period. Seed at delta = 135 deg is **45 deg** from the nearest minimum at 180 deg.

The Sp(2) bloom rotation toward the nearest bion minimum is shorter (45 deg vs 75 deg), suggesting the Sp(2) dynamics may be more "natural" for the bloom, but the endpoint mass spectrum and v_0 ratio are determined by the physical masses, not the gauge group.

For comparison, the lepton sector has v_0(full)/v_0(seed) = 1.014 (not 2), because the sign flip is absent and sqrt(m_e) is negligible compared to the other roots.
