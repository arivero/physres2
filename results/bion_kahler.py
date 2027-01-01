"""Quartic of the explicit holonomy potential. No inference of a Kahler metric."""
from math import exp, isclose, pi, prod, sqrt
from scipy.optimize import brentq

N = 3
ALPHA = .3
SCALE = 300.
MASS_FACTOR = prod(m / SCALE for m in (2.16,4.67,93.4,1270.,4180.))**2


def coefficient(alpha, exponent, factor=1.):
    # cos(2 phi)+2 cos(phi) = 3 - 3 phi^2 + 3/4 phi^4 + ...
    g2 = 4*pi*alpha
    quartic = .75*(2*pi)**4 / g2**2
    assert isclose(quartic, 3*pi*pi/(4*alpha**2))
    return -quartic*exp(-exponent/alpha)*factor


def run(label, exponent):
    a = exponent / 2
    func = lambda x: coefficient(x,exponent) + 1/12
    roots = brentq(func,.01,a),brentq(func,a,100)
    for x in roots:
        assert abs(func(x))<1.e-10
    print(label)
    print("C0 M^2 = 1 crossings", roots, "actions", [exponent/x for x in roots])
    print("peak alpha, magnitude", a, -coefficient(a,exponent))
    print("at 0.3, unit and five-mass coefficients", coefficient(ALPHA,exponent),
          coefficient(ALPHA,exponent,MASS_FACTOR))
    print("five-mass maximum", -coefficient(a,exponent,MASS_FACTOR))
    print("one-mass trial at 0.3, required mass MeV",
          SCALE / sqrt(-12*coefficient(ALPHA,exponent)))


if __name__ == "__main__":
    print("March illustrative mass factor", MASS_FACTOR)
    run("March exponent convention", 4*pi/N**2)
    run("Two constituent actions", 4*pi/N)
