#!/usr/bin/env python3
"""Chiral normalization for odd diquarks in one common static line.
All energies in GeV except the printed static table, which is in MeV.
"""
from argparse import ArgumentParser
from math import exp, pi, sqrt, log
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.special import k1, kv
import sympy as sp

HBARC = .1973269804  # GeV fm
F = .092             # illustrative axial normalization
MPI = .135
# Wagner & Wiese 1104.4921 Tables 1,6 and Appendix A. Same-twist light
# entries uu/dd are distinct from ud+du at finite a. Last three entries
# are dimensionless a*deltaE, measured relative to the same static meson.
ROWS = [(340,.1889,.3519,.4252),(423,.1845,.3878,.3627),
        (485,.2006,.3336,.4621),(525,.2126,.3524,.4327)]


def generators(n):
    for i in range(n):
        for j in range(i+1,n):
            x = sp.zeros(n)
            x[i,j] = x[j,i] = sp.Rational(1,2)
            yield x
            x = sp.zeros(n)
            x[i,j] = -sp.I/2
            x[j,i] = sp.I/2
            yield x
    for i in range(1,n):
        yield sp.diag(*([1]*i+[-i]+[0]*(n-i-1)))/sp.sqrt(2*i*(i+1))


def flav(n,i,j,sign=1):
    m = sp.zeros(n)
    if i==j:
        assert sign==1
        m[i,i] = 1
    else:
        m[i,j],m[j,i] = 1/sp.sqrt(2),sign/sp.sqrt(2)
    return m


def axial(s,t):
    return s*t-t.T*s


def norm(s):
    return sp.simplify(sp.trace(s.H*s))


def charges():
    T = [sp.diag(g,0) for g in generators(2)]
    out = {}
    for pair,(i,j) in {"uu":(0,0),"uc":(0,2),"cc":(2,2)}.items():
        s = flav(3,i,j)
        X = [axial(s,t) for t in T]
        assert all(m.T==-m for m in X)
        w = [norm(m) for m in X]
        out[pair] = w[0]+w[1],w[2],sum(w)
    return out


def spin_check():
    """Check transpose, parity and axial rotation in a Dirac basis."""
    from sympy.physics.matrices import mgamma
    g0,g2,g5 = (mgamma(j) for j in (0,2,5))
    C = sp.I*g2*g0
    V,A = C*g0,C*g0*g5
    assert V.T==V and A.T==-A
    assert g0.T*V*g0==-V and g0.T*A*g0==A
    assert g5.T*V==-A and V*g5==A
    assert g5.T*A==-V and A*g5==V
    for n in (2,3,5):
        T = list(generators(n))
        assert all(sp.trace(t*t)==sp.Rational(1,2) for t in T)
        for i,j in product(range(n),repeat=2):
            s = flav(n,i,j)
            assert sum(norm(axial(s,t)) for t in T)==n-1
            if i<j:
                s = flav(n,i,j,-1)
                assert sum(norm(axial(s,t)) for t in T)==n+1


def split(rows=ROWS):
    for pion,ground,ud,uu in rows:
        yield (pion,*[(state-ground)*HBARC*1000/.079-pion for state in (ud,uu)])


def zero_mode(box,m=MPI,f=F):
    return 1/(2*m*f*f*(box/HBARC)**3)


def finite(box,time,m=MPI,f=F,nmax=18):
    """Tree single-pion term only, infinite time extent. Arguments in fm."""
    p = (2*pi*HBARC/box)*np.arange(-nmax,nmax+1)
    k2 = p**2
    en = np.sqrt(m*m + k2[:,None,None]+k2[None,:,None]+k2[None,None,:])
    return np.sum(np.exp(-en*time/HBARC)/en)/(2*f*f*(box/HBARC)**3)


def infinite(time,m=MPI,f=F):
    t = time/HBARC
    if not m:
        return 1/(4*pi*pi*f*f*t*t)
    return m*k1(m*t)/(4*pi*pi*f*f*t)


def cumulative(omega,m=MPI,f=F):
    if omega<=m:
        return 0.
    k = sqrt(omega**2-m**2)
    return (omega*k-(m**2*log((omega+k)/m) if m else 0.))/(8*pi*pi*f*f)


def spectator(time,m):
    """Free positive-energy spin projection at coincident spatial points."""
    t = time/HBARC
    return m*m*(kv(2,m*t)+k1(m*t))/(4*pi*pi*t)


def null_test():
    """Check the powers and projection on synthetic, dimensionless sources."""
    z = np.array([1.,.6+.1j])
    d = np.array([.1,.4j])
    b = np.array([.2,.9])
    coeff = np.array([-z[1].conjugate(),z[0]])
    assert abs(coeff.conj()@z)<1.e-14
    assert abs(coeff.conj()@b)>.5
    matrix = lambda t: (np.outer(z,z.conj())/t**2+
               2*(np.outer(z,d.conj())+np.outer(d,z.conj()))/t**3+
               6*np.outer(d,d.conj())/t**4)
    for t in (1.,3.,7.):
        assert np.isclose(coeff.conj()@matrix(t)@coeff,6*abs(coeff.conj()@d)**2/t**4)
        assert np.linalg.eigvalsh(matrix(t))[0]>0.


def check():
    spin_check()
    assert [r[-1] for r in charges().values()]==[1,sp.Rational(3,4),0]
    for time in (1.5,2.,4.):
        t = time/HBARC
        raw = quad(lambda w:sqrt(w*w-MPI*MPI)*exp(-t*w)/(4*pi*pi*F*F),
                   MPI,np.inf,epsabs=1.e-13)[0]
        assert np.isclose(raw,infinite(time),rtol=1.e-9,atol=1.e-13)
        m = .28
        free = quad(lambda p:p*p*(1+m/sqrt(p*p+m*m))*exp(-sqrt(p*p+m*m)*t)/
                    (4*pi*pi),0.,np.inf,epsabs=1.e-16)[0]
        assert np.isclose(spectator(time,m),free,rtol=1.e-10,atol=1.e-15)
    for L in (4.,6.,8.):
        assert np.isclose(finite(L,2.),finite(L,2.,nmax=27),rtol=1.e-9)
        assert np.isclose(finite(L,100.)*exp(MPI*100/HBARC),zero_mode(L),rtol=1.e-9)
    assert np.isclose(finite(36.,2.,nmax=80),infinite(2.),rtol=1.e-8)
    assert np.isclose(cumulative(.4),quad(lambda w:sqrt(w*w-MPI*MPI)/(4*pi*pi*F*F),
                                  MPI,.4)[0])
    null_test()
    print("PASS")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    print("charged, neutral, total",charges())
    for line in split():
        print("central excess, MeV",line)
    print("physical extrapolation, two scales, ud and uu")
    for scale,ground,ud,uu in [(.079,430,905,986),(.089,382,803,876)]:
        print(scale,ud-ground-135,uu-ground-135)
    for L in [4.,6.,8.]:
        print("L",L,"mL",L*MPI/HBARC,"pion at rest",zero_mode(L),
              "uc",.75*zero_mode(L),"all modes at 2 fm",finite(L,2.))
    for t in [1.5,2.,3.,4.]:
        print("infinite volume",t,infinite(t),"chiral",infinite(t,0.))
    for w in [.2,.25,.3,.4]:
        print("integral",w,cumulative(w))
    if args.check:
        check()


if __name__=="__main__":
    main()
