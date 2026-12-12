"""Two angle constraints for one common family frame. No fitting algorithm."""
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"porter-matrices"))
from texture import sample, SM_UP, SM_DOWN


def normalized(values):
    return values**2 / (values @ values)


def goal(angle):
    roots = np.sort(1+np.sqrt(2)*np.cos(angle+np.arange(3)*2*np.pi/3))
    assert min(roots) > 0
    return roots**4/sum(roots**4)


def koide(masses):
    return sum(masses)/sum(np.sqrt(masses))**2


def phases(target, base, z):
    c = (target-base.real)/(2*abs(z))
    assert abs(base.imag) < 1e-14 and -1 < c < 1
    return [np.exp(1j*(sign*np.arccos(c)-np.angle(z))) for sign in (-1, 1)]


def solve(v, p, q, a, b):
    # p, q are normalized up and down squared singular values.
    # a, b specify their desired diagonals in the same family basis.
    f = (b[0]-q[0])/(q[1]-q[0])
    c = q[0]*f + q[1]*(1-f)
    t = (b[1]-c)/(q[2]-c)
    assert 0 < f < 1 and 0 < t < 1
    s, h = np.sqrt([f, t])
    r, g = np.sqrt([1-f, 1-t])
    rot = np.array([[r,s,0],[-g*s,g*r,h],[h*s,-h*r,g]])
    m = v.conj().T@np.diag(p)@v
    for z in phases(a[0], r*r*m[0,0]+s*s*m[1,1], r*s*m[1,0]):
        x = np.array([-g*s, g*r*z, 0])
        y = np.array([0, 0, h])
        for w in phases(a[1], x@m@x.conj()+y@m@y, y@m@x.conj()):
            d = rot@np.diag([1,z,w])
            u = d@v.conj().T
            for k, spec, requested in [(d, q, b), (u, p, a)]:
                np.testing.assert_allclose(k@k.conj().T, np.eye(3), atol=1e-13)
                value = abs(k)**2@spec
                np.testing.assert_allclose(value, requested, rtol=0, atol=1e-14)
                assert abs(koide(np.sqrt(value))-2/3) < 1e-13
            np.testing.assert_allclose(u.conj().T@d, v, rtol=0, atol=1e-13)
            yield z, w, d, u


def lower(v, q, b):
    f = (b[0]-q[0])/(q[1]-q[0])
    ratio = (q[2]-q[0])/(q[1]-q[0])
    assert 0 <= f <= 1
    bound = np.sqrt(1-f)*abs(v[:,0])-np.sqrt(f*(abs(v[:,1])**2+abs(v[:,2])**2/ratio))
    assert min(bound[:2]) > 0
    return f, ratio, bound, bound[0]*bound[1]


def main():
    v = sample(66.4)
    p, q = map(normalized, [SM_UP, SM_DOWN])
    a, b = map(goal, [2/27, 4/27])
    f, ratio, bound, cut = lower(v, q, b)
    print("down budget", f, "heavy penalty", ratio)
    print("row lower bounds", bound, "uc bound", cut)
    rows = list(solve(v, p, q, a, b))
    assert len(rows) == 4 and cut > .09712
    print("common |D|", abs(rows[0][2]), sep="\n")
    for z, w, d, u in rows:
        ds = abs(d[0,0]*d[0,1])
        uc = abs(u[0,0]*u[0,1])
        assert uc >= cut
        print("phases", np.angle(z), np.angle(w), "|ds|", ds, "|uc|", uc)
    # Current projectors do not determine coherent sums without phases.
    r = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    d = np.diag([1, 1j])
    for column in np.eye(2):
        np.testing.assert_allclose(r@np.diag(column)@r.T,
                                   r@d@np.diag(column)@d.conj().T@r.T)
    np.testing.assert_allclose(abs(r@[1,2]), [3/np.sqrt(2), 1/np.sqrt(2)])
    np.testing.assert_allclose(abs(r@d@[1,2]), [np.sqrt(2.5)]*2)
    # If only a coherent right vector is measured, its simultaneous change
    # compensates the rephasing exactly.
    np.testing.assert_allclose(r@d@np.diag([1,2])@d.conj().T, r@np.diag([1,2]))


if __name__ == "__main__":
    main()
