"""Finite two-column alternative to the inverse branch in exchange-readout.

Check the charge inventory, homogeneous trace, source residues, and full
30 by 29 Higgs mixing for both selector choices. NumPy and SymPy only.
"""
from itertools import combinations_with_replacement
from math import sqrt
import numpy as np
import sympy as sp


def add(a,b):
    v=tuple(x+y for x,y in zip(a,b))
    return (v[0]%24,)+v[1:]


def inventory():
    # q24, signed charge, sigma, R-link, eta. Drop the unused tau charge.
    links=dict(R=(0,0,0,1,0), T=(8,0,0,0,0), Tb=(16,0,0,0,0),
               U=(18,0,0,0,0), Ub=(6,0,0,0,0))
    higgs=dict(H=(0,0,0,0,0), H2=(4,0,0,1,1))
    for j in (1,-1):
        suffix='+' if j==1 else '-'
        for name,charge in dict(X=(0,j,0,0,0), P=(2,j,0,0,0),
                s=(0,2*j,2,0,0), V=(1,j,1,0,0), D=(1,j,1,1,0),
                K=(2,3*j,2,0,0), W=(0,-j,0,1,0), C=(2,j,0,1,0),
                e=(0,-2*j,0,0,1)).items():
            links[name+suffix]=charge
        higgs['H0'+suffix]=(0,-2*j,0,0,1)
        higgs['H1'+suffix]=(2,-j,0,0,1)
    # Candidates before projection to the sites and the D4 representations.
    def terms(q):
        return {k for k,v in links.items() if v==q} | {
            '*'.join(sorted((k,l))) for k,l in combinations_with_replacement(links,2)
            if add(links[k],links[l])==q}
    checks={
        (4,0,0,0,0):{'P+*P-'},
        (2,0,0,0,0):{'P+*X-','P-*X+','T*U'},
        (0,0,2,0,1):{'e+*s+','e-*s-'},
        (0,4,2,0,1):{'e-*s+'},
        (2,2,2,0,0):{'V+*V+','K+*X-'},
        (2,2,2,1,0):{'D+*V+','K+*W+'},
        links['C+']:{'C+','P+*R'},
        links['D+']:{'D+','R*V+'},
        links['K+']:{'K+','P+*s+'},
        links['W+']:{'W+','R*X-'},
    }
    for q,expected in checks.items():
        assert terms(q)==expected,(q, terms(q))
    expected={'H0+':{'H*e+'},'H1+':{'H0+*P+'},
              'H2':{'H1+*C+','H1-*C-'}}
    for target,allowed in expected.items():
        candidates={a+'*'+b for a,x in higgs.items() for b,y in links.items()
                    if add(x,y)==higgs[target]}
        assert candidates==allowed, (target,candidates)
    print("Charge tests before site and column projections passed")


def exact():
    # Rational example in units F=1. The frame columns have equal length.
    a,b=sp.Matrix([1,-1,0]),sp.Matrix([0,1,-1])
    L=2*a*a.T+b*b.T
    R=4*sp.eye(3)-L
    assert (L*R).trace()==0
    assert L.rank()==2 and R.rank()==3
    for v in (L,R):
        assert 3*(v*v).trace()==2*v.trace()**2
    weights=[]
    for val,n,basis in L.eigenvects():
        assert n==1
        if val:
            w=basis[0].normalized()
            weights.append((val, w))
    u,v=[sp.sqrt(lam/2)*e for lam,e in weights]
    frame=sp.Matrix.hstack(u+v,u-v)
    assert sp.simplify(frame*frame.T-L)==sp.zeros(3)
    gram=sp.simplify(frame.T*frame)
    assert gram[0,0]==gram[1,1]==3
    assert sp.simplify(gram[0,1]**2)==3
    for val,w in weights:
        assert sp.simplify((w.dot(frame[:,0]))**2/3-val/6)==0
    print("Gram matrix, exchange and source weights verified")
    return [np.asarray(c,dtype=float) for c in (L,-R)]


def higgs(links,choice):
    # All mass parameters and polarizations in units of F.
    selectors=np.eye(2)[choice]
    A=np.zeros((29,30))
    A[:2,0]=-selectors
    A[:2,1:3]=np.eye(2)
    for k,p in enumerate(links):
        pos=slice(3+9*k,12+9*k)
        A[pos.start-1:pos.stop-1,pos]=np.eye(9)
        A[pos.start-1:pos.stop-1,1+k]=-p.flatten()
        A[20:,pos]=-np.kron(np.eye(3),p)
    A[20:,21:]=np.eye(9)
    # Nontrivial positive and family-independent kinetic factors on links.
    for z in [(1,1,1,1),(3,2,5,7)]:
        metric=np.repeat(z,[1,2,18,9])
        kernel=A/np.sqrt(metric)
        _,singular,vt=np.linalg.svd(kernel,full_matrices=True)
        assert singular[-1]>0.01
        h=vt[-1]/np.sqrt(metric)
        h*=np.sign(h[0])
        p=links[choice]
        normal=sqrt(z[0]+z[1]+z[2]*np.sum(p*p)+z[3]*np.sum((p@p.T)**2))
        np.testing.assert_allclose(h[-9:].reshape(3,3),p@p.T/normal,atol=2e-14)
        vals=np.linalg.eigvalsh(p@p.T)
        roots=np.sqrt(np.maximum(0,vals))
        if choice:
            roots[0]*=-1
        else:
            assert abs(vals[0])<1e-12
            roots[0]=0
        assert abs(roots@roots/roots.sum()**2-2/3)<1e-12
    print("Finite matching passed on branch",choice)


if __name__=="__main__":
    inventory()
    matrices=exact()
    for branch in (0,1):
        higgs(matrices,branch)
