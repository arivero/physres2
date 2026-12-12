"""Astra 6.3. Threshold and transition weights in a finite cubic box.
Illustrative dimensionless model, not ensemble data.
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import i0e

def loop(B):
    # t=s^2 takes care of both endpoints in the zero-gap integral.
    return quad(lambda s: 2*s*i0e(2*s*s)**3*np.exp(-B*s*s),
                0,np.inf,epsabs=1.e-13,epsrel=1.e-12)[0]

def levels(L):
    n=np.arange(L//2+1)
    w=2*np.ones_like(n)
    w[0]=1
    if L%2==0:
        w[-1]=1
    n=4*np.sin(np.pi*n/L)**2
    en=(n[:,None,None]+n[None,:,None]+n[None,None,:]).ravel()
    weight=(w[:,None,None]*w[None,:,None]*w[None,None,:]).ravel()/L**3
    return en,weight

def pole(data,D):
    e,f=data
    fun=lambda B: np.sum(f/(e+B))-D-B
    B=brentq(fun,1.e-19,4.,xtol=1.e-21)
    Z=1/(1+np.sum(f/(e+B)**2))
    return B,Z

def transition(data,D1,D2):
    e,w=data
    a,z=pole(data,D1)
    b,y=pole(data,D2)
    inner=np.sqrt(z*y)*(1+np.sum(w/((e+a)*(e+b))))
    assert np.isclose((a-b)*inner,(D2-D1)*np.sqrt(z*y),atol=2.e-12)
    return inner**2

def direct():
    L=5
    e,w=levels(L)
    u=np.sqrt(w)
    delta=.31
    mat=np.diag(np.r_[delta,e])
    mat[1:,0]=mat[0,1:]=u
    E,V=np.linalg.eigh(mat)
    B,Z=pole((e,w),delta)
    assert np.isclose(-E[0],B) and np.isclose(V[0,0]**2,Z)
    source=np.r_[delta,u]
    # The combination with zero on-shell vertex at threshold.
    assert np.allclose(source@V,E*V[0])
    assert np.isclose((source@V[:,0])**2,B*B*Z)

if __name__=='__main__':
    direct()
    dc=loop(0.)
    d=loop(.01)-.01
    print("critical, initial level, critical shift",dc,d,dc-d)
    print("L    B    Z    B^2 Z    scaled Z    bound-to-odd    continuum-to-continuum")
    for L in (16,32,64,128,256):
        data=levels(L)
        for tag,D,p in [('bound',d+.01,0),('edge',dc,1),('above',d+.096686284,3)]:
            B,Z=pole(data,D)
            print(tag,L,' '.join('%.7g'%v for v in (B,Z,B**2*Z,L**p*Z,
                  transition(data,d,D),transition(data,dc+.16,D))))
    print('asymptotic L^3 Z',1/(d+.096686284-dc)**2)
