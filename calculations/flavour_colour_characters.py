"""Electric characters of so(32) and its holomorphic tangent, in units of e/3."""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def characters(junction_thirds):
    charges = [2]*6 + [-1]*9 + [junction_thirds]
    tangent = Counter(x+y for x, y in combinations(charges, 2))
    isotropy = Counter(x-y for x in charges for y in charges)
    adjoint = isotropy + tangent + Counter({-q: n for q, n in tangent.items()})
    return charges, tangent, adjoint


if __name__ == "__main__":
    for junction in (0, -3):
        q, tangent, adjoint = characters(junction)
        trace = Fraction(sum(n*k*k for k, n in adjoint.items()), 9)
        assert sum(tangent.values()) == 120 and sum(adjoint.values()) == 496
        assert trace == Fraction(60*sum(k*k for k in q), 9)
        print(f"Junction charge {Fraction(junction, 3)}, trace(Q_16) = {Fraction(sum(q), 3)}")
        print("Q          multiplicity in 496")
        for k, n in sorted(adjoint.items()):
            print(f"{str(Fraction(k, 3)):>5}      {n:4}")
        print(f"trace_496(Q^2) = {trace}")
