# Alternative Mechanisms for Lepton Mass Generation in the SQCD Framework

## What the neutral mass tests imply

A [three-pair Koide crossing](kahler_leptons.md) is possible. The
3.133 MeV upper bound on the middle trial mass uses the specified
kinetic factors. The [six neutral levels](lepton_yukawa.md) concern
a different matrix and choosing three of them does not establish a
charged spectrum. The ISS loop and its dimensions are treated
separately in [issue 28](https://github.com/arivero/physres2/issues/28).

## Mechanism 1: Separate confining sector

The [six-doublet model](lepton_lagrangian.md) uses three flavours of
hidden SU(2) and twelve singlet partners. With only two flavours the
Pfaffian of the four-by-four meson is fixed to a nonzero constant.
In the [rank-two USp(4) alternative](sp2_vacuum.md) the six-by-six
Pfaffian is similarly constrained. Neither supplies the proposed
origin. The neutral construction needs separate electroweak
messengers and a dynamical choice of radius.

## Mechanism 2: Non-Renormalizable Operators

### Assessment

**Principle**: Add higher-dimension operators coupling the SQCD meson fields to lepton
superfields:

    W_NR = (c_ij / M_*) M^i_j L_bar_i e_j

where L, e are lepton superfields and M_* is a UV cutoff (e.g., M_Pl or a GUT scale).

At the Seiberg vacuum, the meson VEVs are <M^i_i> = C/m_i (the seesaw). This gives
lepton Yukawa couplings:

    y_{ij}^{lep} = c_ij * C / (m_i * M_*)

**Does it generate the hierarchy?** The meson VEVs span:

    <M_u> = Lambda^2/m_u = 41667 MeV
    <M_d> = Lambda^2/m_d = 19272 MeV
    <M_s> = Lambda^2/m_s = 964 MeV

The ratio M_u/M_s = m_s/m_u = 43.2. This is much smaller than m_tau/m_e = 3475.
With a single meson insertion, the hierarchy is insufficient by two orders of magnitude.
Even with the Wilson coefficient c_ij, you would need c_tau/c_e ~ 80 to compensate.
This is not naturally explained.

With TWO meson insertions (dimension-7 operator):

    W_NR = (c_ij / M_*^3) M^i_k M^k_j L_bar_i e_j

the effective coupling goes as (Lambda^2/m_i)^2 / M_*^3, and the ratio becomes
(m_s/m_u)^2 ~ 1870, closer to the lepton hierarchy. But this still requires
fine-tuning of c_ij.

**Does it produce Q = 2/3?** Not generically. The lepton masses become:

    m_l^i = v * c_ii * C / (m_i * M_*)

For diagonal c_ij, the lepton masses are proportional to 1/m_i (the seesaw masses).
Q(1/m_u, 1/m_d, 1/m_s) = 0.443, far from 2/3. Q(1/m_d, 1/m_s, 1/m_b) = 0.665,
close to 2/3, but this uses down-type quarks (d, s, b), not the (u, d, s) of the SQCD.

For Q = 2/3 to emerge from c_ij, one needs

    c_ij such that (c_11/m_u, c_22/m_d, c_33/m_s) lies on the Koide manifold.

This is three free parameters constrained by one equation. It works but explains nothing.

**Free parameters**: c_ij (9 complex parameters for a general matrix), M_*. Over-parametrized.

**Verdict**: Technically possible but over-parametrized. The Koide relation becomes
an accidental tuning of Wilson coefficients rather than a dynamical output. Does not
explain why Q = 2/3.

---

## Mechanism 3: Radiative Lepton Masses

### Assessment

**Principle**: Leptons are massless at tree level and acquire masses through loop diagrams
involving the SQCD mesons/mesinos. The loop suppression factor alpha/(4 pi) ~ 10^{-3}
could naturally explain the smallness of lepton masses relative to the quark condensate
scale.

**Loop topology**: The simplest diagram has a lepton line emitting a virtual Higgs, which
couples to a meson loop. The meson propagator involves the VEV <M^i_i> = Lambda^2/m_i.
The one-loop contribution is:

    delta_m_l ~ (y_l * y_M / (16 pi^2)) * m_mesino * log(Lambda^2/m_mesino^2)

where y_l is the lepton-Higgs-meson coupling and y_M is the meson self-coupling. The
mesino masses are the eigenvalues of W_IJ, which are of order Lambda^5/(m_i m_j) ~ MeV to GeV.

**Flavor structure**: The loop factor is generically flavor-dependent through the meson
propagator. If the dominant contribution comes from the diagonal mesons M^i_i, the
lepton mass matrix is diagonal with entries proportional to f(m_i). The flavor dependence
enters through the meson mass m_mesino(i) ~ Lambda^4/(m_i m_j), which is inversely
proportional to quark masses. This produces a seesaw-like hierarchy.

**Does it preserve Q = 2/3?** The loop function f(m_i) would need to map the quark mass
spectrum to a Koide triple. Since the loop involves logarithms and power-law functions
of the meson masses, the Koide condition would require a specific functional form of
the loop integrand. There is no generic reason for this to happen.

However, if the dominant loop topology is a SUSY-breaking insertion on the meson line
(from the F-term F_X), the mass formula becomes:

    delta_m_l^i ~ (alpha/(4 pi)) * F_X / m_mesino^i

With m_mesino^i ~ 1/m_q^i (seesaw), this gives delta_m_l^i ~ m_q^i, reproducing the
quark hierarchy in the lepton sector. But Q(m_u, m_d, m_s) = 0.567, not 2/3.

**Free parameters**: The coupling constants at the loop vertices (at least 2), the
SUSY-breaking insertion F_X, and the UV cutoff.

**Verdict**: The loop suppression factor is qualitatively right for the lepton mass
scale. But the flavor structure generically maps the quark spectrum or its seesaw
to the leptons, neither of which gives Q = 2/3 for (u, d, s) flavors. Would need
specific loop topology engineered to produce Koide, which is unnatural.

---

## Mechanism 4: Koide as UV Boundary Condition

### Assessment

**Principle**: The Koide relation Q = 2/3 is imposed at a UV scale (the confinement
scale Lambda or a higher scale) as a boundary condition on the lepton Yukawa matrix.
The question is whether Q = 2/3 survives RG running to the lepton pole masses.

**RG running of Q**: Under one-loop SUSY RG (gauge + Yukawa), the mass ratios
evolve as:

    d(m_i)/dt = (gamma_i + gamma_H) m_i

where gamma_i are anomalous dimensions. In the MSSM, gauge contributions are
flavor-universal and cancel in Q. The Yukawa contributions are proportional to
y_i^2 ~ m_i^2/v^2, so heavier leptons run faster.

The key result (established in the project): Q flows toward 1/3 under one-loop
SUSY RG by the Cauchy-Schwarz inequality. Specifically:

    dQ/dt = -(2 Q / (sum sqrt(m))^2) * sum_i gamma_i^Y * (sqrt(m_i) - v0)^2

where gamma_i^Y is the Yukawa anomalous dimension. Since (sqrt(m_i) - v0)^2 >= 0,
Q always decreases (Q -> 1/3 = degenerate limit).

**Running from Lambda to m_tau**: For the charged leptons with MSSM-like running:

    delta_Q ~ -(y_tau^2 / (16 pi^2)) * ln(Lambda/m_tau) * Q * (spread factor)

With y_tau ~ 0.01, Lambda ~ 300 MeV (or higher), ln(Lambda/m_tau) ~ 5:

    delta_Q ~ -(10^{-4}) * 5 * (2/3) * O(1) ~ -3 x 10^{-4}

This is a 0.05% shift, comparable to the experimental deviation of Q from 2/3
(which is 0.001%). So the shift is about 50x larger than the observed deviation.

**Does Q = 2/3 survive?** For purely leptonic running from Lambda = 300 MeV,
the shift is small but non-negligible. From a GUT scale (Lambda ~ 10^{16} GeV),
ln(Lambda/m_tau) ~ 40, and delta_Q ~ -0.003, a 0.4% shift. This is 400x larger
than the observed 0.001% deviation. Q = 2/3 at the GUT scale would NOT survive
to Q = 2/3 at low energy.

However, if the boundary condition is set at a LOW scale (e.g., Lambda ~ few hundred MeV,
the confinement scale), the running is minimal. This is consistent with the SQCD framework
where confinement produces the Koide seed at Lambda ~ 300 MeV.

**Conditions for survival**: The boundary scale must be O(GeV) or lower, so that
the RG running is insufficient to destroy Q = 2/3. In the SQCD framework, Lambda ~ 300 MeV
is natural. Below that scale, only QED running applies, which shifts individual masses
by O(alpha/pi) ~ 0.2% but preserves Q to O(alpha^2/pi^2) ~ 10^{-5} (because
QED running is nearly flavor-universal for charged leptons).

**Free parameters**: The boundary scale Lambda_BC and the initial values of the
lepton Yukawa ratios at Lambda_BC. The Koide condition is one constraint, leaving
two free parameters (e.g., M_0 and delta).

**Verdict**: This is the most natural interpretation if the confinement scale is
low (O(100 MeV) to O(GeV)). Q = 2/3 set at the confinement scale survives to
low energy because QED running is nearly universal. However, this mechanism does not
EXPLAIN why Q = 2/3; it merely states that whatever dynamics produces Q = 2/3 at
the confinement scale, the condition is preserved by low-energy running. The
explanation is deferred to the UV dynamics (which must be one of the other mechanisms).

---

## Mechanism 5: Lepton-Meson Duality

### Assessment

**Principle**: In SU(5) flavor, mesons are in 5 x 5_bar = 1 + 24. Leptons are in
the 5_bar (or 10) of SU(5). Is there a group-theoretic map from the meson eigenvalue
spectrum to lepton masses?

**The 24 decomposition under SU(3)_flavor x U(1)**: The adjoint 24 of SU(5) decomposes
as 24 -> (8,0) + (3, 5/3) + (3_bar, -5/3) + (1, 0) under SU(3) x SU(2) x U(1).
The singlet component is the traceless part of the diagonal. This decomposition does
not directly relate meson eigenvalues to lepton quantum numbers.

**Casimir approach**: The quadratic Casimir of SU(3) is C_2 = (p^2 + pq + q^2 + 3p + 3q)/3
for representation (p,q). For the fundamental 3: C_2 = 4/3. For the adjoint 8: C_2 = 3.
These are group-theory constants, not mass ratios.

A more interesting approach: the EIGENVALUES of the meson matrix M^i_j at the vacuum
are Lambda^2/m_i. The sum of eigenvalues is Tr(M) = Lambda^2 sum(1/m_i). The
characteristic polynomial of M has roots Lambda^2/m_u, Lambda^2/m_d, Lambda^2/m_s.
The elementary symmetric polynomials are e_1 = Tr(M), e_2 = sum_{i<j} M_i M_j,
e_3 = det(M) = Lambda^6.

The Koide quotient of the seesaw eigenvalues is Q(1/m_u, 1/m_d, 1/m_s) = 0.443.
For Q(1/m_d, 1/m_s, 1/m_b) = 0.665, close to 2/3. But this uses the DOWN-type
quarks, not the light quarks (u,d,s) of the N_f = 3 SQCD.

**Free parameters**: None beyond the quark masses (already specified). But the
connection is numerical, not group-theoretic.

**Verdict**: No clean group-theoretic map from meson eigenvalues to lepton masses
has been identified. The dual Koide Q(1/m_d, 1/m_s, 1/m_b) = 0.665 is suggestive but
uses different quarks than the SQCD with N_f = 3 light flavors. If one extends to
N_f = 5 (including b), the Seiberg seesaw produces meson VEVs M_i ~ 1/m_i whose
Koide quotient for the down-type subset (d,s,b) is near 2/3. But this is the
dual Koide observation, not a lepton mass mechanism.

---

## Mechanism 6: Seiberg duality cascade

For two electric colours the open interval $2<N_f<3$ contains no
integer. The proposed $(2,4)$ example is outside it. With $(3,4)$ the
magnetic gauge factor is trivial and the baryon fields and determinant
must be retained. Starting at $(3,5)$ leads to $(2,5)$ in the usual
dual description. Neither step puts the two-colour theory inside the
weak magnetic window. Changing labels by duality does not provide
physical flavour breaking. The [March proposals](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/lepton_alternatives.md#L282-L335)
used the wrong inequality for $(2,4)$.

## Matching the overall scale

The [historical mediator estimates](https://github.com/arivero/physres2/blob/f1b6454769cb99a9d9228d346ae48851def6e4d8/results/lepton_alternatives.md#L419-L498)
assumed $m_\tau\sim M_0 v_{\rm EW}/M_*$ with unit coupling.
Taking $M_0=313.84$ MeV and $v_{\rm EW}=246220$ MeV gives
$M_*\simeq43.5$ GeV, below the weak scale. A neutral meson multiplying
$H_d E^c$ alone leaves a weak doublet uncontracted. The effective
superpotential needs a lepton doublet or another charged source.
This illustrates why the dimensional estimate alone is insufficient.
The [charged messenger example](lepton_lagrangian.md) instead gives
both the doublet normalization and a test at finite Higgs background.
A complete flavour model must still suppress lepton flavour violation,
fix the electron deformation and predict mixing with a neutrino sector.
