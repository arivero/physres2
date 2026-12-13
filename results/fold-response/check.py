"""Run with Python 3. The interval certificate uses exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from math import sqrt, acos, degrees, cos, sin, hypot, isclose
import csv

def vec(s):
    return tuple(map(Q,s.split()))

seeds = [vec("121.95 1698 3640"), vec("92.274758 1359.56428 4197.57589")]
old = vec("139.57061 493.677 1869.59 1968.28 5279.32 6274.9")
source = Path(__file__).resolve().parents[1]/"cancellations"/"charged.tsv"
with source.open() as f:
    rows = {r["name"]:r for r in csv.DictReader(f,delimiter="\t")}
data = [rows[name] for name in ("pi","K","D","Ds","B","Bc")]
new = tuple(1000*Q(r["mass"]) for r in data)
err = tuple(1000*max(abs(Q(r[x])) for x in ("mass_plus","mass_minus")) for r in data)


def centroid(m,f):
    l,h = [[x*x for x in branch] for branch in [m[::2],m[1::2]]]
    L,M,H = [(x+y)/2 for x,y in zip(l,h)]
    x,y,z = [v*v for v in f]
    a = (H-L)/(z-x)
    b = L-a*x
    miss = sqrt(M)-sqrt(a*y+b)
    cap1,cap2 = (M+H-2*L)/(y+z-2*x),(2*H-M-L)/(2*z-x-y)
    cap = min(cap1,cap2)
    offset = (L+M+H-cap*(x+y+z))/3
    i,j = (0,1) if cap==cap2 else (1,2)
    u,v = l[j]-l[i],h[j]-h[i]
    gap = cap*(f[j]**2-f[i]**2)
    angle = acos(((2*gap)**2-u*u-v*v)/(2*u*v))/2
    c,s = cos(angle),sin(angle)
    p = (l[i]+h[i]*c*c+h[j]*s*s)/2
    r = (l[j]+h[j]*c*c+h[i]*s*s)/2
    q = -float(v)*s*c/2
    eig = [(p+r+sign*hypot(p-r,2*q))/2 for sign in (-1,1)]
    for k,value in zip((i,j),eig):
        assert isclose(value,cap*f[k]**2+offset,rel_tol=1e-12)
    return sqrt(a*y+b),sqrt(M),miss,float(cap),sqrt(offset),degrees(angle)


def minimax(m,f):
    radius = max((x*h-y*l)/(x+y) for x,l in zip(f,m[::2]) for y,h in zip(f,m[1::2]))
    a = max((h-radius)/x for x,h in zip(f,m[1::2]))
    b = min((l+radius)/x for x,l in zip(f,m[::2]))
    assert a==b
    return radius,a


def certify(m,e,f,R=1000,N=2000):
    # Every mass in its box, every feasible scale. No sampling.
    left = max(Q(0),max((v-d-R)/x for x,v,d in zip(f,m[1::2],e[1::2])))
    right = min((v+d+R)/x for x,v,d in zip(f,m[::2],e[::2]))
    assert left<right
    bounds = []
    step=(right-left)/N
    for j in range(N):
        a,b = left+step*j,left+step*(j+1)
        intervals=[]
        for i,x in enumerate(f):
            l,h=m[2*i:2*i+2]
            dl,dh=e[2*i:2*i+2]
            u,v=(h-l-dl-dh)/2,(h-l+dl+dh)/2
            c,d=(h+l-dl-dh)/2-b*x,(h+l+dl+dh)/2-a*x
            assert u>0
            near,far=max(0,c,-d),max(abs(c),abs(d))
            intervals.append((u/(u+far),v/(v+near)))
        bounds.append(max(i[0] for i in intervals)-min(i[1] for i in intervals))
    return left,right,min(bounds)


if __name__=="__main__":
    lam,delta,t = Q(".02"),Q(".8"),Q(".2")
    D = delta-6*lam
    p = 3*lam**2/(D-2*t)**2
    beta = 9*lam**2/(D*(D-2*t))
    width = 2*beta/(1-beta)
    print("leakage, relative error, spread cap, weight, reachable MeV",
          *map(float,[p,beta,width,(1-2*p)**2,2600*t*(1-beta)]))
    for f in seeds:
        for m,e in [(old,6*(Q(0),)),(new,err)]:
            print("centroid",*centroid(m,f))
            rad,scale=minimax(m,f)
            print("radius and scale",float(rad),float(scale))
            print("shift pairs",*[round(float(x-scale*f[j//2]),4) for j,x in enumerate(m)])
            a,b,g=certify(m,e,f)
            print("scale interval and certified gap",*map(float,[a,b,g]))
            assert g>width and g>(Q(".12") if f==seeds[1] else Q(".47"))
    corners = [centroid(tuple(v+s*w for v,s,w in zip(new,signs,err)),seeds[1])[2]
               for signs in product([-1,1],repeat=6)]
    print("centroid miss corners",min(corners),max(corners))
    assert minimax(new,seeds[1])[0]<2600*t*(1-beta)
    assert minimax(new,seeds[0])[0]>700
    print("fixed scale radii",*[float(max(abs(x-f[j//2]) for j,x in enumerate(new))) for f in seeds])


# Sequential breaking. Work in physical MeV except in the expansion bounds.
def response_bound(t):
    # Resolvent at the one-link source, before and after the hopping terms.
    return 3*Q(".02")**2*(Q(2,9)+1/(2-t)**2)*(1+Q(".42")/(Q(".68")-2*t))**2


def stages():
    f = seeds[1]
    eps = Q(".004")
    local = vec(".0028 .0018")
    T = Q(".2")
    S = 2600
    assert response_bound(T) < eps
    assert all(response_bound(t)<e for t,e in zip(vec(".15 .05"),local))
    R = S*T
    assert minimax(tuple(new[i]+(-1)**i*err[i] for i in range(6)),seeds[0])[0]>R
    a,b = vec("1.3708 1.3817")
    left,right = vec("1.3720 1.3731")
    assert a < (new[5]-err[5]-R)/f[2] < (new[4]+err[4]+R)/f[2] < b
    low = tuple(m-d for m,d in zip(new,err))
    high = tuple(m+d for m,d in zip(new,err))

    def corners(i):
        return product([low[2*i],high[2*i]], [low[2*i+1],high[2*i+1]])

    # Bounds on paired splitting and maximum shift, valid for the whole scale range.
    for i in range(3):
        q = high[2*i+1]-low[2*i]
        r = low[2*i+1]-high[2*i]
        if i==2:
            assert r/(2*R)>Q(".955")
        else:
            assert q/(2*(low[2*i+1]-b*f[i])) < Q(".56")
        bound = max(abs(m-x*f[i]) for pair in corners(i)
                    for m in pair for x in (left,right))
        assert bound < (1-eps)*R
    assert 2*eps/(1-eps)<Q(".955")-Q(".56")

    limits = []
    for i,t,e in zip(range(2),vec(".15 .05"),local):
        # The high shift is always dominant. Fractional linear ratios attain
        # their extrema at endpoints since denominators stay positive.
        pairs=[(l-x*f[i],h-x*f[i]) for l,h in corners(i) for x in (a,b)]
        assert all(abs(l)<h and abs(l/h)<Q(".1") for l,h in pairs)
        assert max(h for l,h in pairs)<S*t*(1-eps)
        qmin=min(h for l,h in pairs)/(1+e)
        qmax=max(h for l,h in pairs)/(1-e)
        emin,emax = min(l/h for l,h in pairs),max(l/h for l,h in pairs)
        # Uniform bounds for the inverse coefficient ratio g.
        gm, gp = emin-e*(1+abs(emin)),emax+e*(1+abs(emax))
        assert max(abs(gm),abs(gp))<Q(".11")
        defect=Q("1.11")*e/(1-e)
        down = f[i]*(1-gp-defect)/qmax
        up = f[i]*(1-gm+defect)/qmin
        assert down>0
        limits.append((down,up))
        print("bounds on inverse high, ratio, negative derivative",
              *map(float,[qmin,qmax,gm,gp,down,up]))
    assert limits[0][1] < Q(".27") and limits[1][0]>11
    for x,sign in [(left,1),(right,-1)]:
        def ratio(i):
            return [(l-x*f[i])/(h-x*f[i]) for l,h in corners(i)]
        margin=min(sign*(v-u) for u,v in product(ratio(0),ratio(1)))
        assert margin>Q(".006") and Q("1.1")*sum(local)<Q(".0051")
        print("scale and directed ratio margin",float(x),float(margin))
    assert 510 < low[5]-right*f[2] < high[5]-left*f[2] < 516
    assert left*f[2]-high[4]>0 and high[5]+high[4]>2*right*f[2]
    strength = [((new[3]-new[2]+s*(err[3]+err[2]))/(new[1]-new[0]-s*(err[1]+err[0]))
                 *(1+s*local[0])/(1-s*local[1])) for s in (-1,1)]
    assert Q(".2770")<strength[0]<strength[1]<Q(".2804")
    assert f[0]/f[1]<strength[0]**2
    print("relative strengths",*map(float,strength))

    # Interpolated absolute masses with fixed sector offsets.
    budget=2*eps*R
    assert budget==Q("4.16")
    assert all(min(low[2*i],a*f[i])>budget for i in range(3))
    assert b*f[0]-(low[1]-high[0])/2+budget < -45
    assert all(a*f[i]-(high[2*i+1]-low[2*i])/2>budget for i in [1,2])
    for l,h in corners(0):
        for x in [a,b]:
            odd=x*f[0]
            c,u=(l+h)/2,(h-l)/2
            assert c-odd>180
            assert odd+Q(".239")*(c-odd)-u+budget<0
            assert odd+Q(".289")*(c-odd)-u-budget>0
    # Bound signed Koide ratios by rational enclosures for square roots.
    from math import isqrt
    def roots(m):
        n = 10**10
        x = isqrt(int(m*n*n))
        return Q(x,n),Q(x+1,n)
    def koide_box(box):
        out=[]
        for signs in product([-1,1],[-1,1],[1]):
            ranges=[sorted(s*y for y in (roots(l)[0],roots(h)[1]))
                    for s,(l,h) in zip(signs,box)]
            lo,hi=map(sum,zip(*ranges))
            assert lo*hi>0
            k0=sum(l for l,h in box)/max(lo**2,hi**2)
            k1=sum(h for l,h in box)/min(lo**2,hi**2)
            assert not k0<=Q(2,3)<=k1
            if signs==(-1,1,1):
                out=[k0,k1]
        return out
    middle=[((low[i]+low[i+1])/2-budget,(high[i]+high[i+1])/2+budget)
            for i in (0,2,4)]
    K=koide_box(middle)
    print("even first signed Koide",*map(float,K))
    # A row's rest offset is set once, using the final odd state.
    # Enclose the masses throughout the common light/charm ramp.
    sizes=(369,105)
    def mass(i,t):
        j=i//2
        mu=local[j]*sizes[j]/3
        d=min(1+5*t,5*(1-t))*mu
        return ((1-t)*left*f[j]+t*low[i]-d,
                (1-t)*right*f[j]+t*high[i]+d)

    for i in range(2):
        H=high[2*i+1]-left*f[i]
        assert H/(1-local[i])<sizes[i]
        for j in [2*i,2*i+1]:
            delta=5*local[i]*sizes[i]/3
            lower=low[j]-right*f[i]-delta
            upper=high[j]-left*f[i]+delta
            assert lower>[11,364,2,100][j] and upper<[15,369,5,104][j]
            print("mass derivative",j,float(lower),float(upper))
    assert mass(0,0)[0]>126 and high[0]<140 and high[1]<494
    assert mass(2,0)[0]>1864 and high[3]<1969
    for j in [4,5]:
        B=(low[j],high[j])
        K=koide_box([mass(0,0),mass(2,0),B])
        print("bottom first signed Koide",j,*map(float,K))
        if j==4:
            assert K[1]<Q(2,3)
        else:
            assert K[0]>Q(2,3)

    # R=3(L+C+B)-2*(-sqrt(L)+sqrt(C)+sqrt(B))**2.
    # Its partial derivatives have signs (+,-,+) on both domains.
    for i,end in enumerate([140,494]):
        ll,lh=roots(126)[0],roots(end)[1]
        cl,ch=roots(1864)[0],roots(1969)[1]
        bl,bh=roots(5279)[0],roots(6275)[1]
        dL=1+2*(cl+bl)/lh
        dC=1-2*(bh-ll)/cl
        assert high[5]<6275 and low[4]>5279
        assert 1-2*(bl-lh)/ch<0 and 1-2*(ch-ll)/bl>0
        assert dL*[11,364][i]+dC*104>0
        print("residual derivative lower bound",i,float(dL*[11,364][i]+dC*104))

    def residual(l,c,b):
        sl,sc,sb=map(roots,(l,c,b))
        x=-sl[1]+sc[0]+sb[0]
        y=-sl[0]+sc[1]+sb[1]
        assert y>=x>0
        return 3*(l+c+b)-2*y*y,3*(l+c+b)-2*x*x

    for i,j,box in [(0,2,".18 .34"),(0,3,".54 .83"),(1,2,".007 .011"),(1,3,".007 .011")]:
        t0,t1=vec(box)
        upper=residual(mass(i,t0)[1],mass(j,t0)[0],high[4])[1]
        lower=residual(mass(i,t1)[0],mass(j,t1)[1],low[4])[0]
        assert upper<0<lower
        print("unique lower-bottom crossing",i,j,box,"signs",float(upper),float(lower))


if __name__=="__main__":
    stages()
