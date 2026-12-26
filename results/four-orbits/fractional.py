"""Finite part of the unbounded intersection test. Python 3 standard library.

The derivation of the finite candidate sets is in README.md. A point has
label 2*x+y where x and y are binary fixed point coordinates. First and
second tori here are tilted, the third has tilt t. Sector indices start at 0.
"""
from functools import lru_cache
from itertools import product
from math import gcd, prod


def primitive(x, y, tilt):
    """Primitive (n,M) on an unoriented rational slope."""
    assert (x, y) != (0, 0)
    g = gcd(x, y)
    if x < 0 or (x == 0 and y < 0):
        g *= -1
    x, y = x//g, y//g
    if tilt and (x-y) % 2:
        x *= 2
        y *= 2
    return x, y


def lines(tilt, bound):
    return {(n, m) for n in range(bound+1) for m in range(-bound, bound+1)
            if (n or m) and primitive(n, m, tilt) == (n, m)}


def diamond(bound):
    return {p for p in lines(1, 2*bound) if abs(p[0])+abs(p[1]) <= 2*bound}


def det(a, b, tilt):
    x = a[0]*b[1]-a[1]*b[0]
    assert x % (1+tilt) == 0
    return x//(1+tilt)


def refl(z):
    return z[0], -z[1]


def last(a, b, tilt):
    """The unique third line with zero orientifold contraction."""
    assert abs(a[0]) != abs(a[1])
    c = primitive(a[0]*b[0]+a[1]*b[1], -a[0]*b[1]-a[1]*b[0], tilt)
    x, y = zip(a, b, c)
    assert prod(u+v for u, v in zip(x, y)) == prod(u-v for u, v in zip(x, y))
    return c


def overlap_choices(z, tilt):
    return (1,) if not tilt or z[0] % 2 else (2, -2)


def self_numerator(r, e, sector):
    p = [a*b for a, b in r]
    active = range(3) if sector == -1 else (sector,)
    return prod(p)+sum(p[i]*e[(i+1) % 3]*e[(i+2) % 3] for i in active)


def half_y(tilt):
    """For sector 0 we may reverse all M to take slope +1 first."""
    for z in sorted(lines(tilt, 4)):
        y = ((1, 1), (1, -1), z)
        if any(abs(self_numerator(y, (1, 1, e), 0)) == 1+tilt
               for e in overlap_choices(z, tilt)):
            yield y


def dots(t):
    return (-1, 1) if t % 2 else (-2, 0, 2)


def compatible(delta, s, goal):
    i, j, k = delta
    if s == -1:
        return any(abs(i*(j*k+x*y)) == 2*goal
                   for x in dots(j) for y in dots(k))
    # A bulk cycle or a half with sector 0 gives even intersections
    # with y. For a different sector only the torus product remains.
    return abs(i*j*k) == goal


def oriented_odd(r, sector, sign):
    n, m = zip(*r)
    f = sign*(1 if sector == -1 else 2)
    return tuple(f*m[i]*n[(i+1) % 3]*n[(i+2) % 3] for i in range(3))+(f*prod(m),)


def candidates(t, y, l, lprime):
    """Admit signs independently in the direct, image and self tests."""
    tilts = (1, 1, t)
    image = tuple(map(refl, y))
    out = set()
    for a in diamond(2*max(l, lprime)):
        u, v = det(a, y[0], 1), det(a, image[0], 1)
        if not (u and v) or 2*l % u or 2*lprime % v:
            continue
        js = diamond(2*max(l, lprime)+4)
        # When a third determinant vanishes, invert the orientifold
        # condition with the known third slope instead of bounding j.
        js.update(last(a, z, 1) for z in (y[2], image[2]))
        for b in js:
            r = (a, b, last(a, b, t))
            ds = tuple(map(det, r, y, tilts))
            rs = tuple(map(det, r, image, tilts))
            for s in (-1, 1, 2):
                if not compatible(ds, s, l) or not compatible(rs, s, lprime):
                    continue
                choices = [overlap_choices(z, tilt) for z, tilt in zip(r, tilts)]
                if any(self_numerator(r, e, s) == 0 for e in product(*choices)):
                    for sign in (-1, 1):
                        out.add((oriented_odd(r, s, sign), r, s, sign))
    return sorted(out)


def fixed(z, tilt):
    """All signed pairs up to an overall sign, in the unscaled basis."""
    n, m = z
    direction = (n % 2)*2 + ((m-tilt*n)//(1+tilt)) % 2
    assert direction
    shift = next(j for j in (1, 2, 3) if j != direction)
    for start, s in product((0, shift), (1, -1)):
        yield ((start, 1), (start ^ direction, s))


def reflect_point(x, tilt):
    return x ^ int(tilt and x >= 2)


@lru_cache(None)
def odd_twists(r, t, i, eta):
    """Odd projected twisted charge in a single sector for a rigid stack.

    Both relative crosscap signs eta are tested. Reversing M on a tilted
    torus relabels the points by R, which commutes with the reflection.
    Reversing the sign on the whole M row cannot affect its sum-zero test.
    """
    j, k = (i+1) % 3, (i+2) % 3
    ts = (1, 1, t)
    n, m = r[i]
    out = set()
    for left, right, sign in product(fixed(r[j], ts[j]), fixed(r[k], ts[k]), (1, -1)):
        e = [0]*32
        for (x, u), (y, v) in product(left, right):
            p = 4*x+y
            q = 4*reflect_point(x, ts[j])+reflect_point(y, ts[k])
            z = u*v*sign
            e[p] += n*z
            e[q] -= n*z*eta
            e[16+p] += m*z
            e[16+q] += m*z*eta
        out.add(tuple(e))
    return out


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def trial(t, y):
    u, d, x = [candidates(t, y, l, r) for l, r in [(3, 4), (1, 1), (4, 3)]]
    yy = oriented_odd(y, 0, 1)
    target = {}
    for c in x:
        target.setdefault(tuple(-r-s for r, s in zip(yy, c[0])), []).append(c)
    number = 0
    for a, b in product(u, d):
        for c in target.get(add(a[0], b[0]), []):
            number += 1
            assert a[2] == b[2] == c[2] == -1
            for i, eta in product((1, 2), (-1, 1)):
                A, B, C = [odd_twists(r[1], t, i, eta) for r in (a, b, c)]
                # C includes both global signs. The half y has no charge here.
                assert not any(add(v, w) in C for v in A for w in B)
    print(t, y[2], len(u), len(d), len(x), number, 0)
    return number


if __name__ == '__main__':
    print("tilt3, y3, u, d, x, bulk triples, twisted survivors")
    counts = [trial(t, y) for t in (0, 1) for y in half_y(t)]
    assert len(counts) == 9 and sum(counts) == 32
