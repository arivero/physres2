"""Mixing bounds, completion witnesses and the two-sector helicity test.

The squared mass gaps and helicities refer to fixed physical fields.
No likelihood analysis. Requires numpy.
"""
from itertools import combinations
from math import sqrt
import numpy as np
from widths import (CHANNEL, LEPTONS, MASSES, PION_DELTA, transfer, scales,
                    PION_WIDTH, unit_width)


def sector_test(fm=1e-14, fp=1e-5):
    sqF, g = scales(fm, fp)
    F = sqF**2
    D = np.diag([PION_DELTA, MASSES["Ds"]**2-MASSES["mu"]**2])
    E = np.array([[0, 1], [1, 0]])
    D1, D2 = (D-F*g*E)/2, (D+F*g*E)/2
    true, other = (D1+D2)/F, (D2-D1)/F
    ms, U = np.linalg.eigh(MASSES["mu"]**2*np.eye(2)+D1+D2)
    assert np.allclose(ms, [MASSES[h]**2 for h in ("pi", "Ds")])
    assert np.allclose(U, np.eye(2))
    print("True and orthogonal contributions by helicity (-,+), partial widths [GeV]")
    widths = {}
    for i, h in enumerate(("pi", "Ds")):
        for name, H in (("true", true), ("other", other)):
            values = unit_width(h, "mu") * abs(H @ U[:, i])**2
            print(h, name, *values)
            widths[h, name] = values
    assert abs(widths["pi", "true"][0]/PION_WIDTH/fm-1) < 1e-12
    assert abs(widths["pi", "other"][1]/PION_WIDTH/fp-1) < 1e-12
    a, b = transfer("Ds", "mu")
    pol_pi = (fp-fm)/(fp+fm)
    pol_ds = (a*fm-b*fp)/(a*fm+b*fp)
    assert abs((fp/fm)*(a*fm/(b*fp)) - (D[1, 1]/D[0, 0])**2) < 1e-8
    print("Polarizations pi and Ds", pol_pi, pol_ds)
    print("Polarization product, sign threshold", a/b, (a-b)/(a+b))
    print("Orthogonal coupling scale [GeV]", MASSES["mu"]/sqrt(g))
    for ell, lo, hi in (("mu", "pi", "Ds"), ("tau", "K", "D")):
        single = F*g*(MASSES[ell]/MASSES["mu"])**2/2
        diff = MASSES[hi]**2-MASSES[lo]**2
        print(ell, "individual mixing term [GeV^2]", single,
              "permitted residual over one contribution", diff/(2*single))


def helicity_stress():
    # If only the orthogonal fermion acquires a mass, the pure-chirality
    # prediction for P in pi -> mu zeta is sqrt(lambda)/(M^2-m^2-r^2).
    m = MASSES["mu"]
    for p in (0.9, 0.99, 0.999):
        j = sqrt(1-p*p)
        r = (PION_DELTA*j)/(sqrt(m*m+PION_DELTA*j*j)+m)
        h = PION_DELTA-r**2
        assert abs(sqrt(h*h-4*m*m*r*r)/h-p)<1e-12
        print("Polarization", p, "requires orthogonal mass below [MeV]", 1e3*r)
    # Independent Hermitian matrices in a rotated two-state system.
    rng = np.random.default_rng(20261212)
    for _ in range(50):
        theta = rng.uniform(0, np.pi/2)
        c, s = np.cos(theta), np.sin(theta)
        U = np.array([[c, -s], [s, c]])
        X = rng.normal(size=(3, 2, 2))+1j*rng.normal(size=(3, 2, 2))
        amps = (X+X.conj().transpose(0, 2, 1)) @ U
        norms = np.linalg.norm(amps, axis=0)
        lower = abs(c*norms[1, 0]-s*norms[0, 0])
        assert lower <= np.linalg.norm(amps[:, :, 1])+1e-13
    print("Mixed two-state Hermitian bound: pass")


def true_upper(use_channels, ds):
    A = [transfer("B", l)[0] for l in LEPTONS]
    if not use_channels:
        return 1/min(A)
    return sum(c/a for c, a, l in zip(CHANNEL["B"], A, LEPTONS)
               if l != "mu" or not ds)


def tau_upper(use_channels, ds):
    labels = [h for h in CHANNEL if h!="Ds" or not ds]
    r = {h:(CHANNEL[h][2] if use_channels else 1)/transfer(h, "tau")[1]
         for h in labels}
    groups = []
    for left in combinations(labels, 2):
        right = [h for h in labels if h not in left]
        groups.append(min(sum(r[h] for h in side) for side in (left, right)))
    return max(groups), r


def rotation(a, b):
    # The first column is a two-dimensional unit vector.
    den = np.hypot(a, b)
    return np.array([[a, -b], [b, a]])/den


def witness(use_channels, ds):
    """Two orthogonal 3x3 matrices. Column order e, mu, tau."""
    upper, r = tau_upper(use_channels, ds)
    if ds:
        pair = ["K", "D" if use_channels else "Bc"]
        w = np.sqrt([r[h] for h in pair])
        left = np.eye(3)[[1, 2, 0]]
        left[1:, [2, 0]] = rotation(*w)
        right = np.eye(3)[[1, 2, 0]]
        other = "Bc" if use_channels else "D"
        return [(("pi", *pair), left), (("Ds", other, "B"), right)]
    left = np.eye(3)[[1, 2, 0]]
    lhs = "Ds" if use_channels else "D"
    other = "D" if use_channels else "Ds"
    rhs = ("K", other, "Bc")
    weights = np.array([r[h] for h in rhs])
    if not use_channels:
        weights *= np.array([1., .99999, .998])
    tau = np.sqrt(weights/sum(weights))
    mu = np.cross(tau, [0, 0, 1] if use_channels else [1, 0, 0])
    mu /= np.linalg.norm(mu)
    right = np.column_stack((np.cross(mu, tau), mu, tau))
    return [(("pi", lhs, "B"), left), (rhs, right)]


def true_witness(use_channels, ds):
    # Target the charged B row's capacity in the right block.
    if not use_channels:
        return [(("pi", "D", "Bc"), np.eye(3)[[1, 0, 2]]),
                (("Ds", "K", "B"), np.eye(3)[[1, 0, 2]])]
    v = np.sqrt([b/transfer("B", l)[0] if not ds or l!="mu" else 0
                 for l, b in zip(LEPTONS, CHANNEL["B"])])
    v /= np.linalg.norm(v)
    # Start with B coupling to tau. A Householder map rotates just this row
    # onto v and keeps the Ds row pure when v_mu=0.
    z = np.array([0, 0, 1])-v
    H = np.eye(3)-2*np.outer(z, z)/(z@z)
    return [(("pi", "D", "Bc"), np.eye(3)[[1, 0, 2]]),
            (("Ds", "K", "B"), H[[1, 0, 2]])]


def capacity(blocks, use_channels, ds, column):
    bounds = [1.]
    seen = set()
    for labels, U in blocks:
        assert np.allclose(U.T@U, np.eye(3), atol=1e-12, rtol=0)
        for h, row in zip(labels, U):
            assert h not in seen
            seen.add(h)
            if h=="pi" or (ds and h=="Ds"):
                assert abs(row[1])==1
            if h=="pi":
                continue
            coeff = [abs(v)**2*transfer(h, l)[column] for v, l in zip(row, LEPTONS)]
            if use_channels:
                bounds.extend(b/c for c, b in zip(coeff, CHANNEL[h]) if c>0)
            # K -> e,mu and tau -> K have different parents.
            if h=="K":
                if sum(coeff[:2])>0:
                    bounds.append(1/sum(coeff[:2]))
                if coeff[2]>0:
                    bounds.append(1/coeff[2])
            else:
                bounds.append(1/sum(coeff))
    assert seen == set(CHANNEL) | {"pi"}
    return min(bounds)


def main():
    sector_test()
    helicity_stress()
    for ds in (False, True):
        for ch in (False, True):
            fm = true_upper(ch, ds)
            real = capacity(true_witness(ch, ds), ch, ds, 0)
            assert abs(real/fm-1)<1e-10
            upper, _ = tau_upper(ch, ds)
            attained = capacity(witness(ch, ds), ch, ds, 1)
            assert .9999 <= attained/upper <= 1+1e-10
            print("fixed Ds" if ds else "free", "channel" if ch else "total",
                  "f- bound %.12g sqrt(F) %.7g f+ witness %.12g upper %.12g" %
                  (fm, scales(fm, 1)[0], attained, upper))


if __name__ == "__main__":
    main()
