"""Finite spectral tests at one endpoint. Python 3, standard library only.

Run python3 horn.py for examples and self-tests. Pass physical squared masses
to criteria(d, plus, minus). Only paired_trace keeps input family labels.
The other tests concern existence of a matrix, without assigning eigenvectors
or following states through crossings. Koide signs are checked separately.

The Horn recursion uses one-based indices as in Fulton, Theorem 1,
https://arxiv.org/pdf/math/9908012#page=5 . Use tol=0 with exact rational
inputs for exact comparisons. The default tolerance is relative to the total
squared mass and can hide violations in very hierarchical spectra.
"""
from functools import lru_cache
from itertools import combinations, product
from math import acos, cos, hypot, isfinite, sin, sqrt


def part(values, positions):
    return sum(values[j-1] for j in positions)


@lru_cache(None)
def horn(n, r):
    """The triples in T_r^n, sorted within each index set."""
    if not 1 <= r < n:
        raise ValueError("require 1 <= r < n")
    subsets = tuple(combinations(range(1, n+1), r))
    lower = [(f, g, h, p*(p+1)//2) for p in range(1, r) for f, g, h in horn(r, p)]
    return tuple((i, j, k) for i, j, k in product(subsets, repeat=3)
                 if sum(i)+sum(j) == sum(k)+r*(r+1)//2 and
                 all(part(i, f)+part(j, g) <= part(k, h)+c for f, g, h, c in lower))


def horn_sum(left, right, total, tol=1e-12):
    """True iff two nonnegative Hermitian spectra admit the indicated sum."""
    a, b, z = (sorted(x, reverse=True) for x in (left, right, total))
    if not len(a) == len(b) == len(z) or not z or min(a+b+z) < 0:
        raise ValueError("nonnegative spectra of equal nonzero length required")
    budget = tol * max(sum(a)+sum(b), sum(z))
    return (abs(sum(a)+sum(b)-sum(z)) <= budget and
            all(part(z, k) <= part(a, i)+part(b, j)+budget
                for r in range(1, len(z)) for i, j, k in horn(len(z), r)))


def criteria(d, plus, minus, tol=1e-12):
    """Classify a proposed set of three nonnegative squared-mass triples."""
    d, plus, minus = map(tuple, (d, plus, minus))
    if not len(d) == len(plus) == len(minus) == 3 or tol < 0 or any(
            x < 0 or not isfinite(x) for x in d+plus+minus):
        raise ValueError("three finite nonnegative triples and tol >= 0 required")
    z, dd = (sorted(v, reverse=True) for v in (plus+minus, d+d))
    h = d+(0, 0, 0)
    eps = tol*max(sum(z), sum(dd))
    trace = abs(sum(z)-sum(dd)) <= eps
    return {
        "global_trace": trace,
        "family_trace": trace and all(sum(dd[:k]) <= sum(z[:k])+eps for k in (2, 4)),
        "bilinear": horn_sum(h, h, z, tol),  # S = [[D, B], [B*, D]], arbitrary B
        "hermitian_branches": horn_sum(plus, minus, [2*x for x in d], tol),
        "paired_trace": trace and all(abs(a+b-2*x) <= eps for x,a,b in zip(d,plus,minus)),
    }


def radius(d, plus, minus):
    """Absolute mass displacement with given labels, and with free matching."""
    def delta(a,b):
        return max(abs(sqrt(x)-sqrt(y)) for x,y in zip(a,b))
    return (max(delta(d, plus), delta(d, minus)),
            delta(sorted(tuple(d)*2), sorted(tuple(plus)+tuple(minus))))


def koide(d, signs=(1, 1, 1), inverse=False):
    """Signed K for direct or inverse masses, given squared masses d."""
    if len(d) != 3 or len(signs) != 3 or any(s not in (-1, 1) for s in signs):
        raise ValueError("three masses and three signs required")
    m = [1/sqrt(x) if inverse else sqrt(x) for x in d]
    return sum(m)/sum(s*sqrt(x) for s,x in zip(signs,m))**2


def shape(x):
    """Positive-root Koide squared masses with heaviest entry one."""
    y = 2*(1+x)+sqrt(3*(1+4*x+x*x))
    return (1, 1/y**4, (x/y)**4)


def scaled(v, t):
    return tuple(t*x for x in v)


def crossing():
    # A and C follow crossed groupings of the parity eigenvalues.
    d = scaled(shape(.98), 1e6)
    a = scaled(shape(.979), 1.1e6)
    lo, hi = .98, 1.
    def residual(x):
        return sum(a[1:])+9e5*sum(shape(x)[1:])-2*sum(d[1:])
    assert residual(lo)>0>residual(hi)
    for _ in range(60):
        x = (lo+hi)/2
        if residual(x)>0:
            lo=x
        else:
            hi=x
    c = scaled(shape((lo+hi)/2), 9e5)
    assert all(abs(koide(v)-2/3)<1e-13 for v in (a,c,d))
    passed = criteria(d,a,c)
    assert passed == dict(global_trace=True, family_trace=True, bilinear=True,
                          hermitian_branches=False, paired_trace=False)
    # Construct D+B and D-B. Leave the heaviest family diagonal. For
    # the light 2x2 subspace take U=diag(p,q), V=R diag(r,s) R^T.
    p,q,r,s = a[1],c[2],a[2],c[1]
    h,k = p-q,r-s
    theta = acos(((2*(d[1]-d[2]))**2-h*h-k*k)/(2*h*k))/2
    gap = hypot(h+k*cos(2*theta), k*sin(2*theta))
    reconstructed = [(p+q+r+s+t*gap)/4 for t in (1,-1)]
    assert max(abs(x-y) for x,y in zip(reconstructed,d[1:]))<1e-9
    # In the eigenbasis of (U+V)/2, B is (U-V)/2.
    b = (p+q-r-s)/4
    diff = (h*h-k*k)/(4*gap)
    off = -h*k*sin(2*theta)/(2*gap)
    for sign, target in [(1,(p,q)),(-1,(r,s))]:
        left = d[1]+sign*(b+diff)
        right = d[2]+sign*(b-diff)
        gap = hypot(left-right,2*off)
        ev = [(left+right+t*gap)/2 for t in (1,-1)]
        assert max(abs(x-y) for x,y in zip(ev,target))<1e-9
    print("Crossed scalar triples, MeV. Maximum shift %.6f MeV." % radius(d,a,c)[0])
    for name,v in zip(("F", "A", "C"), (d,a,c)):
        print(name, *(round(sqrt(x),8) for x in v), "K = %.13f" % koide(v))
    print("B11 = 100000. Light entries B22, B23, B33 in MeV^2:", b+diff,off,b-diff)
    print("Endpoint criteria:", passed)


def tests():
    assert [len(horn(6,r)) for r in range(1,6)] == [21,126,228,126,21]
    for v in [(6,4,0),(8,8,8),(9,4,2),(0,0,0)]:
        assert all(criteria(v, v, v, tol=0).values())
        assert all(criteria(v, scaled(v,2), (0,0,0), tol=0).values())
    assert not any(criteria((3,2,1), (6,3,2), (4,3,1), tol=0).values())
    # All three Koide, family trace feasible but bilinear alone impossible.
    def norm(x,t):
        return scaled(shape(x), t/sum(shape(x)))
    d,a,c = norm(.3,1),norm(.6,1.999),norm(.05,.001)
    assert all(abs(koide(v)-2/3)<1e-13 for v in (d,a,c))
    ct = criteria(d,a,c)
    assert ct["family_trace"] and not ct["bilinear"]
    z = sorted(a+c,reverse=True)
    assert z[0]+sum(z[3:])>2*(d[0]+d[2]) # Horn subset {1,4,5,6}
    print("Family-trace-only example:", ct)
    crossing()
    print("Horn recursion and spectral checks passed.")


if __name__ == "__main__":
    tests()
