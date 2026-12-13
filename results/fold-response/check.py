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
