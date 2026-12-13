"""Stationary bond response using the signed Fock matrices of the gauge article."""
import importlib.util
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from check import new, seeds, minimax
from scipy.optimize import brentq
from functools import lru_cache

path = Path(__file__).resolve().parents[1]/"gauge-string"/"check.py"
spec = importlib.util.spec_from_file_location("gauge",path)
gauge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gauge)

scale=2600.
empty,odd = [list(gauge.states(i)) for i in [0,1]]
full = [x ^ (3<<4 | 3<<10 | 3<<16) for x in empty]
blocks=[]
for basis in [empty,odd,full]:
    a,v=gauge.matrices(basis)
    n=np.array([((x>>4)&3).bit_count() for x in basis])
    blocks.append((a+.02*v,n,np.random.default_rng(42).standard_normal(len(basis))))


def poles(w):
    result=[]
    for a,n,v in blocks:
        H=a+sparse.diags(np.choose(n,[w[0],0.,w[1]]))
        e,u=eigsh(H,k=1,which="SA",v0=v,tol=1e-12)
        assert np.linalg.norm(H@u-e*u)<1e-10
        result.append(e[0])
    return np.array(result)


def response(w):
    values=poles(w)
    return values[[0,2]]-values[1]


f=np.array(seeds[1],dtype=float)
m=np.array(new,dtype=float).reshape(3,2)


@lru_cache(None)
def inverse(i,r):
    goal=(m[i]-r*f[i])/scale
    w=goal.copy()
    for _ in range(12):
        assert np.max(abs(w))<=.2
        residual=goal-response(w)
        if np.max(abs(residual))<1e-12:
            break
        w+=residual
    assert np.max(abs(residual))<1e-12
    return w


@lru_cache(None)
def offset(i,r):
    # This common energy in each row is held fixed along the entire path.
    return r*f[i]-scale*poles(inverse(i,r))[1]


@lru_cache(None)
def path(i,r,a,b):
    w=inverse(i,r)
    mid=w.mean()
    return offset(i,r)+scale*poles(a*mid+b*(w-mid))


def ratio(i,r):
    lo,hi=inverse(i,r)
    return lo/hi


def common():
    return brentq(lambda r:ratio(0,r)-ratio(1,r),1.3720,1.3731,xtol=1e-13)


def residual(i,j,k,r,t):
    # i,j,k select lower (0) or upper (1) branches in the three rows.
    x=path(0,r,t,t)[2*i]
    y=path(1,r,t,t)[2*j]
    z=m[2,k]
    return 3*(x+y+z)-2*(-np.sqrt(x)+np.sqrt(y)+np.sqrt(z))**2


def test():
    assert np.max(abs(response([0,0])))<1e-12
    r=float(minimax(new,seeds[1])[1])
    for i in range(3):
        w=inverse(i,r)
        goal=(m[i]-r*f[i])/scale
        print(i+1,"target",goal*scale,"core coefficients",w*scale,
              "error MeV",np.max(abs(goal-response(w)))*scale)
        a=path(i,r,1.,0.)
        b=path(i,r,0.,1.)
        assert abs(a[0]-a[2])<1e-8
        print("even first",a,"odd first",b)
        assert np.max(abs(path(i,r,1.,1.)[[0,2]]-m[i]))<1e-8
    alpha=brentq(lambda a:path(0,r,a,1.)[0],0,1)
    assert .239<alpha<.289
    print("minimum even fraction",alpha)
    r=common()
    assert abs(ratio(0,r)-ratio(1,r))<1e-9
    strength=inverse(1,r)[1]/inverse(0,r)[1]
    assert .2770<strength<.2804
    print("shared scale, local ratio, relative strength",r,ratio(0,r),strength)
    print("radius",abs(m-r*f[:,None]).max())
    for i in range(3):
        print("row",i+1,"coefficients",scale*inverse(i,r))
    for (i,j),(a,b) in zip([(0,0),(0,1),(1,0),(1,1)],
                           [(.18,.34),(.54,.83),(.007,.011),(.007,.011)]):
        t=brentq(lambda t:residual(i,j,0,r,t),a,b)
        assert abs(residual(i,j,0,r,t))<1e-7
        assert min(residual(i,j,1,r,t) for t in (0.,1.))>0
        print("crossing",i,j,t)


if __name__=="__main__":
    test()
