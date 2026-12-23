#!/usr/bin/env python3
"""Checks for section 7 of the junction-confinement note: a brane quiver for the second completion (about two seconds).

Stacks: u and d with U(3), w with Sp(1), x and y with U(1). Hypercharge (Q_u+Q_d)/6 + (Q_x+Q_y)/2.
A field is (name, copies, ends). An end is a stack with a sign, '+y+y' is the symmetric string of y."""
from collections import Counter, defaultdict
from fractions import Fraction as F
import itertools as it

N = dict(u=3, d=3, w=2, x=1, y=1); HY = dict(u=F(1, 6), d=F(1, 6), w=F(0), x=F(1, 2), y=F(1, 2)); U1 = "udxy"
FIELDS = [("X", 1, "+u+d"), ("Y", 1, "+d-x"), ("qt", 1, "-d+w"), ("a", 1, "-d+y"), ("b", 1, "-d-y"),
          ("Q", 2, "+u+w"), ("uc", 2, "-u-y"), ("dc", 2, "-u+y"), ("L", 2, "+w-x"), ("ec", 2, "+x+y"),
          ("tc", 1, "-u-y"), ("Uc", 1, "-u-y"), ("Dc", 1, "-u+y"), ("Ec", 1, "+x+y"), ("Sp", 1, "+y+y"), ("Hu", 1, "+w+y"), ("nu", 4, "+x-y")]
YW = dict(X=F(1, 3), Y=F(-1, 3), qt=F(-1, 6), a=F(1, 3), b=F(-2, 3), Q=F(1, 6), uc=F(-2, 3), dc=F(1, 3), L=F(-1, 2), ec=F(1),
          tc=F(-2, 3), Uc=F(-2, 3), Dc=F(1, 3), Ec=F(1), Sp=F(1), Hu=F(1, 2), nu=F(0))
ODD = {"X", "Y", "Q", "uc", "dc", "L", "ec", "tc", "Uc", "Dc", "Ec", "nu"}                    # matter parity of section 5
ENDS = lambda e: [(e[i + 1], 1 if e[i] == "+" else -1) for i in range(0, len(e), 2)]
VEC = {f: tuple(sum(k for t, k in ENDS(e) if t == s) for s in U1) for f, _, e in FIELDS}
CH = {f: Counter({t: k for t, k in ENDS(e)}) for f, _, e in FIELDS}


def conditions(fields, g=HY):
    """tadpole number of the stacks u,d,x,y and the condition for a massless vector with the coefficients g,
    (6), (7), (10), (11) of arXiv:0905.3379"""
    T, M = {}, {}
    for s in U1:
        n = sym = 0; tot = F(0)
        for f, c, e in fields:
            a, b = ENDS(e)
            if a[0] == b[0]: sym += c * (a[0] == s); continue
            for (t, k), (o, l) in ((a, b), (b, a)):
                if t == s: n += c * k * N[o]; tot += c * l * g[o] * N[o]
        T[s] = n + (N[s] + 4) * sym
        M[s] = g[s] * (F(n + 8 * sym, 3) if N[s] == 1 else N[s] * sym) + tot                # I_ss' = #sym + #antisym
    return T, M


def fine(T, M): return T["u"] == T["d"] == 0 and T["x"] % 3 == T["y"] % 3 == 0 and not any(M.values())


def neutral(dmin, dmax, names):
    out = defaultdict(list)
    for d in range(dmin, dmax + 1):
        for m in it.combinations_with_replacement(names, d):
            if not any(sum(VEC[f][i] for f in m) for i in range(4)) and sum(CH[f]["w"] for f in m) % 2 == 0: out[d].append(m)
    return out


def main():
    for f, c, e in FIELDS: assert sum(HY[t] * k for t, k in ENDS(e)) == YW[f], f
    T, M = conditions(FIELDS); assert fine(T, M); print("tadpole numbers", T, "hypercharge conditions", {k: int(v) for k, v in M.items()})
    ok = []
    for k in range(-12, 13):
        g = [x for x in FIELDS if x[0] != "nu"] + ([("nu", k, "+x-y")] if k > 0 else [("nu", -k, "-x+y")] if k < 0 else [])
        if fine(*conditions(g)): ok.append(k)
    print("net number of neutral strings (x,ybar) that satisfies all conditions:", ok); assert ok == [4]
    doublets = sum(c * N[a[0]] * N[b[0]] // 2 for f, c, e in FIELDS for a, b in [ENDS(e)] if "w" in e); assert doublets % 2 == 0

    # anomalies: rows U(1)_s, columns SU(3)_u, SU(3)_d, SU(2)_w
    A = {}
    for i, s in enumerate(U1):
        A[s] = [sum(c * VEC[f][i] * N[o] for f, c, e in FIELDS for (t, k), (o, l) in it.permutations(ENDS(e)) if t == g) for g in "udw"]
    print("mixed anomalies of the U(1) factors with SU(3)_u, SU(3)_d, SU(2):", A)
    assert all(sum(HY[s] * A[s][j] for s in U1) == 0 for j in range(3))
    import sympy as sp
    r = sp.Matrix([A[s] for s in U1]).rank(); print("rank %d, weak doublets %d" % (r, doublets))

    # B-L = Q_u/3 + Q_x: usual values, no anomaly, massless by the same conditions
    BL = dict(u=F(1, 3), d=F(0), w=F(0), x=F(1), y=F(0)); val = lambda g, f: sum(g[s] * VEC[f][i] for i, s in enumerate(U1))
    want = dict(Q=F(1, 3), uc=F(-1, 3), dc=F(-1, 3), tc=F(-1, 3), L=F(-1), ec=F(1), nu=F(1), Hu=F(0)); assert all(val(BL, f) == v for f, v in want.items())
    comp = dict(Q3=("X", "qt"), L3=("Y", "qt"), bc=("X", "X", "Y"), tauc=("X", "X", "X"), h=("qt", "a", "b"), S0=("qt", "qt", "a"), N=("Y", "a"))
    print("B-L of the composites:", {k: str(sum(val(BL, f) for f in v)) for k, v in comp.items()})
    size = {f: c * (N[ENDS(e)[0][0]] * N[ENDS(e)[1][0]] if ENDS(e)[0][0] != ENDS(e)[1][0] else 1) for f, c, e in FIELDS}
    for k in range(4): assert sum(size[f] * val(HY, f) ** (3 - k) * val(BL, f) ** k for f in size) == 0
    assert sum(size[f] * val(HY, f) for f in size) == sum(size[f] * val(BL, f) for f in size) == 0
    assert not any(conditions(FIELDS, BL)[1].values()); print("B-L has no anomaly and satisfies the same conditions as hypercharge")

    # matter parity from the brane charges
    par = [p for p in it.product((0, 1), repeat=4) if all((sum(a * b for a, b in zip(p, VEC[f])) % 2 == 1) == (f in ODD) for f, _, _ in FIELDS)]
    print("matter parity as a parity of", U1, ":", par); assert par == [(1, 0, 1, 0)]

    names = [f for f, _, _ in FIELDS]; W = neutral(2, 4, names); cls = defaultdict(list)
    for f in names: cls[ENDS([e for g, _, e in FIELDS if g == f][0]).__repr__()].append(f)
    rep = {f: v[0] for v in cls.values() for f in v}
    show = lambda L: sorted({"*".join(sorted((rep[f] for f in m), key=names.index)) for m in L})
    print("mass terms:", show(W[2])); print("cubic:", show(W[3])); print("quartic:", show(W[4]))
    assert show(W[2]) == [] and len(show(W[3])) == 6
    q = lambda *fs: tuple(sum(VEC[f][i] for f in fs) for i in range(4))
    print("charges of QQQL %s, uc uc dc ec %s, uc dc dc %s" % (q("Q", "Q", "Q", "L"), q("uc", "uc", "dc", "ec"), q("uc", "dc", "dc")))
    one = {k: q(*v) for k, v in dict(mu=("qt", "a", "b", "Hu"), S_mass=("qt", "qt", "b", "Sp"), Q_dc=("Q", "dc", "qt", "a", "b"), L_ec=("L", "ec", "qt", "a", "b"), linear_S0=("qt", "qt", "a")).items()}
    print("terms with three units of the down-type trace:", one); assert len(set(one.values())) == 1
    print("Majorana mass of nu:", q("nu", "nu"))
    print("all assertions hold")


if __name__ == "__main__":
    main()
