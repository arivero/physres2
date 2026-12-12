#!/usr/bin/env python3
"""Independent component calculation of the projected D9 spectrum.
Use g=1. The 12 contains A_up, A_down, B, C in blocks of three. The SO(8)
metric pairs D and D* and pairs the last two singlet directions.
"""
from argparse import ArgumentParser
from itertools import combinations
from math import pi,sqrt
import numpy as np
from scipy.linalg import block_diag

I=np.eye(3)
S=block_diag(np.block([[0*I,I],[I,0*I]]),np.array([[0,1],[1,0]]))
PAIRS=[(3,9,0,3),(4,10,1,4),(5,11,2,5),(0,6,6,7)]
TRIU=np.triu_indices(12,k=1)
TRACE=np.r_[np.ones(12)/sqrt(12),np.zeros(160)]
EM12=np.diag(np.repeat([2,-1,-2,1],3))/3
EM8=np.diag([-1]*3+[1]*3+[0,0])/3


def background(z):
    p=np.zeros((12,8),complex)
    H=np.zeros((12,12),complex)
    for t,(i,j,k,l) in zip(z,PAIRS,strict=True):
        p[i,k]=p[j,l]=H[i,j]=t
        H[j,i]=-t
    return p,H


def couplings(p,H):
    """Fermion bilinear from W=chi1 psi2 psi3 + cyclic terms."""
    pp=np.kron(H,S)
    x=np.zeros((96,66),complex)
    for k,(i,j) in enumerate(zip(*TRIU)):
        x[8*j:8*(j+1),k]=p[i]@S
        x[8*i:8*(i+1),k]=-p[j]@S
    return np.block([[pp,x],[-x.T,np.zeros((66,66))]])


def generators():
    """Hermitian basis with norm one in the original 32."""
    for i in range(12):
        T=np.zeros((12,12),complex)
        T[i,i]=1/sqrt(2)
        yield T,np.zeros((8,8))
    for i,j in combinations(range(12),2):
        T=np.zeros((12,12),complex)
        T[i,j]=.5
        yield T+T.T,np.zeros((8,8))
        yield 1j*(T-T.T),np.zeros((8,8))
    # S=U U^T converts the real-orthogonal basis to paired labels.
    U=(np.eye(8)+S)/2+1j*(np.eye(8)-S)/2
    for i,j in combinations(range(8),2):
        X=np.zeros((8,8),complex)
        X[i,j]=1j/sqrt(2)
        yield np.zeros((12,12)),U@(X-X.T)@U.conj().T


def act(p,H,T,Z):
    return np.r_[(-T.T@p+p@Z.T).ravel(),(T@H+H@T.T)[TRIU]]


def gauge(p,H):
    hit=np.array([act(p,H,T,Z) for T,Z in generators()])
    D=hit.conj()@np.r_[p.ravel(),H[TRIU]]
    return 2*(hit@hit.conj().T).real,D


def roots(z):
    """Squared masses in one grade from all unordered pairs on the 32."""
    spectrum=[]
    for a in z:
        spectrum += [abs(a)**2]*18+[3*abs(a)**2]*2
    for a,b in combinations(z,2):
        for u in np.exp(1j*pi*np.arange(6)/3):
            spectrum += [abs(a+u*b)**2]*2
    return np.sort([0.]*10+spectrum)


def colour_embeddings():
    T=np.diag([.5,-.5,0.])
    # SU(3) up and down act independently when z4=0, z1=z2=z3.
    return [(block_diag(T,0*I,-T.T,0*I),np.zeros((8,8))),
            (block_diag(0*I,T,0*I,-T.T),block_diag(T,-T.T,np.zeros((2,2))))]


def verify_yukawa():
    eps=np.zeros((3,3,3))
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        eps[i,j,k],eps[j,i,k]=1.,-1.
    # Clebsches for the two colour-antisymmetric and colour-trace contractions.
    qqu=np.einsum("iab,jcb,ac->ij",eps,eps,I)/(2*sqrt(3))
    ll=np.einsum("ab,cb,ac->",I,I,I)/(3*sqrt(3))
    assert np.allclose(qqu,I/sqrt(3)) and np.isclose(ll,1/sqrt(3))
    h=np.array([.7,.3+.2j,1.1])
    W=np.einsum("ijk,k->ij",eps,h)
    assert np.allclose(np.linalg.svd(W,compute_uv=False),[np.linalg.norm(h)]*2+[0.])


def check_point(z):
    p,H=background(z)
    mat,D=gauge(p,H)
    Y=couplings(p,H)
    x,U=np.linalg.eigh(mat)
    y=np.linalg.eigvalsh(Y.conj().T@Y)
    bare=roots(z)
    assert max(abs(D))<1.e-12
    assert np.allclose(Y,-Y.T)
    assert np.allclose(y,bare,atol=2.e-12,rtol=0.)
    assert np.allclose(x,np.r_[np.zeros(10),bare],atol=2.e-12,rtol=0.)
    # Trace-direction resolvent entering the rank-one Abelian test.
    for s in [.37,1.+.8j,8.]:
        ref=1/(3*s)+sum(1/(6*(s+3*abs(b)**2)) for b in z)
        assert np.isclose(np.sum((U.T@TRACE)**2/(s+x)),ref,rtol=2.e-12)
    return x,y


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    z=np.array([1.,1.,1.,0.])
    x,y=check_point(z)
    print("vector and chiral (one family) squared levels")
    print(np.unique(np.round(x,9),return_counts=True))
    print(np.unique(np.round(y,9),return_counts=True))
    p,H=background(z)
    print("EM and separated colour residuals",
          *(np.linalg.norm(act(p,H,T,Z)) for T,Z in [(EM12,EM8)]+colour_embeddings()))
    if args.check:
        assert np.linalg.norm(act(p,H,EM12,EM8))<1.e-13
        assert all(np.linalg.norm(act(p,H,T,Z))<1.e-13 for T,Z in colour_embeddings())
        assert np.linalg.norm(act(*background(np.ones(4)),EM12,EM8))>.5
        for z in [np.zeros(4),np.exp(1j*pi*np.array([0,0,1,1])/6),
                  np.array([.78,.44j,.523,1.+.133j])]:
            check_point(z)
        verify_yukawa()
        print("PASS")


if __name__=="__main__":
    main()
