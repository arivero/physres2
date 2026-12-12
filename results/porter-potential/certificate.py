"""Finite proof for Mitchell Porter's all-triples question, Koide post 40.

Standard library only. The proof uses no floating-point comparisons. The
first three roots lie on a rational chart with coefficients in Z[sqrt(2)].
Each chart is covered by dyadic intervals until a strict bound holds.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt

UNIT = 10**18
ROOT = isqrt(2 * UNIT**2)
SCALE = 10**7
# Count unordered triples. The ordered sum is six times as large.
TEST = (1, 42, 69, 172, 359, 1000)
BOUND = Fraction(41, 100)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def energy(xs):
    return sum((Fraction(sum(t*t for t in triple), sum(triple)**2)
                - Fraction(2, 3))**2 for triple in combinations(xs, 3))


# A coefficient is a pair (a,b) standing for a+b sqrt(2). Coefficients
# are in ascending monomial order. Products needed here are just squares.
def lin(*terms):
    return [(sum(w*v[j][0] for w, v in terms),
             sum(w*v[j][1] for w, v in terms)) for j in range(len(terms[0][1]))]


def square(p):
    q = [(0, 0)] * 5
    for i, (a, b) in enumerate(p):
        for j, (c, d) in enumerate(p):
            x, y = q[i+j]
            q[i+j] = x + a*c + 2*b*d, y + a*d + b*c
    return q


def chart(sign, reverse):
    # t = sign*u or sign/u. In the latter case multiply by u^2.
    a = [(2, 2), (0, 0), (6, -6)]
    b = [(2, -1), (0, 6*sign), (6, 3)]
    c = [(2, -1), (0, -6*sign), (6, 3)]
    return [p[::-1] if reverse else p for p in (a, b, c)]


def controls(p):
    # Quartic Bernstein coefficients on [0,1] times 12*UNIT, rounded
    # outwards. A nonnegative basis with unit sum bounds the polynomial.
    lows, highs = [], []
    for k in range(5):
        a, b = lin(*[(comb(k, j)*(12//comb(4, j)), [p[j]])
                     for j in range(k+1)])[0]
        base = a*UNIT + b*ROOT
        lows.append(base + min(b, 0))
        highs.append(base + max(b, 0))
    return lows, highs


def terms(xs):
    # (Q - 2/3)^2 = (F/D)^2.
    for triple in combinations(xs, 3):
        q = lin(*[(1, square(p)) for p in triple])
        s2 = square(lin(*[(1, p) for p in triple]))
        f = lin((3, q), (-2, s2))
        d = lin((3, s2))
        if f == [(0, 0)]*5:
            continue
        lo, hi = controls(f)
        yield lo, hi, controls(d)[1]


def split(row):
    # de Casteljau at 1/2, child controls 16 times the parental scale.
    left, right = [], []
    for k in range(5):
        left.append(row[0] << (4-k))
        right.append(row[-1] << (4-k))
        row = [a+b for a, b in zip(row, row[1:])]
    return left, right[::-1]


def cover(box, depth=0):
    floor = 0
    for lo, hi, den in box:
        upper = max(den)
        require(upper > 0, 'degenerate denominator polynomial')
        distance = max(0, min(lo), -max(hi))
        floor += SCALE * distance**2 // upper**2
    if floor * BOUND.denominator > SCALE * BOUND.numerator:
        return 1, depth
    require(depth < 28, 'increase depth or lower the proposed bound')
    children = [list(zip(*(split(row) for row in term))) for term in box]
    l, ld = cover([v[0] for v in children], depth+1)
    r, rd = cover([v[1] for v in children], depth+1)
    return l+r, max(ld, rd)


def prove():
    trial = energy(TEST)
    require(trial < Fraction(2, 5) < BOUND, 'trial does not separate')
    print('positive trial', float(trial), 'strictly below 2/5')
    total, maximum = 0, 0
    for choices in product('RN', repeat=3):
        n = level = 0
        for sign, reverse in product((-1, 1), (False, True)):
            xs = chart(sign, reverse)
            require(len(list(terms(xs))) == 0, 'chart not on cone')
            for c in choices:
                p, q, r = xs[-3:]
                xs.append(p if c == 'R' else lin((-1, p), (4, q), (4, r)))
                require(len(list(terms(xs[-3:]))) == 0, 'broken chain')
            leaves, depth = cover(list(terms(xs)))
            n += leaves
            level = max(level, depth)
        print(''.join(choices), n, 'leaves, depth', level)
        total += n
        maximum = max(maximum, level)
    print(total, 'leaves, max depth', maximum, 'strictly above', BOUND)


if __name__ == '__main__':
    prove()
