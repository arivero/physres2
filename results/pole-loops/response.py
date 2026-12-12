#!/usr/bin/env python3
"""Which parts of a Higgs-source loop can the observed charged poles cancel?
Units GeV. Finite permutation calculations use exact rational masses.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction as Q
from itertools import permutations,combinations,product
from math import log,pi,sqrt
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

V = 246.21967190389205
H = 125.13
DATA = Path(__file__).resolve().parents[1]/"cancellations/charged.tsv"
with DATA.open() as stream:
    TABLE = list(csv.DictReader(stream,delimiter="\t"))
M2 = [Q(row["mass"])**2 for row in TABLE]
ALPHA = 1/137.035999177


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def floating(a):
    return np.array(a,float)


def pole_data(n):
    x=M2[3:3+n]
    d=[t for t in M2[3-n//2:3] for _ in range(2)]
    return x,d


def polynomial(roots,weights):
    """Ascending numerator coefficients of sum w_i / (s + x_i)."""
    answer=[Q(0)]*len(roots)
    for skip,w in enumerate(weights):
        p=[w]
        for j,x in enumerate(roots):
            if j==skip:
                continue
            p=[a*x+b for a,b in zip(p+[0],[0]+p)]
        answer=[a+b for a,b in zip(answer,p)]
    while answer and answer[-1]==0:
        answer.pop()
    return answer


def section(x,d):
    total=dot(d,d)
    vertices=sorted(set(permutations(d)))
    excess=[dot(v,x)-total for v in vertices]
    assert 0 not in excess
    print(len(vertices),"assignments, nearest unmixed mismatch",float(min(map(abs,excess))))
    # All crossing vertex segments contain all vertices of the cut.
    # This includes diagonals of the hull and needs no adjacency oracle.
    for i,a in enumerate(vertices):
        if excess[i]>=0:
            continue
        for j,b in enumerate(vertices):
            if excess[j]<=0:
                continue
            t=excess[i]/(excess[i]-excess[j])
            w=[(1-t)*u+t*v for u,v in zip(a,b)]
            yield total-dot(w,w),w,a,b,t


def realise(record):
    """Real orthogonal mixing on the two entries exchanged by an extremizer."""
    cost,w,a,b,t=record
    i,j=[i for i in range(len(a)) if a[i]!=b[i]]
    S=np.eye(len(a))
    S[i,i]=S[j,j]=sqrt(1-t)
    S[i,j]=sqrt(t)
    S[j,i]=-sqrt(t)
    G=S@np.diag(floating(a))@S.T
    assert np.allclose(np.diag(G),floating(w))
    assert np.isclose(np.sum((G-np.diag(np.diag(G)))**2),float(cost))
    return G


def axial_matrix(record):
    """Charge-linear auxiliary vertex in a fixed electric charge basis."""
    _,w,a,b,t=record
    i,j=[i for i in range(len(a)) if a[i]!=b[i]]
    S=np.eye(len(a))
    S[i,i]=S[j,j]=sqrt(1-t)
    S[i,j]=sqrt(t)
    S[j,i]=-sqrt(t)
    J=np.zeros((len(a),len(a)),complex)
    for value in set(a):
        u,v=[k for k,x in enumerate(a) if x==value]
        J[u,v],J[v,u]=-1j,1j
    return S@J@S.T


def response(x,d,w,cut=None):
    """Derivative with respect to H^dagger H at the vacuum."""
    x,d,w=map(floating,(x,d,w))
    if cut is None:
        f=lambda t:t*np.log(t)
    else:
        f=lambda t:-t*np.log1p(cut*cut/t)
    return (w@f(x)-d@f(d))/(8*pi*pi*V*V)


def cap_vertex(x,d):
    """Minimum maximum diagonal response when its spectrum is allowed to change.
    Intersect the box at each trial bound with both linear equations. At a
    vertex all but two weights can be placed at the ends of the interval.
    """
    x,d=map(floating,(x,d))
    n=len(x)
    def extreme(bound):
        best=-1.e6
        vec=None
        for i,j in combinations(range(n),2):
            for mask in product([0.,bound],repeat=n-2):
                w=np.zeros(n)
                w[[k for k in range(n) if k not in (i,j)]]=mask
                A,B=d.sum()-w.sum(),d@d-x@w
                w[i]=(x[j]*A-B)/(x[j]-x[i])
                w[j]=A-w[i]
                if w.min()>=-1.e-12 and w.max()<=bound+1.e-12 and w@w>best:
                    best=w@w
                    vec=w
        return best-d@d,vec
    bound=brentq(lambda b:extreme(b)[0],d.max(),d.sum(),xtol=1.e-13)
    return bound,extreme(bound)[1]


def four_lifetime(x,d):
    total=(d[-1]*sum(x)-dot(d,d))/(d[-1]-d[0])
    leak=(total-x[0]-x[1])/(x[-1]-x[0])
    for T in (0.,1.,1.7):
        rate=min(ALPHA*(float(s)-(sqrt(d[0])+T)**2)**2/(2*float(s)**1.5)
                 for s in x[2:])
        print("neutral cutoff",T,"weight cap",
              sum(float(y["width"]) for y in TABLE[5:7])/(float(leak)*rate))
    return leak


def study(n,check=False):
    x,d=pole_data(n)
    rows=list(section(x,d))
    B=dot(d,d)
    print("n",n,"sum d, sum d^2, mean",float(sum(d)),float(B),float(B/sum(d)))
    print("crossings",len(rows))
    integral=min(rows,key=lambda a:response(x,d,a[1]))
    off=min(rows,key=lambda a:a[0])
    cap,alt=cap_vertex(x,d)
    for label,row in [("minimum integral",integral),("minimum off-diagonal",off)]:
        cost,w,u,v,t=row
        G=realise(row)
        print(label,"fraction",float(cost/B),"off rate",float(cost)/(4*pi*H*V**2))
        print("weights",floating(w),"t",float(t),"response in MeV^2",
              response(x,d,w)*1e6)
        print("from",floating(u),"to",floating(v))
        print("lowest eigenvalue at vanishing source",np.linalg.eigvalsh(np.diag(floating(x))-G)[0])
    print("least diagonal cap",cap,cap/float(max(d)),alt)
    print("diagonal response in MeV^2",response(x,d,alt)*1e6)
    for cut in [.092,.3,1.,2.,5.,10.]:
        print("minimum-integral example below",cut,response(x,d,integral[1],cut)*1e6)
    if n==4:
        print("heavy muon weight at least",float(four_lifetime(x,d)))
        coeffs=[polynomial(x+d[::2],w+[-2*z for z in d[::2]]) for _,w,*_ in rows]
        print("minimum numerator coefficients by power",floating(list(map(min,zip(*coeffs)))))
        assert min(map(min,coeffs))>0
    if check:
        X,D=map(floating,(x,d))
        assert np.isclose(alt.sum(),D.sum()) and np.isclose(X@alt,D@D)
        assert np.isclose(alt@alt,D@D) and min(alt)>-1.e-10
        assert np.isclose(float(off[0]/B),{4:.19791469409589135,6:.04738946876979827}[n])
        assert all(dot(w,x)==B and sum(w)==sum(d) for _,w,*_ in rows)
        # Exact minimizer certificate via the K,Ds secant.
        h=lambda t:t*np.log(t)
        rest=h(X)-h(X[1])-(h(X[3])-h(X[1]))/(X[3]-X[1])*(X-X[1])
        assert rest[0]>0>rest[2]
        if n==6:
            assert min(rest[4:])>rest[0]
        assert integral[1][0]==d[-4] and integral[1][2]==d[-1]
        assert n==4 or integral[1][4:]==[d[0],d[0]]
        for row in (integral,off):
            w=floating(row[1])
            G=realise(row)
            J=axial_matrix(row)
            assert np.allclose(J@J,np.eye(n)) and np.allclose(J,J.conj().T)
            assert np.allclose(G@J,J@G)
            for source in (.97,1.,1.5):
                mat=np.diag(X)+(source-1)*G
                for s in (.05,1.,10.):
                    assert abs(np.trace(J@np.linalg.inv(mat+s*np.eye(n))))<1.e-10
            assert np.allclose(np.linalg.eigvalsh(G),D)
            assert np.isclose(np.trace(G@(np.diag(X)-G)),0.,atol=2.e-12)
            # Subtract both ultraviolet moments exactly before integration.
            def kernel(s):
                if s<=1:
                    return s*(w@(1/(s+X))-D@(1/(s+D)))
                return (w@(X**2/(s+X))-D@(D**2/(s+D)))/s
            raw=quad(kernel,0.,1.,epsabs=1.e-11,points=[1.e-6,.01])[0]
            raw+=quad(kernel,1.,np.inf,epsabs=1.e-11)[0]
            assert np.isclose(raw/(8*pi*pi*V*V),response(x,d,w),rtol=2.e-8,atol=1.e-15)
        print("PASS")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    for n in (4,6):
        study(n,args.check)
