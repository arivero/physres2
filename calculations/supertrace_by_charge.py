#!/usr/bin/env python3
"""Full charged Dirac blocks and neutral Hessian in the 16-field example.

From the repo root, python3 calculations/supertrace_by_charge.py [--write].
The historical numbers correspond to the explicit matching convention
Z = 1 MeV below. No pole or vacuum interpretation of this background.
"""
import argparse
from functools import lru_cache
from pathlib import Path

from mpmath import mp
import sympy as sy

OUT = Path(__file__).resolve().parents[1]/"results"/"supertrace_by_charge.md"
N = 16
PLUS = [1, 2, 12]
MINUS = [3, 6, 15]
ZERO = [i for i in range(N) if i not in PLUS+MINUS]


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def block(a, i, j):
    return mp.matrix([[a[k, l] for l in j] for k in i])


def trace(a):
    return mp.fsum(a[i, i] for i in range(a.rows))


def norm2(a):
    return mp.fsum(x*x for x in a)


def close(x, y, scale=1):
    if abs(x-y) > mp.mpf("1e-35")*max(abs(x), abs(y), scale):
        raise ArithmeticError((x, y))


@lru_cache(maxsize=1)
def derivatives():
    # Keep coefficients exact through differentiation. Every field has
    # dimension one. Z is the missing dimensionful conversion factor.
    z = sy.symbols("z0:16", real=True)
    m = sy.Matrix(3, 3, z[:9])
    x, b, bt, hp, hu, hd, hm = z[9:]
    Z = sy.symbols("Z", positive=True)
    scale = sy.symbols("Lambda", positive=True)
    mu, md, ms, yc, yb, lam = sy.symbols("mu md ms yc yb lam")
    w = (Z*(mu*z[0]+md*z[4]+ms*z[8]+yc*hu*z[4]+yb*hd*z[8])
         + x*(m.det()/Z-b*bt-scale**6/Z**4+lam*(hu*hd-hp*hm)))
    grad = sy.Matrix([w.diff(i) for i in z])
    W = grad.jacobian(z)
    hol = sy.zeros(N)
    for i, t in enumerate(z):
        hol += grad[i]*W.diff(t)
    return sy.lambdify([Z, scale, mu, md, ms, yc, yb, lam, *z],
                       (grad, W, hol), modules="mpmath")


def benchmark(unit="1", xi="0"):
    Z, xi = mp.mpf(unit), mp.mpf(xi)
    light = list(map(mp.mpf, ("2.16", "4.67", "93.4")))
    scale, v, f = mp.mpf(300), mp.mpf(246220), mp.mpf(92)
    lam = mp.mpf(".72")
    yc, yb = 2540/v, 8360/v
    h = v/mp.sqrt(2)
    det = scale**6-lam*h*h*Z**4
    check(det>0, "chosen real positive background does not exist")
    c = mp.root(det*mp.fprod(light), 3)
    phi = mp.matrix(N, 1)
    for i in range(3):
        phi[4*i] = c/(light[i]*Z)
    phi[9] = -Z**4*c/det
    phi[13] = phi[14] = h
    grad, W, hol = derivatives()(Z, scale, *light, yc, yb, lam, *phi)
    close(grad[9], 0)
    # This zero is known algebraically. Do not retain cancellation noise.
    grad[9] = 0
    q = [1 if i in PLUS else -1 if i in MINUS else 0 for i in range(N)]
    soft = mp.diag([(f*f if i < 9 else 0)+q[i]*xi for i in range(N)])
    herm = W.T*W+soft
    for i in range(N):
        for j in range(N):
            if q[i]+q[j]:
                close(W[i,j], 0)
                close(hol[i,j], 0)
            if q[i]!=q[j]:
                close(herm[i,j], 0)
    # Nonzero at the reference point. This is half the derivative with
    # respect to the real background entries, including the soft term.
    tadpole = W.T*grad+soft*phi
    # Independent diagonal evaluation of the charged Dirac masses and B terms.
    for i,j,k in [(1,3,8), (2,6,4)]:
        close(W[i,j], -phi[9]*phi[k]/Z)
        close(hol[i,j], -phi[9]*grad[k]/Z)
    close(W[12,15], -lam*phi[9])
    return W, soft, hol, f, tadpole


def eig(a):
    return sorted(mp.eigsy(a,eigvals_only=True))


def moment(scalars, fermions, k, real=1, spin=2):
    return mp.fsum([real*x**k for x in scalars]+[-spin*y**(2*k) for y in fermions])


def spectrum(unit="1", xi="0"):
    W, soft, hol, f, tadpole = benchmark(unit, xi)
    # Real symmetric W and hol at the specified real background.
    # Combine the positively charged fields and conjugates of the negative
    # ones into ONE Hermitian sector. Each eigenmode is complex.
    C = block(W, PLUS, MINUS)
    L = block(hol, PLUS, MINUS)
    Fcharged = sorted(mp.svd(C,compute_uv=False))
    h = W.T*W+soft
    hc = block(h, PLUS+MINUS, PLUS+MINUS)+block(hol, PLUS+MINUS, PLUS+MINUS)
    Scharged = eig(hc)
    Fneutral = sorted(abs(t) for t in eig(block(W,ZERO,ZERO)))
    Sneutral = sorted(eig(block(h+hol,ZERO,ZERO))+eig(block(h-hol,ZERO,ZERO)))
    # Full matrix cross-check before taking any traces. Do not discard
    # negative curvatures or limit the comparison to a few light levels.
    Ffull = sorted(abs(t) for t in eig(W))
    Sfull = sorted(eig(h+hol)+eig(h-hol))
    for x,y in zip(Ffull,sorted(Fneutral+Fcharged*2),strict=True):
        close(x,y)
    for x,y in zip(Sfull,sorted(Sneutral+Scharged*2),strict=True):
        close(x,y)
    charged = [moment(Scharged,Fcharged,k,2,4) for k in (1,2)]
    neutral = [moment(Sneutral,Fneutral,k) for k in (1,2)]
    close(charged[0],8*f*f)
    close(neutral[0],10*f*f)
    close(neutral[1]+charged[1], 4*trace(W.T*W*soft)+2*norm2(hol)+2*norm2(soft))
    sc = block(soft,PLUS+MINUS,PLUS+MINUS)
    close(charged[1],4*trace(block(W.T*W,PLUS+MINUS,PLUS+MINUS)*sc)
          +4*norm2(L)+2*norm2(sc))
    return dict(charged=charged,neutral=neutral,tadpole=mp.norm(tadpole),f=f,
                fc=Fcharged,sc=Scharged,fn=Fneutral,sn=Sneutral,hol=L)


def fmt(v, digits=13):
    return mp.nstr(v,digits,min_fixed=-4,max_fixed=5)


def render(out):
    c,n=out["charged"],out["neutral"]
    s = r"""# Charge-resolved supertrace in the 16-field example

**Corrected 12 December 2026.** The charged fermion entries of the March calculation were obtained by projecting the mass matrix onto equal charges. This erased every allowed charged Dirac mass. The quadratic supertrace survived the mistake. The claimed charged masslessness, absence of holomorphic mixing and identity for all higher moments do not survive. The old calculation is preserved at [fc9478b](https://github.com/arivero/physres2/blob/fc9478b4f33bb9645a0a4d063774193e1ca91b53/results/supertrace_by_charge.md).

## Scope and normalization

This is a numerical check of the specified canonical polynomial, with the electroweak and strong vector multiplets omitted. It retains unbroken electric charge. Electroweak completion and the kinetic metric of the confined variables are additional inputs. The diagonal background is **not stationary** for the potential being differentiated. The eigenvalues below are curvatures there, not a physical spectrum.

Use dimension-one chiral coordinates $\Phi,X,B,\tilde B,H_u,H_d$. In terms of the holomorphic meson, baryons and constraint multiplier the convention is $M_{\rm hol}=Z\Phi$, $B_{\rm hol}=Z^2 B$, $\tilde B_{\rm hol}=Z^2\tilde B$, $X_{\rm hol}=X/Z^4$. At $Z=1$ MeV this reproduces the old numerical coefficients with explicit units. The same choice for all conversion scales and a propagating canonical $X$ are assumptions. A Lagrange multiplier without a kinetic term is a different calculation.

$$
 W= Z\left(\sum_i m_i\Phi_{ii}+y_c H_u^0\Phi_{dd}+y_b H_d^0\Phi_{ss}\right)
 +X\left(\frac{\det\Phi}{Z}-B\tilde B-\frac{\Lambda^6}{Z^4}
          +\lambda(H_u^0H_d^0-H_u^+H_d^-)\right).
$$

Use $\Lambda=300$ MeV, $v=246220$ MeV, $m_i=(2.16,4.67,93.4)$ MeV, $y_c=2540\,{\rm MeV}/v$, $y_b=8360\,{\rm MeV}/v$, $\lambda=0.72$ and $H_u^0=H_d^0=h=v/\sqrt2$. Write $D=\Lambda^6-\lambda h^2 Z^4$ and $c=(D\prod m_i)^{1/3}$. Evaluate at $\Phi_{ii}=c/(m_i Z)$, $X=-Z^4 c/D$, all other entries zero. The only explicit soft term is $f^2\operatorname{tr}\Phi^\dagger\Phi$, $f=92$ MeV.

For real data write $W_2=(W_{ij})$, $S$ for the added Hermitian soft block, $L_{jk}=\sum_i W_i^* W_{ijk}$ and $H=W_2^\dagger W_2+S$. The tadpole norm $\|W_2^\dagger W'+S\phi\|$ is **TADVALUE MeV³**. A vanishing constraint $W_X$ does not imply a stationary point. Gauge D terms, if present, must also be differentiated.

## Opposite charges belong together

The chiral lists are $+=(\Phi_{ud},\Phi_{us},H_u^+)$ and $-=(\Phi_{du},\Phi_{su},H_d^-)$. Their fermionic matrix has off-diagonal block $C=(W_2)_{+-}$, with entries $-X\Phi_{ss}/Z,-X\Phi_{dd}/Z,-\lambda X$. The masses are singular values of $C$. The scalar matrix in the basis $(\phi_+,\phi_-^*)$ has diagonal blocks $H_{++},H_{--}^T$ and off-diagonal block $L_{+-}^*$. For example $L_{ud,du}=-X W_{ss}^*/Z$ when $W_X=0$, where $W_{ss}$ here denotes the first derivative with respect to $\Phi_{ss}$. The neutral real scalar matrices are $H_0\pm L_0$.

"""
    s=s.replace("TADVALUE",fmt(out["tadpole"]))
    s+="| Sector | Curvatures or singular values in increasing order |\n|---|---|\n"
    for label,key in [("Three charged Dirac masses, MeV","fc"),
                      ("Six charged complex curvatures, MeV²","sc"),
                      ("Ten neutral Weyl masses, MeV","fn"),
                      ("Twenty neutral real curvatures, MeV²","sn")]:
        s+="| "+label+" | "+", ".join(fmt(v,16) for v in out[key])+" |\n"
    s+="\nThe two meson holomorphic cross terms are "+", ".join(fmt(out['hol'][i,i]) for i in (0,1))+" MeV². The calculation retains the sign of each curvature.\n\n"
    s+=r"""## Quadratic and quartic moments

Count real scalars with weight one and Weyl fermions with weight minus two. Each charged complex scalar counts twice, each charged Dirac fermion with weight minus four. The conjugate charged matrix is not a second list of complex oscillators.

$$
 \operatorname{Str} M^2=2\operatorname{tr} S,\qquad
 \operatorname{Str} M^4=4\operatorname{tr}(W_2^\dagger W_2 S)
       +2\operatorname{tr} S^2+2\operatorname{tr} L^\dagger L.
$$

| Sector | Str M², MeV² | Str M⁴, MeV⁴ |
|---|---:|---:|
"""
    for name,p in [('Neutral',n),('Both charged signs',c),('Total',[n[i]+c[i] for i in range(2)])]:
        s+=f"| {name} | {fmt(p[0])} | {fmt(p[1],22)} |\n"
    s+="\nCharged fourth moment minus the soft-only value $8 f^4$ is "+fmt(c[1]-8*out["f"]**4)+" MeV⁴.\n"
    s+=r"""
## A current insertion differs from a charge-squared weight

The neutral and charged parts are $10 f^2$ and $8 f^2$. The full $18 f^2$ depends on assigning the same mass squared to all nine complex meson entries. This counts nine matrix entries, three on the diagonal. It gives no individual pion–muon splitting.

At zero Fayet–Iliopoulos source the chiral traces $\operatorname{tr}Q$ and $\operatorname{tr}(QS)$ vanish. Those are the relevant linear charge weights in an Abelian D tadpole. The charged $Q^2$-weighted supertrace $8 f^2$ can be nonzero without an FI term. Generic soft scalar masses can do this in other supersymmetric models too.

For the formal replacement $S\mapsto S+\xi Q$ the two **chiral-coordinate** contributions to $2\operatorname{tr}S$ are $4 f^2\pm6\xi$. Their signed difference is an insertion in the original basis. Physical charged particles and their antiparticles have equal mass spectra. The physical block contains both signs of the shift. This is a formal insertion with no stability assumption. Its trace stays fixed, and the change in its fourth moment is $12\xi^2$ here.

[Reproducer](../calculations/supertrace_by_charge.py). With Python 3.10+, SymPy and mpmath run the script from any directory. It computes the derivatives from the polynomial, compares all charged and neutral levels with both full real Hessians, and checks traces at 85 digits. Use --write to regenerate this note.
"""
    return s


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    with mp.workdps(85):
        out=spectrum()
        other=spectrum("2")
        check(out["fc"]!=other["fc"],"matching convention should affect masses")
        xi=mp.mpf(".001")
        shifted=spectrum(xi=xi)
        close(shifted["charged"][1]-out["charged"][1],12*xi**2)
        text=render(out)
        if args.write:
            OUT.write_text(text)
        print("neutral and charged Hessians, Dirac masses, FI test and two matching choices passed")
        print("charged masses", [fmt(x) for x in out["fc"]])
        print("nonzero tadpole", fmt(out["tadpole"]))
        print("charged fourth moment excess",fmt(out["charged"][1]-8*out["f"]**4))


if __name__=="__main__":
    main()
