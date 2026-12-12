#!/usr/bin/env python3
"""Cutoff-dependent lower bound after matching the two linear moments.
Exact inputs for the shell polynomial, decimals for the integrated zero.
"""
from argparse import ArgumentParser
from decimal import Decimal as DecimalValue, localcontext
from fractions import Fraction as F
from math import fsum, log, log1p, pi, isclose
from charm import (HERE, K, LIGHT, LIGHT_ERRORS, LIGHT_RATIOS, X, dot, light,
                   moments, nonlinear, remainder, scenario)

V = 246.21967190389205   # GeV, same normalization as ../pole-loops
GEV4_TO_MEV2 = 1.e6/(8*pi*pi*V**2)


def leptons(n):
    return [X[name] for name in ("e", "mu", "tau")[-n//2:]]


def envelope(n, known, fixed):
    """Residual strength placed at its mean squared mass."""
    a, b = moments(n)
    r, t = remainder(a, b, known, fixed)
    assert r > 0 and t > 0
    masses = list(known)+[t/r]+leptons(n)
    weights = list(fixed)+[r]+[-2*d for d in leptons(n)]
    assert sum(weights) == 0 == dot(weights, masses)
    assert len(set(masses)) == len(masses) and min(masses) > 0
    return masses, weights


def numerator(xs, ws):
    """Sum w_i prod_{j != i} (s+x_j), coefficients in ascending order."""
    out = [F(0)]*len(xs)
    for skip, w in enumerate(ws):
        poly = [w]
        for j, x in enumerate(xs):
            if j != skip:
                poly = [x*p+q for p, q in zip(poly+[0], [0]+poly, strict=True)]
        out = [p+q for p, q in zip(out, poly, strict=True)]
    assert out[-2:] == [0, 0]
    return out[:-2]


def response(xs, ws, cutoff=None):
    if cutoff is None:
        return GEV4_TO_MEV2*fsum(float(x*w)*log(float(x)) for x, w in zip(xs, ws, strict=True))
    return -GEV4_TO_MEV2*fsum(float(x*w)*log1p(cutoff**2/float(x))
                              for x, w in zip(xs, ws, strict=True))


def dec(x):
    return DecimalValue(x.numerator)/DecimalValue(x.denominator)


def evaluate(xs, ws, cutoff):
    """Sign of the integrated derivative, with the positive common factor omitted."""
    l = dec(cutoff)**2
    return -sum(dec(x*w)*(1+l/dec(x)).ln() for x, w in zip(xs, ws, strict=True))


def cutoff_root(xs, ws):
    coeffs = numerator(xs, ws)
    signs = "".join("+" if v > 0 else "-" for v in coeffs if v)
    assert signs[0] == "-" and signs[-1] == "+" and signs.count("-+") == 1
    assert signs.count("+-") == 0
    with localcontext() as ctx:
        ctx.prec = 48
        low, high = F(1, 100), F(1)
        assert evaluate(xs, ws, low) < 0 < evaluate(xs, ws, high)
        for _ in range(50):
            mid = (low+high)/2
            if evaluate(xs, ws, mid) < 0:
                low = mid
            else:
                high = mid
        assert evaluate(xs, ws, low) < 0 <= evaluate(xs, ws, high)
    return signs, float((low+high)/2)


def inputs():
    yield "leading", light((1, 1))
    yield "direct", light()
    yield "lower", light([v-3*e for v, e in zip(LIGHT_RATIOS, LIGHT_ERRORS, strict=True)])


def checks(n, xs, ws):
    # Test the polynomial against exact resolvents at three nonzero momenta.
    poly = numerator(xs, ws)
    for s in (F(".001"), F(1), F(12)):
        rational = sum(w/(s+x) for x, w in zip(xs, ws, strict=True))
        for x in xs:
            rational *= s+x
        assert rational == sum(c*s**k for k, c in enumerate(poly))
    # Split the unknown pole preserving both moments.
    loc = xs.index(max(xs[:-(n//2)]))
    x0, w0 = xs[loc], ws[loc]
    more_x = xs[:loc]+[x0/2, 3*x0/2]+xs[loc+1:]
    more_w = ws[:loc]+[w0/2, w0/2]+ws[loc+1:]
    assert sum(more_w) == 0 == dot(more_x, more_w)
    for mu in (0.05, 0.3, 1., 10., None):
        assert response(more_x, more_w, mu) > response(xs, ws, mu)


def study(n, check):
    for name, fixed in inputs():
        for keep in (1, 2):
            xs, ws = envelope(n, LIGHT[-keep:], fixed[-keep:])
            signs, root = cutoff_root(xs, ws)
            print(n, name, keep, signs, "root MeV", round(root*1.e3, 6),
                  "floor at 0.3 GeV, infinity in MeV^2",
                  f"{response(xs, ws, .3):.10f}", f"{response(xs, ws):.10f}")
            if check:
                checks(n, xs, ws)
                assert response(xs, ws, root-1.e-6) < 0 < response(xs, ws, root+1.e-6)
                assert response(xs, ws) > 0
                if name == "direct" and keep == 2:
                    assert 0.13134 < root < 0.13137
                    assert 0.08120 < response(xs, ws) < 0.08122
                    assert response(xs, ws, 0.3) > 0.000265
    # Subtract the tangent of x log x at the tau squared mass.
    tau = X["tau"]
    def excess(m):
        return float(m)*log(float(m/tau))+float(tau-m)
    crit = sum(2*float(m)*excess(m) for m in leptons(n))/excess(K)
    print(n, "sufficient K weight at infinite cutoff", f"{crit:.10f}")
    if n == 4:
        x, w, _, _ = nonlinear(*moments(4), scenario())
        d = leptons(4)
        value = response(x+d, w+[-2*m for m in d])
        print("nonlinear example", f"{value:.10f}", "MeV^2")
        if check:
            assert isclose(value, 0.2983676, abs_tol=0.0000001)


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    ink, sea, clay = "#17374D", "#056977", "#944022"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink,
                         "axes.edgecolor": "#a7bdc1", "xtick.color": ink,
                         "ytick.color": ink})
    fig, ax = plt.subplots(figsize=(7.85, 3.48))
    momentum = np.geomspace(.04, .5, 400)
    ax.axhline(0, color="#91a5a9", linewidth=1)
    for (name, fixed), label, colour, style in zip(
            inputs(), ["Leading chiral", "Direct", "Lower sensitivity case"],
            [ink, sea, clay], ["--", "-", "-."], strict=True):
        xs, ws = envelope(4, LIGHT, fixed)
        _, root = cutoff_root(xs, ws)
        values = [response(xs, ws, k) for k in momentum]
        ax.plot(1e3*momentum, values, label=label, color=colour, lw=2.2, ls=style)
        ax.scatter(1.e3*root, 0, color=colour, zorder=4, s=22)
    ax.set_yscale("symlog", linthresh=.00001, linscale=.65)
    ax.set(xlim=(40, 500), ylim=(-1.5e-5, .0031),
           xlabel="Upper Euclidean momentum  (MeV)",
           ylabel=r"Lower bound  (MeV$^2$)")
    ax.set_yticks([-1.e-5, 0, 1.e-5, 1.e-4, 1.e-3])
    ax.grid(which="major", axis="y", alpha=.28, color="#a6babb")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", frameon=False, fontsize=10)
    fig.tight_layout()
    fig.savefig(HERE/"infrared.png", dpi=215, bbox_inches="tight", pad_inches=.08)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    cli.add_argument("--plot", action="store_true")
    opt = cli.parse_args()
    for n_states in (4, 6):
        study(n_states, opt.check)
    if opt.plot:
        plot()
