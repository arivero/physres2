"""One value per Dirac pair in the March 6 by 6 *trial* matrix.

Run with Python, NumPy and SciPy. These are historical mixed-scale inputs.
The X column is a model input. The matrix omits the X*M_k entries of the
full determinant Hessian. See kahler_leptons.md for the two distinct tests.
"""
from itertools import product
from math import sqrt

import numpy as np
from scipy.optimize import brentq

QUARK = np.array([2.16, 4.67, 93.4])
SCALE = 300.0
C, B = 2 * SCALE * np.array([1270.0, 4180.0]) / 246220.0
X_COLUMN = (SCALE**3 / np.prod(QUARK)) * QUARK
DIRAC = np.column_stack((X_COLUMN, [0, C, 0], [0, 0, B]))


def block(ku=1., kd=1., ks=1., kx=1.):
    """The off-diagonal 3 by 3 mass block in MeV, both Higgs metrics one."""
    k = np.array([ku, kd, ks, kx], dtype=float)
    if not np.all(np.isfinite(k) & (k > 0)):
        raise ValueError("finite positive kinetic factors required")
    return DIRAC / np.sqrt(k[:3, None]) / np.sqrt([kx, 1, 1])


def spectrum(*k, **kwargs):
    return np.linalg.svd(block(*k, **kwargs), compute_uv=False)


def quotient(m):
    return np.sum(m) / np.sum(np.sqrt(m))**2


def second_bound():
    # Project diag(0,C^2,B^2) to the plane perpendicular to the X column.
    u, d, s = QUARK / np.linalg.norm(QUARK)
    trace = C*C*(1-d*d) + B*B*(1-s*s)
    det = C*C * B*B * u*u
    return sqrt((trace + sqrt(trace*trace-4*det))/2)


def main():
    maximum = spectrum()[1]
    cap = second_bound()
    assert maximum <= cap + 1e-10
    print(f"Maximum at the identity {maximum:.12g} MeV, projection bound {cap:.12g} MeV")
    # Repeat all 6^3 * 5 positive diagonal metrics of the old final grid.
    points = []
    for u, d, s, x in product(range(0, 11, 2), range(0, 11, 2),
                               range(0, 11, 2), range(0, 21, 5)):
        k = 10.**np.array([u, d, s, x], dtype=float)
        m = spectrum(*k)
        assert np.all(m > 0) and m[1] <= maximum + 1e-9
        assert quotient(m[[0, 0, 1]]) <= .5 + 1e-14
        points.append(quotient(m))
    print(len(points), "metrics, Q range", min(points), max(points))
    fun = lambda log_x: quotient(spectrum(kx=10.**log_x)) - 2/3
    root = brentq(fun, 9., 10., xtol=1.e-14)
    for t in (0., 9., root, 10., 20.):
        w = block(kx=10.**t)
        m = np.linalg.svd(w, compute_uv=False)
        zero = np.zeros_like(w)
        full = np.block([[zero, w], [w.T, zero]])
        six = np.linalg.svd(full, compute_uv=False)
        assert np.allclose(six, np.repeat(m, 2), rtol=2e-9, atol=1e-10)
        print(f"log10 K_X {t:.10f}, masses {m}, Q {quotient(m):.10f}")
    assert abs(fun(root)) < 1e-12
    # Restoring the symmetric meson block for the separate determinant test.
    c_hol = SCALE**2 * np.cbrt(np.prod(QUARK))
    a = -SCALE**2 * np.outer(QUARK, QUARK) / c_hol
    np.fill_diagonal(a, 0.)
    print("Full determinant block, row norm bound plus Yukawa norm",
          np.linalg.norm(a, np.inf) + B, "MeV")


if __name__ == "__main__":
    main()
