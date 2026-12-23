"""Channels and weights of a light odd charge on the charge-4/3 pairs uu, uc, cc. Checks of README.md.

Run python3 mixed_pole.py (standard library and sympy, about one second). Masses in MeV.
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product

from sympy import Rational, S
from sympy.physics.quantum.cg import CG

charge = {"u": Fr(2, 3), "d": Fr(-1, 3), "c": Fr(2, 3)}
iso = {"u": Fr(1, 2), "d": Fr(-1, 2), "c": Fr(0)}
q = lambda c: sum(charge[f] * n for f, n in c.items())
i3 = lambda c: sum(iso[f] * n for f, n in c.items())
fmt = lambda c: " ".join((f if n > 0 else f + "bar") + ("^%d" % abs(n) if abs(n) > 1 else "") for f, n in sorted(c.items()) if n)

# 1. net flavour of the final fermionic slot: pair minus a neutron or a proton
nucleon = {"neutral member (antineutron)": Counter(u=1, d=2), "charged member (antiproton)": Counter(u=2, d=1)}
for name, pair in (("uu", Counter(u=2)), ("uc", Counter(u=1, c=1)), ("cc", Counter(c=2))):
    for label, N in nucleon.items():
        out = Counter(pair)
        out.subtract(N)
        quarks = sum(abs(n) for n in out.values())
        dq, di = q(out) - q(pair), i3(out) - i3(pair)
        print("%s, %-28s -> %-16s net quarks and antiquarks %d, charge change %s, I3 = %s" % (name, label, fmt(out), quarks, dq, i3(out)))
        assert (dq == 0 and di == Fr(1, 2)) if "neutral" in label else (dq == -1 and di == -Fr(1, 2))
        if name == "uu":
            assert quarks == (3 if "neutral" in label else 1)
        if name == "uc":
            assert quarks == 3
        if name == "cc":
            assert quarks == 5

# 2. one-body strength on two bosonic labels: number of light quarks
for name, occ in (("uu", (2, 0)), ("uc", (1, 1)), ("cc", (0, 2))):
    print("one-body strength of", name, "=", occ[0], "units")

# 3. a light quark cloud (1/2,1/2) under the adjoint charge: shares of the antidiquarks (0,0) and (1,1)
half = Rational(1, 2)


def share(j):
    """sum over final and charge components of the squared Clebsch-Gordan coefficients <1/2 s| 1/2 a; j m>, averaged over s"""
    tot = 0
    for a, m, s in product((-half, half), [S(k) for k in range(-j, j + 1)], (-half, half)):
        if a + m == s:
            tot += CG(half, a, S(j), m, half, s).doit() ** 2
    return tot / 2


print("spin or isospin sums for j = 0 and j = 1:", share(0), share(1))
assert share(0) == 1 and share(1) == 1
# reduced strengths alpha^2 and beta^2 enter with the same factor, so the ratio of the isovector to the isoscalar share is r = beta^2/alpha^2
cg2 = {(a, m, s): CG(half, a, S(1), m, half, s).doit() ** 2 for a, m, s in product((-half, half), (S(-1), S(0), S(1)), (-half, half))}
neutral, charged = cg2[(-half, S(1), half)], cg2[(half, S(0), half)]
print("split of the isovector part between the component with I3 = 0 and the other one:", charged, ":", neutral)
assert (charged, neutral) == (Rational(1, 3), Rational(2, 3))
for r in (Fr(1), Fr(9, 4), Fr(3), Fr(9)):
    print("r = %s: isoscalar share %s, for the charged member alone %s" % (r, 1 / (1 + r), 3 / (3 + r)))
assert 1 / (1 + Fr(9, 4)) == Fr(4, 13)

# 4. masses: heavy-pair relation with measured masses
B = (3 * 5324.7 + 5279.5) / 4
D = (3 * 2008.6 + 1867.2) / 4
Lb, Lc, Sb = 5619.57, 2286.46, (5813.1 + 2 * 5832.5) / 3
print("Lambda_b - B = %.0f, Lambda_c - D = %.0f, Sigma_b - Lambda_b = %.0f" % (Lb - B, Lc - D, Sb - Lb))
assert abs(Lb - B - 306) < 2 and abs(Sb - Lb - 206) < 4
kappa = (2 * 1864.84 * 2010.26 / (1864.84 + 2010.26) * 0.36) ** .5
print("T_cc - Xi_cc = %.0f MeV, binding length %.1f fm" % (3874.8 - 3621.6, 197.327 / kappa))
assert abs(197.327 / kappa - 7.5) < .1
# 5. a charged spectator line: content of the ten triplets, masses that conserve flavour
charge.update(s=Fr(-1, 3), b=Fr(-1, 3))
iso.update(s=Fr(0), b=Fr(0))
clean = lambda c: Counter({f: n for f, n in c.items() if n})
ordinary = []
for f in "udscb":
    for sign in (-1, 1):
        c = clean(Counter({f: 1, "u": 2 * sign + (f == "u"), "d": sign + (f == "d")}))
        assert q(c) == charge[f] + sign
        ordinary += [(f, sign)] if sum(abs(n) for n in c.values()) == 2 else []
        print("%s with the line of charge %+d: charge %s, cloud %s, I3 = %s" % (f, sign, q(c), fmt(c), i3(c)))
assert ordinary == [("u", -1), ("d", -1)]
needed = {(pair, a): tuple(sorted((Counter(pair) + Counter(a)).items())) for pair in ("uu", "uc", "cc") for a in "dsb"}
assert len(set(needed.values())) == 9                                       # one line of definite flavour allows one entry
assert needed["uu", "d"] == (("d", 1), ("u", 2)) and 2 * 105 + 225 + 4 * 15 + 1 == 496

# 6. crossing for a Lorentz spinor without derivatives, flavour tensor antisymmetric in the first two indices
seed, k = 1, {}
for i, j, l in product(range(5), repeat=3):
    if i < j:
        seed = seed * 48271 % 2147483647
        k[i, j, l] = seed % 1000 - 500
        k[j, i, l] = -k[i, j, l]
get = lambda i, j, l: k.get((i, j, l), 0)
T = {(i, j, l): get(l, i, j) + get(l, j, i) for i, j, l in product(range(5), repeat=3)}   # pair ij from the antiquark l
assert all(T[i, j, l] == T[j, i, l] and T[i, j, l] + T[j, l, i] + T[l, i, j] == 0 for i, j, l in T)
assert all(T[a, b, u] == -(T[u, a, b] + T[u, b, a]) for u in (0, 1) for a, b in product((2, 3, 4), repeat=2))
print("crossing: A = -(B + B^T), no part symmetric in the three flavours")
assert 3 / (3 + Fr(1, 9)) == Fr(27, 28) and 1 / (1 + Fr(1, 9)) == Fr(9, 10)
print("all assertions hold")
