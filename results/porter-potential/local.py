"""Finish the localization proof with outward-rounded interval arithmetic."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import ceil, floor

P = 10**18
UNIT = 10**9
R = 10_000
signed = (-4184622, 57120128, 57120128, 171638524, 357679988, UNIT)
positive = (0, 41757668, 68622244, 171753028, 358610787, UNIT)


def require(ok):
    if not ok:
        raise ArithmeticError("inconclusive enclosure")


class Interval:
    """Endpoints in units of 1/P. All operations are integer except display."""
    def __init__(self, lo, hi=None):
        self.lo = floor(lo*P)
        self.hi = ceil((hi if hi is not None else lo)*P)
        require(self.lo <= self.hi)

    @staticmethod
    def raw(a, b):
        out = Interval(0)
        out.lo, out.hi = a, b
        return out

    def __add__(self, other):
        y = box(other)
        return Interval.raw(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval.raw(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        y = box(other)
        ab = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return Interval.raw(min(ab)//P, -(-max(ab)//P))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        require(y.lo > 0)
        return self * Interval.raw(P**2//y.hi, -(-P**2//y.lo))


def box(a):
    return a if isinstance(a, Interval) else Interval(a)


def local(v, limit, start):
    x = [Interval(Fraction(t-R, UNIT), Fraction(t+R, UNIT)) for t in v[:-1]]
    x.append(Interval(1))
    if start:
        x[0] = Interval(0, Fraction(R, UNIT))
    e = 0
    ev, flexible = {}, {}
    g = [0]*6
    h = [[0]*6 for _ in range(6)]
    for triple in combinations(range(6), 3):
        y = [v[i] for i in triple]
        e += (Fraction(sum(t*t for t in y), sum(y)**2)-Fraction(2, 3))**2
        s = sum(x[i] for i in triple)
        require(s.lo > 0)
        q = sum(x[i]*x[i] for i in triple)/(s*s)
        a = q - Fraction(2, 3)
        ev[triple] = max(0, a.lo, -a.hi)
        # Allow a fresh relative sign at each incidence. If the denominator
        # can vanish, |S| still has an upper bound and Q a lower bound.
        u = sum(x[i]*x[i] for i in triple)
        options = []
        for signs in product((-1, 1), repeat=3):
            t = sum(sign*x[i] for sign, i in zip(signs, triple))
            largest = max(abs(t.lo), abs(t.hi))
            smallest = max(0, t.lo, -t.hi)
            lo = P**2*u.lo//largest**2 - 2*P//3 - 1
            if smallest:
                hi = -(-P**2*u.hi//smallest**2) - 2*P//3
                options.append(max(0, lo, -hi))
            else:
                options.append(max(0, lo))
        flexible[triple] = min(options)
        grad = {i: 2*(x[i]/s-q)/s for i in triple}
        for i in triple:
            g[i] += 2*a*grad[i]
            for j in triple:
                qij = (2*int(i == j)-4*(x[i]+x[j])/s+6*q)/(s*s)
                h[i][j] += 2*(grad[i]*grad[j]+a*qij)
    require(e < Fraction(limit, 10**12))
    print("trial score", float(e))
    if start:
        print("first derivative lower", g[0].lo/P)
        require(g[0].lo > 0)
    # Symmetric elimination. A positive lower bound for each pivot
    # proves strict convexity throughout this convex box.
    for i in range(start, 5):
        d = h[i][i]
        print("pivot lower", d.lo/P)
        require(d.lo > 0)
        for j in range(i+1, 5):
            for k in range(i+1, 5):
                h[j][k] -= h[j][i]*h[i][k]/d
    worst = min(max(ev[tuple(sorted(p[i:i+3]))] for i in range(4))
                for p in permutations(range(6)))
    print("best possible maximum error is at least", worst/P)
    require(1000*worst > (74 if start else 101)*P)
    relaxed = min(max(flexible[tuple(sorted(p[i:i+3]))] for i in range(4))
                  for p in permutations(range(6)))
    print("independent window signs, error at least", relaxed/P)
    require(1000*relaxed > (18 if start else 17)*P)


def score(v, y, start, lower):
    """Use the tangent plane at a rational point, once convexity is proved."""
    g = [Fraction(0)]*6
    e = 0
    for j in range(6):
        require(abs(y[j]-Fraction(v[j], UNIT)) <= Fraction(R, UNIT))
    require(y[5] == 1 and (not start or y[0] == 0))
    for triple in combinations(range(6), 3):
        s = sum(y[j] for j in triple)
        q = sum(y[j]**2 for j in triple)/s**2
        a = q - Fraction(2, 3)
        e += a*a
        for j in triple:
            g[j] += 4*a*(y[j]/s-q)/s
    penalty = Fraction(2*R, UNIT)*sum(abs(b) for b in g[start:5])
    require(lower < (e-penalty)*10**15 <= e*10**15 < lower+1)
    print("minimum between", lower, "and", lower+1, "in units of 1e-15")


if __name__ == "__main__":
    local(signed, 380990737460, 0)
    local(positive, 381916249130, 1)
    score(signed, list(map(Fraction, (
        "-0.004184622206987305", "0.0571201284429139", "0.0571201284429139",
        "0.1716385244238805", "0.3576799875981906", "1"))), 0, 380990737447271)
    score(positive, list(map(Fraction, (
        "0", "0.04175766824323698", "0.06862224366621473", "0.1717530281672729",
        "0.3586107866612098", "1"))), 1, 381916249112978)
