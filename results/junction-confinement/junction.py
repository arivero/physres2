"""One colour group from a confining colour factor: anomalies, composite charges, soft masses. Checks of README.md.

Run python3 junction.py (standard library and sympy, a few seconds).
Gauge factors: G = SU(3)_d (confining), c = SU(3)_u (colour), L = SU(2) weak, Y = hypercharge. All fields are left-handed chiral superfields.
"""
from fractions import Fraction as Fr
from itertools import combinations, product

import sympy as sp

# (name, G, c, L, Y); 3 and -3 are triplet and antitriplet
UV = [("X", 3, 3, 1, Fr(1, 3)), ("Y", 3, 1, 1, Fr(-1, 3)), ("q1", -3, 1, 2, Fr(-1, 6)), ("q2", -3, 1, 2, Fr(-1, 6)),
      ("u1", 1, -3, 1, Fr(-2, 3)), ("u2", 1, -3, 1, Fr(-2, 3)), ("d2", 1, -3, 1, Fr(1, 3)), ("e2", 1, 1, 1, Fr(1)),
      ("Hu1", 1, 1, 2, Fr(1, 2)), ("Hu2", 1, 1, 2, Fr(1, 2))]
IR = [("Q1", 1, 3, 2, Fr(1, 6)), ("Q2", 1, 3, 2, Fr(1, 6)), ("L1", 1, 1, 2, Fr(-1, 2)), ("L2", 1, 1, 2, Fr(-1, 2)),
      ("d1", 1, -3, 1, Fr(1, 3)), ("e1", 1, 1, 1, Fr(1)), ("h1", 1, 1, 2, Fr(-1, 2)), ("h2", 1, 1, 2, Fr(-1, 2))] + UV[4:]


def anomalies(F):
    s = lambda f: sum(f(*x[1:]) for x in F)
    return {"G^3": s(lambda g, c, l, y: (g // 3 if abs(g) == 3 else 0) * abs(c) * l), "c^3": s(lambda g, c, l, y: (c // 3 if abs(c) == 3 else 0) * abs(g) * l),
            "G^2 Y": s(lambda g, c, l, y: y * abs(c) * l if abs(g) == 3 else 0), "c^2 Y": s(lambda g, c, l, y: y * abs(g) * l if abs(c) == 3 else 0),
            "L^2 Y": s(lambda g, c, l, y: y * abs(g * c) if l == 2 else 0), "Y^3": s(lambda g, c, l, y: y ** 3 * abs(g * c) * l), "grav Y": s(lambda g, c, l, y: y * abs(g * c) * l),
            "doublets": s(lambda g, c, l, y: abs(g * c) if l == 2 else 0)}


a, b = anomalies(UV), anomalies(IR)
assert all(a[k] == 0 == b[k] for k in a if k != "doublets") and a["doublets"] % 2 == 0 == b["doublets"] % 2
print("anomalies vanish above and below the confinement scale; weak doublets", a["doublets"], "and", b["doublets"])

# 't Hooft matching for the flavour group SU(4) x SU(4) x U(1)_B x U(1)_R of SU(3) with four flavours, in fermion charges
N, Nf = 3, 4
R = Fr(1, Nf)                                                                               # R charge of the quarks, (Nf - N)/Nf
uvR3 = 2 * N * Nf * (R - 1) ** 3 + (N * N - 1)
irR3 = Nf ** 2 * (2 * R - 1) ** 3 + 2 * Nf * (N * R - 1) ** 3
uvR, irR = 2 * N * Nf * (R - 1) + N * N - 1, Nf ** 2 * (2 * R - 1) + 2 * Nf * (N * R - 1)
uv4, ir4 = N, Nf - 1                                                                        # SU(4)^3: triplets; mesons minus one antifundamental baryon
uvBB, irBB = 2 * N * Nf * (R - 1), 2 * Nf * N ** 2 * (N * R - 1)
assert (uvR3, uvR, uv4, uvBB) == (irR3, irR, ir4, irBB)
print("'t Hooft anomalies of the four-flavour theory match: R^3, R, SU(4)^3, B^2 R")

# electric charges of the composites
q = [Fr(1, 3)] * 3 + [Fr(-1, 3)]                                                              # X^a and Y
qt = [Fr(1, 3), Fr(-2, 3)] * 2                                                              # two weak doublets
print("mesons:", sorted({(("colour 3" if i < 3 else "singlet"), str(q[i] + x)) for i in range(4) for x in qt}))
print("baryons:", {("anticolour 3" if 3 in c else "singlet"): str(sum(q[i] for i in c)) for c in combinations(range(4), 3)}, "antibaryons:", sorted(str(sum(qt[i] for i in c)) for c in combinations(range(4), 3)))

# antitriplets with the charges of two-ended strings: which sets cancel the photon anomaly of the confining factor?
sol = [n for n in product(range(2), range(2), range(5), range(5)) if 3 * n[0] + 3 * n[1] + n[2] + n[3] == 4 and -n[0] + 3 * n[1] + Fr(n[2], 3) - Fr(2 * n[3], 3) == -Fr(2, 3)]
print("solutions (ubar dbar, u dbar, 0 dbar, dd):", sol)
assert sol == [(0, 0, 2, 2), (1, 0, 1, 0)]

# matter parity: odd triplets of each colour group have to come in even number
odd = {"X", "Y", "u1", "u2", "d2", "e2"}
for grp in (1, 2):
    alone = sum((3 if grp == 2 and x[1] in (3, -3) else 1) * (3 if grp == 1 and x[2] in (3, -3) else 1) * x[3] for x in UV if x[0] in {"X", "Y"} and abs(x[grp]) == 3)
    together = sum((3 if grp == 2 and x[1] in (3, -3) else 1) * (3 if grp == 1 and x[2] in (3, -3) else 1) * x[3] for x in UV if x[0] in odd and abs(x[grp]) == 3)
    print("colour group", ("G_d", "G_u")[grp - 1], ": odd triplets from X and Y alone", alone, "- with u^c, d^c, e^c", together)
    assert together % 2 == 0

# the ordinary product Z = eps X Y has rank at most two for one Y
X = sp.Matrix(3, 3, sp.symbols("x0:9"))
y = sp.symbols("y0:3")
cross = sp.Matrix(3, 3, lambda i, j: sum(sp.LeviCivita(j, i, k) * y[k] for k in range(3)))
assert sp.expand((X * cross).det()) == 0
print("det(eps X Y) = 0 for one Y")

# soft masses of the composites: beta coefficient b = 3N - Nf = 5, s = sum of all elementary squared masses
mq, mt = sp.symbols("m1:5"), sp.symbols("n1:5")
s = sum(mq) + sum(mt)
beta = 3 * N - Nf
M = lambda i, j: mq[i] + mt[j] - s / sp.Integer(beta)
B = lambda i: sum(mq) - mq[i] - 2 * s / sp.Integer(beta)
Bt = lambda j: sum(mt) - mt[j] - 2 * s / sp.Integer(beta)
assert all(sp.expand(M(i, j) + B(i) + Bt(j)) == 0 for i in range(4) for j in range(4))
uni = {x: 1 for x in mq + mt}
print("sum rule m_B^2 + m_M^2 + m_Bt^2 = 0 holds for all pairs; universal mass m^2: mesons", M(0, 0).subs(uni), "baryons", B(0).subs(uni))
total = sp.expand(sum(M(i, j) for i in range(4) for j in range(4)) + sum(B(i) + Bt(i) for i in range(4)))
print("sum over the 24 light fields:", sp.factor(total), "against", sp.factor(3 * s), "of the constituents")

# determinant of one pair (B, M) in the background of the antibaryon doublet, a = squared mass, S = squared momentum
S, aa, p, r = sp.symbols("S a p r")
num = (S + aa + p) * (S + aa + r)
den = (S + aa) ** 2
ratio = sp.series(sp.log(num / den).subs(S, 1 / sp.Symbol("t", positive=True)), sp.Symbol("t", positive=True), 0, 3).removeO()
t = sp.Symbol("t", positive=True)
c1, c2 = sp.expand(ratio).coeff(t, 1), sp.expand(ratio).coeff(t, 2)
print("log ratio at large momentum: 1/S: %s, 1/S^2: %s" % (sp.factor(c1), sp.expand(c2)))
assert sp.expand(c1 - p - r) == 0 and sp.expand(sp.diff(c2, aa) + (p + r)) == 0
assert sp.expand(c2 + aa * (p + r) + (p ** 2 + r ** 2) / 2) == 0

# soft inputs at a finite scale: C_F/b rule, gaugino mass alone, masses of X and Y alone, in units of |m_lambda|^2 or m^2
g2, K, bb, CF = sp.symbols("g2 K b C_F", positive=True)
dg2 = -2 * bb * g2 ** 2                        # d g^2 / dt in units 1/16 pi^2, m_lambda = K g^2, d m_i^2 / dt = -8 C_F g^2 m_lambda^2
assert sp.simplify(-8 * CF * g2 * (K * g2) ** 2 - 2 * CF / bb * sp.diff((K * g2) ** 2, g2) * dg2) == 0
inv = sp.Rational(2) * sp.Rational(4, 3) / beta
gaugino = {x: -inv for x in mq + mt}
strings = {**{x: 1 for x in mq}, **{x: 0 for x in mt}}
print("invariant m_i^2 - %s |m_lambda|^2; gaugino mass alone: mesons %s, baryons %s" % (inv, M(0, 0).subs(gaugino), B(0).subs(gaugino)))
print("masses of X and Y alone: mesons %s, d^c and e^c %s, h %s" % (M(0, 0).subs(strings), B(0).subs(strings), Bt(0).subs(strings)))
assert (inv, M(0, 0).subs(gaugino), B(0).subs(gaugino)) == (sp.Rational(8, 15), -sp.Rational(16, 75), sp.Rational(8, 75))
assert [x.subs(strings) * 5 for x in (M(0, 0), B(0), Bt(0))] == [1, 7, -8]

# constituents (X, Y, qt) of the composites and of the superpotential terms
content = {"Q": (1, 0, 1), "L": (0, 1, 1), "dc": (2, 1, 0), "ec": (3, 0, 0), "h": (0, 0, 3)}
term = lambda *names: tuple(sum(content[n][i] for n in names) for i in range(3))
assert term("h", "dc", "Q") == term("h", "ec", "L") == term("Q", "Q", "Q", "L") == (3, 1, 4)
bx, by, bq = sp.symbols("bx by bq")
number = lambda n: sum(c * v for c, v in zip(content[n], (bx, by, bq)))
usual = {"Q": sp.Rational(1, 3), "L": 0, "dc": -sp.Rational(1, 3), "ec": 0}
assert sp.solve([number(n) - v for n, v in usual.items()], [bx, by, bq]) and not sp.solve([number(n) - v for n, v in usual.items()] + [number("h")], [bx, by, bq])
print("h dc Q, h ec L and Q Q Q L have the constituents X^3 Y qt^4; no baryon number of the constituents leaves h neutral")

# Peccei-Quinn charge: baryon number of the confining factor, extended to the elementary family
PQ = {"X": 1, "Y": 1, "qt": -1, "dc2": 3, "ec2": 3, "uc": 0, "Hu": 0}
charge = lambda n: sum(c * PQ[k] for c, k in zip(content[n], ("X", "Y", "qt")))
assert charge("h") + charge("dc") + charge("Q") == 0 == charge("h") + PQ["dc2"] + charge("Q") == charge("Q") + PQ["uc"] + PQ["Hu"] and charge("h") + PQ["Hu"] != 0
Gd, Gu, weak = 3 * PQ["X"] + PQ["Y"] + 4 * PQ["qt"], 3 * PQ["X"] + PQ["dc2"] + 2 * PQ["uc"], 2 * 3 * PQ["qt"] + 2 * PQ["Hu"]
print("anomalies of this charge with G_d, G_u, SU(2):", Gd, Gu, weak)
assert Gd == 0 and Gu != 0 and weak != 0

# second completion: antitriplets qt (weak doublet), a, b (weak singlets); one composite family, two elementary ones
F2 = {"X": (3, 3, 1, sp.Rational(1, 3), 1), "Y": (3, 1, 1, -sp.Rational(1, 3), 1), "qt": (-3, 1, 2, -sp.Rational(1, 6), 1), "a": (-3, 1, 1, sp.Rational(1, 3), 1),
      "b": (-3, 1, 1, -sp.Rational(2, 3), 1), "tc, Uc": (1, -3, 1, -sp.Rational(2, 3), 2), "Dc": (1, -3, 1, sp.Rational(1, 3), 1), "Ec, S+": (1, 1, 1, 1, 2), "Hu": (1, 1, 2, sp.Rational(1, 2), 1),
      "Q": (1, 3, 2, sp.Rational(1, 6), 2), "uc": (1, -3, 1, -sp.Rational(2, 3), 2), "dc": (1, -3, 1, sp.Rational(1, 3), 2), "L": (1, 1, 2, -sp.Rational(1, 2), 2), "ec": (1, 1, 1, 1, 2)}
dim = lambda v, skip=None: sp.prod([abs(v[k]) for k in range(3) if k != skip])
total2 = lambda g: sum(v[4] * g(v) for v in F2.values())
gauge = [total2(lambda v: sp.sign(v[0]) * (abs(v[0]) == 3) * dim(v, 0)), total2(lambda v: sp.sign(v[1]) * (abs(v[1]) == 3) * dim(v, 1)), total2(lambda v: (abs(v[0]) == 3) * dim(v, 0) * v[3]),
         total2(lambda v: (abs(v[1]) == 3) * dim(v, 1) * v[3]), total2(lambda v: (v[2] == 2) * dim(v, 2) * v[3]), total2(lambda v: dim(v) * v[3] ** 3), total2(lambda v: dim(v) * v[3])]
assert gauge == [0] * 7 and total2(lambda v: (v[2] == 2) * dim(v, 2)) % 2 == 0
made = {"Q3": ("X", "qt"), "L3": ("Y", "qt"), "U": ("X", "a"), "D": ("X", "b"), "N": ("Y", "a"), "E": ("Y", "b"), "bc": ("X", "X", "Y"), "tauc": ("X", "X", "X"), "h": ("qt", "a", "b"), "S0": ("qt", "qt", "a"), "S-": ("qt", "qt", "b")}
u = dict(zip(("X", "Y", "qt", "a", "b"), sp.symbols("u1:6")))
q2 = lambda n: sum(u[c] for c in made[n])
for label, usual2 in (("baryon number", {"Q3": sp.Rational(1, 3), "L3": 0, "bc": -sp.Rational(1, 3), "tauc": 0, "h": 0}), ("lepton number", {"Q3": 0, "L3": 1, "bc": 0, "tauc": -1, "h": 0})):
    s2 = sp.solve([q2(n) - v for n, v in usual2.items()], list(u.values()), dict=True)[0]
    Gd2 = sp.expand((3 * u["X"] + u["Y"] + 2 * u["qt"] + u["a"] + u["b"]).subs(s2))
    Gu2 = sp.expand((3 * u["X"] - q2("U") - q2("D")).subs(s2) - usual2["Q3"])          # partners of U, D and the antiquark tc
    assert Gd2 == 0 == Gu2 and all(sp.expand((q2(x) + q2(y) + q2(z)).subs(s2)) == 0 for x, y, z in (("bc", "Q3", "h"), ("tauc", "L3", "h"), ("bc", "U", "S-"), ("bc", "D", "S0"), ("tauc", "N", "S-"), ("tauc", "E", "S0")))
    print("second completion,", label, "of X, Y, qt:", [str(s2[u[n]]) for n in ("X", "Y", "qt")], " a + b:", sp.expand((u["a"] + u["b"]).subs(s2)), " no anomaly with G_d, G_u")
heavy = {"U", "D", "E"}
assert all({x, y} & heavy for x in ("U", "N") for y in ("D", "E"))                       # one entry of column a and one of column b in every term of det M

# baryon number of G_d in the second completion, broken by a singlet P of charge 3/2
g = {"X": 1, "Y": 1, "qt": -1, "a": -1, "b": -1, "Uc": 0, "tc": 0, "Dc": 0, "Ec": 0, "S+": 3, "Hu": 0, "Q": 0, "L": 0, "uc": 0, "dc": 3, "ec": 3, "P": sp.Rational(3, 2)}
w2 = lambda *names: sum(sum(g[c] for c in made[n]) if n in made else g[n] for n in names)
assert all(w2(*x) == 0 for x in (("h", "bc", "Q3"), ("h", "tauc", "L3"), ("h", "dc", "Q"), ("h", "ec", "L"), ("U", "Uc"), ("D", "Dc"), ("E", "Ec"), ("S-", "S+"), ("tc", "Q3", "Hu"), ("h", "Hu", "P", "P")))
assert w2("h", "Hu") == -3 == w2("S0") and 3 * g["X"] + g["Y"] + 2 * g["qt"] + g["a"] + g["b"] == 0
colour = w2("bc") + 2 * g["dc"]
print("charge of h H_u:", w2("h", "Hu"), " colour anomaly:", colour, " degenerate vacua:", colour / g["P"])
for scale in (1e9, 1e14):
    print("  M = Lambda_d = %.0e GeV, mu = 1 TeV: <P> = %.1e GeV" % (scale, (1e3 * scale) ** .5))
print("  neutrino mass y_t^2 v^2 / M = 0.05 eV for y_t = 0.65: M = %.1e GeV" % (.65 ** 2 * 174 ** 2 / 5e-11))
# the light singlet S0 against h in the soft-mass formula: quartet (qt1, qt2, a, b), one member missing
nq, na, nb = sp.symbols("nq na nb")
four = [nq, nq, na, nb]
bt = lambda j: sum(four) - four[j] - 2 * (sum(mq) + sum(four)) / sp.Integer(beta)
assert sp.expand(bt(3) - bt(0) - (nq - nb)) == 0
print("  m^2(S0) - m^2(h) = m^2(qt) - m^2(b); masses of X and Y alone give S0 %s, h %s" % tuple(bt(j).subs({**{x: 1 for x in mq}, nq: 0, na: 0, nb: 0}) for j in (3, 0)))

# proton decay: lifetime short by 10^14 for coefficient one over the reduced Planck mass and superpartners at 1 TeV, rate ~ 1/(Lambda m)^2
product = 10 ** 7 * 2.4e18 * 1e3
print("Lambda_d m > %.0e GeV^2, superpartners above %.0e GeV for Lambda_d at the reduced Planck mass" % (product, product / 2.4e18))
print("all assertions hold")
