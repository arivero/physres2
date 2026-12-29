"""Numerical checks for the historical Rivero follow-up plan.

Run with Python 3 and NumPy. No repository data is needed.
Covers the Lie algebra, weights and signed Narain map.
Does not calculate worldsheet vertices or a physical spectrum.
"""
from collections import Counter
from itertools import combinations
import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-11)


def generators(n):
    """Traceless Hermitian generators, trace(t_a t_b) = delta_ab."""
    eye = np.eye(n)
    for i, j in combinations(range(n), 2):
        unit = np.outer(eye[i], eye[j])
        yield (unit + unit.T) / np.sqrt(2)
        yield 1j * (unit.T - unit) / np.sqrt(2)
    for k in range(1, n):
        yield np.diag([1] * k + [-k] + [0] * (n - k - 1)) / np.sqrt(k * (k + 1))


def embed(m):
    return np.pad(m, ((0, 1), (0, 1)))


# Coordinates in the first test use adjacent colours for each flavour.
flavour = [embed(np.kron(t, np.eye(3)) / np.sqrt(3)) for t in generators(5)]
colour = [embed(np.kron(np.eye(5), t) / np.sqrt(5)) for t in generators(3)]
pairs = list(combinations(range(16), 2))
i, j = np.array(pairs).T
eye = np.eye(16)
columns = eye[i, :, None] * eye[j, None, :] - eye[j, :, None] * eye[i, None, :]
columns = columns.reshape(120, 256).T / np.sqrt(2)
check(columns.T @ columns, np.eye(120))


def wedge(g):
    action = np.kron(g, eye) + np.kron(eye, g)
    return columns.T @ action @ columns


def adjoint(g):
    return np.kron(g, eye) - np.kron(eye, g.T)


def residue(probes, action):
    matrices = [action(t) for t in probes]
    return sum(m.conj().T @ m for m in matrices)


def verify_joint(f, c, data):
    """Check all simultaneous multiplicities, retaining degenerate subspaces."""
    check(f @ c, c @ f)
    d, v = np.linalg.eigh(f)
    for f_value, colour_decomposition in data:
        sub = v[:, np.isclose(d, f_value)]
        want = sorted(x for x, mult in colour_decomposition for _ in range(mult))
        check(np.linalg.eigvalsh(sub.conj().T @ c @ sub), want)
        print(f"  R_F = {f_value:.9g}   (R_c, multiplicity) = {colour_decomposition}")
    if sum(m for _, charges in data for _, m in charges) != len(d):
        raise AssertionError("Incomplete decomposition")


def verify_projector(p, three_q, counts):
    check(p @ p, p)
    check(p, p.conj().T)
    check(p @ three_q, three_q @ p)
    d, v = np.linalg.eigh(p)
    v = v[:, d > 0.5]
    expected = sorted(k for k, n in counts.items() for _ in range(n))
    check(np.linalg.eigvalsh(v.conj().T @ three_q @ v), expected)
    print(f"  projector rank = {v.shape[1]}   multiplicities by 3Q = {counts}")


def representation_test():
    q = np.diag([2] * 6 + [-1] * 9 + [-3])
    f, c = residue(flavour, wedge), residue(colour, wedge)
    print("Odd, one 120")
    verify_joint(f, c, [(56/15, [(8/15, 45)]), (12/5, [(4/3, 60)]), (8/5, [(8/15, 15)])])
    p = (45/128) * (f - 12/5 * np.eye(120)) @ (f - 8/5 * np.eye(120))
    verify_projector(p, wedge(q), {-2: 18, 1: 18, 4: 9})
    check(c @ p, 8/15 * p)
    f, c = residue(flavour, adjoint), residue(colour, adjoint)
    print("Even, End(W)")
    verify_joint(f, c, [(10/3, [(0, 24), (6/5, 192)]), (8/5, [(8/15, 30)]),
                        (0, [(0, 2), (6/5, 8)])])
    p = (9/52) * f @ (f - 8/5 * np.eye(256)) @ (np.eye(256) - 5/6 * c)
    verify_projector(p, adjoint(q), {-3: 6, 0: 12, 3: 6})
    check(c @ p, np.zeros_like(p))


# The remaining checks use the signed circle ordering and one-based labels.
def e(k):
    return np.eye(16, dtype=int)[k-1]


a = e(1) - e(9)
b = np.array([1]*4 + [-1]*4 + [0]*8)
q = np.array([2, -1, -1, -1, 2, -1, -1, -1, 2, 2, 2, 2, -1, -1, -1, -3])
V = np.array([1]*15 + [-3]) / 4


def lift(z):
    w = b @ z
    n = -(a + b) @ z
    return np.r_[w, n, z + w*a]


def right_numerator(image, line):
    w, n, weights = image[0], image[1], image[2:]
    return n - line @ weights - w * (3/64 + line @ line / 2)


def lattice_test():
    line = -a - b/16
    check(lift(q), np.r_[0, 0, q])
    check(lift(V), np.r_[0, 0, V])
    check(2 * (V @ V - 1/2), 2)
    windings = Counter()
    trace = 0
    for i, j in pairs:
        for sign in (-1, 1):
            z = sign * (e(i+1) + e(j+1))
            p = lift(z)
            w, n, weights = p[0], p[1], p[2:]
            check(2*w*n + weights @ weights, 2)
            check((weights @ V) % 1, 0.5)
            check(weights @ q, z @ q)
            for block in (weights[:8], weights[8:]):
                check(sum(block) % 2, 0)
            check(right_numerator(p, line), 0)
            windings[w] += 1
            trace += (q @ z)**2
    check([windings[k] for k in range(-2, 3)], [12, 64, 88, 64, 12])
    check(trace, 1176)
    print(f"Odd roots with winding = {240 - windings[0]}/240   tr[(3Q)^2] = {trace}")


def unit(i, j):
    return np.outer(e(i), e(j))


def ket(i, j):
    x = np.outer(e(i), e(j))
    return columns.T @ (x - x.T).ravel() / np.sqrt(2)


def channel_test():
    target = e(1) + e(9)
    check(lift(target), np.r_[1, -1, 2*e(1)])
    check(right_numerator(lift(target), np.zeros(16)), -1 - 3/64)
    for s, g, ws, ns in [(e(1)+e(6), e(9)-e(6), 0, -1),
                          (e(9)+e(2), e(1)-e(2), 1, 0)]:
        check(s + g, target)
        check([q @ s, q @ g], [1, 3])
        check(lift(s)[:2], [ws, ns])
        check(lift(s) + lift(g), lift(target))
        check(s @ g, -1)
    x, y = ket(1, 6), ket(9, 2)
    path1 = wedge(unit(9, 6)) @ x
    path2 = wedge(unit(1, 2)) @ y
    check(path1, ket(1, 9))
    check(path2, -ket(1, 9))
    components = np.column_stack([path1, path2])
    matrix = components.conj().T @ components
    check(matrix, [[1, -1], [-1, 1]])
    check(np.linalg.eigvalsh(matrix), [0, 2])
    J = (unit(1, 2) + unit(9, 6) + unit(10, 3)) / np.sqrt(3)
    check(np.trace(J.conj().T @ J), 1)
    all_channels = wedge(J) @ np.column_stack([x, y])
    check(all_channels.conj().T @ all_channels, matrix/3)
    check(wedge(J) @ ((x-y) / np.sqrt(2)), np.sqrt(2/3)*ket(1, 9))
    check(wedge(J) @ ((x+y) / np.sqrt(2)), np.zeros(120))
    print("Two reduced eigenvalue pairs = (2, 0) and (2/3, 0)")


if __name__ == "__main__":
    representation_test()
    lattice_test()
    channel_test()
    print("All checks passed. No worldsheet amplitudes were computed.")
