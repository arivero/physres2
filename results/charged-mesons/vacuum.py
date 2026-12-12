"""Check the charged cofactor, vacuum, spectrum, breaking and source bounds.

Run with Python 3, SymPy and mpmath. The analytic example has no measured
parameters. Only the closing scale and sensitivity estimates use lepton data.
"""
from itertools import combinations

import sympy as sp
from mpmath import mp

mp.dps = 55


def invariant_checks():
    s, w, t, m, lam, gamma, g, scale, d = sp.symbols(
        "s w t m lambda gamma g Lambda d", nonzero=True)
    # D=t^3 locally at an invertible, simple-root point. d^3=m_U Lambda^2.
    eff = m * (3*s*s + w)/2 + lam * (s**3 + s*w) + gamma*t**3 + 3*g*d*t**2
    s0 = -m / (2 * lam)
    sol = {s: s0, w: 3*s0**2, t: -2*g*d/gamma}
    coords = [s, w, t]
    assert all(sp.simplify(sp.diff(eff, x).subs(sol)) == 0 for x in coords)
    assert sp.factor(sp.hessian(eff, coords).subs(sol).det()) == 6*d*g*lam**2
    y = sp.Matrix(3, 3, sp.symbols("y:9"))
    left = sp.Matrix(sp.symbols("l:3"))
    right = sp.Matrix(1, 3, sp.symbols("r:3"))
    p = sp.Symbol("p")
    full = y.row_join(left).col_join(right.row_join(sp.Matrix([[p]])))
    assert sp.expand(full.det() - p*y.det() + (right*y.adjugate()*left)[0]) == 0
    q1, q2, q3, r = sp.symbols("q1:4 r", nonzero=True)
    phi = sp.diag(q1, q2, q3)
    y0 = r * phi.det() * phi.inv()**2
    assert (y0.adjugate() - r**2*phi**2).applyfunc(sp.factor).is_zero_matrix
    assert sp.factor(y0.det() - r**3 * phi.det()) == 0
    print("Cofactor identity, neutral F equations, transverse determinant: pass")


def full_hessian():
    # Build W on 33 independent complex coordinates before substitution.
    n = sp.Matrix(4, 4, sp.symbols("n:16"))
    phi = sp.Matrix(3, 3, sp.symbols("f:9"))
    b = sp.Matrix(1, 4, sp.symbols("b:4"))
    bt = sp.Matrix(sp.symbols("c:4"))
    y, p = n[:3, :3], n[3, 3]
    scale = sp.Integer(10000)
    g, lam = sp.Rational(1, 10), sp.Rational(1, 2)
    r = sp.Rational(3, 2)
    gamma = -2*g*r
    q = sp.diag(1, 4, 10 + 3*sp.sqrt(11))
    m, mu = -2*lam*q.trace()/3, r**3*q.det()/scale**2
    s = phi.trace()/3
    w = (phi**2).trace() - 3*s*s
    W = ((b*n*bt)[0] - n.det()/scale + mu*scale*p + g*(phi**2*y).trace()
         + m*(3*s*s+w)/2 + lam*(s**3+s*w) + gamma*phi.det())
    y0 = r*q.det()*q.inv()**2
    p0 = g*scale/r**2
    n0 = sp.diag(y0, p0)
    variables = list(n) + list(phi) + list(b) + list(bt)
    point = dict(zip(variables, list(n0) + list(q) + [0]*8))
    # Work in the exact quadratic number field, including for matrix rank.
    field = sp.QQ.algebraic_field(sp.sqrt(11))
    from sympy.polys.matrices import DomainMatrix
    assert len(variables) == 33
    grad = sp.Matrix([W.diff(v) for v in variables])
    assert all(field.from_sympy(x) == field.zero for x in grad.subs(point))
    H = grad.jacobian(variables).subs(point)
    def block(xs, ys):
        return H.extract([variables.index(x) for x in xs],
                         [variables.index(x) for x in ys])
    def rank(mat):
        return DomainMatrix.from_Matrix(mat).convert_to(field).rank()
    def zero(mat):
        return all(field.from_sympy(x) == field.zero for x in mat)
    charged = block(n[3, :3], n[:3, 3])
    assert zero(charged - r**2*q**2/scale)
    assert zero(block(b, bt) - n0)
    assert rank(H) == 27
    # All six flat directions are simultaneous conjugations.
    for i, j in combinations(range(3), 2):
        for a, c in ((i, j), (j, i)):
            E = sp.zeros(3)
            E[a, c] = 1
            variation = (list(sp.diag(E*y0-y0*E, 0)) +
                         list(E*q-q*E) + [0]*8)
            assert zero(H*sp.Matrix(variation))
    fixed = sp.diag(1, 2, 4)
    pin = ((fixed*phi - phi*fixed)**2).trace()/2
    assert all(v == 0 for v in [pin.diff(z).subs(point) for z in variables])
    assert rank(H + sp.hessian(pin, variables)) == 33
    print("Orientation term lifts all six flat modes")
    print("Full F-flat example: rank 27 of 33, six conjugation zero modes")
    print("Charged mesino masses:", *(sp.N(x, 10) for x in charged.diagonal()))


def breaking():
    # Eliminate a pair of finite chains at zero superfield momentum.
    q, L, R, x, chi, y, h, M, scale = sp.symbols(
        "q L R x chi y h M Lambda", nonzero=True)
    a, ab, c, cb = (sp.symbols(name + ":3") for name in ("a", "b", "c", "d"))
    W = y*scale*(L*a[0] + R*c[0]) + chi*x*ab[2]*cb[2]
    for fields, conjugates in ((a, ab), (c, cb)):
        W += M*sum(u*v for u, v in zip(fields, conjugates))
        W += h*q*sum(conjugates[i]*fields[i+1] for i in range(2))
    heavy = a + ab + c + cb
    solution = sp.solve([W.diff(z) for z in heavy], heavy, dict=True)[0]
    eta = chi*y**2*h**4*scale**2/M**6
    assert sp.factor(W.subs(solution) - eta*x*R*q**4*L) == 0
    print("Two chains, twelve heavy F equations: pass")

    # Unrelated kinetic factors and additive pair means.
    root = [mp.mpf(1), mp.mpf(4), 10+3*mp.sqrt(11)]
    z = [mp.sqrt(a*b) for a, b in ((2, 1), (3, 2), (1, 5))]
    m = [v**2/Z for v, Z in zip(root, z)]
    b = [v**4/(10*Z) for v, Z in zip(root, z)]
    def test(gs):
        K = sum(gs)/sum(mp.sqrt(v) for v in gs)**2
        assert abs(K-mp.mpf(2)/3) < mp.mpf("1e-49")
    for d in (0, 1):
        gap = []
        for i in range(3):
            mean = m[i]**2 + i + 1
            asym = d*mean/5
            v, U = mp.eigsy(mp.matrix([[mean+asym, b[i]], [b[i], mean-asym]]))
            assert v[0] > 0
            sin = abs(2*U[0, 0]*U[1, 0])
            gap.append((v[1]-v[0])*sin/(2*m[i]))
        test(gap)
    print("Nonuniversal kinetic factors and both mixing tests: pass")


def scales():
    # MeV, light two as in the mild-breaking note, tau completed exactly.
    e, mu = mp.mpf("0.51099895069"), mp.mpf("105.6583755")
    a, b = mp.sqrt(e), mp.sqrt(mu)
    c = 2*(a+b) + mp.sqrt(3*(e + mu + 4*a*b))
    tau = c*c
    w = [v*(v-2*(a+b+c)/3) for v in (a, b, c)]
    assert w[0] < 0 and w[1] < 0 < w[2] and abs(sum(w)) < mp.mpf("1e-49")
    def show(label, *values):
        print(label, *(mp.nstr(v, 13) for v in values))
    show("Seed [MeV]", e, mu, tau)
    show("Scale for y_e/Lambda=1 [GeV]", mu*tau/e/1000)
    show("Bounds from tangency and fixed determinant:",
         w[2]*tau/(-w[0]*e-w[1]*mu), tau/(e+mu))
    # Endpoints for a source on the up-flavour mass with s,w fixed.
    u = [a, b, c]
    slopes = [2*mp.fprod(v/(v-x) for v in u if v != x) for x in u]
    assert abs(sum(slopes)-2) < mp.mpf("1e-49")
    assert abs(sum(x*y for x, y in zip(slopes, w))) < mp.mpf("1e-49")
    show("d log h / d log m_U", *slopes)
    eps = [abs(v/x**2) for v, x in zip(slopes, u)]
    show("Fractional splits relative to first", *(z/eps[0] for z in eps))


if __name__ == "__main__":
    invariant_checks()
    full_hessian()
    breaking()
    scales()
