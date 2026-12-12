"""Independent phase tests for K327, K347, K356 and K358."""
import numpy as np
from inverse import A, shape, target
from math import sqrt


def check():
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
