"""Reproduce the two-leg normalization and electron vacuum-polarization tests.

The reference scale Z0 has dimensions of mass. Wave is a dimensionless
metric factor for each chiral field. All mass inputs are in MeV.
"""
from math import isclose, log, log1p, pi, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq

QUARK = {"u": 2.16, "d": 4.67, "s": 93.4}
PAIRS = ("ud", "us", "ds")
LAMBDA = 300.
M_UV = 2.4e21
Z0 = 1.
C_HOL = LAMBDA**2 * (QUARK["u"]*QUARK["d"]*QUARK["s"])**(1/3)
ELECTRON = 0.51099895
MUON = 105.6583755
ALPHA = 1/137.035999
BUDGET = 2.8e-13


def mass(pair, z=Z0, wave=(1., 1.)):
    i, j = pair
    return z*z * QUARK[i]*QUARK[j] / C_HOL / sqrt(wave[0]*wave[1])


def exponent(tree, target):
    return log(target/tree) / (2*log(M_UV/LAMBDA))


def vp_kernel(ratio):
    """Coefficient of (alpha/pi)^2 for one extra unit-charge Dirac field."""
    def outer(x):
        a = (x/ratio)**2 / (1-x)
        def inner(z):
            t = z*(1-z)
            return t*log1p(t*a)
        return 2*(1-x)*quad(inner, 0, 1, epsabs=1e-19, epsrel=1e-10)[0]
    return quad(outer, 0, 1, epsabs=1e-17, epsrel=1e-9, limit=200)[0]


def anomaly(m):
    return (ALPHA/pi)**2 * vp_kernel(m/ELECTRON)


def main():
    assert isclose(vp_kernel(1.), 119/36 - pi**2/3, rel_tol=1e-9)
    assert isclose(vp_kernel(1000.), 1/(45*1000**2), rel_tol=2e-5)
    for pair in PAIRS:
        a, b = mass(pair), mass(pair, LAMBDA)
        assert isclose(b/a, 90000)
        print(pair, "MeV at 1, 300:", a, b)
        if pair != "ds":
            for m in (a, b):
                da = anomaly(m)
                print("   delta a_e", da, "in units of budget", da/BUDGET)
    for pair, target in zip(PAIRS, [ELECTRON, MUON]):
        gamma = exponent(mass(pair), target)
        wave = (LAMBDA/M_UV)**(2*gamma)
        assert isclose(mass(pair, wave=(wave, wave)), target)
        print(pair, "gamma to lepton", gamma, "to 100 GeV", exponent(mass(pair), 1e5))
    assert isclose(mass("us")/mass("ud"), 20)
    for ratio in (None, 20., 1.):
        def f(m):
            return anomaly(m) + (0 if ratio is None else anomaly(ratio*m)) - BUDGET
        print("us/ud", ratio, "lower ud threshold (MeV)", brentq(f, 30, 2000))


if __name__ == "__main__":
    main()
