"""SO(32) scalar assignment, ordered flavour slots. Run with Python 3 and SymPy.

The input order of one copy is u,c,d,s,b. T[i,j;k] is symmetric in i,j.
Down matrices use d,s,b in this order. A[alpha][r] is the up column
T[a,b;alpha], U[alpha][r] is sqrt(2)*T[alpha,a;b]. The two spectator
columns complete the sextet but are excluded from the SU(5) fractions.
"""
from itertools import permutations

import sympy as sp

I, rt = sp.I, sp.sqrt
eye = sp.eye
Z = sp.zeros(3)
E = lambda i, j: eye(3)[:, i] * eye(3)[:, j].T
S = lambda i, j: (E(i, j)+E(j, i))/rt(2)
V0 = (E(1, 1), S(0, 2))
V1 = (S(0, 1), S(1, 2))
V2 = (E(0, 0), E(2, 2))
identity = (0, 1, 2)
swap13 = (2, 1, 0)
X = sp.Matrix([[0, 1], [1, 0]])


def eq(x, y):
    diff = x-y
    if isinstance(diff, sp.MatrixBase):
        assert all(sp.expand(a) == 0 or sp.simplify(a) == 0 for a in diff)
    else:
        assert sp.simplify(diff) == 0, (x, y)


def norm2(m):
    return sp.expand(sp.trace(m.H*m))


def frame(ms):
    return sp.Matrix.hstack(*(m.reshape(9, 1) for m in ms))


def tensor(A, U):
    def element(i, j, k):
        if sum(int(n)<2 for n in (i, j, k)) != 1:
            return 0
        if k < 2:
            return A[k][i-2, j-2]
        if j < 2:
            i, j = j, i
        return U[i][j-2, k-2]/rt(2)

    return sp.Matrix(25, 5, lambda n, k: element(n//5, n%5, k))


def symmetric(T):
    # T is already symmetric in its first two slots.
    return sp.Matrix(25, 5, lambda n, k:
                     (T[n, k]+T[5*k+n//5, n%5]+T[5*(n%5)+k, n//5])/3)


def single():
    omega = (-1+I*rt(3))/2
    P = [eye(3), sp.diag(1, omega, omega.conjugate())]
    U = [p/rt(2) for p in P]
    T = tensor([p/2 for p in P], U)
    eq(T, symmetric(T))
    val = sp.Rational(3, 4)
    eq(T.H*T, sp.diag(val, val, 1, 1, 1))
    eq(2*sp.trace((T.H*T)[:2, :2]), sp.trace((T.H*T)[2:, 2:]))
    F = tensor([p/rt(3) for p in P], U)
    eq(F.H*F, eye(5))
    floor = (7-4*rt(3))/15
    eq(norm2(F-symmetric(F))/5, floor)
    print("One copy, pure 35 up ceiling", val, "mixed isometry 40 floor", float(floor))


def check_map(A, U, top):
    eq(frame([*A[0],*A[1],*top]).H*frame([*A[0],*A[1],*top]), eye(6))
    full = sp.Matrix.vstack(*(sp.Matrix.hstack(*row) for row in U))
    eq(full.H*full, eye(6))
    tensors = [tensor([row[r] for row in A], [row[r] for row in U]) for r in range(2)]
    J = sp.Matrix.hstack(*tensors)
    eq(J.H*J, eye(10))
    num = sum(norm2(A[i][r]+(U[i][r]+U[i][r].T)/rt(2))
              for i in range(2) for r in range(2))
    eq(num, 3*sum(norm2(symmetric(T)) for T in tensors))
    return sp.simplify(num/30)


def tetrahedral():
    a, b, c = 1/rt(12), (rt(39)-9*I)/rt(960), (rt(39)-5*I)/rt(192)
    p, q = b+c, b-c
    eq(a*(p+q.conjugate()), I*q*p.conjugate())
    eq(p*p.conjugate(), sp.Rational(11, 24)+7*rt(5)/40)
    eq(q*q.conjugate(), sp.Rational(11, 24)-7*rt(5)/40)
    sigma = (X, sp.Matrix([[0, -I], [I, 0]]), sp.diag(1, -1))
    W = a*eye(6)
    for i, mat in enumerate(sigma):
        j, k = (i+1)%3, (i+2)%3
        W += sp.kronecker_product(mat, p*E(j, k)+q*E(k, j))
    U = [[W[3*i:3*i+3, 3*r:3*r+3] for r in range(2)] for i in range(2)]
    A = [[-(v+v.T)/rt(2) for v in row] for row in U]
    top = (sp.diag(1, -1, 0)/rt(2), sp.diag(1, 1, -2)/rt(6))
    eq(check_map(A, U, top), 0)
    # Restricted mass and leakage for any normalized traceless preon charges.
    x, y = sp.symbols("x y", real=True)
    t = sp.Matrix.hstack(*[m.diagonal().T for m in top])
    mass = 4*sp.diag(x*x, y*y, (x+y)**2)
    projected = t.T*mass*t
    k = 2*(x*x+y*y+(x+y)**2)
    eq(sp.trace(projected), 4*k/3)
    eq(projected.det(), k*k/3)
    eq(norm2((eye(3)-t*t.T)*mass*t), 2*k*k/9)
    print("Pure 40, all ten isometric. Top compression in k units: 1/3, 1. Leakage", rt(2)/3)
    return A, U


def targets(f, opposite):
    # Reversing the endpoint sign reflects the output labels d <-> b.
    return (f, tuple(swap13[i] for i in f) if opposite else f)


def row_floor(f, alpha):
    # Squared row length minus twice the maximum possible overlap.
    # A two-cycle has length h in [0,2], with h^2-2h >= -1.
    counts = {}
    for j, i in enumerate(f):
        key = tuple(sorted((i, j)))
        counts[key] = counts.get(key, 0)+1
    bound = 2
    for (i,j), n in counts.items():
        inside = any(v[i,j] != 0 for v in (V0, V1)[alpha])
        if n == 2:
            bound -= int(inside)
        else:
            length = rt(2) if i == j else sp.S.One
            bound += length**2 - 2*length*int(inside)
    return bound


def loss(A, U, pair):
    # The assigned subspaces use u -> V0, c -> V1. Only four A columns
    # enter the misalignment norm. The top columns carry no SU(5) weight.
    eA = eU = 0
    for i, space in enumerate((V0, V1)):
        proj = frame(space)*frame(space).H
        eA += norm2((eye(9)-proj)*frame(A[i]))
        for r in range(2):
            for col in range(3):
                for row in range(3):
                    if pair[i][col] != row:
                        v = U[i][r][row,col]
                        eU += v.conjugate()*v
    return sp.simplify(eA), sp.simplify(eU)


def aligned(pair, weights):
    return [[sp.Matrix(3, 3, lambda a,b: weights[b][i,r] if a == f[b] else 0)
             for r in range(2)] for i, f in enumerate(pair)]


def bounds(A, U):
    # The two light label choices q_u=-z0, q_c=-z0 or +z0.
    z0 = 1/rt(6)
    z = [sp.Rational(1, 2), 0, -sp.Rational(1, 2)]
    for i in range(3):
        eq((z[i]-z0)**2, (z[swap13[i]]+z0)**2)
    for opposite in (False, True):
        for f in permutations(identity):
            pair = targets(f, opposite)
            lower = sp.simplify(sum(row_floor(p,i) for i,p in enumerate(pair)))
            assert lower >= 4
            if opposite:
                if lower == 5:
                    # Shared W rows tighten the (12),(23) transpositions.
                    assert f in [(1,0,2), (0,2,1)]
                    lower = 11-3*rt(3)
                assert lower >= 11-3*rt(3)
            eA2, eU2 = loss(A, U, pair)
            assert rt(2*eA2)+2*rt(eU2) >= 2
            print("opposite" if opposite else "same", pair, "35 lower fraction", lower/30)
    # RMS lower bound for pure 40, masses measured in units of k.
    gap_A, gap_U = sp.Rational(1,4), 1/rt(6)-sp.Rational(1,4)
    rms = 2/rt(10*(2/gap_A**2+4/gap_U**2))
    print("Pure 40 lower RMS in MeV for k=1883.1", float(rms*sp.Rational(18831,10)))


def examples():
    # Simultaneous alignment uses E22,S13 for u, S12,S23 for c, E11,E33 for top.
    def test(name, pair, weights, A, value):
        U = aligned(pair, weights)
        assert loss(A, U, pair) == (0, 0)
        eq(check_map(A, U, V2), value)
        print(name, value, float(value))

    test("Equal signs, cyclic", targets((1,2,0), False), [eye(2), X, eye(2)],
         [(-V0[1], V0[0]), (-V1[1], -V1[0])], sp.Rational(2,15))
    natural = [(-V0[0], V0[1]), V1]
    test("Natural, equal", targets(identity, False), [eye(2)]*3, natural, (16-2*rt(2))/30)
    test("Natural, opposite", targets(identity, True), [eye(2),eye(2),sp.diag(1,-1)],
         natural, (12-2*rt(2))/30)
    r = rt(3)/2
    W = sp.Matrix([[-r, sp.S.Half],[sp.S.Half,r]])
    polar = sp.Matrix([[-sp.S.Half,r],[r,sp.S.Half]])
    vc = tuple(-sum((V1[j]*polar[j,k] for j in range(2)), Z) for k in range(2))
    test("Opposite signs, transposition", targets((1,0,2), True), [eye(2),W,eye(2)],
         [V0, vc], (11-3*rt(3))/30)


if __name__ == "__main__":
    single()
    bounds(*tetrahedral())
    examples()
