"""Reproduce the weak Higgs region of PhysRes2 #25. OpenAI Codex, 1 Jan 2027.

Three explicit positive masses in SU(3) with zero strong angle. Integrate
out flavour 3 when m1, m2 and the real compensator s are small compared
with m3. Write h = m3 Lambda^6. The leading metric on the remaining
two by two block X is K = 2 tr sqrt(X^dag X) at large squark expectation
values. Yukawa-generated masses and extra soft interactions are excluded.

This is a local calculation. Holding h=1 in the Hessian tests fixes units
of X, since the light mass squares are independent of h in this limit.
A separate UV test uses all three elementary flavours, with fixed m and s
at the reference scale. Neither test assumes the strong-region metric.

Dependencies: NumPy, SymPy. Run python3 -B calculations/amsb_higgs.py.
"""

import math

import numpy as np
import sympy as sp


def certify_root():
    """Prove existence and uniqueness on r >= (x+1)(y+1), in units s=1.

    G = N/sqrt(r D), where the positive denominator is essential.
    P>0 means G at the left endpoint lies below the target.
    T>0 means dG/dr>0 on the entire indicated half-line.
    """
    x, y, z, r = sp.symbols("x y z r", nonnegative=True)
    a, b = x*(x - 1), y*(y - 1)
    left = (x + 1)*(y + 1)
    D = (r + a)*(r + b)
    N = 5*r**2 + 2*(a + b)*r - a*b
    T = D**2 + 2*r*(2*r + a + b)*D - 3*r**2*(a - b)**2
    P = (2*(x + y) + 7)**2*r*D - N**2
    assert sp.expand(2*N.diff(r)*r*D - N*(r*D).diff(r) - T) == 0
    checks = [
        sp.Poly(P.subs(r, left), x, y),
        sp.Poly(T.subs(r, left + z), x, y, z),
    ]
    for p in checks:
        assert min(p.coeffs()) > 0 and p.coeff_monomial(1) > 0
        print("terms, minimum coefficient, constant", len(p.terms()),
              min(p.coeffs()), p.coeff_monomial(1))


def solution(m1, m2, s, h):
    """Return x1, x2 (dimension two), rho (two), z (three)."""
    if min(m1, m2, s, h) <= 0:
        raise ValueError("Positive masses, s and h required")
    a, b = m1*(m1 - s), m2*(m2 - s)

    def slope(r):
        return ((5*r*r + 2*(a + b)*r - a*b)/math.sqrt(r*(r + a)*(r + b))
                - 2*(m1 + m2) - 7*s)

    low = (m1 + s)*(m2 + s)
    high = 2*low
    while slope(high) < 0:
        high *= 2
    for _ in range(80):
        r = (low + high)/2
        if slope(r) < 0:
            low = r
        else:
            high = r
    z = (h*r)**(1/3)
    ratio = (r + b)/(r + a)
    return z/np.sqrt(r)*np.sqrt([ratio, 1/ratio]), r, z


def check_light_block(m1, m2, s, h=1.0):
    """Vary all eight real entries and diagonalize with their kinetic metric."""
    val, r, z = solution(m1, m2, s, h)
    m = np.diag([m1, m2])

    def potential(t):
        M = np.diag(val) + (t[:4] + 1j*t[4:]).reshape(2, 2)
        U, X, Vh = np.linalg.svd(M)
        ads = h/np.linalg.det(M)
        # Singular frames give g^{-1}_{ij} = x_i + x_j for each slot.
        d = Vh @ (m - ads*np.linalg.inv(M)) @ U
        return float(np.sum((X[:, None] + X[None, :])*abs(d)**2)
                     - 2*s*(np.trace(m @ M) + 7*ads).real)

    k1, k2 = m1*(m1 - s), m2*(m2 - s)
    energy = z*(2*math.sqrt((r + k1)*(r + k2)/r) - 2*(m1 + m2) - 7*s)
    np.testing.assert_allclose(potential(np.zeros(8))/2, energy, atol=1e-10)
    step = np.eye(8)*1e-4*min(val)
    gradient = np.array([potential(i) - potential(-i) for i in step])/2/step[0, 0]
    hessian = np.array([
        [(potential(i+j) - potential(i-j) - potential(j-i) + potential(-j-i))
         / (4*step[0, 0]**2) for i in step] for j in step])
    kinetic = 2*np.tile(1/(val[:, None] + val[None, :]).flatten(), 2)
    normalized = hessian/np.sqrt(kinetic[None, :]*kinetic[:, None])
    poles = np.linalg.eigvalsh(normalized)
    assert max(abs(gradient)) < 3e-4 and poles[0] > 0
    x, y = val
    # Common and opposite infinitesimal rotations of the two singular frames.
    even = 2*r + k1 + k2
    odd = ((k2 - k1)*(x - y) + 4*z*(m1 + m2) + 2*s*(m1*y + m2*x))/(x + y)
    off = [1, 2, 5, 6]
    np.testing.assert_allclose(np.linalg.eigvalsh(normalized[np.ix_(off, off)]),
                               sorted([even, even, odd, odd]), rtol=2e-6)
    if m1 != m2:
        assert np.isclose(x, y) == np.isclose(s, m1 + m2)
    print(f"m1={m1:g}, m2={m2:g}, s={s:g}: x1/x2={x/y:.9g}, "
          f"off-diagonal squares {even:.9g} {odd:.9g}, minimum {poles[0]:.9g}")
    return val


def electric():
    """Illustration of the separate UV test with explicit mass parameters.

    Define the inputs in GeV at 2 GeV as a formal one-loop SQCD example.
    L is log(mu/Lambda), with Lambda=0.300 GeV and mu at the Higgs threshold.
    """
    for s, L in [(1., 20.), (50000., 45.)]:
        gamma = 4/(9*L)
        mass = np.array([.00216, .00467, .0934])*(math.log(2/.300)/L)**(4/9)
        c = mass@mass + 3*s**2/(9*L**2) - s*mass.sum()*(1 + gamma)
        print(f"s={s:g} GeV L={L:g}: leading V/(2v^2) = {c:.8g} GeV^2")


if __name__ == "__main__":
    certify_root()
    for source in [.25, 1, 2.4, 3, 4, 10]:
        check_light_block(1, 2, source)
    check_light_block(1, 1, 3)
    vec = check_light_block(2.16, 4.67, 1., 93.4*300.**6)
    print("Formal March trial only, sqrt(x_i)/Lambda", np.sqrt(vec)/300)
    electric()
