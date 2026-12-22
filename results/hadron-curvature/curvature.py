#!/usr/bin/env python3
"""Higgs derivatives of the charged charm mesons and the sign of the curvature. Numbers of README.md.

x = alpha_s/(4 pi), dx/dlog mu = -2 x^2 (b0 + b1 x + b2 x^2). Masses in GeV.
"""
import numpy as np

M = {"mu": 0.1056583755, "tau": 1.77693, "pi": 0.13957039, "K": 0.493677, "D": 1.86966, "Ds": 1.96835, "B": 5.27941}
MZ, MT, MB, MC, ALPHA = 91.1880, 162.5, 4.183, 1.273, 0.1180              # running quark masses m(m), PDG 2026
W_LIGHT = {"pi": 0.01274, "K": 0.18022}                                   # GeV^2, ../charm-response/README.md, section 5
A = 2 * (M["mu"] ** 2 + M["tau"] ** 2)
B = 2 * (M["mu"] ** 4 + M["tau"] ** 4)


def coef(n):
    return 11 - 2 * n / 3, 102 - 38 * n / 3, 2857 / 2 - 5033 * n / 18 + 325 * n * n / 54


def beta(n, x, loops):
    return sum(c * x ** k for k, c in enumerate(coef(n)[:loops]))


def run(x, mu0, mu1, n, steps=1000):
    h, f = np.log(mu1 / mu0) / steps, lambda y: -2 * y * y * beta(n, y, 3)
    for _ in range(steps):
        k1 = f(x); k2 = f(x + h * k1 / 2); k3 = f(x + h * k2 / 2); k4 = f(x + h * k3)
        x += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return x


xz = ALPHA / (4 * np.pi)
xt, xb = run(xz, MZ, MT, 5), run(xz, MZ, MB, 5)
xc = run(xb, MB, MC, 4)
b3, b4, b5, b6 = (coef(n)[0] for n in (3, 4, 5, 6))
step = lambda n, x, l: 1 - beta(n, x, l) / beta(n - 1, x, l)                              # d log Lambda_(n-1) / d log m_Q(m_Q)
# exponents of the running masses m_Q(m_Q) and of the light and charm masses, with the one-loop mass anomalous dimension 8 x
tau_t = 1 / (1 + 8 * xt)
eta5 = {l: step(6, xt, l) * tau_t for l in (1, 2, 3)}
tau_b = (1 - 8 * xt * (1 - b6 / b5) * tau_t + 8 * xb * eta5[2]) / (1 + 8 * xb)
eta = {l: (1 - step(5, xb, l)) * eta5[l] + step(5, xb, l) * tau_b for l in (1, 2, 3)}    # d log Lambda_4 / d log v
zeta = 1 - 8 * xt * (1 - b6 / b5) * tau_t - 8 * xb * (1 - b5 / b4) * (tau_b - eta5[2])   # d log m_q (four flavours) / d log v
tau_c = (zeta + 8 * xc * eta[2]) / (1 + 8 * xc)
eta3 = {l: (1 - step(4, xc, l)) * eta[l] + step(4, xc, l) * tau_c for l in (1, 2, 3)}    # d log Lambda_3 / d log v
sea = {l: step(4, xc, l) / (1 + 8 * xc) for l in (1, 2, 3)}                              # charm loop, per invariant charm mass at fixed Lambda_4
print("exponents of m_t(m_t), m_b(m_b), m_c(m_c): %.3f %.3f %.3f" % (tau_t, tau_b, tau_c))
print("eta (Lambda_4) one, two, three loops: %.3f %.3f %.3f;  Lambda_3: %.3f %.3f %.3f" % (*eta.values(), *eta3.values()))
print("charm loop factor %.3f, exponent of the light and charm masses %.3f" % (sea[2], zeta))
print("exponent of the mixed term in H^dagger H: %.2f, of the confinement term: %.2f" % ((zeta + eta3[2]) / 2, eta3[2]))
assert abs(step(6, xt, 1) - 2 / 23) < 1e-12 and abs(step(5, xb, 1) - 2 / 25) < 1e-12

# valence charm derivative: heavy-light masses in lattice units, tables quoted in ../charm-response/README.md, section 4
points = {"D": [(0.433, 0.83388), (0.683, 1.11418), (0.800, 1.23589)], "Ds": [(0.433, 0.87715), (0.500, 0.95446), (0.800, 1.27560)]}
val, second = {}, {}
for name, p in points.items():
    q2, q1, _ = np.polyfit(*zip(*p), 2)
    m, mass = p[0]
    val[name], second[name] = m * (2 * q2 * m + q1) / mass, 2 * q2 * m * m / mass
    print("%-2s valence: m dM/dm / M = %.3f, m^2 M'' / M = %+.3f, sigma_c = %.2f GeV" % (name, val[name], second[name], val[name] * M[name]))
    assert second[name] < 0
# perturbative cross-check: pole mass at one loop, derivative with respect to the renormalized mass at a fixed scale
al = 4 * np.pi * xc
pole = MC * (1 + 4 * al / (3 * np.pi) * (1 - 2 * b4 * xc)) / (1 + 8 * xc)
print("perturbative sigma_c at one loop = %.2f GeV" % pole)

# light quarks: valence strange from M(Ds) - M(D), sea strange an estimate of 0.01(1) M
ms_over_md = 27.2 / 1.35
delta = (M["Ds"] - M["D"]) * ms_over_md / (ms_over_md - 1)
light = {"D": delta / ms_over_md / M["D"] + 0.01, "Ds": delta / M["Ds"] + 0.01}
s, r, w, c = {}, {}, {}, {}
for h in ("D", "Ds"):
    s[h] = val[h] + sea[2] * (1 - val[h] - light[h]) + light[h]
    r[h] = eta[2] * (1 - s[h]) + zeta * s[h]
    x = M[h] ** 2
    sdot = val[h] + second[h] - val[h] ** 2
    w[h] = r[h] * x
    rdot = (zeta - eta[2]) ** 2 * sdot
    c[h] = (r[h] ** 2 - r[h] + 0.5 * rdot) * x
    print("%-2s sigma fraction %.3f, r = %.3f, slope w = %.2f GeV^2, curvature c = %+.2f GeV^2, x c = %+.2f GeV^4" % (h, s[h], r[h], w[h], c[h], x * c[h]))
    print("   d r / d log v = %.3f, needed for negative curvature: below %.2f; bound of Proposition 2: %+.2f GeV^2" % (rdot, 2 * r[h] * (1 - r[h]), -0.5 * r[h] * (1 - r[h]) * x))
    assert c[h] <= -0.5 * r[h] * (1 - r[h]) * x
err = 0.03
xd, xs = M["D"] ** 2, M["Ds"] ** 2
first, logsum = w["D"] + w["Ds"], xd * w["D"] + xs * w["Ds"]
print("quadratic sum: %.2f +- %.2f of A = %.2f;  logarithmic sum: %.2f +- %.2f of B = %.2f, fraction %.2f" % (first, err * (xd + xs), A, logsum, err * (xd ** 2 + xs ** 2), B, logsum / B))
R = A - first - sum(W_LIGHT.values())
T = B - logsum - sum(M[p] ** 2 * W_LIGHT[p] for p in W_LIGHT)
print("left over: slope R = %.2f GeV^2, mass-weighted slope T = %.2f GeV^4" % (R, T))
need = B - w["D"] ** 2 - w["Ds"] ** 2 - sum(y * y for y in W_LIGHT.values())
print("needed sum x c between %.1f and %.1f GeV^4, the two mesons give %.1f" % (need - R ** 2, need, xd * c["D"] + xs * c["Ds"]))
print("B+ alone fills the logarithmic sum for r = %.3f, the top threshold alone gives %.3f" % (B / M["B"] ** 4, 2 / 23))
assert 2 / 23 > 3 * B / M["B"] ** 4

# a fermionic hadron: Lambda_c+ with the valence sigma terms of arXiv:2411.18402, Table III, in GeV
mass, parts = 2.2729, {"charm": 1.0759, "light": 0.0262, "strange": 0.0597}
e, light_l = parts["charm"] / mass, (parts["light"] + parts["strange"]) / mass
sl = e + sea[2] * (1 - e - light_l) + light_l
rl = eta[2] * (1 - sl) + zeta * sl
cl = (rl ** 2 - rl + 0.5 * (zeta - eta[2]) ** 2 * 0.14) * mass ** 2
print("Lambda_c+: r = %.2f, contribution to the sum of curvatures %+.1f GeV^2, to the sum of slopes %+.1f GeV^2; D and Ds: %+.2f and %+.2f" % (rl, -2 * cl, -2 * rl * mass ** 2, c["D"] + c["Ds"], first))

# the proposition: trace of the squared mass matrix for random positive matrices and exponents in [0, 1]
rng = np.random.default_rng(1)
for _ in range(200):
    n, k = rng.integers(1, 6), rng.integers(1, 5)
    G = rng.normal(size=(k, n, n))
    C, a = G @ G.transpose(0, 2, 1), rng.uniform(0, 1, k)
    trace = lambda u: (np.linalg.eigvalsh(np.tensordot(u ** (a / 2), C, 1)) ** 2).sum()
    h = 1e-3
    numeric = (trace(1 + h) - 2 * trace(1) + trace(1 - h)) / h ** 2
    e = (a[:, None] + a[None, :]) / 2
    exact = -(e * (1 - e) * np.einsum("kij,lji->kl", C, C)).sum()
    assert exact <= 1e-12 and abs(numeric - exact) < 1e-4 * trace(1)
print("proposition: 200 random mass matrices, sum of curvatures never positive")

# first derivative of the loops below a sharp cutoff, in MeV^2, with v = 246.22 GeV
v, cut = 246.220, 0.3
I = lambda x: cut ** 2 - x * np.log1p(cut ** 2 / x)
leptons = sum(2 * M[l] ** 2 * I(M[l] ** 2) for l in ("mu", "tau"))
poles = sum(w[h] * I(M[h] ** 2) for h in ("D", "Ds")) + sum(W_LIGHT[p] * I(M[p] ** 2) for p in W_LIGHT)
unit = 1e6 / (8 * np.pi ** 2 * v ** 2)
print("300 MeV: poles %.2e, leptons %.2e, difference %.2e MeV^2" % (poles * unit, leptons * unit, (poles - leptons) * unit))
print("all assertions hold")
