"""Exact eight-triple classification and conditional charged-meson distance.

Run python3 fold_check.py with SymPy. Floats are used only for display.
"""
from itertools import product
from math import isqrt
import sympy as sp

x, y, z, p, q, s, t, h = sp.symbols("x y z p q s t h")
R = sp.Rational


def F(a, b, c):
    return a*a + b*b + c*c - 4*(a*b + b*c + c*a)


def P(a, b, c):
    u = a + b + c
    return (u**2 - 16*(a*b + b*c + c*a))**2 - 1536*u*a*b*c


def identities():
    signs = list(product((1, -1), repeat=2))
    assert sp.expand(P(x*x, y*y, z*z) - sp.prod(F(i*x, j*y, z) for i, j in signs)) == 0
    assert sp.expand(F(x+p, y+q, z)-F(x+p, y, z)-F(x, y+q, z)+F(x, y, z)+4*p*q) == 0
    mixed = sum((-1)**(3-i-j-k)*P(x+i*p, y+j*q, z+k*s)
                for i, j, k in product((0, 1), repeat=3))
    assert sp.expand(mixed + 1172*p*q*s*(2*(x+y+z)+p+q+s)) == 0
    assert sp.factor(P(x, y, 0) - (x*x - 14*x*y + y*y)**2) == 0
    k = 2+sp.sqrt(3)
    assert sp.simplify(sp.expand(P(x, k, 1/k) - x*(x-8)**2*(x-96))) == 0


class I:
    """Closed intervals with rational endpoints. Square roots round outwards."""
    def __init__(self, lo, hi=None):
        self.lo = R(lo)
        self.hi = R(hi) if hi is not None else self.lo
        assert self.lo <= self.hi

    def __add__(self, b):
        b = interval(b)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        b = interval(b)
        products = [a*v for a in (self.lo, self.hi) for v in (b.lo, b.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def sqrt(self):
        scale = 10**55
        assert self.lo >= 0
        floor = lambda a: isqrt(int(a*scale**2))
        return I(R(floor(self.lo), scale), R(floor(self.hi)+1, scale))

    def display(self):
        assert self.hi-self.lo < R(1, 10**25)
        return f"{float(self.lo):.10g}"


def interval(x):
    return x if isinstance(x, I) else I(x)


def evaluate(expr, arg):
    out = I(0)
    for c in sp.Poly(expr, h, domain=sp.QQ).all_coeffs():
        out = out*arg + c
    return out


def classify():
    # Two distinct masses in each of two rows, repeated mass 1 in the third.
    rem = sp.rem(sp.rem(P(x, y, 1), x*x-s*x+p, x), y*y-t*y+q, y)
    equations = sp.Poly(rem, x, y).coeffs() + [s+t-h]
    G = sp.groebner(equations, p, q, s, t, h, order="grevlex", domain=sp.QQ)
    assert G.is_zero_dimensional
    gp, gq, gs, gt, gh = G.fglm(order="lex")
    E = ((3*h-58)*(7*h+1054)*(9*h*h-5280*h+195052)
         *(7*h**4-1560*h**3+54600*h**2+760608*h-35840016))
    assert sp.Poly(gh, h) == sp.Poly(E, h, domain=sp.QQ).monic()
    assert gs == s + t - h
    w = sp.expand(gt-t*t+h*t)
    assert w.free_symbols == {h}
    U, V = sp.expand(p-gp), sp.expand(q-gq)
    assert all(r.free_symbols == {t, h} and sp.degree(r, t) == 1 for r in (U, V))
    assert sp.rem(U.subs(t,h-t)-V, E, h) == 0
    intervals = sp.Poly(E, h).intervals(eps=R(1, 10**65))
    assert len(intervals) == 8
    accepted = []
    for (lo, hi), mult in intervals:
        assert mult == 1
        H = I(lo, hi)
        if H.hi < 0:
            print("negative sum", H.display())
            continue
        disc = H*H - 4*evaluate(w,H)
        if disc.hi < 0:
            print("complex row sums", H.display())
            continue
        assert disc.lo > 0
        S, T = (H+disc.sqrt())*R(1,2), (H-disc.sqrt())*R(1,2)
        assert T.lo > 0
        prod = lambda r: evaluate(r.coeff(t), H)*T + evaluate(r.subs(t,0),H)
        A, B = prod(U), prod(V)
        if min(A.hi,B.hi) < 0:
            print("negative row product", H.display())
            continue
        assert min(A.lo,B.lo) > 0
        X,Y = [],[]
        for total, mul, row in ((S,A,X),(T,B,Y)):
            D = total*total-4*mul
            assert D.lo > 0
            row.extend((total+j*D.sqrt())*R(1,2) for j in (-1,1))
            assert row[0].lo > 0
        accepted.append(H)
        # Each vertex has one allowed sign pattern up to global reversal.
        patterns = []
        for a,b in product(X,Y):
            choices = []
            for i,j in product((1,-1), repeat=2):
                value = F(i*a.sqrt(),j*b.sqrt(),I(1))
                if value.lo <= 0 <= value.hi:
                    choices.append(('+' if i>0 else '-')+('+' if j>0 else '-'))
            assert len(choices)==1
            patterns.append(choices[0])
        masses = sorted([*X,*Y,I(1),I(1)],key=lambda a:a.lo)
        assert masses[-1].lo > R(9,5)*max(m.hi for m in masses[:-1])
        print("h, X, Y, signs", H.display(), [a.display() for a in X],
              [b.display() for b in Y], patterns)
    assert len(accepted)==4


def fermion_distance():
    # The two illustrative mass columns from Table 1 of Folding a pattern, MeV.
    for values, radius in [
        (["0","8.75","121.95","1698","3640","174100"], "2521.033812"),
        (["0.03564","5.32","92.275","1359","4197","173260"], "2510.520679")
    ]:
        up, down, strange, charm, bottom, top = map(R,values)

        def complete(delta, sign):
            a,b = (delta+up).sqrt(), (delta+down).sqrt()
            amp = 2*(a+b)+sign*(3*(a*a+4*a*b+b*b)).sqrt()
            if sign < 0:
                assert amp.hi < 0
            return amp*amp

        lo, hi = R(0), R(5000)
        for _ in range(120):
            mid = (lo+hi)/2
            value = complete(I(mid),1)+mid-top
            if value.lo > 0:
                hi = mid
            else:
                assert value.hi < 0
                lo = mid
        delta = I(lo,hi)
        assert R(radius)-R(1,2*10**6)<lo<hi<R(radius)+R(1,2*10**6)
        for val, mass in [(delta+up,bottom),(delta+down,charm),(complete(delta,-1),strange)]:
            assert mass-lo < val.lo and val.hi < mass+lo
        print("fermion radius and strange completion", delta.display(), complete(delta,-1).display())


def waterfall_distance():
    for values, radius in [
        (["0","8.75","121.95","1698","3640","174100"], "1093.519878"),
        (["0.03564","5.32","92.275","1359","4197","173260"], "928.887496")
    ]:
        up, down, strange, charm, bottom, top = map(R,values)
        lo, hi = R(0), R(5000)
        for _ in range(120):
            mid = (lo+hi)/2
            C,B = I(mid+down).sqrt(),I(mid+bottom).sqrt()
            T = 2*(C+B)+(3*(C*C+4*B*C+B*B)).sqrt()
            value = T*T+mid-top
            if value.lo > 0:
                hi = mid
            else:
                assert value.hi < 0
                lo = mid
        delta = I(lo,hi)
        assert R(radius)-R(1,2*10**6)<lo<hi<R(radius)+R(1,2*10**6)
        assert up+hi < bottom-hi
        assert top-hi > 16*(max(charm,bottom)+hi)
        C,B = (delta+down).sqrt(),(delta+bottom).sqrt()
        assert 5*C.lo>2*B.hi
        # The derivative signs at 2/5 persist for larger C/B.
        r = R(2,5)
        assert 55**2*(1+4*r+r*r)>1200*(r+2)**2
        assert 36**2*(1+4*r+r*r)<1200*(1+2*r)**2
        root = (3*(C*C+4*B*C+B*B)).sqrt()
        assert (36*B+55*C-20*root).lo > C.hi
        S = 2*(B+C)-root
        U = 4*(C+S)-B
        for val,mass in [(U*U,up),(S*S,strange),(C*C,charm)]:
            assert mass-lo < val.lo and val.hi < mass+lo
        print("fixed-sign waterfall radius", delta.display())


        # Reconstruct the four vertices allowing the strange sign to change once.
        U,S = I(up).sqrt(),I(strange).sqrt()
        C = 2*(U+S)+(3*(U*U+4*U*S+S*S)).sqrt()
        D = 4*(U+S)-C
        # For U=0, C=(2+sqrt(3))*S identically, hence the discriminant vanishes.
        root = I(0) if up==0 else (3*(S*S-4*S*C+C*C)).sqrt()
        B = 2*(C-S)+root
        T = 2*(C+B)+(3*(C*C+4*C*B+B*B)).sqrt()
        rescale = I(top/(T*T).hi,top/(T*T).lo)
        error = R("0.881" if up==0 else "0.536")
        for a,val in zip((U,D,S,C,B,T),(up,down,strange,charm,bottom,top)):
            mass = a*a*rescale
            assert val-error<mass.lo and mass.hi<val+error
        print("changing-sign waterfall reconstruction within", str(error), "MeV")


def distance():
    # Central masses in MeV from the PDG 2026 mass and width table.
    pi,K,D,Ds,B,Bc = map(R,["139.57039","493.677","1869.66","1968.35","5279.41","6274.47"])
    delta = (Bc-B)/2
    assert K+delta < D-delta and Ds+delta < B-delta
    assert Bc+delta < R(9,5)*(B-delta)
    assert 13*(Ds-delta)>Bc+delta
    u,v = I(B-delta).sqrt(),I(Bc-delta).sqrt()
    a = (u+v)*R(1,4)
    b = ((2*u*v+a*a)*R(1,3)).sqrt()
    lower = (a+b)*(a+b)*R(1,4)
    assert lower.lo>D+delta
    # Vieta completion, repeated in each row.
    y0,z0=R(1900),(B+Bc)/2
    yroot,zroot=I(y0).sqrt(),I(z0).sqrt()
    signed=2*(yroot+zroot)-(3*(yroot*yroot+4*yroot*zroot+zroot*zroot)).sqrt()
    x0=signed*signed
    assert signed.hi<0
    assert all(m-delta<x0.lo and x0.hi<m+delta for m in (pi,K))
    assert max(abs(m-y0) for m in (D,Ds))<delta
    print("middle-row bound, attaining lower mass, optimum in MeV",
          lower.display(), x0.display(), str(delta))


if __name__=="__main__":
    identities()
    classify()
    fermion_distance()
    waterfall_distance()
    distance()
