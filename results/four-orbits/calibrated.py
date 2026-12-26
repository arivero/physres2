"""Rectangular argument and integral witness for the five-stack quiver."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import gcd, prod
from collections import Counter

from fractional import fixed, refl

H, V, B = (1, 0), (0, 1), (0, -1)
horizontal, vertical, diagonal = (1, 0, 1, 0), (1, 1, 0, 0), (1, 0, 0, 1)
weak = ((H,)*3, (horizontal,)*3, (1, 1, 1))


def supports(r):
    for entries in fixed(r, 0):
        points = [0]*4
        for i, t in entries:
            points[i] = t
        yield tuple(points)


@lru_cache(None)
def charges(r, goal):
    result = []
    for sheets in product(*(supports(a) for a in r)):
        for eta in product((1, -1), repeat=3):
            a = (r, sheets, eta)
            if prod(eta) == 1 and index(a, weak) == goal:
                assert index(a, prime(a)) == 0
                result.append(a)
    return result


def prime(a):
    return tuple(map(refl, a[0])), a[1], a[2]


def index(a, b):
    d = [x*v-y*u for (x, y), (u, v) in zip(a[0], b[0])]
    h = [sum(x*y for x, y in zip(q, r)) for q, r in zip(a[1], b[1])]
    n = prod(d) + sum(a[2][i]*b[2][i]*d[i]*h[(i+1) % 3]*h[(i+2) % 3] for i in range(3))
    assert n % 4 == 0
    return -n//4


def even(z):
    n, m = zip(*z)
    return (prod(n),)+tuple(-n[i]*m[(i+1) % 3]*m[(i+2) % 3] for i in range(3))


def odd(z):
    n, m = zip(*z)
    return tuple(m[i]*n[(i+1) % 3]*n[(i+2) % 3] for i in range(3))+(prod(m),)


def two_units(bound):
    for p in range(2, bound+1):
        for q in range(1, p):
            if gcd(p, q) == 1:
                for s in (1, -1):
                    yield p, q, ((1, s), (1, -s), (p, -q*s))


def possible(alpha, remainder, r):
    # A<0, so A*R_i+B_i >= 0 caps each R_i at C_i.
    a, *b = remainder
    assert a < 0
    if min(b) <= 0:
        return False
    cx, cy, cz = (F(t, -a) for t in b)
    if cx <= alpha:
        return False
    # R1 = alpha + R2 + alpha R3. Extremize d's angular form on the
    # closed clipped rectangle. Including the lower edges only enlarges it.
    points = []
    for y in (0, cy):
        points.append((y, (cx-alpha-y)/alpha))
        for z in (0, cz):
            points.append((y, z))
    for z in (0, cz):
        points.append((cx-alpha-alpha*z, z))
    u, v, w, t = odd(r)
    tests = [u*(alpha+y+alpha*z)+v*y+w*z-t for y, z in points
             if 0 <= y <= cy and 0 <= z <= cz and alpha+y+alpha*z <= cx]
    return min(tests) <= 0 <= max(tests)


def pairs():
    legs = {s for _, _, bulk in two_units(5) for s in permutations(bulk)}
    legs.update(s for n in (1, 2) for s in permutations((H, (n, 1), (n, -1))))
    # The two choices of sign on the vertical legs are equivalent after
    # allowing all three twist signs with product one.
    legs.update(((H, V, B), (V, H, B), (V, B, H)))
    output = []
    for p, q, ur in two_units(5):
        if q < 2:
            continue
        for dr in sorted(legs):
            rem = tuple(a-3*b-3*c for a, b, c in
                        zip((-17, 16, 16, 16), even(ur), even(dr)))
            if not possible(F(q, p), rem, dr):
                continue
            for u in charges(ur, 2):
                for d in charges(dr, -1):
                    if index(u, d) == 0 and index(u, prime(d)) == 1:
                        output.append((p, q, u, d, rem))
    return output


@lru_cache(None)
def halves(r, sector):
    # A half as two fractions with the same bulk and cancelling
    # exceptional charges in the two other sectors.
    out = []
    for sheets in product(*(supports(a) for a in r)):
        for t in (1, -1):
            signs = [1]*3
            signs[sector] = signs[(sector+1)%3] = t
            other = tuple(z if j==sector else -z for j,z in enumerate(signs))
            pair = ((r, sheets, tuple(signs)), (r, sheets, other))
            if sum(index(a, weak) for a in pair) == -2:
                out.append(pair)
    return out


def extra_x(solutions):
    # Each allowed x has either the same axis 3 or the exchanged axis 2.
    totals = Counter()
    for p, q, u, d, rem in solutions:
        assert d[0] == (V, H, B)
        assert u[0] == ((1, 1), (1, -1), (p, -q))
        assert rem[2] == rem[3]
        alpha = F(q, p)
        sigma = rem[2]*(F(1, -rem[0])-alpha/rem[1])
        assert sigma < F(3, 50)
        assert (1-alpha)*sigma < F(1, p*rem[2])
        for r in [u[0], prime(u)[0]]:
            for z in [r, (r[0], r[2], r[1])]:
                if 2*p < rem[2]:
                    for xs in halves(z, 2 if z == r else 1):
                        assert tuple(sum(index(a, b) for b in xs) for a in
                                     (d, prime(d), u, prime(u))) != (1,0,0,0)
                for x in charges(z, -2):
                    if (index(d, x), index(d, prime(x)), index(u, x), index(u, prime(x))) == (1,0,0,0):
                        assert x == prime(u)
                        totals[p] += 1
    assert totals == {3: 192, 4: 192}
    print('No distinct half or full x')
    print('Rigid x completions before identifying stacks', dict(totals), 'all coincide with u prime')


# Full 8+96 component fixed-point lattice in fractional units.
def cycle(a):
    r, sheets, eta = a
    z = [prod(r[i][s[i]] for i in range(3)) for s in product((0, 1), repeat=3)]
    for i, (n, m) in enumerate(r):
        for x, y in product(sheets[(i+1) % 3], sheets[(i+2) % 3]):
            z.extend((eta[i]*x*y*n, eta[i]*x*y*m))
    return tuple(z)


def flip(z):
    return tuple(v*(-1)**(j.bit_count() if j < 8 else j % 2) for j, v in enumerate(z))


def contract(x, y):
    raw = sum(v*(-1)**j.bit_count()*y[7-j] for j, v in enumerate(x[:8]))
    raw += sum(x[j]*y[j+1]-x[j+1]*y[j] for j in range(8, 104, 2))
    assert raw % 4 == 0
    return -raw//4


def combine(*terms):
    return tuple(sum(c*v[j] for c, v in terms) for j in range(104))


def witness():
    u0 = (((1,1), (1,-1), (3,-2)), (diagonal, diagonal, horizontal), (1,-1,-1))
    d0 = ((V,H,B), (vertical, horizontal, vertical), (-1,-1,1))
    donor = ((H,)*3, (horizontal,)*3, (-1,-1,1))
    u, d, w, b = map(cycle, (u0, d0, weak, donor))
    O = (-8,0,0,-8,0,-8,-8,0)+(0,)*96
    assert all(flip(cycle(z)) == cycle(prime(z)) for z in (u0, d0, weak, donor))
    x = combine((1,flip(u)), (1,b))
    y = combine((2,O), (-1,w), (-2,u), (-1,flip(u)), (-2,d), (-1,flip(d)), (-1,x))
    a = [u,d,x,y]
    assert [contract(z,w) for z in a] == [2,-1,-2,1]
    assert [contract(z,O) for z in a] == [0]*4
    assert [[contract(z,t) for t in a] for z in a] == [
        [0,0,0,-3],[0,0,1,-1],[0,-1,0,4],[3,1,-4,0]]
    assert [[contract(z,flip(t)) for t in a] for z in a] == [
        [0,1,0,-4],[1,0,0,-1],[0,0,0,3],[-4,-1,3,2]]
    total = combine((3,u),(3,d),(1,x),(1,y),(1,w))
    assert combine((1,total),(1,flip(total))) == combine((4,O))
    for z in (combine((1,u),(1,d),(1,x),(1,y)), combine((1,u),(1,x))):
        assert z == flip(z)
    odd_u = combine((1,u),(-1,flip(u)))
    odd_d = combine((1,d),(-1,flip(d)))
    assert total == combine((2,O),(1,odd_u),(1,odd_d))
    assert any(odd_u[i]*odd_d[j] != odd_u[j]*odd_d[i] for i in range(104) for j in range(i))
    rho = (F(27,40),F(1,200),F(1,200))
    for z in a+[w]:
        assert sum(z[1 << (2-j)]*rho[j] for j in range(3)) == z[7]
        evenz = (z[0],-z[3],-z[5],-z[6])
        assert evenz[0]+sum(k/r for k,r in zip(evenz[1:],rho)) > 0
        if evenz[0] < 0:
            assert evenz == (-30,24,5,4)
            assert (-evenz[0])*sum(r/k for k,r in zip(evenz[1:],rho)) < 1
        print('Even charges',evenz)
    print('All visible indices, 104 tadpoles and both odd equations verified as classes.')


if __name__ == '__main__':
    solutions = pairs()
    print('Calibrated filters',Counter((p,q) for p,q,*_ in solutions))
    assert len(solutions) == 384
    extra_x(solutions)
    witness()
