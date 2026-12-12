#!/usr/bin/env python3
"""A complete finite one-loop shell for a canonical meson background.

Run with Python, SymPy and mpmath. This is the 12-field model, not the
16-field Higgs example. The variable c is sqrt(2) Re Phi_ij in MeV.
"""
import argparse
from mpmath import mp
from supertrace_by_charge import block, close, derivatives, trace


def matrices(Z, i, j, soft, c):
    light = list(map(mp.mpf, ("2.16", "4.67", "93.4")))
    k = mp.mpf(300)
    C = k**2*mp.root(mp.fprod(light), 3)
    phi = mp.matrix(16, 1)
    for r in range(3):
        phi[4*r] = C/(Z*light[r])
    phi[9] = -Z**4*C/k**6
    phi[3*i+j] = c/mp.sqrt(2)
    _, W, L = derivatives()(Z, k, *light, 0, 0, 0, *phi)
    idx = list(range(12))
    W, L = (block(m, idx, idx) for m in (W, L))
    F = W.T*W
    H = F+mp.diag([soft]*9+[0]*3)
    return H+L, H-L, F


def I(x, a, b):
    return b-a-x*mp.log((b+x)/(a+x))


def J(x, y, a, b):
    if abs(x-y) < mp.mpf("1e-36")*max(abs(x), abs(y), 1):
        return mp.log((b+x)/(a+x))+x/(b+x)-x/(a+x)
    return (I(x, a, b)-I(y, a, b))/(y-x)


def shell(base, first, second, a, b):
    vals, U = mp.eigsy(base)
    D = U.T*first*U
    H = U.T*second*U
    direct = mp.fsum(H[i,i]*I(x, a, b) for i,x in enumerate(vals))
    bubble = mp.fsum(D[i,j]**2*J(x,y,a,b) for i,x in enumerate(vals)
                     for j,y in enumerate(vals) if D[i,j])
    return direct-bubble


def evaluate(Z, i, j, soft, lo, hi, check_det=False):
    a,b = mp.mpf(lo)**2,mp.mpf(hi)**2
    Z=mp.mpf(Z)
    def mat(t):
        return matrices(Z,i,j,soft,t)
    # Each entry polynomial is at most quadratic in c, since the determinant
    # is multilinear. The stencil has no truncation error here.
    base = mat(0)
    plus,minus=mat(1),mat(-1)
    weights = (1,1,-2)
    result = quad = logmoment = mp.mpf(0)
    for w,G,P,N in zip(weights,base,plus,minus):
        D=(P-N)/2
        H=P+N-2*G
        quad += w*trace(H)
        logmoment += 2*w*trace(D*D+G*H)
        result += w*shell(G,D,H,a,b)
    close(quad,0)
    if check_det:
        # Independent check at an interior momentum, using direct determinants.
        t=mp.sqrt(a*b)
        def logdet(x):
            return mp.fsum(w*mp.log(mp.det(t*mp.eye(12)+M)) for w,M in zip(weights,mat(x)))
        h=mp.mpf('1e-15')
        numerical=(logdet(h)-2*logdet(0)+logdet(-h))/h**2
        expected=0
        for w,G,P,N in zip(weights,base,plus,minus):
            R=(t*mp.eye(12)+G)**-1
            X=R*(P-N)/2
            expected+=w*trace(R*(P+N-2*G)-X*X)
        if abs(expected-numerical)>mp.mpf('1e-22')*max(1,abs(expected)):
            raise ArithmeticError("log determinant derivative mismatch")
    return result/(32*mp.pi**2), logmoment


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="test determinant and shell additivity")
    args=parser.parse_args()
    with mp.workdps(90):
        print("Z [MeV], pair, k1, k2, curvature(t=0), curvature(t=92^2), difference, change of log moment")
        for Z in (1,300):
            for i,j,name in [(0,1,"ud"),(0,2,"us"),(1,2,"ds")]:
                for a,b in [(1,100),(100,300)]:
                    u, m0=evaluate(Z,i,j,0,a,b,args.check)
                    v, m1=evaluate(Z,i,j,92**2,a,b,args.check)
                    print(Z,name,a,b,*(mp.nstr(x,11) for x in (u,v,v-u,m1-m0)))
                    # Soft contribution to d² Str M⁴ from differentiating 4 tr W†W S.
                    light = list(map(mp.mpf, ("2.16","4.67","93.4")))
                    C=300**2*mp.root(mp.fprod(light),3)
                    spectator=C/(Z*light[3-i-j])
                    x=-Z**4*C/300**6
                    close(m1-m0,4*92**2*(spectator**2+4*x**2)/Z**2)
            if args.check:
                E=lambda a,b:evaluate(Z,0,1,92**2,a,b)[0]
                close(E(1,300),E(1,100)+E(100,300))
        print("PASS")


if __name__ == "__main__":
    main()
