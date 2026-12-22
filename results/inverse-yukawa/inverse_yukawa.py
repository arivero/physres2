#!/usr/bin/env python3
"""Physical Yukawa couplings of the determinant superpotential for chirally invariant Kahler potentials. Checks of README.md.

Fields and conjugates are independent symbols. M is 5 x 5 with vacuum diag(p1, p2, p3, 0, 0); rows 4, 5 are the weak doublet,
column 4 couples to N and H_d, column 5 to E and H_u.
"""
import itertools

import numpy as np
import sympy as sp

p = sp.symbols("p1:4", positive=True)
a2, b2, a3, b3, c3, g = sp.symbols("a2 b2 a3 b3 c3 g")                     # coefficients of the invariants, cutoff = 1
t = sp.symbols("t")                                                        # counts the fields outside the nonet


def fields(i):
    """Vacuum plus L (row 4, column i), E (row i, column 5), H_u (4, 5), H_d (5, 4) and their conjugates."""
    names = {"L": (3, i), "E": (i, 4), "Hu": (3, 4), "Hd": (4, 3)}
    f = {n: sp.symbols(n) for n in names}
    fb = {n: sp.symbols(n + "b") for n in names}
    M, Mb = sp.zeros(5, 5), sp.zeros(5, 5)
    for k in range(3):
        M[k, k] = Mb[k, k] = p[k]
    for n, (r, c) in names.items():
        M[r, c] += t * f[n]
        Mb[r, c] += t * fb[n]
    return M, Mb, f, fb


def truncate(e, order=3):
    e = sp.expand(e)
    return sum(e.coeff(t, k) * t ** k for k in range(order + 1))


def tr(X):
    return truncate(X.trace())


def physical(i, kahler):
    M, Mb, f, fb = fields(i)
    P = (M * Mb.T).applyfunc(truncate)
    P2 = (P * P).applyfunc(truncate)
    T1, T2, T3 = tr(P), tr(P2), tr((P2 * P).applyfunc(truncate))
    W = truncate(M.det())                                                  # lambda = 1
    D, Db = W, truncate(Mb.det())
    K = truncate(kahler(T1, T2, T3, D, Db)).subs(t, 1)
    W = W.subs(t, 1)
    zero = {s: 0 for s in list(f.values()) + list(fb.values())}
    d = lambda e, *v: sp.diff(e, *v).subs(zero)
    metric = {n: sp.factor(d(K, fb[n], f[n])) for n in f}
    connection = d(K, fb["Hu"], f["L"], f["E"]) / metric["Hu"]
    mu = d(W, f["Hu"], f["Hd"])
    vertex = d(W, f["L"], f["E"], f["Hd"]) - connection * mu               # third covariant derivative at a supersymmetric vacuum
    square = sp.factor(sp.simplify(vertex ** 2 / (metric["L"] * metric["E"] * metric["Hd"])))
    return square, metric, sp.simplify(connection), mu


general = lambda T1, T2, T3, D, Db: T1 + a2 * T2 + b2 * T1 ** 2 + a3 * T3 + b3 * T1 * T2 + c3 * T1 ** 3 + g * (D + Db) * (1 + T1)
values = []
for i in range(3):
    square, metric, connection, mu = physical(i, general)
    j, k = [n for n in range(3) if n != i]
    assert sp.simplify(square - (p[j] * p[k]) ** 2 / metric["Hd"] ** 3) == 0
    assert sp.simplify(metric["L"] - metric["E"]) == 0 and sp.simplify(metric["Hu"] - metric["Hd"]) == 0
    assert sp.simplify(connection - (metric["L"] / metric["Hu"] - 1) / p[i]) == 0
    values.append(square)
    print("family %d: Y^2 = (p%d p%d)^2 / k0^3" % (i + 1, j + 1, k + 1))
for i, j in itertools.combinations(range(3), 2):
    assert sp.simplify(values[i] / values[j] - (p[j] / p[i]) ** 2) == 0
print("Y_i / Y_j = p_j / p_i for six independent invariants, to all orders in their coefficients")

# only SU(3) x SU(3): K = |L|^2 (1 + aL p^2) + |E|^2 (1 + aE p^2) + |H|^2 + kap (Hu* L p E + h.c.)
aL, aE, kap, e, x = sp.symbols("aL aE kap e x")
y = (1 + kap * e * x ** 2) / sp.sqrt((1 + aL * e * x ** 2) * (1 + aE * e * x ** 2))
assert sp.simplify(sp.series(y, e, 0, 2).removeO() - 1 - e * x ** 2 * (kap - (aL + aE) / 2)) == 0
print("with SU(3) x SU(3) alone: Y_i = lambda p_j p_k [1 + (kappa - (a_L + a_E)/2) p_i^2]")


def leptons(phi, hd, hu, a2):
    """Normalized charged-lepton masses for K = tr MM^+ + a2 tr (MM^+)^2, W = det M, with both Higgs expectation values."""
    M = np.diag([*phi, hd, hu]).astype(float)
    basis = [(i, j) for i in range(5) for j in range(5)]
    E = np.zeros((25, 5, 5))
    for k, (i, j) in enumerate(basis):
        E[k, i, j] = 1
    metric = np.einsum("aij,bij->ab", E, E) + 2 * a2 * (np.einsum("aij,bkj,ki->ab", E, E, M @ M.T) + np.einsum("aij,jk,bik->ab", E, M.T @ M, E))
    third = 2 * a2 * (np.einsum("aij,bkj,ckl,il->bac", E, E, E, M) + np.einsum("aij,kj,ckl,bil->bac", E, M, E, E))
    d = np.diag(M)
    W1 = np.array([np.prod(np.delete(d, i)) if i == j else 0 for i, j in basis])
    out = []
    for i in range(3):
        L, X = basis.index((4, i)), basis.index((i, 4))                                  # paired by the expectation value of H_d
        W2 = -np.prod(np.delete(d, [i, 4]))
        mass = W2 - np.linalg.solve(metric, W1) @ third[:, L, X]
        out.append(abs(mass) / np.sqrt(metric[L, L] * metric[X, X]))
    return np.array(out)


trial = np.array([0.3, 0.7, 1.1])
for a2 in (0.2, -0.05):
    flat = leptons(trial, 0.2, 0.0, a2) * trial
    assert np.ptp(flat) < 1e-12 * flat[0]
    hu = 0.02
    ratio = leptons(trial, 0.2, hu, a2) * trial
    law = 1 - 16 * a2 ** 2 * trial ** 2 * hu ** 2 / (1 + 4 * a2 * trial ** 2)
    assert np.abs(ratio / ratio[0] - law / law[0]).max() < 1e-7
print("m_i p_i is common for <H_u> = 0; a second expectation value gives 1 - 16 a2^2 p_i^2 <H_u>^2/(1 + 4 a2 p_i^2)")

# charged leptons fix the nonet: p_i proportional to 1/m_i
m = np.array([0.51099895e-3, 0.1056583755, 1.77693])
phi = m[2] / m
koide = lambda z: z.sum() / np.sqrt(z).sum() ** 2
print("nonet ratios e : mu : tau = %.0f : %.2f : 1, Koide ratio of the masses %.5f, of the nonet %.4f" % (phi[0], phi[1], koide(m), koide(phi)))
print("largest correction to m_mu / m_tau relative to that of the electron: %.1e" % (phi[1] / phi[0]) ** 2)

# neutral sector: m_nu = D X D with D = diag(m), X = inverse Majorana matrix
rng = np.random.default_rng(0)
angles = []
for _ in range(20000):
    X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    X = (X + X.T) / 2
    nu = m[:, None] * X * m[None, :]
    _, V = np.linalg.eigh(nu @ nu.conj().T)
    angles.append(abs(V[1, 2]) ** 2 / (1 - abs(V[0, 2]) ** 2))
angles = np.array(angles)
print("generic Majorana matrix: median sin^2(theta_23) = %.4f, fraction above 0.4: %.4f" % (np.median(angles), (angles > 0.4).mean()))
print("universal Majorana mass: m3/m2 = (m_tau/m_mu)^2 = %.0f, data at most sqrt(2.51e-3/7.5e-5) = %.1f" % ((m[2] / m[1]) ** 2, np.sqrt(2.51e-3 / 7.5e-5)))
assert np.median(angles) < 0.02
print("all assertions hold")
