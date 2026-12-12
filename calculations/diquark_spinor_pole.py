"""Positive-energy rank-one kernel for a diquark plus a neutral spinor.

MeV. Run python3 calculations/diquark_spinor_pole.py with SciPy and SymPy.
The neutral constituent and the momentum cutoff are model inputs.
"""
from math import hypot, sqrt, asin, cos, sin, sinh, cosh
from scipy.integrate import quad
from scipy.optimize import brentq
import sympy as sp

K = 6*313.85
M = 2*K/3


def mass_identities():
    a, k = sp.symbols("alpha k", real=True)
    d, s, b = (sp.cos(a)/2+sp.sin(a)/(2*sp.sqrt(3)),
               -sp.sin(a)/sp.sqrt(3), -sp.cos(a)/2+sp.sin(a)/(2*sp.sqrt(3)))
    assert sp.trigsimp(d+s+b) == 0
    assert sp.trigsimp(d*d+s*s+b*b-sp.S.Half)==0
    mass = lambda u,v: k*(u+v)**2
    spl = [mass(s,s)-mass(d,b), mass(d,s)-mass(s,b), mass(d,d)-mass(b,b)]
    for expr in (spl[0]-k*sp.sin(a)**2, spl[2]+4*spl[1],
                 spl[2]-2*k*sp.sin(2*a)/sp.sqrt(3),
                 3*spl[2]**2-16*spl[0]*(k-spl[0])):
        assert sp.trigsimp(sp.expand_trig(expr)) == 0
    # Compare independently with the rounded alpha=pi/4 column of EPJC Table 2.
    for expr,rounded in zip(spl,[1255.4-313.85,42.048-585.65,2342.61-168.192]):
        assert abs(float(expr.subs({a:sp.pi/4,k:K}))-rounded)<.02
    print("Signed sextet splitting identities and pi/4 column passed")
    for sign in (1,-1):
        alpha=asin(sqrt(3)*(1/sqrt(6)-sign*sqrt(.51099895069/K)))
        X=3*(sqrt(K/6)-sign*sqrt(.51099895069))**2
        radius=2*sqrt(X*(K-X)/3)
        z=[cos(alpha)/2+sin(alpha)/(2*sqrt(3)), -sin(alpha)/sqrt(3),
           -cos(alpha)/2+sin(alpha)/(2*sqrt(3))]
        masses=sorted(K*(v+u)**2 for i,v in enumerate(z) for u in z[:i+1])
        assert abs(2*K*abs(z[0]**2-z[2]**2)-radius)<1.e-9
        if sign==1:
            assert abs(masses[-1]-2388.9)<.1 and abs(masses[-2]-1156.1)<.1
            assert (masses[-1]-masses[-2])/2>616
        print("electron root, angle and minimum labelled radius",sign,alpha,radius)


def integral(m,n,E,L,mode=0):
    """J, its E derivative, or the numerator for the Feynman-Hellmann slope."""
    def value(p):
        em,en=hypot(p,m),hypot(p,n)
        den=(m+n-E)+p*p/(em+m)+p*p/(en+n)
        if mode==0:
            return p*p/den
        return p*p/den**2 * (1 if mode==1 else m/em)
    return quad(value,0,L,epsabs=1e-8,epsrel=1e-12)[0]


def matched_partner(m,n,L,invG):
    if integral(m,n,m+n,L)<=invG:
        return None
    return brentq(lambda E:integral(m,n,E,L)-invG,0,m+n,xtol=1.e-10)


def compare(L):
    threshold=lambda n:integral(0,n,n,L)-integral(M,n,M,L)
    ncrit=brentq(threshold,0,M)
    print(f"Cutoff {L:g}, critical neutral mass {ncrit:.8f}")
    for n in (100.,200.,300.):
        invG=integral(M,n,M,L)
        assert abs(matched_partner(M,n,L,invG)-M)<1.e-8
        other=matched_partner(0,n,L,invG)
        assert (other is not None)==(n>ncrit)
        # Keep the same interaction on the two shifted input masses.
        slope=integral(M,n,M,L,2)/integral(M,n,M,L,1)
        h=.01
        finite=(matched_partner(M+h,n,L,invG)-matched_partner(M-h,n,L,invG))/(2*h)
        assert 0<slope<1 and abs(slope-finite)<1.e-8
        if other is not None:
            assert 0<other<n
            # At m=0 use an independent radial change p=n*sinh(u).
            upper=sp.asinh(L/n)
            check=quad(lambda u:n**3*sinh(u)**2*cosh(u)/(n*(sinh(u)+cosh(u))-other),
                       0,float(upper),epsrel=1e-12)[0]
            assert abs(check/invG-1)<1.e-10
        print("n",n,"pole at zero scalar mass",other,"heavy-channel slope",slope)
    return ncrit


if __name__=="__main__":
    mass_identities()
    critical=[compare(L) for L in (200.,300.,450.)]
    assert critical[0]<critical[1]<critical[2]
