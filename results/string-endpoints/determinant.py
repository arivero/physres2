#!/usr/bin/env python3
"""Grade-matched open-sector loops on the D-flat slice. Soft gaugino mass
M sets the unit. No massive string oscillators or closed-field potential.
"""
from argparse import ArgumentParser
from math import sqrt,log,pi
from functools import lru_cache
import numpy as np
from scipy.integrate import quad,quad_vec
from scipy.optimize import brentq
from itertools import combinations
from branch import roots


def masses(a,p,q,A2):
    # Return scalar squared masses, and the two singular squares of the
    # chiral-1 and gaugino matrix. a is a supersymmetric squared mass.
    s=sqrt((p-q)**2+4*a*A2)
    d=sqrt(1+4*a)
    return ((2*a+p+q-s)/2,(2*a+p+q+s)/2),((d-1)**2/4,(d+1)**2/4)


def ratio(s,a,p,q,A2):
    return ((s+a+p)*(s+a+q)-A2*a)/((s+a)**2+s)


def primitive(x):
    return x*x*(log(x)-1.5)/2 if x>0 else 0.


def cw(a,p=.4,q=.4):
    # Field-dependent log cancellation fixes A^2=2-p-q.
    b,f=masses(a,p,q,2-p-q)
    value=lambda v:sum(map(primitive,v))
    return value(b)-value(f)-(primitive(p)+primitive(q)-primitive(1.))


@lru_cache(maxsize=2048)
def radial(a,p=.4,q=.4):
    """First and second derivatives of the finite difference by direct integration."""
    u=p+q-1
    def integrand(s):
        D=(s+a)**2+s
        delta=u*(s+2*a)+p*q
        N=D+delta
        U=u*(s-a*(s+a))-p*q*(s+a)
        out=2*s/(D*N)
        return out*np.array([U,-delta-U*(2*(s+a+u)/N+2*(s+a)/D)])
    return quad_vec(integrand,0.,np.inf,epsabs=1.e-11,epsrel=5.e-12)[0]


def gs_derivatives(t,B):
    """A rank-one supersymmetric Stückelberg mass B in squared units.
    First and second derivatives with respect to the four |z_i|^2.
    """
    if not B:
        return np.zeros(4),np.zeros((4,4))
    def fun(s):
        def resolvent(u):
            x=1/(u+3*t)
            eta=B/(1+B*(1/(3*u)+x.sum()/6))
            g=-eta*x*x/2
            return g,np.diag(3*eta*x**3)-np.outer(g,g)
        g,H=resolvent(s)
        f,K=resolvent(s+1j*sqrt(s))
        return 2*s*np.r_[g-f.real,(H-K.real).ravel()]
    ans=quad_vec(fun,0.,np.inf,epsabs=2.e-9,epsrel=1.e-9)[0]
    return ans[:4],ans[4:].reshape(4,4)


def gauge_cw_prime(a):
    F=lambda x:x*(log(x)-1) if x>0 else 0.
    d=sqrt(1+4*a)
    l,h=(d-1)**2/4,(d+1)**2/4
    return 2*F(a)-F(l)-F(h)-(F(h)-F(l))/d


def gs_slope(t,B):
    """Uniform derivative from the eigenvalues on the two-dimensional span."""
    if not B:
        return 0.
    d=sqrt(B*B+2*B*t+9*t*t)
    hp=(3+(B+9*t)/d)/2
    hi=(B+3*t+d)/2
    lo=B*t/hi
    return hp*gauge_cw_prime(hi)+(3-hp)*gauge_cw_prime(lo)-3*gauge_cw_prime(3*t)


def forms():
    """Quadratic forms for |z_i|^2, 3|z_i|^2, |z_i+w z_j|^2."""
    V=np.c_[np.eye(4),1j*np.eye(4)]
    gram=lambda v:np.outer(v.conj(),v).real
    for v in V:
        yield 18,gram(v)
        yield 2,3*gram(v)
    for x,y in combinations(V,2):
        for w in np.exp(1j*pi*np.arange(6)/3):
            yield 2,gram(x+w*y)


def point(r,pattern):
    z=r*np.array(pattern,dtype=complex)
    return np.r_[z.real,z.imag]


MIXED=(1,1,np.exp(1j*pi/6),np.exp(1j*pi/6))
THREE=(1,1,1,0)


def derivatives(z,p=.4,q=.4,B=0.):
    grad=np.zeros(8)
    H=np.zeros((8,8))
    for k,A in forms():
        u=A@z
        fp,fpp=radial(round(max(0.,z@u),13),p,q)
        grad+=2*k*fp*u
        H+=2*k*(fp*A+2*fpp*np.outer(u,u))
    t=z[:4]**2+z[4:]**2
    f,K=gs_derivatives(t,B)
    J=2*np.hstack([np.diag(z[:4]),np.diag(z[4:])])
    return grad+J.T@f,H+2*np.diag(np.tile(f,2))+J.T@K@J


def find_stationary(pattern,p=.4,q=.4,B=0.):
    """Root on a symmetric ray followed by all eight independent directions."""
    z=point(1.,pattern)
    if B:
        assert np.allclose(z[:4]**2+z[4:]**2,1.)
    args=roots(np.array(pattern))
    levels,counts=np.unique(np.round(args,12),return_counts=True)
    def energy_derivative(t):
        return sum(qty*u*radial(u*t,p,q)[0] for u,qty in zip(levels,counts) if u>0)+gs_slope(t,B)
    r=sqrt(brentq(energy_derivative,.01,20.,xtol=4.e-14))
    g,H=derivatives(r*z,p,q,B)
    assert max(abs(g))<5.e-7
    return r,np.linalg.eigvalsh(H)


def check():
    for a in [0.,.04,1.,2.,8.,30.]:
        for p,q,A in [(0.,1.,1.),(.4,.4,1.2),(.3,.5,1.2)]:
            v=sqrt(a)
            eigen=np.linalg.eigvalsh([[a+p,v*sqrt(A)],[v*sqrt(A),a+q]])
            singular=np.sort(np.linalg.svd([[1.,v],[v,0.]],compute_uv=False)**2)
            X,Y=masses(a,p,q,A)
            assert np.allclose(eigen,X) and np.allclose(singular,Y)
            for s in [.07,.9,12.]:
                assert np.isclose(ratio(s,a,p,q,A),np.prod(s+eigen)/np.prod(s+singular))
                if not p:
                    assert abs(ratio(s,a,p,q,A)-1)<1.e-13
            if (p,q)==(.4,.4):
                assert min(eigen)>=0.099999999 and max(abs(np.sqrt(eigen)-v))<=1.
        assert np.allclose(radial(a,0.,1.),0.)
        direct=quad(lambda u:radial(u)[0],0.,a,epsabs=1.e-10)[0]
        assert abs(cw(a)-direct)<2.e-9
    # Finite differences of an independently evaluated Coleman-Weinberg sum.
    z=point(.9063517233443,MIXED)
    def value(x):
        return sum(cw(a) for a in roots(x[:4]+1j*x[4:]))
    g,H=derivatives(z)
    assert max(abs(g))<1.e-8
    for k in (0,1,3):
        vec=np.cos(np.arange(8)+k)
        delta=2.e-4
        fd=(value(z+delta*vec)+value(z-delta*vec)-2*value(z))/delta**2
        assert np.isclose(fd,vec@H@vec,atol=2.e-5,rtol=1.e-6)
    for B in (1.,100.,1.e4):
        t=np.ones(4)*1.24
        assert np.isclose(gs_derivatives(t,B)[0].sum(),gs_slope(t[0],B),atol=1.e-8)
    r,h=find_stationary(THREE)
    assert h[3]<-1
    r,h=find_stationary(MIXED)
    assert h[1]>.17 and abs(h[0])<1.e-9
    print("PASS")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    print("one-block minimum",brentq(lambda a:radial(a)[0],.8,1.8))
    print("three coincident",*find_stationary(THREE))
    for B in [0.,1.,10.,100.,1.e4,1.e6]:
        print("two plus two, B",B,*find_stationary(MIXED,B=B))
    print("Stueckelberg residual derivative at t=1,B=100",gs_slope(1.,100.))
    if args.check:
        check()


if __name__=="__main__":
    main()
