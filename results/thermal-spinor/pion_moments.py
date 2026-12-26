"""Numerical illustration with integer enclosures. Physics inputs are synthetic.
Times and energies are in the units of the pinned three-dimensional spectator model.
L=0 denotes the infinite lattice. No external data or package dependencies.
"""
from fractions import Fraction as R
from math import log, exp
from functools import lru_cache

N = 1120
UNIT = 2 ** 400

def ceilratio(a, b):
    return -(-a // b)

@lru_cache(None)
def adj_3d(L):
    """Integer closed walks of all lengths <= N on Z^3 or the L torus."""
    one = []
    for n in range(N+1):
        tot = 0
        row = 1
        for k in range(n+1):
            if (n-2*k == 0 if not L else (n-2*k)%L==0):
                tot += row
            row = row * (n-k) // (k+1)
        one.append(tot)
    cur = one
    for _ in range(2):
        out = []
        for n in range(N+1):
            row = 1
            total = 0
            for k in range(n+1):
                total += row * one[k]*cur[n-k]
                row = row * (n-k) // (k+1)
            out.append(total)
        cur = out
    return cur

def upper_green(L, B):
    """I_L(B) plus a geometric upper bound on the positive tail."""
    q = R(1)/(6+B)
    s = 0
    for a in reversed(adj_3d(L)):
        s = q*(a+s)
    return s+(6*q)**(N+1)/B

@lru_cache(None)
def K_moments(L,A):
    """Outward-rounded diagonal powers at D of the nonnegative matrix 6I-H."""
    M = 6 - A
    a = adj_3d(L)
    lo, hi = [UNIT], [UNIT]
    for n in range(1,N+1):
        l = M.numerator*lo[-1]//M.denominator
        u = ceilratio(M.numerator*hi[-1],M.denominator)
        l += sum(a[k]*lo[n-2-k] for k in range(n-1) if a[k])
        u += sum(a[k]*hi[n-2-k] for k in range(n-1) if a[k])
        lo.append(l)
        hi.append(u)
    return lo, hi

def taylor(t, data):
    """N! times partial series."""
    acc = 0
    p = 1
    for k,item in enumerate(data):
        acc = max(1,k)*acc+item*p
        p *= t
    return acc

def remainder(t):
    """N! times upper tail after degree N for exp(t)."""
    if t<0 or t>=N+2:
        raise ValueError('time outside tail estimate')
    return R(t)**(N+1)*(N+2)/(N+1)/(N+2-t)

@lru_cache(None)
def C(L,A,t):
    """Threshold-shifted vacuum reading in [lo,hi]."""
    lo,hi = K_moments(L,A)
    den = taylor(6*t,[1]*(N+1))
    return (R(taylor(t,lo),UNIT)/(den+remainder(6*t)),
            (R(taylor(t,hi),UNIT)+remainder(7*t))/den)

def decimals(r,digits=9,up=False):
    a = ceilratio(r.numerator*10**digits,r.denominator) if up else r.numerator*10**digits//r.denominator
    x = str(abs(a)).zfill(digits+1)
    return ('-' if a<0 else '')+x[:-digits]+'.'+x[-digits:]


def upper_ac():
    # r(2m) <= (3 pi)^(3/2)/(32 m^(3/2)) < m^(-3/2)
    a = adj_3d(0)
    return sum(R(a[2*j],6**(2*j+1)) for j in range(N//2+1))+R(1,3*23)

def report():
    baseline = R('.23466164')
    shallow = R('.24466164')
    dissolved = R('.331347924')
    print("upper edge below",decimals(upper_ac(),8,True))
    for L, A, times in ((8,dissolved,(24,48,72)),(32,baseline,(24,48,72)),
                        (48,baseline,(32,64,96)),(48,shallow,(32,64,96))):
        print('L',L,'A',float(A),'I(1/16) ≤',decimals(upper_green(L,R(1,16)),8,True))
        for t in times:
            lo,hi=C(L,A,t)
            a,b=C(0,A,t)
            print(' t',t,'box',decimals(lo),decimals(hi,up=True),
                  'infinite',decimals(a),decimals(b,up=True),
                  'winding at most',decimals(hi-a,10,True))
    # Rational source limits are printed above. Logarithms here for display.
    for h,Y,V in [(24,[.9767,1.1947,1.4944],[.000001,.000094,.001295]),
                  (32,[1.03999,1.38436,1.88117],[.000001,.000002,.000056]),
                  (32,[.79256,.82592,.88858],[.000001,.000002,.000047])]:
        for e in [0,.001]:
            l=[(.99*y-v)*exp(-(j+1)*h*e) for j,(y,v) in enumerate(zip(Y,V))]
            u=[1.01*y*exp(-(j+1)*h*e) for j,y in enumerate(Y)]
            print('threshold reduction',e,'L,U',l,u)
            if l[2] <= u[1]:
                print('no 2-to-3 crossing')
                continue
            rlo=l[2]/u[1]
            print('lower binding',log(rlo)/h)
            if l[1] > u[0]:
                rhi=(u[2]-l[1])/(l[1]-u[0])
                print('upper binding',log(rhi)/h,'residue at least',
                      (l[1]-u[0])/(rhi*(rhi-1)))

if __name__=='__main__':
    report()
