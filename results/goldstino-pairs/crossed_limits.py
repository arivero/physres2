#!/usr/bin/env python3
"""Ceilings on a chiral baryon-lepton-meson vertex and B-lifetime floors on sqrt(F)
for a massive neutral fermion (issue 15).

Baryon decay *(m_*) -> P^- l^+ through g ubar_{l^c} P_L u_*:
    Gamma = |g|^2 m_* / (32 pi) * sqrt(lambda(1, x_P, x_l)) * (1 + x_l - x_P),  x_j = m_j^2/m_*^2.
Inputs (90% CL):
    Super-Kamiokande, arXiv:1705.07221, Table III (p. 14): tau/B(n -> e+ pi-) > 5.3e33 yr,
        tau/B(n -> mu+ pi-) > 3.5e33 yr.
    CLAS, arXiv:1507.03859, Table II: B(Lambda -> pi- e+) < 4e-7, B(pi- mu+) < 6e-7,
        B(K- e+) < 2e-6, B(K- mu+) < 3e-6.
    tau_Lambda = 2.617e-10 s (PDG).

B -> l + invisible fermion of mass r (README section 7 extended): with a chiral pair (g_L, g_R),
    sum|M|^2 = (|g_L|^2+|g_R|^2) D -/+ 4 m_l r Re(g_L g_R^*),  D = M^2 - m_l^2 - r^2,
    Gamma = sum|M|^2 sqrt(lambda(M^2, m_l^2, r^2)) / (16 pi M^3).
At fixed |g_L|^2+|g_R|^2 the minimum over phases and helicity split is (D - 2 m_l r).
The coupling law sum_h |g_hi|^2 = (M_B^2 - m_i^2)^2 w_i / |F|^2 is the issue's assumption.
"""
from math import pi, sqrt

HBAR = 6.582119569e-25          # GeV s
YEAR = 365.25 * 86400           # s
M_N, M_LAMBDA, M_SIGMA0 = 0.93956542, 1.115683, 1.192642
M_PI, M_K = 0.13957039, 0.493677
LEPTON = {"e": 0.00051099895069, "mu": 0.1056583755, "tau": 1.77693}
TAU_LAMBDA = 2.617e-10
# Inputs of README section 5 for the B row and the pion normalization.
M_B, TAU_B = 5.27941, 1.637e-12
GAMMA_PI_MU = 2.52806e-17
SQRT_F_REF = 192.8925864        # GeV, f_0 = (SQRT_F_REF / sqrt F)^4


def kallen(a, b, c):
    return a * a + b * b + c * c - 2 * a * b - 2 * a * c - 2 * b * c


def vertex_ceiling(m_star, m_meson, m_lepton, width):
    xp, xl = (m_meson / m_star) ** 2, (m_lepton / m_star) ** 2
    shape = sqrt(kallen(1, xp, xl)) * (1 + xl - xp)
    return sqrt(32 * pi * width / (m_star * shape))


def j_massless(mass, m):
    return mass / (16 * pi) * (1 - m * m / mass / mass) ** 2


def b_coefficient(lepton, r=0.0, interference=True):
    """A_{B l} of README section 4, multiplied by the massive-fermion rate ratio."""
    m = LEPTON[lepton]
    mpi, mmu = M_PI, LEPTON["mu"]
    c = j_massless(M_B, m) / j_massless(mpi, mmu) * GAMMA_PI_MU * TAU_B / HBAR
    a = c * ((M_B**2 - m**2) / (mpi**2 - mmu**2)) ** 2
    if r > 0:
        d = M_B**2 - m**2 - r**2
        spin = d - 2 * m * r if interference else d
        a *= spin * sqrt(kallen(M_B**2, m**2, r**2)) / (M_B**2 - m**2) ** 2
    return a


def main():
    print("Vertex ceilings |g| (dimensionless):")
    for label, m_star, mp, ml, width in [
        ("n -> pi- e+", M_N, M_PI, "e", HBAR / (5.3e33 * YEAR)),
        ("n -> pi- mu+", M_N, M_PI, "mu", HBAR / (3.5e33 * YEAR)),
        ("Lambda -> pi- e+", M_LAMBDA, M_PI, "e", 4e-7 * HBAR / TAU_LAMBDA),
        ("Lambda -> pi- mu+", M_LAMBDA, M_PI, "mu", 6e-7 * HBAR / TAU_LAMBDA),
        ("Lambda -> K- e+", M_LAMBDA, M_K, "e", 2e-6 * HBAR / TAU_LAMBDA),
        ("Lambda -> K- mu+", M_LAMBDA, M_K, "mu", 3e-6 * HBAR / TAU_LAMBDA),
    ]:
        print(f"  {label:18s} {vertex_ceiling(m_star, mp, LEPTON[ml], width):.4e}")
    print("B-lifetime floor on sqrt(F) [TeV]: full interference / no interference")
    for label, r in [("massless", 0.0), ("m_n", M_N), ("m_Lambda", M_LAMBDA),
                     ("m_Sigma0", M_SIGMA0)]:
        floors = []
        for interference in (True, False):
            a_min = min(b_coefficient(l, r, interference) for l in LEPTON)
            floors.append(SQRT_F_REF * a_min**0.25 / 1000)
        print(f"  {label:9s} {floors[0]:.4f}  {floors[1]:.4f}")


if __name__ == "__main__":
    main()
