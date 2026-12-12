"""Two-band BdG diagonalization and a conditional three-mass test."""
from math import atan2, cos, hypot, pi, sqrt
from itertools import product
import numpy as np
from scipy.optimize import brentq

# MeV. The archived table and the interpretation of the errors are in README.md.
E, M, T = .51099895069, 105.6583755, 1776.93
DE, DM, DT = .00000000016, .0000023, .09


def pattern(angle):
    return np.sort([1+sqrt(2)*cos(angle+2*pi*j/3) for j in range(3)])


def koide(masses):
    return sum(masses)/sum(np.sqrt(masses))**2


def energy(gap, split):
    return 2*abs(gap)**2/(np.hypot(split, 2*abs(gap))+split)


def check_bdg(gap, split, eps):
    h = np.diag([eps, eps+split])
    pair = np.array([[0, gap],[-gap,0]], dtype=complex)
    bdg = np.block([[h,pair],[pair.conj().T,-h.T]])
    ph = np.eye(4)[[2,3,0,1]]
    np.testing.assert_allclose(ph@bdg.conj()@ph, -bdg)
    w, v = np.linalg.eigh(bdg)
    light = energy(gap, split+2*eps)+eps
    heavy = light + split
    np.testing.assert_allclose(w, [-heavy,-light,light,heavy], atol=1e-12)
    z = abs(v[0,2])**2
    if eps == 0:
        np.testing.assert_allclose(z, heavy/(heavy+light))
        np.testing.assert_allclose(abs(v[0,0])**2, 1-z, atol=1e-12)
        np.testing.assert_allclose(light*z/(2*z-1), abs(gap)**2/split)
    return z


def infer(e, mu, theta=2/9):
    roots = pattern(theta)
    r = (roots[1]/roots[0])**2
    split = (mu**2-r*e**2)/(r*e-mu)
    if split <= 0:
        raise ValueError("outside the positive detuning branch")
    amp = sqrt(e*(split+e))/roots[0]
    tau = energy(amp*roots[2], split)
    return np.array([split/1.e6, amp/1.e3, tau])


def fitted_shape(e, mu, tau):
    masses = np.array([e,mu,tau])
    equation = lambda u: koide(masses*(1+u*masses))-2/3
    if equation(0) >= 0:
        return None
    u = brentq(equation, 0, 1., xtol=1.e-20)
    a,b,c = np.sqrt(masses*(1+u*masses))
    return 1/u/1.e6, atan2(sqrt(3)*(b-a), 2*c-b-a)


def main():
    x = pattern(2/9)
    np.testing.assert_allclose(koide(x**2),2/3)
    print("outside positive chamber", koide(pattern(pi/3)**2))
    for angle, split, eps in product([0., .12, 2/9], [1.,5.,12.], [0.,1.]):
        gaps = pattern(angle)
        for i,d in enumerate(gaps):
            check_bdg(d*np.exp(1j*i), split, eps)
        assert koide(energy(gaps, split)) < koide(gaps**2)
    # Exact finite-detuning alternative. At eps=0 all upper levels equal L0.
    L0 = 5.
    energies = x**2/L0
    for gap, light in zip(x, energies):
        split = L0-light
        check_bdg(gap,split,0.)
        np.testing.assert_allclose(energy(gap,split)+split,L0)
    y = infer(E,M)
    print("common detuning [TeV], amplitude [GeV], conditional tau [MeV]", y)
    se = (infer(E+DE,M)-infer(E-DE,M))/2
    sm = (infer(E,M+DM)-infer(E,M-DM))/2
    print("linearized separate-input uncertainty",np.hypot(se,sm))
    print("difference from tau [MeV] and in units of its quoted error",
          y[2]-T, (y[2]-T)/DT)
    split = y[0]*1.e6
    m = energy(x*y[1]*1.e3,split)
    np.testing.assert_allclose(m[:2],[E,M],rtol=2e-14)
    z = (split+m)/(split+2*m)
    print("heavy-hole fractions",1-z)
    np.testing.assert_allclose(koide(m*z/(2*z-1)),2/3)
    for tau in [T-DT,T,T+DT]:
        print("all three as inputs",tau,fitted_shape(E,M,tau))
    edge = (2*(sqrt(E)+sqrt(M))+sqrt(3*(E+M+4*sqrt(E*M))))**2
    print("infinite-detuning endpoint [MeV]",edge)
    print("shift in the direct muon/electron ratio on fixing theta",
          (x[1]/x[0])**2*E/M-1)


if __name__ == "__main__":
    main()
