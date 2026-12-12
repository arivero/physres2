"""Reproduce the charged-pole comparison in comparison.md. Python 3, stdlib.

The scan includes every pair assignment (not every permutation of the
two masses within a pair). All exclusion decisions use rational enclosures.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import isqrt, sqrt

# PDG 2026 mass_width_2026.txt, central value and maximum error in MeV.
leptons = ("e", "mu", "tau")
mesons = ("pi", "K", "D", "Ds", "B", "Bc")
data = {
    "e": ("0.51099895069", "0.00000000016"),
    "mu": ("105.6583755", "0.0000023"),
    "tau": ("1776.93", "0.09"),
    "pi": ("139.57039", "0.00018"),
    "K": ("493.677", "0.015"),
    "D": ("1869.66", "0.05"),
    "Ds": ("1968.35", "0.07"),
    "B": ("5279.41", "0.07"),
    "Bc": ("6274.47", "0.32"),
}
center = {k: Q(v) for k, (v, s) in data.items()}
radius = {k: 3 * Q(s) for k, (v, s) in data.items()}
fold = (("B", "Bc"), ("pi", "K"), ("D", "Ds"))
positive = (1, 1, 1)
target = Q(2, 3)


def assignments():
    for order in permutations(range(len(mesons))):
        pairs = tuple(zip(order[::2], order[1::2]))
        if all(a < b for a, b in pairs):
            yield tuple((mesons[a], mesons[b]) for a, b in pairs)


def gaps(pairs, side=0):
    """side=-1,+1 gives the exact lower, upper limits on each G."""
    out = []
    for (a, b), f in zip(pairs, leptons):
        low = center[a] - side * radius[a]
        high = center[b] + side * radius[b]
        mass = center[f] - side * radius[f]
        assert high > low > 0 and mass > 0
        out.append((high**2 - low**2) / (2 * mass))
    return out


def root_bound(x, upper=False):
    base = 10**24
    n = isqrt(x.numerator * base**2 // x.denominator)
    return Q(n + int(upper), base)


def enclosure(pairs, signs):
    """Enclose K by bounding numerator and denominator independently."""
    lo, hi = gaps(pairs, -1), gaps(pairs, 1)
    left = sum(root_bound(a) if s == 1 else -root_bound(b, True)
               for a, b, s in zip(lo, hi, signs))
    right = sum(root_bound(b, True) if s == 1 else -root_bound(a)
                for a, b, s in zip(lo, hi, signs))
    assert left <= right
    lower = sum(lo) / max(left**2, right**2)
    if left <= 0 <= right:
        return lower, float("inf")
    return lower, sum(hi) / min(left**2, right**2)


def koide(g, signs=positive):
    return float(sum(g)) / sum(s * sqrt(x) for x, s in zip(g, signs))**2


def completion(a, b):
    return (2 * (sqrt(a) + sqrt(b)) + sqrt(3 * (a + b + 4 * sqrt(a * b))))**2


def mixing(g):
    """Largest possible min_i |sin(2 theta_i)| on the positive branch."""
    a, b, c = sorted(map(float, g))
    ratio = completion(a, b) / c
    factors = [min(1.0, ratio) if x == c else min(1.0, 1 / ratio)
               for x in map(float, g)]
    corrected = [float(x) * f for x, f in zip(g, factors)]
    assert abs(koide(corrected) - float(target)) < 1e-14
    return min(factors), factors


def compare(pairs, signs):
    values = gaps(pairs)
    k = koide(values, signs)
    lo, hi = enclosure(pairs, signs)
    assert float(lo) <= k <= float(hi)
    return (abs(k - float(target)), pairs, signs, k, lo, hi)


def report(row):
    _, pairs, signs, k, lo, hi = row
    print(pairs, signs, "K=%.11f  enclosure [%.11f, %.11f]" %
          (k, float(lo), float(hi)))
    print("G [MeV]", *(float(x) for x in gaps(pairs)))
    if signs == positive:
        print("max min mixing and attaining factors:", mixing(gaps(pairs)))


def scan():
    all_pairs = list(assignments())
    assert len(set(all_pairs)) == len(all_pairs) == 90 and fold in all_pairs
    print("Historical")
    report(compare(fold, positive))
    for label, signs in [("positive", [positive]),
                         ("extra signs", [(1, a, b) for a, b in product((1, -1), repeat=2)
                                          if (a, b) != (1, 1)])]:
        rows = [compare(p, s) for p in all_pairs for s in signs]
        hits = [r for r in rows if r[4] <= target <= r[5]]
        print(label, "tests", len(rows), "box candidates", len(hits))
        report(min(rows))
        print("Smallest guaranteed distance from 2/3",
              float(min(max(lo - target, target - hi, 0) for *_, lo, hi in rows)))
        for row in hits:
            report(row)
    best = max(all_pairs, key=lambda p: mixing(gaps(p))[0])
    print("Best mixing")
    report(compare(best, positive))


if __name__ == "__main__":
    scan()
