#!/usr/bin/env python3
"""Higgs-source moments of charged mesons, with masses in GeV.
Only the optional --plot mode needs numpy and matplotlib.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction as F
from math import sqrt, isclose
from pathlib import Path

HERE = Path(__file__).resolve().parent
with (HERE.parent / "cancellations/charged.tsv").open() as stream:
    X = {row["name"]: F(row["mass"])**2 for row in csv.DictReader(stream, delimiter="\t")}
P, K, C, S = (X[name] for name in ("pi", "K", "D", "Ds"))
LIGHT = P, K
SPECTRUM = P, K, C, S
# Table 1, Blackstone et al., arXiv:2407.13587v1. Ratios to leading order.
LIGHT_RATIOS = (F("1.07"), F("1.21"))
LIGHT_ERRORS = (F("0.05"), F("0.14"))
# (a m_h, a M_H) from Tables I, X of arXiv:2207.12468v2, set 3,
# and Tables I-III of arXiv:1906.00701v2, set 2. Fixed sea masses.
VALENCE = [
    [("0.433", "0.83388"), ("0.683", "1.11418"), ("0.800", "1.23589")],
    [("0.433", "0.87715"), ("0.500", "0.95446"), ("0.800", "1.27560")],
]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def moments(n):
    assert n in (4, 6)
    d = [X[name] for name in ("e", "mu", "tau")[-n//2:]]
    return 2*sum(d), 2*dot(d, d)


def valence(data):
    (x, y), (x1, y1), (x2, y2) = [(F(a), F(b)) for a, b in data]
    s = (y1-y)/(x1-x)
    curvature = ((y2-y1)/(x2-x1)-s)/(x2-x)
    return x/y*s, x/y*(s-(x1-x)*curvature)


def light(ratios=LIGHT_RATIOS):
    return [F(11, 18)*x*r for x, r in zip(LIGHT, ratios, strict=True)]


def remainder(a, b, masses, slopes):
    return a-sum(slopes), b-dot(masses, slopes)


def vertices(a, b, r, s):
    """Trace triples for the three-block relaxation, at two lower elasticities."""
    assert b < C*a and r >= 0 and s >= 0
    d, ds = r*C, s*S
    if C*d + S*ds > b:
        return []
    return [(u, v, a-u-v) for u, v in
            ((d, ds), ((b-S*ds)/C, ds), (d, (b-C*d)/S))]


def gap(a, b, r, s):
    points = vertices(a, b, r, s)
    if not points:
        return None   # the linear constraints themselves are infeasible
    return b - max(dot(t, t) for t in points)


def critical(a, b):
    """Rational bracket of the largest common lower elasticity allowed."""
    lo, hi = F(0), F(1, 2)
    assert gap(a, b, lo, lo) < 0 < gap(a, b, hi, hi)
    for _ in range(50):
        mid = (lo+hi)/2
        if gap(a, b, mid, mid) > 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


def scenario(which=0, heavy=True, spectator=False):
    """Sensitivity study only. None of these are full physical Higgs slopes."""
    rates = [valence(v)[which] for v in VALENCE]
    if spectator:
        rates[1] += 1-F("1.86966")/F("1.96835")
    if heavy:
        rates = [F(4, 25)+F(21, 25)*r for r in rates]
    return light()+[C*rates[0], S*rates[1]]


def pair(total, first, y, z):
    return [(z*total-first)/(z-y), (first-y*total)/(z-y)]


def nonlinear(a, b, w, y=F(1), z=F("2.56")):
    """Close both traces for K_i(u) = x_i u^(w_i/x_i) and two added modes."""
    x = SPECTRUM
    r, t = remainder(a, b, x, w)
    assert y*r < t < z*r and r > 0
    slopes = w + pair(r, t, y, z)
    curv = [v*(v/m-1) for v, m in zip(w, x, strict=True)]
    q = b-dot(slopes, slopes)
    second = curv + pair(-sum(curv), q-dot(x, curv), y, z)
    all_x = list(x)+[y, z]
    assert sum(slopes) == a and dot(slopes, all_x) == b
    assert sum(second) == 0 and dot(all_x, second) == q

    def solution(u):
        base = [float(m)*u**float(v/m) for m, v in zip(x, w, strict=True)]
        total = float(sum(all_x))+float(a)*(u-1)-sum(base)
        norm = float(dot(all_x, all_x))+float(b)*(u*u-1)-dot(base, base)
        root = sqrt(2*norm-total*total)
        return base+[(total-root)/2, (total+root)/2]

    return all_x, slopes, second, solution


def display(*items):
    print(" ".join(i if isinstance(i, str) else f"{float(i):.10f}" for i in items))


def verify(n, a, b):
    lo, hi = critical(a, b)
    assert F("0.356381") < lo < hi < F("0.356383")
    assert gap(a, b, lo, lo) <= 0 < gap(a, b, hi, hi)
    assert gap(a, b, F("0.36"), F("0.36")) > 0
    assert gap(a, b, F("0.30"), F("0.36")) > F("0.01272")
    assert gap(a, b, F("0.5"), F("0.5")) > F("2.82355")
    assert not vertices(a, b, F(1), F(1))
    # Independent grid inside the simplex and exact reassembly of its traces.
    basis = vertices(a, b, F("0.4"), F("0.4"))
    ceiling = b-gap(a, b, F("0.4"), F("0.4"))
    for j in range(21):
        for k in range(21-j):
            t = [dot(col, (F(j, 20), F(k, 20), F(20-j-k, 20))) for col in zip(*basis)]
            assert sum(t) == a and min(t) >= 0 and C*t[0]+S*t[1] <= b
            assert dot(t, t) <= ceiling
    assert F("0.63667") < (C*a-b)/(C-P) < F("0.63669")
    for ratios in [(1, 1), LIGHT_RATIOS,
                   [u+3*v for u, v in zip(LIGHT_RATIOS, LIGHT_ERRORS, strict=True)]]:
        r, t = remainder(a, b, LIGHT, light(ratios))
        assert 0 < t < r*C
    # Exercise the eigenvalue-curvature identity in a two-level system.
    # lambda_+ - lambda_- = sqrt((S-C)^2 + 4 g^2 (u-1)^2).
    mixing = F("0.72")
    second = 2*mixing**2/(S-C)
    assert dot((C, S), (-second, second)) == 2*mixing**2
    if n == 4:
        raw = [valence(v) for v in VALENCE]
        assert all(F("0.56") < e < F("0.62") for pair0 in raw for e in pair0)
        x, w, c, model = nonlinear(a, b, scenario())
        assert min(w) > 0 and c[-1] > 0 > c[-2]
        for j in range(-50, 51):
            u = 1+j/1000
            values = model(u)
            assert min(values) > 0
            assert isclose(sum(values)-float(sum(x)), float(a)*(u-1), abs_tol=4e-13)
            assert isclose(dot(values, values)-float(dot(x, x)), float(b)*(u*u-1), abs_tol=4e-13)
        h = 0.0002
        for plus, v0, minus, target, bend in zip(model(1+h), model(1), model(1-h), w, c, strict=True):
            assert isclose((plus-minus)/(2*h), float(target), abs_tol=8e-7)
            assert isclose((plus-2*v0+minus)/(h*h), float(bend), abs_tol=5e-6)


def study(n, check):
    a, b = moments(n)
    display(str(n)+" poles in the reference count. A, B", a, b)
    display("minimum light sum", (C*a-b)/(C-P))
    display("elasticity bracket", *critical(a, b))
    display("asymmetric 0.30, 0.36 gap", gap(a, b, F(".3"), F(".36")))
    for k in ("0.36", "0.4", "0.5"):
        diff = gap(a, b, F(k), F(k))
        display("elasticity, ceiling, gap, fraction", F(k), b-diff, diff, diff/b)
    if check:
        verify(n, a, b)
    if n != 4:
        return
    for ratios in [(1, 1), LIGHT_RATIOS,
                   [u+3*v for u, v in zip(LIGHT_RATIOS, LIGHT_ERRORS, strict=True)]]:
        w = light(ratios)
        r, t = remainder(a, b, LIGHT, w)
        display("pi, K, sum, min extra below D, rms mass", *w, sum(w), r-t/C, sqrt(t/r))
        display("forced D, Ds if alone", *pair(r, t, C, S))
    for v in VALENCE:
        display("valence estimates", *valence(v))
    for choice in [(0, False, False), (0, True, False), (1, True, False), (0, True, True)]:
        w = scenario(*choice)
        r, t = remainder(a, b, SPECTRUM, w)
        display(str(choice)+" slopes, R, T, rms", *w, r, t, sqrt(t/r))
    x, w, c, model = nonlinear(a, b, scenario())
    display("matched slopes", *w)
    display("matched curvature", *c)
    display("curvature moment", dot(x, c))
    for u in (0.95, 1., 1.05):
        display("u and masses squared", u, *model(u))


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--plot", action="store_true")
    flags = cli.parse_args()
    for count in (4, 6):
        study(count, flags.check)
    if flags.plot:
        from figure import draw
        draw(float(C), float(S), *map(float, moments(4)),
             [tuple(map(float, valence(data))) for data in VALENCE])
