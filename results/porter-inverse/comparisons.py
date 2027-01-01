"""Phase tests for K327, K347, K356, K358 and the Nem–Eguchi addendum."""
import numpy as np
from inverse import A, shape, target
from inverse_koide_ratio import required_light_ratio
from math import sqrt


def rotation(i, j, theta, delta=0):
    """Complex plane rotation with zero-based indices, January §§4.2–4.5."""
    v = np.eye(3, dtype=complex)
    v[i, i] = v[j, j] = np.cos(theta)
    v[i, j] = np.sin(theta)*np.exp(-1j*delta)
    v[j, i] = -v[i, j].conjugate()
    return v


def mixing(c):
    """January 2026 prescriptions, including the empirical 3–1 estimate."""
    a, delta = 1/9, np.arccos(c)
    h = np.arcsin(np.tan(2*a)/2)
    w = rotation(1, 2, -a, delta).conj().T @ rotation(1, 2, a, -delta)
    v = rotation(0, 1, -h).conj().T @ w @ rotation(0, 1, h)
    u, top = 2.16, 172570  # MeV, January §4.5.1
    theta = np.arctan2(-sqrt(2*u*top), top-u)
    full = rotation(2, 0, theta, np.pi/4).conj().T @ v
    np.testing.assert_allclose(full.conj().T @ full, np.eye(3), atol=1e-14)
    np.testing.assert_allclose(full[1], v[1], rtol=0, atol=1e-14)
    np.testing.assert_allclose([w[1, 2], v[1, 2], -v[2, 1]],
                               c*np.sin(2*a)*np.array([1, np.cos(h), np.cos(h)]),
                               rtol=0, atol=1e-14)
    return abs(w[1, 2]), abs(full[1, 2]), abs(full[2, 1])


def nem_eguchi():
    # December v13 §3.2.1 calls the January shape M1. M2 fixes r by inversion.
    a = 1/9
    cone = target(a)[0]
    for label, c in [('M1', np.cos(3*np.pi/8)/2), ('M2', 2*cone[2]**2-1)]:
        x = 1+sqrt(2*(1+c))*np.cos(a+2*np.pi*np.arange(1, 4)/3)
        assert 0 < x[0] < x[1] < x[2]
        m = x**2
        out = shape(m)
        k = m.sum()/x.sum()**2
        np.testing.assert_allclose([out[0], k], [a, (2+c)/3], rtol=0, atol=1e-14)
        mix = mixing(c)
        if label == 'M1':
            np.testing.assert_allclose(m*(53.148/3**(2/3))**2,
                                       [4.687, 94.862, 4192.291], rtol=0, atol=5e-4)
            np.testing.assert_allclose(out[-1], 0.6662185539, rtol=0, atol=5e-11)
            np.testing.assert_allclose(mix, [.042171, .041901, .041113],
                                       rtol=0, atol=5e-7)
        else:
            np.testing.assert_allclose(out, cone, rtol=0, atol=1e-11)
        print(label, 'c, direct K, s/d, b/s, inverse K', c, k, *out[3:])
        print(label, 'January rotations |W23|, |Vcb|, |Vts|', *mix)

    # December Eqs. (49), (52)–(55). Use the published transport, no QCD refit.
    z, s, b = .8446244311, 92.90, 4186.
    common = shape(np.array([4.70*z, s*z, b]))
    B = required_light_ratio(common[4])
    np.testing.assert_allclose(shape(np.array([s*z/B, s*z, b]))[-1],
                               2/3, rtol=0, atol=1e-14)
    print('Common-scale H, input inverse K, conditional B, d(2 GeV) [MeV]',
          common[4], common[5], B, s/B)


def check():
    nem_eguchi()
    # Ndiaye v3 Eq. 66 and Table 1. Inverse Koide is our extra test.
    alpha = 1/9
    r = sqrt(3/5)
    x = np.sort(1+2*r*np.cos(alpha+2*np.pi*np.arange(3)/3))
    assert min(x)>0
    m = 4180*(x/x[-1])**2
    assert abs(sum(m)/sum(np.sqrt(m))**2-11/15) < 1e-14
    print("down column", m)
    print("direct phase, inverse phase, radius, s/d, b/s, inverse K")
    print("Ndiaye", shape(m))
    a = np.arccos((r**4+4*r*r-1)/(4*r**3))/3
    print("11/15 plus inverse", target(a))
    # Brilliant, Eqs. 12–13. Solve for b/s using the inverse cone.
    g = 2+sqrt(6)
    t = 3/(2*(1+g)+sqrt(3*(1+4*g+g*g)))
    assert abs(1/g-(sqrt(1.5)-1)) < 1e-15
    s = shape(np.array([1/g**2, 1, 1/t**2]))
    np.testing.assert_allclose(s[-1], 2/3, rtol=0, atol=1e-13)
    np.testing.assert_allclose(target(s[0])[0], s, atol=1e-11)
    print("GST seed plus inverse", s, "implied f_pi", target(s[0])[1])
    # Ndiaye v3 Eq. 74. Positive Hermitian circulant square.
    p = np.roll(np.eye(3), 1, axis=1)
    z = np.exp(2j/9)/np.sqrt(2)
    root = np.eye(3)+z*p+z.conjugate()*p.T
    assert np.min(np.linalg.eigvalsh(root))>0
    w = (root@root.conj().T)[0,1]
    assert abs(w-(2*z+z.conjugate()**2)) < 1.e-14
    print("root phase, square entry phase, half", np.angle(z),
          np.angle(w), np.angle(w)/2)
    # K347. The invariants do not distinguish any of these angles.
    for phase in (.03, 2/9, .24, .45):
        roots = 1+np.sqrt(2)*np.cos(phase+np.arange(3)*2*np.pi/3)
        assert np.isclose(np.sum(roots)**2/3, np.sum((roots-roots.mean())**2))
        print("flavon angle, product, positive-root K", phase,
              np.prod(roots), sum(roots**2)/sum(abs(roots))**2)


if __name__ == "__main__":
    check()
