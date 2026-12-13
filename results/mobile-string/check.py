"""Run with OPENBLAS_NUM_THREADS=1 python3 check.py. Requires NumPy and SciPy."""
from itertools import combinations
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh

rho, h = .5, .02


def basis(n, k):
    return [sum(1 << i for i in occ) for occ in combinations(range(n), k)]


def create(n, k, i):
    src = basis(n, k)
    dst = {x: j for j, x in enumerate(basis(n, k+1))}
    pairs = [(dst[x | (1 << i)], j, (-1)**((x & ((1 << i)-1)).bit_count()))
             for j, x in enumerate(src) if not x & (1 << i)]
    row, col, data = zip(*pairs)
    return sp.csr_matrix((data, (row, col)), shape=(len(dst), len(src)))


def links(m, r):
    # Sites ordered A_-m, B_-m, ... , A_m.
    return np.array([t for j in range(-m, m) for t in
                     (rho if j >= r else 1., rho if j < -r else 1.)])


def sector(m, extra, u):
    n, k = 4*m+1, 2*m
    blocks, seas = [], []
    for r in (0, 1):
        t = links(m, r)
        e, v = np.linalg.eigh(np.diag(t, 1)+np.diag(t, -1))
        assert abs(e[k]) < 1e-12 and e[k+1] >= 1/(r+2)-1e-12
        seas.append(v[:, :k])
        parts, density = [], []
        for count in (k+extra, k):
            ops = [create(n, count-1, i) for i in range(n)]
            one = sum(w*(a@b.T) for w, a, b in zip(t, ops, ops[1:]))
            parts.append(one+one.T)
            density.append([a@a.T-.5*sp.eye(a.shape[0]) for a in ops])
        mat = sp.kronsum(parts[1], parts[0], format="csr")
        if u:
            mat += u*sum(sp.kron(a, b, format="csr") for a, b in zip(*density))
        blocks.append(mat - 2*sum(e[:k])*sp.eye(mat.shape[0]))
    move = -h*sp.eye(blocks[0].shape[0])
    H = sp.bmat([[blocks[0], move], [move, blocks[1]]], format="csr")
    val, vec = eigsh(H, k=2, which="SA", tol=1e-12,
                     v0=np.random.default_rng(42).normal(size=H.shape[0]))
    assert np.linalg.norm(H@vec-vec*val) < 1e-9
    return val, vec[:, 0], np.linalg.det(seas[0].T@seas[1])**2


def run(m):
    n, k = 4*m+1, 2*m
    e, a, s = sector(m, 0, 0)
    f, b, _ = sector(m, 1, 0)
    assert np.max(abs(e-f)) < 1e-10
    coeff = []
    for i in range(n):
        op = sp.kron(sp.eye(2), sp.kron(create(n, k, i), sp.eye(len(basis(n, k)))))
        coeff.append(b@(op@a))
    weight = coeff[k]**2
    deltas = []
    for u in (-.001, .001):
        deltas.append(sector(m, 0, u)[0][0]-sector(m, 1, u)[0][0])
    slope = (deltas[1]-deltas[0])/.002
    assert s >= .28 and e[0] <= -h*s+1e-10
    assert np.diff(e)[0] >= 2*h*s-h*h/(1/3-2*h)
    assert weight >= (np.sqrt(3/11)-2*h*3)**2 and slope > 0
    print(m, *(f"{x:.8f}" for x in (s, e[0], e[1]-e[0], a[:len(a)//2]@a[:len(a)//2],
                                      weight, np.dot(coeff, coeff), slope)))


if __name__ == "__main__":
    print("M overlap E gap prob0 center_weight sum_weights d(Eeven-Eodd)/dU")
    for size in (1, 2):
        run(size)
