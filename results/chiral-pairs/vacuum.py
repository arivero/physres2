#!/usr/bin/env python3
"""A fitted composite effective theory below hypercolour confinement.
GeV, tree convention. The numbers are benchmarks, not a threshold fit.
"""
from argparse import ArgumentParser
from math import cos, sin, sqrt, pi, radians
import numpy as np

GF = 1.1663785e-5
V = 1/sqrt(sqrt(2)*GF)
MW,MZ,MH = 80.362,91.1880,125.13
# Antusch-Hinze-Saad 2510.01312v2 (2.4),(2.5), MS-bar at M_Z
VZ = 248.401
YUK = np.array([[7.04e-6,3.56e-3,.967],[1.54e-5,3.06e-4,.01630],
                [2.77713e-6,5.85042e-4,.0099378]])
# NuFIT 6.0 2410.05380v2 Table 1 IC24+SK normal ordering. Choose m_1=0.
MN = np.array([0.,sqrt(7.49e-5),sqrt(2.513e-3)])*1e-9
MASSES = np.vstack((VZ*YUK/sqrt(2), MN))
MULT = np.array([3,3,1,1])


def unitary(sines,phase):
    s12,s23,s13 = sines
    u,v,w = [sqrt(1-x*x) for x in sines]
    z = complex(cos(phase),sin(phase))
    return np.array([[u*w,s12*w,s13*z.conjugate()],
                     [-s12*v-u*s23*s13*z,u*v-s12*s23*s13*z,s23*w],
                     [s12*s23-u*v*s13*z,-u*s23-s12*v*s13*z,v*w]])


CKM = unitary([.2251,.04193,.00370],1.139)
PMNS = unitary(np.sqrt([.308,.470,.02215]), radians(212.))
LEFT = (np.eye(3),CKM,np.eye(3),PMNS)
Y = [U.conj()@np.diag(2*m/V) for U,m in zip(LEFT,MASSES)]


def matter(h=0.,soft=.3,eps=0.):
    """Trace with colour. B term from trilinear A_i = eps*m_i(vac)."""
    trace = np.zeros(3)
    poles = []
    for mult,M0 in zip(MULT,Y):
        M = M0*(V+h)/2
        # Chiral coordinates with both scalar blocks in one charge sector.
        H = M.conj()@M.T
        R = M.T@M.conj()
        # In this orientation H=U d^2 U^dagger and R=d^2.
        m = np.linalg.svd(M,compute_uv=False)
        B = eps*M.conj()@np.diag(np.linalg.norm(M0*V/2,axis=0))
        S = np.block([[H,B],[B.conj().T,R]])+soft**2*np.eye(6)
        sc = np.linalg.eigvalsh(S)
        trace += mult*np.array([0.,2*sc.sum()-4*np.sum(m**2),
                                2*np.sum(sc**2)-4*np.sum(m**4)])
        poles.append(np.sqrt(np.maximum(0.,sc)))
    return trace,np.array(poles)


def expected(h,soft,eps):
    m0 = MASSES
    m = m0*(V+h)/V
    a = 4*soft**2*3*MULT.sum()
    b = ((8*m*m*soft**2+4*soft**4+4*(eps*m0*m)**2)*MULT[:,None]).sum()
    return np.array([0.,a,b])


def z_width(cap=10.,sw2=1-(MW/MZ)**2):
    b = (1-4*(cap/MZ)**2)**1.5
    k = GF*MZ**3/(6*sqrt(2)*pi)
    # The first column counts colour and flavour. No open top pair.
    groups = [(6,.5,2/3),(9,-.5,-1/3),(3,-.5,-1),(3,.5,0)]
    sc = np.array([k*n*((t-q*sw2)**2+(q*sw2)**2) for n,t,q in groups])
    return sc,2*sc.sum(),b*sc.sum()


def higgs_width():
    total = 0.
    for i,mass in enumerate(MASSES):
        for m in mass:
            if 2*m<MH:
                total += 2*MULT[i]*(2*m*m/V)**2*sqrt(1-4*(m/MH)**2)/(16*pi*MH)
    return total


def checks():
    for h in [-100.,0.,43.]:
        for soft,eps in [(0.,0.),(.3,0.),(0.,.001),(.3,.001)]:
            t,sc = matter(h,soft,eps)
            assert np.allclose(t,expected(h,soft,eps),rtol=3e-9,atol=4e-5)
            m = MASSES*(V+h)/V
            match = np.sqrt(np.sort(np.concatenate(
                [m*m+soft**2+sgn*eps*m*MASSES for sgn in (1,-1)],axis=1),axis=1))
            assert np.allclose(sc,match,rtol=1.e-7,atol=5.e-9)
    for U,mat,m in zip(LEFT,Y,MASSES):
        assert np.allclose(U.conj().T@U,np.eye(3))
        assert np.allclose(U.T@mat,np.diag(2*m/V),atol=1.e-16)
    assert np.isclose(np.linalg.norm(CKM)**2,3.)
    assert np.isclose(np.linalg.norm(PMNS)**2,3.)
    assert z_width()[2]>1.13
    # Relative movement cap for a common fractional squared split.
    top = MASSES.max()
    eps = 2*.3/top-(.3/top)**2
    assert np.isclose(top*(1-sqrt(1-eps)),.3)
    print("PASS")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--matrices",action="store_true")
    args = parser.parse_args()
    print("v, g2, gY, Higgs singlet coupling",V,2*MW/V,2*sqrt(MZ**2-MW**2)/V,sqrt(2)*MH/V)
    print("fermion matching masses",MASSES)
    print("diagonal Yukawa strengths",2*MASSES/V)
    print("Jarlskog", (CKM[0,0]*CKM[1,1]*CKM[0,1].conj()*CKM[1,0].conj()).imag)
    print("charged Koide at MZ",MASSES[2].sum()/np.sqrt(MASSES[2]).sum()**2)
    if args.matrices:
        for i,Yi in enumerate(Y):
            print("u d e nu".split()[i],Yi)
    print("Z benchmark widths",z_width())
    print("scalar h width",higgs_width())
    for soft,eps in [(0.,0.),(.3,0.),(0.,.001)]:
        print("soft, eps, supertraces",soft,eps,expected(0.,soft,eps))
    print("maximum fraction at radius .3",2*.3/MASSES.max()-(.3/MASSES.max())**2)
    if args.check:
        checks()


if __name__=="__main__":
    main()
