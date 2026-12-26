"""Charge and threshold checks for the four horizontal instanton candidates.

Standard library only. Run with assertions enabled. These contractions do not
construct the Abelian boundary states or count their vectorlike zero modes.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, pi, prod

H, V, B = (1, 0), (0, 1), (0, -1)
P13, P24 = (1, 0, 1, 0), (0, 1, 0, 1)
W13, W24 = (1, 0, -1, 0), (0, 1, 0, -1)
P12, P14 = (1, 1, 0, 0), (1, 0, 0, 1)


def frac(legs, supports, signs):
    """Eight product charges then three 4 x 4 arrays of signed leg vectors."""
    assert prod(signs) == 1
    for (n, m), support in zip(legs, supports):
        i, j = (a for a, v in enumerate(support) if v)
        assert i ^ j == (n % 2)*2 + m % 2
    v = [prod(r[i] for r, i in zip(legs, ix)) for ix in product((0, 1), repeat=3)]
    for i, (n, m) in enumerate(legs):
        for a, b in product(supports[(i+1) % 3], supports[(i+2) % 3]):
            v.extend((signs[i]*a*b*n, signs[i]*a*b*m))
    assert len(v) == 104
    return tuple(v)


def image(x):
    return tuple(a * (-1)**(i.bit_count() if i < 8 else i % 2) for i, a in enumerate(x))


def lin(*terms):
    return tuple(sum(c*v[i] for c, v in terms) for i in range(104))


def pairing(x, y):
    raw = sum((-1)**i.bit_count()*x[i]*y[7-i] for i in range(8))
    raw += sum(x[i]*y[i+1]-x[i+1]*y[i] for i in range(8, 104, 2))
    assert raw % 4 == 0
    return -raw//4


u = frac(((1,1),(1,-1),(3,-2)), (P14,P14,P13), (1,-1,-1))
d = frac((V,H,B), (P12,P13,P12), (-1,-1,1))
w = frac((H,H,H), (P13,P13,P13), (1,1,1))
donor = frac((H,H,H), (P13,P13,P13), (-1,-1,1))
O = (-8,0,0,-8,0,-8,-8,0) + (0,)*96
x = lin((1,image(u)),(1,donor))
y = lin((2,O),(-1,w),(-2,u),(-1,image(u)),(-2,d),(-1,image(d)),(-1,x))
stacks = [u,d,x,y]
assert [[pairing(a,b) for b in stacks] for a in stacks] == [
    [0,0,0,-3],[0,0,1,-1],[0,-1,0,4],[3,1,-4,0]]
assert [[pairing(a,image(b)) for b in stacks] for a in stacks] == [
    [0,1,0,-4],[1,0,0,-1],[0,0,0,3],[-4,-1,3,2]]
assert [pairing(a,w) for a in stacks] == [2,-1,-2,1]
assert [pairing(a,O) for a in stacks] == [0]*4
T = lin((3,u),(3,d),(1,x),(1,y),(1,w))
assert T == lin((2,O),(1,u),(-1,image(u)),(1,d),(-1,image(d)))
assert lin((1,T),(1,image(T))) == lin((4,O))
for terms in (stacks,[u,x]):
    cycle = lin(*((1,a) for a in terms))
    assert cycle == image(cycle)
R = F(27,40), F(1,200), F(1,200)
for a in stacks + [w]:
    assert a[4]*R[0] + a[2]*R[1] + a[1]*R[2] == a[7]
    assert a[0] - a[3]/R[0] - a[5]/R[1] - a[6]/R[2] > 0
print("Five-stack indices, tadpole, odd charges, probe identity, periods passed")


def epair(support):
    return [frac((H,)*3, (W24,support,P13), (s,1,s)) for s in (1,-1)]


def sector2(v):
    return v[40:72]


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


EW, ED = epair(W13), epair(P24)
common = lin((1,EW[0]),(1,EW[1]))
assert common == lin((1,ED[0]),(1,ED[1]))
assert len(set(EW+ED)) == 4
for e in EW + ED:
    assert image(e) == e
    assert all(pairing(e,a) == pairing(e,image(a)) == 0 for a in stacks + [w,O])
    assert dot(sector2(e)[::2],sector2(d)[::2]) == -1
    assert all(a == 0 for a in sector2(e)[1::2])
assert [pairing(e,d) for e in epair(P13)] == [1,-1]
mobile = lin((1,d),(1,image(d)))
assert not any(mobile[8:40]+mobile[72:]) and sector2(mobile) == tuple(2*k for k in sector2(d))
print("Four invariant instanton classes, neutrality, sector 2, pair identity passed")

# Quantify the difference of the two log curvatures, using normalized period 1.
# The strict sign for any positive area follows analytically from the theta
# series for theta_2 and the product formula for theta_4 in the note.
def theta_curvatures(v):
    q = exp(-pi*v)
    modes = range(-70,71)
    w2 = [(n+0.5,q**((n+0.5)**2)) for n in modes]
    d4 = [(n,(-1)**n*q**(n*n)) for n in modes]
    def curvature(weights):
        return -4*pi*pi*sum(n*n*p for n,p in weights)/sum(p for _,p in weights)
    c2,c4 = curvature(w2),curvature(d4)
    t3 = sum(q**(n*n) for n in modes)
    assert c2 < 0 < c4
    assert abs(c2-c4+pi*pi*t3**4) < 1e-10
    return c2,c4


for v in (0.5,1.,2.,5.):
    c2,c4 = theta_curvatures(v)
    print(f"v={v:g}  W={c2:.9g}  D={c4:.9g}  W-D={c2-c4:.9g}")
