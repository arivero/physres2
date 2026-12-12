#!/usr/bin/env python3
"""Endpoint Higgs sources, with scales in GeV. Run with --check for all tests."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import sqrt
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"chiral-pairs"))
from representations import V, LIGHT, EXAMPLE, decompose
from vacuum import YUK, VZ

# Eq. (2.4) inputs from the chiral parent, all at the same M_Z reference point.
M = VZ*YUK/sqrt(2)
A = 2*np.sum(M**2, axis=1)
B = 2*np.sum(M**4, axis=1)
RATIO = B/A**2
DD = tuple(combinations_with_replacement(range(3), 2))


def roots(z):
    return [z[i]+z[j] for i, j in DD]


def mixed(z, q):
    return sum((u+r)**4 for u, r in product(q, z))


def symbolic():
    """No angle sampling. The auxiliary scale c only obeys 3 c^2 = sum z_i^2."""
    x, y, c = sp.symbols("x y c", real=True)
    z = [x, y, -x-y]
    p, e = sum(u*u for u in z), sp.prod(z)
    up = sum(t**4 for t in roots(z))
    assert sp.expand(up-17*p**2/2) == 0
    assert sp.expand(sum(t**8 for t in z)-p**4/8-4*p*e**2) == 0
    for i, j in product((-1, 1), repeat=2):
        down = mixed(z, (i*c, j*c))
        lepton = mixed(z, (-i*c, -j*c))
        residual = sp.expand(4*up-3*(down+lepton))
        assert sp.rem(residual, 3*c*c-p, c) == 0
    z = sp.symbols("a b d")
    linear = roots(z)
    assert sp.expand(sum(t*t for t in linear)-5*sum(t*t for t in z)-sum(z)**2) == 0


def quartic_fractions(b):
    z = np.array([1., -b, b-1])
    g = np.sort(np.array(roots(z))**4)
    return g/g.sum()


def radius(w):
    # The upper rearrangement increases monotonically in the displacement.
    masses = np.repeat(M[0], 2)
    return brentq(lambda r:w@((masses+r)**2)-B[0]/A[0], 0., 50., xtol=1.e-13)


def response_test():
    ratio = RATIO[0]
    scale = .75*(A[1]+A[2])
    print("reference masses", M)
    print("A, B and B/A^2", A, B, RATIO)
    print("universal up trace, fraction, deficit factor", scale, scale/A[0], A[0]/scale)
    print("additive, upper fraction of combined quark target", 3*A[2]/(A[0]+A[1]))
    min_interaction = brentq(lambda t:3/8+t/4+3*t*t/8-ratio, 0., 1.)
    print("minimum two-body fraction for the two trace norms", min_interaction)
    b = brentq(lambda t:np.sum(quartic_fractions(t)**2)-ratio, .5, 1., xtol=1.e-14)
    w = quartic_fractions(b)
    print("charge ratio, sorted fractions", b, w)
    print("largest two", w[-2:].sum(), "moment radius", radius(w))
    print("loose radius", radius(np.array([0., 0., 0., 1/17, 0., 16/17])))
    print("mass-law radius", (M[0, 2]-4*M[0, 1])/5)
    return min_interaction, b, w


# Twice the family generator in the preon basis. Uppercase D,S,B denote R.
CHARGE = dict(u=1, c=-1, d=3, s=1, b=-1, A=-1, D=-1, S=1, B=3, E=-1, J=-11)
ROWS = dict(EXAMPLE, Nc=["dD", "sD", "bD"])


def charge(pair):
    return sum(CHARGE[i] for i in pair)


def anomaly_test():
    assert sum(V[i].dim*f for i, f in CHARGE.items()) == 0
    content = decompose()
    # Check the actual light labels and the flipped complement.
    for rep, labels in ROWS.items():
        valid = {tuple(sorted(v)) for v in content[LIGHT[rep]]}
        assert all(tuple(sorted(t)) in valid for t in labels)
        assert sorted(map(charge, labels)) == [-2, 0, 2]
    all_charges = [(V[i], f) for i, f in CHARGE.items()]
    mesons = [(rep, charge(label)) for rep, labels in content.items() for label in labels]
    light = [(LIGHT[rep], charge(label)) for rep, labels in ROWS.items() for label in labels]
    rest = Counter(mesons)
    rest.subtract(Counter(light))
    assert all(n >= 0 for n in rest.values())
    flips = [(rep.conj(), -f) for (rep, f), n in rest.items() for _ in range(n)]
    assert sum(rep.dim for rep, f in flips) == 430

    def traces(rows):
        out = Counter()
        for rep, f in rows:
            out["F gravity"] += rep.dim*f
            out["F colour"] += f*rep.colour()
            out["F weak"] += f*rep.weak()
            # All Abelian cubic traces containing the family generator.
            for i in range(3):
                for j in range(3-i):
                    out[i,j] += rep.dim*rep.y**i*(rep.b-6*rep.l)**j*f**(3-i-j)
        return {key:v for key, v in out.items() if v}
    assert not traces(all_charges*28+flips)
    assert not traces(mesons+flips) and not traces(light)

    # Unique up coupling prior to lifting. Higgs H_u has F=+2.
    def full(tag):
        return content[LIGHT[tag]]
    pairings = [(a, b) for a, b in product(full("Q"), full("Uc")) if charge(a)+charge(b)+4==0]
    assert pairings == [("AD", "bb")]
    for left, right, h in [("Q", "Uc", 4), ("Q", "Dc", -4),
                           ("L", "Ec", -4), ("L", "Nc", 4)]:
        allowed = [(a, b) for a, b in product(ROWS[left], ROWS[right])
                   if charge(a)+charge(b)+h == 0]
        print("selected", left, right, allowed)
        assert len(allowed) == 1
    assert all(charge(i)+charge(j)==0 for i, j in zip(ROWS["X"], reversed(ROWS["T"]), strict=True))


def checks(t, b, w):
    symbolic()
    anomaly_test()
    assert 3416 < 4*A[0]/(3*(A[1]+A[2])) < 3418
    # Positive one-end contribution plus a positive two-end contribution.
    h = (1-t)/4
    g = np.array(roots([h, 0, 0]))
    g[0] += t
    assert np.isclose(g.sum(), 1.) and np.isclose(g@g, RATIO[0])
    assert np.isclose(t, .33330623)
    assert np.isclose(b, .83082233) and w[-2:].sum() < 16/17
    r = radius(w)
    assert np.isclose(r, 5.26849258)
    assert np.isclose(w@w, RATIO[0])
    x = (np.repeat(M[0], 2)+r)**2
    g = A[0]*w
    assert np.isclose(g@x, B[0]) and np.isclose(g@g, B[0])
    # At the paired point the mass-law minimax bound is attained.
    u, charm, top = M[0]
    rho = (top-4*charm)/5
    masses = (charm+rho)*np.sort(np.array(roots([1, 0, -1]))**2)
    assert np.isclose(max(abs(masses-np.repeat(M[0], 2))), rho) and u < rho
    for i, j in product((-1, 0, 1), repeat=2):
        y = (i+j)**2
        assert F(y*(y-1), 12) == F(i*i*j*j+i*j, 2) == int(i == j and i != 0)
    # A two-end top interaction and an arbitrary common positive soft mass.
    slopes = np.repeat([0., 0., M[0, 2]**2], 2)
    for h in (.2, .8, 1., 1.25, 2.):
        f = slopes*h
        s = f+.3**2
        assert np.isclose((s-f).sum(), 6*.3**2)
        assert np.all(np.sqrt(s)-np.sqrt(f) <= .3+1.e-12)
    print("PASS")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    inputs = response_test()
    if args.check:
        checks(*inputs)
