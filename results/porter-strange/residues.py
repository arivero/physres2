"""SU(3) tensor contractions, unitary mixing and first-order null tests."""
from itertools import combinations_with_replacement, permutations
from math import sqrt
import numpy as np


def decuplet(index):
    # Tensor product basis u,d,s = 0,1,2.
    t = np.zeros((3, 3, 3))
    for label in set(permutations(index)):
        t[label] = 1.
    return t/np.linalg.norm(t.ravel())


def contraction(t, mat):
    # Insert mat in a single line of the normalized symmetric tensor.
    return np.einsum("ijk,il,ljk", t.conj(), mat, t)


def algebra():
    h = np.diag([1., 1., -2.])
    states = []
    for ind in combinations_with_replacement(range(3), 3):
        t = decuplet(ind)
        states.append(t.ravel())
        y = 1-ind.count(2)
        assert abs(contraction(t, np.eye(3))-1) < 1e-14
        assert abs(contraction(t, h)-y) < 1e-14
        same = contraction(t, h@h)
        two = np.einsum("ijk,il,jm,lmk", t.conj(), h, h, t)
        assert abs(same-(2-y)) < 1e-14
        assert abs(two-(3*y*y+y-2)/2) < 1e-14
    np.testing.assert_allclose(np.array(states)@np.array(states).T, np.eye(10), atol=1e-14)
    print("ten normalized tensors, all hypercharges and two insertions verified")


def fidelity(rows):
    x, o = rows/np.linalg.norm(rows, axis=1)[:, None]
    corr = abs(np.vdot(x, o))
    a = np.outer(x.conj(), x) - np.outer(o.conj(), o)
    vals, vecs = np.linalg.eigh(a)
    best = rows@vecs[:, ::-1]
    result = np.sum(abs(np.diag(best))**2/np.sum(abs(best)**2, axis=1))/2
    assert np.isclose(result, (1+vals[1])/2)
    assert np.isclose(result, (1+np.sqrt(max(0., 1-corr**2)))/2)
    return corr, result


def test():
    rng = np.random.default_rng(298)
    h = np.array([1., 0., -1., -2.])
    for _ in range(100):
        a,b = rng.normal(size=2)+1j*rng.normal(size=2)
        u = np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        matrix = np.column_stack((a+0*h,b*h))@u
        x, o = matrix[2:]
        su, so = np.linalg.norm(x)**2, np.linalg.norm(o)**2
        np.testing.assert_allclose(abs(np.vdot(x, o)), (2*su+so)/3)
        assert fidelity(matrix[2:])[1] <= 2/3+1e-13
        t = rng.normal(size=5)+1j*rng.normal(size=5)
        correction = np.column_stack((t[0]+t[1]*h,t[2]+t[3]*h+t[4]*h**2))@u
        np.testing.assert_allclose(np.diff(correction, n=3, axis=0), 0, atol=1e-13)
        # One more octet can give a cubic and a nonzero third difference.
    assert np.diff(h**3, n=3).item() == -6
    m = np.array([[sqrt(2),-1],[sqrt(2),-2]])
    print("sharp overlap and best mean fraction", fidelity(m))
    np.testing.assert_allclose(fidelity(m), [sqrt(8)/3,2/3])
    print("nominal mass differences (MeV)", 1640-1525,1672-1530,1260-1160)


if __name__ == "__main__":
    algebra()
    test()
