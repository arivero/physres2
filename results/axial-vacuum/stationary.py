#!/usr/bin/env python3
"""Stationary propagating-singlet model, analytic elimination and pole tests.
All dimensional quantities use GeV. Inputs are in README, section 1.
"""
import argparse
from itertools import product
from math import sqrt, pi
import numpy as np
from scipy.optimize import root
import sympy as sp

u, v, L, S, y, G = sp.symbols("u v L S y G", real=True)
R = sp.Rational
q, ratio = R("27.42"), R("1.1872")
a, p, k = R("0.1305")/sp.sqrt(8), R(".135")**2, R(".4946")**2
sigma = sp.Matrix([[R("-.0208"), R(".4032")]])
r = 2*ratio-1
c = (2*r*r+1)/(2*r+q)
j = k*(r+1)/(q+1)
ell = (p-j)/(r-1)
t = j-ell
sK2 = (q-1)*(t-ell)/(r-1)
s2 = (sK2+k)/2-y
H = (sK2-k)/2-ell+r*y
w = sp.Matrix([L,L,S])
x = sp.Matrix([u,u,v])
C = sp.Matrix([u*v,u*v,u**2])
det = u*u*v
V = (c*c*y*(w.dot(w)-w.dot(C)**2/C.dot(C))+G*(det-r)**2-2*H*det
     +s2*x.dot(x)-2*t*w.dot(x)-2*(ell-c*y)*w.dot(C))
eta = ell-c*y+c*c*y*w.dot(C)/C.dot(C)
pion = L*(t+eta*v)/u
kaon = (L+S)*(t+eta*u)/(u+v)
basis = (u,v,L,S)
obs = sp.Matrix([sp.log(pion)/2-sp.log(u),sp.log(kaon)/2-sp.log(u),
                 sp.log(u+v)-sp.log(u)])
origin = {u:1,v:r,L:1,S:q}
ev = sp.Matrix([V.diff(x)/2 for x in basis[:2]])


def at(f):
    return sp.expand(f.subs(origin))


def eliminate():
    """Exact necessary polynomial even if the mixed Hessian is singular."""
    assert at(ev) == sp.zeros(2,1) and at(pion)==p and at(kaon)==k
    J = at(ev.jacobian(basis))
    A,B = J[:,:2],J[:,2:]
    T = at(obs.jacobian(basis))
    left = T[2:3,:]-sigma*T[:2,:]
    P = sp.expand(left[:,:2]*B.det()-left[:,2:]*B.adjugate()*A)
    E = sp.Poly(P[0]-2*r*P[1],y)
    print("Q(y) =", E.as_expr().n(12), "\nP2 =", P[1].evalf(10))
    assert E.degree()==2 and not E.as_expr().has(G)
    assert sp.gcd(E,sp.Poly(P[1].diff(G),y)).degree()==0
    assert sp.gcd(E,sp.Poly(B.det(),y)).degree()==0
    viable = []
    for mass2 in sp.nroots(E,n=24,maxsteps=100):
        g2 = -P[1].subs({G:0,y:mass2})/P[1].diff(G).subs({y:mass2})
        print("candidate y,G",float(mass2),float(g2))
        if mass2<=0 or g2<=0:
            continue
        sub = {G:g2,y:mass2}
        response = T[:,2:]-T[:,:2]*A.inv()*B
        R0 = np.array(response.subs(sub),float)
        fit = R0[2]@np.linalg.inv(R0[:2])
        assert np.allclose(fit, np.array(sigma,float), atol=1e-12,rtol=0.)
        print("slopes",fit,"det",np.linalg.det(R0[:2]))
        viable.append((sqrt(float(mass2)),sqrt(float(g2))/float(a)))
    assert len(viable)==1
    return viable[0]


def branch(m,g):
    """Continue at fixed strange mass, without changing soft parameters."""
    args = {y:m*m,G:float(a)**2*g*g,S:q}
    eqs = sp.lambdify((u,v,L),ev.subs(args),modules="numpy")
    Q = sp.lambdify((u,v,L),[pion.subs(args),kaon.subs(args)],modules="numpy")
    xx = [1.,float(r)]
    for l in np.linspace(1.,0.,21):
        rt = root(lambda X:eqs(*X,l).flatten(),xx,tol=1.e-11)
        assert np.linalg.norm(rt.fun)<1e-11
        xx = rt.x
        assert min(xx)>0
    print("L=0",xx,Q(*xx,0.),"Fpi/F",1/xx[0])
    return 1/xx[0]


def spectrum(m,g,check=True):
    """Differentiate the original 12 complex fields, including X and baryons."""
    av,rv,qv,z = float(a),float(r),float(q),float(c)*m
    h0 = float(H.subs(y,m*m))
    soft = float(s2.subs(y,m*m))
    gamma = g/av
    det0 = rv*av**3+h0*av/g**2
    T = float(t)/z
    U = (float(ell)/z-m)/av
    sb = 0.3
    A = sp.diag(z*av,z*av,z*av*qv)
    val = [av,0.,0.,0.,av,0.,0.,0.,rv*av,-m/g,0.,0.]
    fields = sp.symbols("c0:12",real=True)
    loc = dict(zip(fields,val))
    M = sp.Matrix(3,3,fields[:9])
    X,B,Bt = fields[9:]
    W = sp.trace(A*M)+X*(gamma*(M.det()-det0)-B*Bt)
    lin = T*sp.trace(A*M)+U*sp.trace(A*M.cofactor_matrix())
    grad = lambda f:sp.Matrix([f.diff(x) for x in fields])
    num = lambda f:np.array(f.subs(loc),float)
    F = num(grad(W)).reshape(-1)
    ferm = num(sp.hessian(W,fields))
    diag = np.diag([soft]*9+[0.,sb**2,sb**2])
    tad = ferm@F+diag@val-num(grad(lin)).reshape(-1)
    hol = num(sp.hessian(grad(W).dot(sp.Matrix(F))-lin,fields))
    h0mat = ferm.T@ferm+diag
    even,odd = h0mat+hol,h0mat-hol
    sig = np.r_[np.linalg.eigvalsh(even),np.linalg.eigvalsh(odd)]
    ss = sig.sum()-2*np.trace(ferm.T@ferm)
    neutral = np.ix_([0,4,8,9],[0,4,8,9])
    print("a, r, m, g, soft mass, z,T,U,d",av,rv,m,g,sqrt(soft),z,T,U,det0)
    print("max tadpole",max(abs(tad)),"min curvature",sig.min(),"Str",ss)
    print("neutral even, odd, fermion signed eigenvalues")
    for mat in (even,odd,ferm):
        print(np.linalg.eigvalsh(mat[neutral]))
    print("baryon minimum soft mass",sqrt(h0/g-m*m/g**2))
    if check:
        assert max(abs(tad))<1.e-12 and min(sig)>0
        assert np.isclose(ss,2*(9*soft+2*sb**2),rtol=1.e-12)
        for i,j,ps,ff in [(0,1,p,rv*m),(0,2,k,m),(1,2,k,m)]:
            x1,x2 = i*3+j,j*3+i
            vec = np.eye(12)[x1]+np.eye(12)[x2]
            alt = np.eye(12)[x1]-np.eye(12)[x2]
            assert np.allclose(ferm@vec,ff*vec)
            assert np.allclose(odd@vec,float(ps)*vec)
            assert np.allclose(even@alt,float(ps)*alt)
            assert np.allclose(even@vec,(2*(ff**2+soft)-float(ps))*vec)
        # One charged component of each cyclic determinant monomial.
        assert np.isclose(float(W.diff(fields[2],fields[3],fields[7]).subs(loc)),-m/av)
        assert np.isclose(float(W.diff(fields[1],fields[5],fields[6]).subs(loc)),-m/av)


def channel(P,m1,m2,coupling):
    if m1+m2>=P:
        return 0.,0.
    dp,dn = P**2-(m1+m2)**2,P**2-(m1-m2)**2
    pre = coupling**2*sqrt(dp*dn)/(8*pi*P**3)
    return pre*dp,pre*dn


def run(check=False):
    ratio_test = j/p
    tilt = ((2+4*q*r)*t+(2*r+4*q)*ell)/(4*(q-r)**2*(2*r**2+1)/(2*r+q)**2)
    print("J/p, t, ell, K scalar, mmax, smin",
          *map(float,[ratio_test,t,ell,sp.sqrt(sK2),sp.sqrt(tilt),sp.sqrt(s2.subs(y,tilt))]))
    m,g = eliminate()
    spectrum(m,g,check)
    f = branch(m,g)
    amp = m/float(a)/sqrt(2)
    wp = channel(sqrt(float(p)),m,m,amp)
    wk = channel(sqrt(float(k)),m,float(r)*m,amp)
    print("two spin signs for pion, kaon",wp,wk)
    if check:
        assert np.isclose(f,1.0080911686,atol=2e-10,rtol=0.)
        assert wp[0]>.00095 and wk[0]>.0106
        # Sensitivity of the obstruction to the quoted R and q errors.
        vals = []
        for er,eq in product([-1,1],repeat=2):
            R0,Q0 = float(ratio)+er*sqrt(.0059**2+.0084**2),float(q)+eq*.12
            vals.append(2*R0*float(k/p)/(1+Q0))
        print("four J/p corners",vals)
        assert min(vals)>1.
        print("PASS")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    run(parser.parse_args().check)
