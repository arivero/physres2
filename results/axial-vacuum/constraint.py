#!/usr/bin/env python3
"""A determinant constraint and a two-flavour infrared matching scout.
GeV, F_pi convention 92 MeV. The strange mass is held fixed on the path.
"""
from argparse import ArgumentParser
from dataclasses import dataclass
from math import exp, log, pi, sqrt
from itertools import product
import numpy as np
from scipy.optimize import brentq

MP, MK, FP = .135,.4946,.1305/sqrt(2)
R, Q = 1.1872,27.42
SP, SK = -.0208,.4032
C0 = 4*pi
XI = (MP/FP/C0)**2


def log_terms(ratio=MP/FP, scale=C0):
    xi = (ratio/C0)**2
    ell = 2*xi*log(ratio/scale)
    return xi,ell,2*(ell+xi)


@dataclass
class Constraint:
    counter: float
    scale: float = C0
    ratio: float = R
    q: float = Q
    sp: float = SP
    sk: float = SK

    def __post_init__(self):
        xi,f,fp = log_terms(scale=self.scale)
        self.logshift = f
        self.a = FP*exp(f)/2
        self.r = r = 2*self.ratio*exp(-5*f/8-self.counter*xi)-1
        self.p = p = MP**2*exp(-f/2)
        self.k = k = MK**2
        self.sp0 = (self.sp+(self.sk-5/8)*fp-2*self.counter*xi)/(1-5*fp/4)
        q = self.q
        j = k*(1+r)/(1+q)
        self.ell = ell = (p-j)/(r-1)
        self.t = t = j-ell
        self.D = 1+2*r**2
        self.sk2 = (q-1)*(t-ell)/(r-1)
        self.avg = (self.sk2+k)/2
        self.sprule = -self.sk*(1+r)*(t-ell)/((1+q)*(t*r-ell))

    def solve_mass(self):
        r,q,t,ell = self.r,self.q,self.t,self.ell
        ap = -3/2-ell*r/self.p
        ak = -1+ell/(2*(t+ell))-(1-2*r)/(2*(1+r))
        b = -3*r/(1+r)
        self.stiffness = -4*(1+q)*(t*r-ell)*(b-self.sp0*ap-self.sk*ak)/self.sk
        intercept = self.avg*(2+10*r*r)-6*t*r*q-2*ell*(2*r+q)
        slope = 4*(1-r*r)-16*(1-r*r)**2/self.D
        self.y = (self.stiffness-intercept)/slope
        self.soft2 = self.avg-self.y
        return self

    def det_norm(self,u):
        r = self.r
        return 2*r**2/u**2+u**4, 4*(u**3-r**2/u**3),12*(u*u+r*r/u**4)

    def gradient(self,u,l,s):
        r = self.r
        d,dp,dpp = self.det_norm(u)
        return (self.y*self.D**2*dp/(2*d*d)+self.soft2*(2*u-2*r*r/u**5)
                -2*self.t*(l-s*r/u**3)-2*self.ell*(s*u-l*r/u**2))

    def curvature(self,u,l,s):
        r = self.r
        d,dp,dpp = self.det_norm(u)
        return (self.y*self.D**2*(dpp-2*dp*dp/d)/(2*d*d)+self.soft2*(2+10*r*r/u**6)
                -6*self.t*s*r/u**4-2*self.ell*(s+2*l*r/u**3))

    def solve_u(self,l,s):
        return brentq(self.gradient, .96,1.04,args=(l,s),xtol=5.e-15)

    def observables(self,l,s):
        u = self.solve_u(l,s)
        v = self.r/u**2
        mp = sqrt(l*(self.t+self.ell*v)/u)
        mk = sqrt((l+s)*(self.t+self.ell*u)/(u+v))
        fp = 2*self.a*u
        if not mp:
            return np.array([0.,mk/fp,(u+v)/(2*u),fp])
        # Solve the implicit definition of the physical mass ratio.
        def equate(X):
            _,f,_ = log_terms(X,self.scale)
            return log(X)-5*f/4-log(mp/fp)
        X = brentq(equate,mp/(2*fp),mp*2/fp,xtol=5e-15)
        xi,f,_ = log_terms(X,self.scale)
        return np.array([X,mk/fp*exp(f),(u+v)/(2*u)*exp(5*f/8+self.counter*xi),fp*exp(-f)])

    def masses(self,l=1.):
        """Eight complex chiral tangents, no normal field or singlet multiplier."""
        s = self.q
        u = self.solve_u(l,s)
        v = self.r/u**2
        p = l*(self.t+self.ell*v)/u
        k = (l+s)*(self.t+self.ell*u)/(u+v)
        m = sqrt(self.y)*self.D/self.det_norm(u)[0]
        fp,fk,f8 = m*v,m*u,3*m*v/(1+2*(v/u)**2)
        scalar = [(p,2*(self.soft2+fp*fp)-p),(k,2*(self.soft2+fk*fk)-k),
                  ((self.t*(2*l*u+4*s*v)+self.ell*(2*l*u*v+4*s*u*u))/(2*u*u+4*v*v),
                   self.curvature(u,l,s)/(2+4*(v/u)**2))]
        return np.sqrt(np.array(scalar)), np.array([fp,fk,f8])

    def summary(self):
        if self.y<=0:
            return {"mass2":self.y}
        bos,ferm = self.masses()
        return dict(counter=self.counter, y=self.y, soft2=self.soft2,
                    mass_K=ferm[1],mass8=ferm[2],threshold=ferm[1]+ferm[2]-MK,
                    F_ratio=FP/self.observables(0.,self.q)[3], eta=bos[2,0])

    def chiral(self):
        u = self.solve_u(0.,self.q)
        v = self.r/u**2
        df = 2*(self.t-self.ell*v)/u/self.curvature(u,0.,self.q)
        # df = d log u / dL at L=0
        C = (self.t+self.ell*v)/u
        slope_m = (-1-2*self.ell*v/(self.t+self.ell*v))*df
        f = 2*self.a*u
        xi0 = C/(4*pi*f)**2
        common = 2*log(self.scale*f/.13957039)
        return dict(F=f,C=C,log_coefficient=3*C*C/(64*pi**2),
                    l4=common+df/xi0,l3=common-2*slope_m/xi0)


def fit(**kw):
    def error(counter):
        trial = Constraint(counter,**kw)
        return trial.sprule-trial.sp0
    ct = brentq(error,0.,2.5,xtol=2.e-14)
    return Constraint(ct,**kw).solve_mass()


def eta_widths(model,mass=None):
    """Two off-diagonal K pairs (Dirac), one diagonal Majorana pair."""
    bos,ferm = model.masses()
    m = bos[2,0] if mass is None else mass
    F8 = 2*model.a*sqrt(model.D)
    kap = (1-4*model.r**2)/model.D
    return [n*g*g*m*sqrt(max(0.,1-4*(s/m)**2))/(8*pi)
            for s,n,g in [(ferm[1],2.,ferm[1]/F8),(ferm[2],.5,2*kap*ferm[2]/F8)]]


def transport(model):
    """Differentiate the complex fermion Hessian in a parallel tangent frame."""
    m,r,D = sqrt(model.y),model.r,model.D
    kap = (1-4*r*r)/D
    def tensors(t):
        v = np.array([1.,1.,r])*np.exp(1j*t*np.array([1.,1.,-2.]))
        normal = np.prod(v)/v
        tangent = v*np.array([1.,1.,-2.])*np.exp(-1j*kap*t)/sqrt(2*D)
        assert abs(normal@tangent)<1.e-13
        assert np.isclose(tangent.conj()@tangent,1.)
        W = -m*np.array([[0.,v[2],v[1]],[v[2],0.,v[0]],[v[1],v[0],0.]])
        return tangent, tangent@W@tangent, m*v[1]
    eps = 1.e-5
    tm,sm,km = tensors(-eps)
    tp,sp,kp = tensors(eps)
    t0,s0,k0 = tensors(0.)
    assert abs(t0.conj()@(tp-tm)/(2*eps))<1.e-10
    assert np.isclose(s0,3*r*m/D)
    assert np.isclose((sp-sm)/(2*eps),-2j*kap*s0,rtol=1.e-8)
    assert np.isclose((kp-km)/(2*eps),1j*k0,rtol=1.e-8)


def check():
    model = fit()
    transport(model)
    assert min(eta_widths(model))>0.035
    assert max(eta_widths(fit(scale=9.3)))==0.
    assert abs(model.gradient(1.,1.,Q))<2e-14
    assert abs(model.curvature(1.,1.,Q)-model.stiffness)<2e-12
    assert np.allclose(model.observables(1.,Q),[MP/FP,MK/FP,R,FP],rtol=1.e-13)
    # Independent finite differences solve for the shifted vacuum and
    # redo the implicit log matching at every step.
    eps = 2.e-5
    def move(d):
        return np.log(model.observables(exp(d[0]),Q*exp(d[1])))
    F = np.array([(move(d)-move(-d))/(2*eps) for d in eps*np.eye(2)]).T
    slopes = F[2]@np.linalg.inv(F[:2])
    assert np.allclose(slopes,[SP,SK],rtol=2.e-8,atol=1.e-10)
    print("finite-difference slopes",slopes)
    for l in np.linspace(0.,1.,41):
        u = model.solve_u(l,Q)
        bos,ferm = model.masses(l)
        assert np.all(ferm>0.) and np.all(bos[1:,:]>0.) and bos[0,1]>0.
        assert (bos[0,0]>0.) == (l>0.)
        # Vector orbit formula for nondegenerate light and strange condensates.
        assert np.isclose(bos[1,1]**2,(Q-l)*(model.t-model.ell*u)/(model.r/u**2-u))
    assert np.isclose(model.summary()["threshold"],.004943,atol=1.e-6)
    assert fit(q=Q+.12).summary()["threshold"]<0.
    assert fit(ratio=R+np.hypot(.0059,.0084)).y<0.
    print("PASS")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    res = fit()
    print("parameters",vars(res))
    print("observables",res.summary(),"chiral",res.chiral())
    print("tree scalar P,S rows and fermions",*res.masses())
    r = 2*R-1
    j = MK**2*(1+r)/(1+Q)
    ell = (MP**2-j)/(r-1)
    t = j-ell
    print("tree ratio rule without loop",-SK*(1+r)*(t-ell)/((1+Q)*(t*r-ell)))
    print("eta widths",eta_widths(res),eta_widths(res,.547862))
    for title,fn in [("pair closure",lambda m: 2*m["mass8"]-m["eta"]),
                     ("Fpi/F at 1.055",lambda m:m["F_ratio"]-1.055),
                     ("kaon closure",lambda m:m["threshold"])]:
        print(title,brentq(lambda c:fn(fit(scale=c).summary()),7.,16.))
    print("example",fit(scale=9.3).summary())
    print("threshold q",brentq(lambda q:fit(q=q).summary()["threshold"],Q,Q+.12))
    print("ceiling on R",brentq(lambda r:fit(ratio=r).y,R,R+.011))
    for scale in [8.35,10.,12.,4*pi,13.,14.]:
        print("scale",scale,fit(scale=scale).summary())
    for ratio,q in product([R-np.hypot(.0059,.0084),R,R+np.hypot(.0059,.0084)],
                           [Q-.12,Q,Q+.12]):
        print("input",ratio,q,fit(ratio=ratio,q=q).summary())
    if args.check:
        check()


if __name__=="__main__":
    main()
