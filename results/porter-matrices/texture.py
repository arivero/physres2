"""Read the phase of Fig. S6 #24 from CKM and down singular values.

Numerical illustration using a subset of Table S2 (arXiv:2607.27315v1).
The calculation is an inverse construction, not a 17-observable fit.
"""
import numpy as np
from scipy.optimize import brentq

SM_UP = np.array([7.04e-6, 3.56e-3, .967])
SM_DOWN = np.array([1.54e-5, 3.06e-4, .01630])


def ckm(delta):
    s13 = .003763
    c13 = np.sqrt(1-s13**2)
    s12, s23 = .22517/c13, .04189/c13
    c12, c23 = np.sqrt(1-s12**2), np.sqrt(1-s23**2)
    z = np.exp(1j*delta)
    return np.array([[c12*c13, s12*c13, s13/z],
                     [-s12*c23-c12*s23*s13*z, c12*c23-s12*s23*s13*z, s23*c13],
                     [s12*s23-c12*c23*s13*z, -c12*s23-s12*c23*s13*z, c23*c13]])


def gamma(v):
    return np.angle(-v[0, 0]*v[0, 2].conj()/(v[1, 0]*v[1, 2].conj()))


def sample(angle):
    return ckm(brentq(lambda d: gamma(ckm(d))-np.deg2rad(angle), .1, 3.))


def mass_form(values, v):
    return (v*values**2)@v.conj().T


def graph(v, up, down, show=False):
    # Align q1 with u and diagonalize the compression of H_d to u-perp.
    h = mass_form(down, v)
    w = np.eye(3, dtype=complex)
    w[1:, 1:] = np.linalg.eigh(h[1:, 1:])[1]
    d = w.conj().T@h@w
    u = mass_form(up, w.conj().T)
    np.testing.assert_allclose(d[1, 2], 0, atol=1e-18)
    p = d[0, 1]*u[1, 2]*d[2, 0]
    phi = np.arctan2(abs(p.imag), abs(p.real))
    # Reconstruct the two original zero patterns in the q-row convention.
    b = np.sqrt(u[1, 1].real)
    e = u[2, 1]/b
    c = up[1]*up[2]/b
    yu = np.array([[up[0], 0, 0], [0, 0, b], [0, c, e]])
    r, s = np.sqrt(d.diagonal().real[1:])
    yd = np.array([[np.prod(down)/(r*s), d[0, 1]/r, d[0, 2]/s],
                   [0, r, 0], [0, 0, s]])
    for y, k, spectrum in ((yu, u, up), (yd, d, down)):
        np.testing.assert_allclose(y@y.conj().T, k, atol=3e-14)
        np.testing.assert_allclose(np.linalg.svd(y, compute_uv=False)[::-1],
                                   spectrum, rtol=2e-10)
    if show:
        print("up moduli", np.abs(yu), "down moduli", np.abs(yd), sep="\n")
    return np.rad2deg(phi)


def main():
    v = sample(66.4)
    np.testing.assert_allclose(v@v.conj().T, np.eye(3), atol=1e-14)
    base = graph(v, SM_UP, SM_DOWN, True)
    print("S2 central subset, phase in degrees", base)
    for up in (SM_UP, SM_UP*np.array([1, 1.8, 1.2])):
        v1 = np.exp(1j*np.arange(3))[:, None]*v*np.exp(1j*np.arange(3)**2)
        assert abs(graph(v1, up, SM_DOWN)-base) < 1e-10
    for label, down in [
        ("Table S2", SM_DOWN),
        ("rotated fold ratios", np.array([5.32, 92.275, 4197.])/4197*.0163),
        ("inverse plus 1/9", np.array([1/20.321717409, 1, 44.23807975])*.000306),
        ("pion target", np.array([1/19.75290716, 1, 52.90390763])*.000306)]:
        def phi(g):
            return graph(sample(g), SM_UP, down)
        root = brentq(lambda g: phi(g)-67.5, 55, 80)
        print(label, "loop phase at 66.4", phi(66.4), "gamma at 67.5", root)
        assert abs(phi(root)-67.5) < 1e-8


if __name__ == "__main__":
    main()
