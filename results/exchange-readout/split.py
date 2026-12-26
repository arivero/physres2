"""Off-diagonal heavy measurements with unequal messenger masses."""
import numpy as np
from scipy.integrate import quad


def measure(M, beta, gamma, phi):
    # Both orientations give the same diagonal spectral readings.
    c = np.diag(np.asarray(M,dtype=float))
    c[0,1] = beta*phi
    c[1,2] = gamma*phi
    eig,rot = np.linalg.eigh(c@c.T)
    w = rot[1]**2
    r = w@(1/eig)
    return w@eig, r, w@((1/eig-r)**2), w@np.log(eig)


def check_moments(M, beta, gamma):
    phi = np.array([.2,.65,1.3])
    D,R,V,_ = np.array([measure(M,beta,gamma,f) for f in phi]).T
    h = (D[1]-D[0])/(R[1]-R[0])
    d = D[0]-h*R[0]
    b = (d+np.sqrt(d**2+4*h))/2
    u = b*R-1
    kappa = h/b**2
    z = b*b*V/u
    x = (1+u)**2
    slope = (z[1]-z[0])/(x[1]-x[0])
    A = 1/(z[0]-slope*x[0])
    np.testing.assert_allclose([b,A,kappa],[M[1]**2,(M[0]/M[1])**2,
                                           (gamma*M[0]/(beta*M[1]))**2],atol=2.e-10)
    np.testing.assert_allclose(u,(beta*phi/M[0])**2)
    np.testing.assert_allclose([D[2],z[2]],[d+h*R[2],1/A+slope*x[2]])
    if kappa>1.e-10:
        np.testing.assert_allclose(kappa/slope,(M[2]/M[1])**2)
    else:
        assert abs(slope)<1.e-10


def check_sign(A,C3,k,x):
    def integrand(t):
        p = 1+t+k*x*t/(t+C3)-x/(t+A+x)
        return (k*t/(t+C3)-(t+A)/(t+A+x)**2)/p**2
    val,err = quad(integrand,0,np.inf,epsabs=1.e-12)
    def f(z):
        return measure([np.sqrt(A),1.,np.sqrt(C3)],1.,np.sqrt(k),np.sqrt(z))[3]
    h = min(x*.001,1.e-4*(1+x))
    numerical = (8*(f(x+h)-f(x-h))-(f(x+2*h)-f(x-2*h)))/(12*h)
    np.testing.assert_allclose(numerical,val,atol=4.e-8,rtol=3.e-7)
    assert val < -err if k==0 else val > err


if __name__ == '__main__':
    for M in ([.7,1.,2.],[1.2,.9,.4],[2.,1.4,1.7]):
        for gamma in [0.,.5,2.1]:
            check_moments(M,.8,gamma)
    for A in [.3,1.,2.]:
        for C3 in [.5,1.,4.]:
            for k in [0.,max(A,C3,1.)/A]:
                for x in [.01,.45,3.,8.]:
                    check_sign(A,C3,k,x)
    print('9 two-line reconstructions, 72 resolvent derivatives passed.')
