"""Six-doublet Pfaffian, selected bilinears, CW tadpole and two charged families.

SymPy and mpmath only. This checks a model in the canonical local metric
at a supplied background. It does not choose that background.
"""
from itertools import combinations
import sympy as sp
from mpmath import mp


def pf(indices, fields):
    if not indices:
        return sp.S.One
    return sum((-1)**(j+1)*fields[indices[0], indices[j]] *
               pf(indices[1:j]+indices[j+1:], fields)
               for j in range(1, len(indices)))


def mesons():
    labels = range(1, 7)
    v = {p: sp.Symbol("V%d%d" % p) for p in combinations(labels, 2)}
    keep = {(1, 2), (3, 4), (5, 6)}
    spectators = {p: sp.Symbol("S%d%d" % p) for p in v if p not in keep}
    full = sp.expand(pf(tuple(labels), v))
    assert len(full.as_ordered_terms()) == 15
    truncate = {v[p]: 0 for p in spectators}
    a, d, b = [v[p] for p in sorted(keep)]
    assert full.subs(truncate) == a*d*b
    assert all(sp.diff(full, k).subs(truncate) == 0 for k in truncate)
    assert len(spectators) == 12
    mu, h = sp.symbols("mu h")
    w = mu*sum(s*v[p] for p,s in spectators.items()) - h*full
    modes = list(truncate) + list(spectators.values())
    mass = sp.hessian(w, modes).subs(dict.fromkeys(v.values(), 0))
    assert mass*mass == mu**2 * sp.eye(24)
    print("Pfaffian terms 15, off-pair equations 12, massive Weyl block 24")


def charged():
    t, m, M, u = sp.symbols("t m M u", positive=True)
    a = m*sp.Matrix([[2*t, 1], [1, 0]])
    b = a.adjugate()
    norm = (4*t**2 + 2)*m**2
    assert sp.simplify(a.T*a+b.T*b) == norm*sp.eye(2)
    plus, minus = [m*(sp.sqrt(1+t**2)+sign*t) for sign in (1, -1)]
    # For amplitudes sqrt(mass), the cross term is twice the geometric mean.
    q = (plus+minus)/(plus+minus+2*m)
    assert sp.simplify(q.subs(t, sp.sqrt(3))) == sp.Rational(2, 3)
    for x,y in [(plus,-minus), (-minus,plus)]:
        mat = sp.Matrix([[0,u,0],[x,M,0],[y,0,M]])
        assert sp.simplify(mat.det()+u*M*x) == 0
        assert sp.simplify((mat.T*mat).trace()-u*u-2*M*M-norm) == 0
    print("Charged kinetic matrix scalar, common sum of squared singular values and exact mass products verified")


def cw(m):
    # Units of the reference m, fixed gv and gf, fixed subtraction scale.
    gv, gf = mp.sqrt(3), mp.mpf("0.1")
    def trace(sign):
        a = 4*gv**2 + m**2 + sign*2*gf
        d = m**2
        disc = mp.sqrt((a-d)**2 + 16*gv**2*m**2)
        return sum(x*x*(mp.log(x)-mp.mpf("1.5"))
                   for x in ((a+d+disc)/2, (a+d-disc)/2))
    return trace(1)+trace(-1)-2*trace(0)


if __name__ == "__main__":
    mesons()
    charged()
    with mp.workdps(55):
        slope = mp.diff(cw, 1)
        assert abs(slope) > mp.mpf("1e-4")
        print("64 pi^2 dV_CW/dm_eff at m=1:", mp.nstr(slope, 15))
