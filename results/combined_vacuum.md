# Combined Vacuum Analysis: SQCD + NMSSM X-Higgs Coupling

**Computation date:** 2026-03-04

## Setup

N=1 SU(3) SQCD with N_f = N_c = 3 and superpotential:

W = sum_i m_i M^i_i + X(det M - BB~ - Lambda^6) + lambda X H_u . H_d + m_B BB~

Soft SUSY breaking: V_soft = f_pi^2 Tr(M^dag M)

Parameters: m_u = 2.16 MeV, m_d = 4.67 MeV, m_s = 93.4 MeV, Lambda = 300 MeV, f_pi = 92 MeV, lambda = 0.72, v = 246220 MeV, m_B = 300 MeV.

## Problem 1: EWSB-Shifted Seesaw Vacuum

### Dimensional Analysis

The NMSSM coupling lambda X H_u H_d requires careful dimensional analysis:

- [M^i_j] = MeV^2 (composite meson)
- [X] = MeV^{-3} (Lagrange multiplier, so that [X det M] = MeV^3 = [W])
- [lambda X H_u H_d] must equal MeV^3

For [H_u] = [H_d] = MeV (canonical scalars), [lambda] must be MeV^4. Writing lambda_phys = lambda_hat Lambda^4 with lambda_hat = 0.72 dimensionless:

| Quantity | Value | Units |
|----------|-------|-------|
| Lambda^6 | 7.290e+14 | MeV^6 |
| lambda_hat | 0.72 | -- |
| lambda_phys = lambda_hat Lambda^4 | 5.832e+09 | MeV^4 |
| lambda_phys v^2/2 | 1.768e+20 | MeV^6 |
| Delta = lambda_phys v^2/(2 Lambda^6) | 2.425e+05 | -- |

**Delta >> 1.** The EWSB shift completely overwhelms Lambda^6. This means:
- If the constraint is det M = Lambda^6 - lambda_phys v^2/2, the shifted det M is deeply negative
- For the constraint to make physical sense with positive meson VEVs, lambda_hat must be extremely small (lambda_hat < 3.0e-06)
- This is a strong constraint on the NMSSM coupling: the X-Higgs coupling must be suppressed by at least (Lambda/v)^2 ~ 1.5e-06

### Unshifted Seiberg Seesaw

| Quantity | Value |
|----------|-------|
| C = Lambda^2 (m_u m_d m_s)^{1/3} | 882297 MeV^3 |
| M_u = C/m_u | 408471 MeV^2 |
| M_d = C/m_d | 188929 MeV^2 |
| M_s = C/m_s | 9446 MeV^2 |
| X_0 = -C/Lambda^6 | -1.210e-09 MeV^{-3} |
| det M / Lambda^6 | 1.000000000000 |

### Shifted Seesaw (benchmark Delta = 0.01)

| Quantity | Shifted | Original | Fractional shift |
|----------|---------|----------|-----------------|
| det M | 7.217e+14 | 7.290e+14 | -1.00% |
| C' | 879347 | 882297 | -0.33% |
| M_u' | 407105 | 408471 | -0.33% |
| M_d' | 188297 | 188929 | -0.33% |
| M_s' | 9415 | 9446 | -0.33% |

For small Delta, C' = C(1-Delta)^{1/3} and all meson VEVs shift uniformly by factor (1-Delta)^{1/3}.

## Problem 2-4: Off-Diagonal Meson Mass-Squared Matrix

### Two Interpretations of X

**(A) X = Lagrange multiplier** (Seiberg electric, N_f = N_c = 3):
- X has NO kinetic term
- Its equation of motion IS the constraint det M - BB~ = Lambda^6
- The constraint is modified by EWSB: det M = Lambda^6 - lambda_phys v^2/2
- F_X = 0 at the shifted vacuum (constraint satisfied by construction)

**(B) X = dynamical field** (hypothetical, ISS-like):
- X has a canonical Kahler potential
- The trial background is the original seesaw with det M = Lambda^6
- W_X = lambda_phys v^2/2 is nonzero at that point

### Canonical Variables

To properly compare terms with different field dimensions, define:
- Phi_{ij} = M^i_j / Lambda (dim MeV, canonical)
- X_c = X Lambda^4 (dim MeV, canonical)

| Canonical field | Value | Units |
|----------------|-------|-------|
| Phi_u | 1361.6 | MeV |
| Phi_d | 629.8 | MeV |
| Phi_s | 31.5 | MeV |
| X_c | -9.80 | MeV |
| F_{X_c} = lambda v^2/2 | 2.182e+10 | MeV^2 |

### Key Derivative: d^2(det M)/d(M^a_b)d(M^b_a) = -M_c

Verified explicitly from the Levi-Civita expansion of the determinant. The minus sign comes from the signature of the transposition permutation (ab).

### Off-Diagonal Mass-Squared: Case A

F_X = 0. No B-terms. All masses positive.

| Pair | m^2_F = (X_c/Lambda)^2 Phi_c^2 | m^2_soft = f_pi^2 | m^2_total |
|------|-----|---------|---------|
| u-d (spectator s) | 1.06 | 8464 | 8465 MeV^2 |
| u-s (spectator d) | 424 | 8464 | 8888 MeV^2 |
| d-s (spectator u) | 1980 | 8464 | 10444 MeV^2 |

These are positive curvatures on the diagonal background. A nonzero
[tadpole](cw_offdiag_meson.md) with soft masses prevents inferring a
minimum from this block. This table uses $Z_0=\Lambda$ in the
[metric comparison](mesino_phenomenology.md#dirac-blocks-and-units).
The physical metric remains undetermined.

### Off-Diagonal Mass-Squared: Case B

F_{X_c} = lambda v^2/2 = 2.182e+10 MeV^2 (nonzero). B-terms from holomorphic mass:

B_{(M^a_b)(M^b_a)} = F_{X_c} * (-Phi_c / Lambda)

| Pair | m^2_diag | B magnitude | m^2_min | Tachyonic? |
|------|----------|-----|---------|-----------|
| u-d (spectator s) | 8465 | 2.29e+09 | -2.29e+09 | YES |
| u-s (spectator d) | 8888 | 4.58e+10 | -4.58e+10 | YES |
| d-s (spectator u) | 10444 | 9.91e+10 | -9.91e+10 | YES |

The B-term exceeds the diagonal mass by 5-7 orders of magnitude. All sectors are deeply tachyonic.

**B-term hierarchy:**
- B(d-s) : B(u-s) : B(u-d) = Phi_u : Phi_d : Phi_s = M_u/M_s : M_d/M_s : 1 = 43.2 : 20.0 : 1

This is proportional to 1/m_quark (seesaw), NOT to sqrt(m_d/m_s). The tachyon does NOT reproduce the Oakes relation.

## Problem 5: Which Interpretation is Correct?

**X is a Lagrange multiplier. Case A is correct.**

Three independent arguments:

1. **Seiberg's result (1994):** For N_f = N_c, the low-energy description is in terms of gauge-invariant composites M, B, B~ subject to the quantum modified constraint det M - BB~ = Lambda^{2N_c}. The Lagrange multiplier X enforces this constraint. It has no kinetic term.

2. **No magnetic dual:** Seiberg duality maps N_f = N_c to N_c' = N_f - N_c = 0. There is no magnetic gauge group. The ISS mechanism requires N_f > N_c to produce a dynamical pseudo-modulus. For N_f = N_c, there is no magnetic theory and no dynamical X.

3. The constraint is smooth. If both baryons vanish, $\det M=\Lambda^6$
forces $M$ to be invertible, so its cofactor matrix cannot vanish.
If either baryon is nonzero, a baryon derivative is nonzero. No
inverse-determinant ADS potential is needed at $N_f=N_c$.

Case A has no independent $|W_X|^2$ source. This removes the proposed
large holomorphic contribution of Case B.

## Problem 6: Soft-Term Tachyons?

At the shifted seesaw with F_X = 0:

m^2(Phi^a_b) = f_pi^2 + |X_c/Lambda|^2 Phi_c^2 > 0

Both terms are positive. The soft mass f_pi^2 = 8464 MeV^2 dominates over the F-term contribution (which is at most ~2000 MeV^2 for the d-s sector). No tachyonic directions exist from soft terms alone.

## Summary Assessment

### Is the off-diagonal meson sector tachyonic?

The case A off-diagonal curvatures above are positive. Their sign
alone cannot settle stability against all variations. With diagonal
inputs the seesaw transmits no flavour rotation. The case B hierarchy
is linear in $M_k=C/m_k$. It does not derive the Cabibbo angle.
See [mixing and the two textures](ckm_perturbative.md).

### Critical constraint on the NMSSM coupling

For the shifted seesaw to have physical (positive) meson VEVs, the dimensionless coupling lambda_hat must satisfy:

lambda_hat < Lambda^2 / (v^2/2) = 2.97e-06

This is an extremely small coupling. If lambda_hat ~ O(1), the EWSB shift destroys the seesaw vacuum entirely (det M becomes deeply negative). This suggests the X-Higgs coupling is either:
- Absent (no direct X-Higgs coupling in the confined theory)
- Generated radiatively (suppressed by loop factors)
- Mediated through a separate singlet field (not X itself)

## Historical test with a dynamical singlet

The [32-real-component calculation](vacuum_stabilization.py) identified
$X$ with the Higgs singlet and used $\lambda=0.72$, equal neutral Higgs
values $v/\sqrt2$ and a soft meson term $f_\pi^2$ at the **unshifted**
point. These are the reported negative entries in that study's numerical
convention. The point fails the shifted constraint and the numbers cannot
be identified with the canonical block above. In particular the two
$us$ values disagree with twice the estimate $4.12\times10^{15}$.

| Mode | m^2 (MeV^2) | Eigenvector | Sector |
|------|-------------|-------------|--------|
| 1 | -1.637e16 | Im(M^s_d + M^d_s) | ds (Im, symmetric) |
| 2 | -1.637e16 | Re(M^s_d - M^d_s) | ds (Re, antisymmetric) |
| 3 | -1.091e16 | Im(M^u_s + M^s_u) | us (Im, symmetric) |
| 4 | -1.091e16 | Re(M^u_s - M^s_u) | us (Re, antisymmetric) |
| 5 | -2.148e15 | Im(0.87 M^d_d + 0.49 M^u_u) | diagonal Im |
| 6 | -6.294e10 | Im(H_d^0 + H_u^0) | Higgs Im |
| 7 | -2.146e6 | Re(M^d_u) | ud (Re) |
| 8 | -1.311e6 | Im(M^d_u) | ud (Im) |

The study counted eight near-zero and sixteen positive modes
($1.6$ to $1.19\times10^{22}$ in the same units). For real pair
couplings in its sign convention the symmetric imaginary and
antisymmetric real combinations carry $m_{\rm nh}^2-|B|$,
with the other two at $m_{\rm nh}^2+|B|$.
The trial displacement $\epsilon_{ab}\propto1/\sqrt{M_aM_b}$
gives $\arctan\sqrt{m_u/m_d}=34.2^\circ$. A separate singlet with
no $XH_uH_d$ vertex cannot generate that source by shifting the Higgs.

## Comparing the earlier numerical spectra

For the fixed, **unshifted** diagonal point with no $XH_uH_d$ coupling,
the [16-field calculation](full_spectrum.py) used $Z=1$ MeV,
$h=v/\sqrt2$ and $y_{c,b}=2m_{c,b}/v$. In its numerical convention the
four entries induced by the two Yukawa terms were

| Derivative | Source in canonical fields | Value in MeV$^2$ |
|---|---|---:|
| $W_{\Phi_{dd}}$ | $Z y_c h$ | 1796 |
| $W_{\Phi_{ss}}$ | $Z y_b h$ | 5911 |
| $W_{H_u}$ | $Z y_c\Phi_{dd}$ | 1949 |
| $W_{H_d}$ | $Z y_b\Phi_{ss}$ | 321 |

The sum of their squared magnitudes was $4.207\times10^7$ MeV$^4$.
Using $y=\sqrt2 m/v$ at the same $h$ divides each entry by $\sqrt2$.
The [original table](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/full_spectrum.md#L103-L115)
predates the explicit metric convention. These are derivatives at a
specified background. Replacing the light determinant by the
$(s,c,b)$ block would give $C_{scb}/v\simeq289.6$ in the old units.
That substitution led to the [equal-weight Higgsino direction](https://github.com/arivero/physres2/blob/48b66af7476a767111dc94cddc6423a1d4a95d18/results/vacuum_structure.md#L112-L125)
and cannot establish a Goldstino in the three-light-flavour theory.

With $\lambda=0.72$ on the shifted point in the
[charge-resolved calculation](supertrace_by_charge.md), the four
negative curvatures in the [early numerical output](nmssm_spectrum.py)
do not recur. For example, a constraint residual
$3.814697\times10^{-6}$ produces a spurious charged cross term of
$0.72\times3.814697\times10^{-6}=2.7466\times10^{-6}$.
The corrected point still has a nonzero tadpole. The quadratic
supertrace depends on the explicit soft matrix. The numerical proximity
of $2\sum m_j^2=17492$ to $2f_\pi^2=16928$ in the March units cannot
change that trace. The eight negative directions of the preceding
section refer to a different background.
