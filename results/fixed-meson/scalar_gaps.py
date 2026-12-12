"""Exact interval tests with only the charged scalar mass differences.

Reuses the PDG inputs, rational square-root bounds and mass ordering in
the companion note. No lepton parameters are used.
"""
from itertools import product
from math import sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "charged-mesons"))
from gaps import assignments, fold, positive, center, radius, root_bound, target
from gaps import koide, mixing


def partition(pairs):
    return tuple(sorted(pairs, key=lambda pair: center[pair[0]]))


def squared_gap(pair, side):
    a, b = pair
    lo = center[a] - side*radius[a]
    hi = center[b] + side*radius[b]
    assert hi > lo > 0
    return hi**2 - lo**2


def check(pairs, signs):
    # First enclose the square root of the squared-mass difference.
    units = [sqrt(squared_gap(p, 0)) for p in pairs]
    lower = [root_bound(squared_gap(p, -1)) for p in pairs]
    upper = [root_bound(squared_gap(p, 1), True) for p in pairs]
    # Enclose the signed sum of fourth roots.
    left = sum(root_bound(x) if s == 1 else -root_bound(y, True)
               for x, y, s in zip(lower, upper, signs))
    right = sum(root_bound(y, True) if s == 1 else -root_bound(x)
                for x, y, s in zip(lower, upper, signs))
    lo = sum(lower) / max(left**2, right**2)
    hi = (sum(upper) / min(left**2, right**2)
          if left*right > 0 else float("inf"))
    k = koide(units, signs)
    assert float(lo) <= k <= float(hi)
    return abs(k-float(target)), pairs, signs, k, lo, hi


def describe(row):
    _, pairs, signs, k, lo, hi = row
    print(pairs, signs, "K %.12f enclosure [%.12f, %.12f]" % (k, lo, hi))
    if signs == positive:
        units = [sqrt(squared_gap(p, 0)) for p in pairs]
        # Correcting Delta by |sin(2 theta)| corrects each unit by
        # sqrt(|sin(2 theta)|). Square the factors from the earlier test.
        best, factors = mixing(units)
        print("Units [MeV]", *units)
        print("max min mixing", best**2, "factors", [x**2 for x in factors])
        print("min max distinguishing response", sqrt(1-best**4))


def scan():
    partitions = sorted({partition(pairs) for pairs in assignments()})
    assert len(partitions) == 15
    signs = [(1, a, b) for a, b in product((1, -1), repeat=2)]
    print("Historical")
    describe(check(fold, positive))
    for group in (signs[:1], signs[1:]):
        rows = [check(p, s) for p in partitions for s in group]
        hits = [r for r in rows if r[4] <= target <= r[5]]
        print("tests, inconclusive boxes:", len(rows), len(hits))
        print("minimum guaranteed distance",
              float(min(max(lo-target, target-hi, 0) for *_, lo, hi in rows)))
        describe(min(rows))
        for row in hits:
            describe(row)
    best = max(partitions, key=lambda p: mixing([sqrt(squared_gap(x, 0))
                                                for x in p])[0])
    print("Best mixing")
    describe(check(best, positive))


if __name__ == "__main__":
    scan()
