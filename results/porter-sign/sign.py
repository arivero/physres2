"""Tree-level check of the mixed neutral correlator and the full scalar Hessian."""
from itertools import product
import sympy as sp

k, t, c, s, q = sp.symbols("k t c s q", positive=True)
eps = sp.Symbol("eps", real=True)
sqrt2 = sp.sqrt(2)
I = sp.I
h, a, g, b, x, y, z, w = xi = sp.symbols("h a g b x y z w", real=True)
X0 = sp.diag(c, s)
fluct = sp.Matrix([[h+I*a, x+I*y], [z+I*w, g+I*b]])/sqrt2
B = X0**2 + sp.eye(2)*t/(2*k**2)


def norm2(mat):
    return sp.expand(sp.trace(mat.adjoint()*mat))


def charges():
    # Y in sixths for the right-handed conjugate fields, with the
    # opposite weights for the Higgs-contracted doublet row.
    charges = [-4, 2]
    def y(i, j):
        return charges[i]-charges[j]
    assert [y(0,1),y(1,0)] == [-6,6]
    for i, j, l in product(range(2), repeat=3):
        assert y(i,j)+y(j,l)+y(l,i)==0
        assert -charges[i]+y(i,j)+y(j,l)+charges[l]==0
    Y = sp.diag(*charges)/6
    spurion = -2*(Y-sp.trace(Y)*sp.eye(2)/2)
    assert spurion == sp.diag(1, -1)
    assert spurion**2 == sp.eye(2)
    print("gauge charges and normalized traceless direction checked")


def hessians():
    # X0 is the shifted real vacuum when B_i = x_i^2 + t/(2 k^2).
    X = X0 + eps*fluct
    potential = sp.expand(k**2*norm2(X**2-B)+t*norm2(X))
    assert potential.coeff(eps,1)==0
    hs = sp.hessian(potential.coeff(eps,2),xi)
    m1, m2, mx = 2*k*c, 2*k*s, k*(c+s)
    assert hs[:4,:4] == sp.diag(m1**2, m1**2+2*t, m2**2, m2**2+2*t)
    assert hs[:4,4:] == sp.zeros(4)
    for sign in (-1, 1):
        for v in [sp.Matrix([1,0,sign,0]), sp.Matrix([0,1,0,-sign])]:
            val = mx**2+(1-sign)*t
            assert (hs[4:,4:]*v-val*v).applyfunc(sp.expand)==sp.zeros(4,1)
    A, C, Z, W = fields = sp.symbols("A C Z W")
    F = sp.Matrix([[A,Z],[W,C]])
    spw = k*sp.trace(F**3/3-B*F)
    mf = sp.hessian(spw, fields).subs({A:c,C:s,Z:0,W:0})
    assert sp.simplify(mf-sp.diag(m1,m2,sp.Matrix([[0,mx],[mx,0]]))) == sp.zeros(4)
    print("eight real scalar and four chiral fermion directions checked")
    return m1, m2, mx


def residues(mc, ms, mx):
    g = sp.Matrix([[1,1],[1,-1]])/sqrt2
    assert g*g.T == sp.eye(2)
    assert sp.prod(g) == -sp.Rational(1,4)
    mixed = (g*sp.diag(1/(q+mc**2),1/(q+ms**2))*g.T)[0,1]
    assert sp.simplify(mixed-(ms**2-mc**2)/(2*(q+mc**2)*(q+ms**2))) == 0
    assert sp.limit(q*mixed,q,sp.oo)==0
    assert sp.simplify(2*mx-mc-ms)==0
    print("negative quartet, opposite residues, charged mass rule verified")


if __name__ == "__main__":
    charges()
    residues(*hessians())

    # Algebraic zero-up example. Units are set by the strange root.
    r = 2+sp.sqrt(3)
    u, d, strange, charm = 0, 1/r, 1, r
    bot = 2*(charm-strange)
    top = 2*(bot+charm)+sp.sqrt(3*(bot**2+4*bot*charm+charm**2))
    for triple in [(d,u,strange),(u,charm,strange),(bot,charm,-strange),
                   (top,bot,charm)]:
        assert sp.simplify(3*sum(v**2 for v in triple)-2*sum(triple)**2) == 0
    assert sp.simplify(3*(bot**2+charm**2+1)-2*(bot+charm+1)**2) != 0
    print("four windows and the opposite-sign control checked")
