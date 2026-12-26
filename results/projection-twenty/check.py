"""Exact checks for the colour-locking example. Python 3 standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

# An integer column carries three times the electric charge.
q = (2, 2, -1, -1, -1)
labels = list(product(range(5), range(3))) + [(5, 0)]
charges = [(*q, -3)[i] for i, _ in labels]


def exchange(pair):
    (i, a), (j, b) = pair
    assert j != 5
    p = ((i, b), (j, a))
    return (p, 1) if p[0] < p[1] else (p[::-1], -1)


def projectors():
    # Flatten the normalized 120 wedge basis. Colour permutation exchanges
    # the colour labels while leaving the flavour labels in place.
    traces = [Counter() for _ in range(3)]
    for p in combinations(labels, 2):
        (i, a), (j, b) = p
        w = (*q, -3)[i]+(*q, -3)[j]
        if j == 5:
            traces[2][w] += 1
            continue
        r, sign = exchange(p)
        assert exchange(r) == (p, sign)
        diag = sign if p == r else 0
        traces[0][w] += F(1-diag, 2)
        traces[1][w] += F(1+diag, 2)
    assert traces == [Counter({4: 9, 1: 18, -2: 18}),
                      Counter({4: 6, 1: 36, -2: 18}),
                      Counter({-1: 6, -4: 9})]
    assert [sum(t.values()) for t in traces] == [45, 60, 15]
    mesons = Counter(x-y for x, y in product(q, repeat=2))
    mesons[0] -= 1
    assert mesons == Counter({3: 6, 0: 12, -3: 6})
    return traces, mesons


def masses():
    assert sum(charges) == 0
    qnorm = 2*sum(F(z, 3)**2 for z in charges)
    assert qnorm == F(28, 3)
    # Twice the trace of the embedded colour diag(1/2,-1/2,0)^2.
    cnorm = 2*5*(F(1, 4)+F(1, 4))
    assert cnorm == 5
    # Independent variables are squared gauge couplings and 2v^2.
    for a, b, e, scale in product([F(1, 11), F(3, 5), F(4, 17)], repeat=4):
        x0 = scale*a
        ratios = []
        for g, index in [(b, cnorm), (e, qnorm)]:
            # Gram of the two mass columns, check determinant and trace.
            diagonal = (scale*a, scale*index*g)
            assert diagonal[0]*diagonal[1] == scale**2*index*a*g
            squared_mass = sum(diagonal)
            squared_coupling = 1/(index/a+1/g)
            ratios.append((1-x0/squared_mass)/(index*squared_coupling))
        assert ratios == [1/a, 1/a]
    # Count chirals before eating, then subtract vectors and massive pairs.
    initial = 2*256 + 256 + 24 + 4*120 + 2*(60+15)
    assert initial - 256 - 2*256 - 2*120 - 4*(60+15) == 114
    # One-loop matter and vector terms. The singlet charges are in units
    # where the untwisted 16 has charge one.
    assert 2+2*3-8 == 0
    assert (2-8) % 3 == 0 and (2+8) % 3 != 0
    assert 3*16-16-16-4*7 == -12
    assert 3*3-16*5-2*10*F(5, 2)-2*5*F(1, 2) == -126
    assert 3*3-2*15*F(1, 2) == -6


if __name__ == "__main__":
    sectors, mesons = projectors()
    masses()
    for title, c in zip(["Antitriplets", "Sextets", "Junctions", "Mesons"],
                        sectors + [mesons]):
        print(title, "by 3Q", {k: int(v) for k, v in sorted(c.items())})
    print("114 light chiral components before soft breaking")
    print("81 gauge examples and one-loop index counts passed")
