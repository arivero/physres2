"""Two phase conventions and absolute-normalization tests for Porter K322–326."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "calculations"))
from inverse_koide_ratio import CENTRAL, CORR, ERROR
from inverse_koide_threshold import DOWN, inverse_koide, load_smdr, pion_target

A = 313.850
F = 130.56
SAMPLE = np.array([4.67, 93.4, 4180.])


def phase(x):
    """x is an ascending amplitude triple, with positive branch angles."""
    a, b, c = x
    return np.arctan(np.sqrt(3)*(b-a)/(2*c-b-a))


def shape(m):
    """Order d,s,b. Return direct, inverse, radius, s/d, b/s and inverse K."""
    d, s, b = m
    x = m**.5
    k = (x@x)/sum(x)**2
    return np.array([phase(x), phase(1/x[::-1]), np.sqrt((3*k-1)/2),
                     s/d, b/s, inverse_koide(m)])


def target(angle):
    rho = brentq(lambda r: r**4+4*r*r-1-4*r**3*np.cos(3*angle),
                 np.sqrt(2)-1-1.e-10, 1., xtol=1.e-14)
    x = np.sort(1+2*rho*np.cos(angle+np.arange(3)*2*np.pi/3))
    assert np.min(x) > 0
    z = (1/x)/np.mean(1/x)
    assert np.isclose(np.prod(z), (1-rho*rho)/4, rtol=0, atol=1e-12)
    m = x**2
    out = shape(m)
    np.testing.assert_allclose(out[[0, 2, 5]], [angle, rho, 2/3],
                               rtol=0, atol=1e-12)
    return out, 2*A*np.prod(z)**(2/3)


def changes(y, target_ratios):
    """Log multipliers from observed to target, centered for minimax."""
    sd, bs = target_ratios/shape(y)[3:5]
    shifts = np.log([1/sd, 1., bs])
    shifts -= (np.max(shifts)+np.min(shifts))/2
    np.testing.assert_allclose(shape(np.exp(shifts)*y)[3:5], target_ratios)
    return shifts


def lattice(params):
    return shape(params[2::-1])


def main():
    np.set_printoptions(precision=9)
    print("direct, inverse, radius, s/d, b/s, inverse K")
    print("old mixed inputs", shape(SAMPLE))
    obs = lattice(CENTRAL)
    jac = np.column_stack([lattice(CENTRAL+1e-22j*v).imag/1e-22
                           for v in np.eye(4)])
    cov = jac @ (CORR*np.outer(ERROR, ERROR)) @ jac.T
    sigma = np.sqrt(np.diag(cov))
    print("Table IV", obs)
    print("linearized errors", sigma)
    print("phase correlation", cov[0, 1]/(sigma[0]*sigma[1]))
    for angle in (1/9, np.pi/3-1/9, phase(np.sqrt([.511,105.658,1776.86]))/2):
        out, fp = target(angle)
        print("locked", out, "f_pi", fp)
    sd, bs = pion_target(A, F)
    pion = shape(np.array([1/sd, 1, bs]))
    print("pion target", pion)
    np.testing.assert_allclose(pion[2]**2, 1-4*(F/(2*A))**1.5)
    np.testing.assert_allclose(target(pion[0])[0], pion, atol=2.e-12)
    ratios = target(1/9)[0][3:5]
    sm, _ = load_smdr()
    assert len(sm) == 10
    for scale, row in sm.items():
        y = row[DOWN]
        a = shape(y)
        t = changes(y, ratios)
        eta_s = a[3]/ratios[0]-1
        eta_b = a[4]/ratios[1]*(1+eta_s)-1
        np.testing.assert_allclose(shape(y/[1,1+eta_s,1+eta_b])[3:5], ratios)
        assert a[3] < ratios[0] and a[4] > ratios[1]
        print(f"{scale:.6g} GeV", a, "minimax", np.max(abs(t)),
              "eta_s, eta_b", eta_s, eta_b)


if __name__ == "__main__":
    main()
