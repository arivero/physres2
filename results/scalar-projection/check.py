"""Exact checks for the two projected scalar sectors. Python 3.10+, no packages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run without -O so that the checks are active")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def add(x, y, scale=1):
    return tuple(a + scale * b for a, b in zip(x, y, strict=True))


def axis(n, i):
    return tuple(int(k == i) for k in range(n))


def dplus(x):
    return (sum(x) % 2 == 0 and 2*x[0] % 1 == 0
            and all(a % 1 == x[0] % 1 for a in x))


def d_roots(n):
    for i, j in combinations(range(n), 2):
        for s, t in product((-1, 1), repeat=2):
            yield tuple(s * (i == k) + t * (j == k) for k in range(n))


def spinors(n):
    for v in product((-1, 1), repeat=n):
        if sum(v) % 4 == 0:
            yield tuple(F(c, 2) for c in v)


def e_roots():
    zero = (0,) * 8
    block = set(d_roots(8)) | set(spinors(8))
    return {r + zero for r in block} | {zero + r for r in block}


q = (2, -1, -1, -1) * 2 + (2, 2, 2, 2, -1, -1, -1, -3)  # 3Q
V0 = (F(1, 4),) * 16
V = add(V0, axis(16, 15), -1)
a = add(axis(16, 0), axis(16, 8), -1)
b = (1,) * 4 + (-1,) * 4 + (0,) * 8
c = F(-1, 16)
A = add(tuple(-t for t in a), b, c)
radius2 = -c - 4*c*c


def lift(x):
    w = dot(b, x)
    return w, -dot(add(a, b), x), add(x, a, w)


def metric(p, r):
    return p[0]*r[1] + p[1]*r[0] + dot(p[2], r[2])


def right(p):
    w, n, z = p
    return n - dot(A, z) - w*(radius2 + dot(A, A)/2)


def grade(x):
    phase = 2*dot(V, x)
    assert phase % 1 == 0
    return int(phase) % 2


def character(weights):
    result = Counter(dot(q, r) for r in weights)
    assert all(t % 1 == 0 and result[-t] == count for t, count in result.items())
    return {int(t): result[t] for t in sorted(result) if t >= 0}


def check_spin():
    assert dot(V, V) == F(3, 2) and dot(V0, V0) == 1
    assert 2*(dot(V, V) - F(1, 2)) == 2
    assert 2*(dot(V0, V0) - F(1, 2)) == 1
    # Four complex transverse planes. The first is external, the last is inert.
    v = (0, F(1, 2), F(-1, 2), 0)
    assert Counter(dot(s, v) % 1 for s in spinors(4)) == {0: 4, F(1, 2): 4}
    # Doubled spinor weights keep the 2^15 element loop integral.
    split = Counter()
    for s in product((-1, 1), repeat=16):
        if sum(s) % 4 == 0:
            old = (sum(s)//4) % 2
            new = ((sum(s) - 4*s[-1])//4) % 2
            split[old, new] += 1
    assert split == {(0, 1): 16512, (1, 0): 16256}
    print("Spinor coset, (old grade, new grade):", dict(split))


def check_lift(odd):
    assert radius2 == F(3, 64) and dot(q, q) == 42 and sum(q) == 0
    for x in (q, add(V, V)):
        assert dplus(x) and dplus(x[:8]) and dplus(x[8:])
        assert lift(x) == (0, 0, x)
    assert lift(V) == (0, 0, V)
    u = (-2, 2, tuple(-2*t for t in a))
    v = (2, -3, add(tuple(2*t for t in a), b, F(1, 2)))
    assert metric(u, u) == metric(v, v) == 0 and metric(u, v) == 1
    assert right(u) + right(v) == -F(1, 4)
    gen = [add(axis(16, i), axis(16, i+1), -1) for i in range(15)]
    gen += [add(axis(16, 14), axis(16, 15)), (F(1, 2),)*16]
    for x in gen:
        p = lift(x)
        assert all(metric(p, lift(y)) == dot(x, y) for y in gen)
        assert metric(p, u) == metric(p, v) == 0
    for p in [u, v] + [lift(x) for x in gen]:
        assert p[0] % 1 == p[1] % 1 == 0
        assert dplus(p[2][:8]) and dplus(p[2][8:])
    for x in gen + list(d_roots(16)):
        for t in (0, 1):
            y = add(x, V, t)
            p = lift(y)
            assert right(p) == 0 and metric(p, p) == dot(y, y)
            assert metric(p, lift(q)) == dot(q, y)
            assert metric(p, lift(V)) == dot(V, y)
            assert p[2] == add(lift(x)[2], V, t)
    uu = add(axis(16, 0), axis(16, 8))
    assert uu in odd and dot(q, uu) == 4
    assert lift(uu) == (1, -1, tuple(2*t for t in axis(16, 0)))
    wind = Counter(lift(r)[0] for r in odd)
    assert wind == {-2: 12, -1: 64, 0: 88, 1: 64, 2: 12}
    assert sum(lift(r)[:2] == (0, 0) for r in odd) == 66
    print("D matter winding:", dict(sorted(wind.items())))


def shifted_minima(n, lattice_shift):
    # All shortest points coincide with a nearest point or one 1-unit change.
    # This holds here because the quarter entries have absolute minimum 1/4
    # and changing the preferred sign costs 1/2 in squared norm.
    for sign in (-1, 1):
        lead = (F(sign, 4),)*n
        for p in [lead] + [add(lead, axis(n, j), -sign) for j in range(n)]:
            if dplus(add(p, lattice_shift, -1)):
                yield p


def check_twisted():
    d = set(shifted_minima(16, V))
    left = set(shifted_minima(8, V[:8]))
    right_block = set(shifted_minima(8, V[8:]))
    assert len(left) == 2 and len(right_block) == 16
    assert {dot(r, r) for r in left} == {F(1, 2)}
    assert {dot(r, r) for r in right_block} == {1}
    e = {r+s for r in left for s in right_block}
    assert len(e) == len(d) == 32
    assert {dot(r, r) for r in e | d} == {F(3, 2)}
    assert all(right(lift(x)) == 0 and metric(lift(x), lift(x)) == F(3, 2) for x in d)
    assert character(d) == {1: 9, 2: 6, 3: 1}
    assert character(e) == {1: 7, 2: 7, 3: 1, 4: 1}
    print("Twisted shortest weights per sign:", character(d), character(e))


def doubled(r):
    assert all(2*x % 1 == 0 for x in r)
    return tuple(int(2*x) for x in r)


def interaction(even, odd):
    # Compute the Cartan part directly. For a normalized root generator X_r,
    # its squared Hilbert-Schmidt norm counts the arrows s -> s+r on odd roots.
    even, odd = {doubled(r) for r in even}, {doubled(r) for r in odd}
    gram = [[F(sum(s[i]*s[j] for s in odd), 4) for j in range(16)] for i in range(16)]
    indices = {}
    bracket = set()
    products = Counter()
    for r, s in product(odd, repeat=2):
        k = add(r, s)
        if k in even:
            bracket.add(k)
        if dot(r, s) == 0:
            products[k] += 1
    assert bracket == even
    for r in even:
        indices[r] = sum(add(r, s) in odd for s in odd)
    arrows = Counter(indices.values())
    strength = sum(dot(row, row) for row in gram)
    strength += sum(index**2 * count for index, count in arrows.items())
    # An independent check of the inclusive strength on each external state.
    partial = Counter()
    for r in odd:
        gr = [dot(row, r) for row in gram]
        cartan = dot(gr, r)/4
        moves = [index for t, index in indices.items() if add(r, t) in odd]
        assert len(moves) + dot(r, r)//4 == 30
        partial[cartan + sum(moves)] += 1
    return arrows, strength, Counter(products.values()), partial


def main():
    check_spin()
    for name, roots in (("D", set(d_roots(16))), ("E", e_roots())):
        odd = {r for r in roots if grade(r)}
        even = roots - odd
        assert len(odd) == len(even) == 240
        assert all(dot(r, r) == 2 for r in roots)
        positive = character(odd)
        trace = sum(dot(q, r)**2 for r in odd)
        arrows, strength, products, partial = interaction(even, odd)
        if name == "D":
            check_lift(odd)
            assert all((dot(r, V0)-dot(r, V)) % 1 == 0 for r in roots)
            assert positive == {1: 60, 2: 36, 4: 24} and trace == 1176
            assert sum(dot(q[:-1], r[:-1])**2 for r in odd) == 942
            assert arrows == {28: 240} and strength == 203520
            assert partial == {848: 240}
            assert products == {2: 10920, 6: 3640}
        else:
            assert sum(any(r[:8]) for r in odd) == 112
            assert positive == {1: 62, 2: 34, 4: 22, 5: 1, 7: 1} and trace == 1248
            assert arrows == {32: 112, 24: 126, 56: 2} and strength == 208896
            assert partial == {960: 128, 768: 112}
            assert products == {2: 14336, 4: 756, 8: 1120, 12: 252}
        assert sum(k*n for k, n in partial.items()) == strength
        print(name, "odd 3Q multiplicities per sign:", positive, "trace:", int(trace))
        print("  Gauge exchange:", int(strength), "partial:", sorted((int(k), v) for k, v in partial.items()))
        print("  Orthogonal odd sums:", sum(products.values()), sorted(products.items()))
    check_twisted()


if __name__ == "__main__":
    main()
