"""Independent checks for the fixed-meson operator and charged projection."""
from mpmath import mp
import sympy as sp

from finite_source import q, koide, e, mu, tau, shape, show


def blocks():
    # Keep all charged coordinates. Check factorization at generic matrices.
    T = sp.Matrix(3, 3, sp.symbols("t:9"))
    L = sp.Matrix(sp.symbols("l:3"))
    R = sp.Matrix(1, 3, sp.symbols("r:3"))
    B = sp.Matrix(1, 3, sp.symbols("b:3"))
    Bt = sp.Matrix(sp.symbols("c:3"))
    P, U, Ut = sp.symbols("p u u_t", nonzero=True)
    Y = T+L*R/P
    N = Y.row_join(L).col_join(R.row_join(sp.Matrix([[P]])))
    assert sp.cancel(N.det(method="berkowitz")-P*T.det()) == 0
    before = B.row_join(sp.Matrix([[U]]))*N*Bt.col_join(sp.Matrix([[Ut]]))
    after = (B*T*Bt)[0]+P*(U+(B*L)[0]/P)*(Ut+(R*Bt)[0]/P)
    assert sp.expand(before[0]-after) == 0
    assert (P*Y-L*R-P*T).applyfunc(sp.cancel).is_zero_matrix

    A, d, C, f = [sp.Matrix(sp.symbols(n+":3")) for n in ("A", "d", "C", "f")]
    det = lambda i, j, k: sp.LeviCivita(i, j, k)
    triangle = sum(det(i, j, k)*det(a, b, k)*A[i]*d[j]*C[a]*f[b]
                   for i in range(3) for j in range(3) for k in range(3)
                   for a in range(3) for b in range(3))
    assert sp.expand(triangle - A.dot(C)*d.dot(f)+A.dot(f)*d.dot(C)) == 0
    print("Non-diagonal meson factorization and electric colour contraction: pass")


def light_pole(Y, b):
    # All masses normalized to z. b is signed F/z^2.
    T = Y**2+2+b
    return mp.sqrt(2*(1+b)/(T+mp.sqrt(T*T-4*(1+b))))


def finite_mixing():
    for Y in map(q, (".01", ".1", "1.5", "5", "100")):
        m = light_pole(Y, 0)
        assert abs(1/Y-m/(1-m*m)) < q("1e-49")
        for b in map(q, ("-.7", "-.01", "0", ".2", ".99")):
            A = mp.matrix([[0, 1], [1, Y]])
            true = mp.eigsy(A*A+mp.diag([0, b]), eigvals_only=True)[0]
            assert abs(true-light_pole(Y, b)**2) < q("1e-54")
            actual = mp.diff(lambda y: mp.log(light_pole(y, b)), Y)
            assert abs(actual+Y/mp.sqrt((Y**2+b)**2+4*Y**2)) < q("1e-51")
    for f in map(q, (".0001", ".1", ".75")):
        for unit in map(q, (".001", "1", "100")):
            v = [unit/x for x in shape]
            kp, kf, km = [koide([light_pole(y, b) for y in v]) for b in (f, 0, -f)]
            assert kp < km < q(2)/3 and kp < kf < q(2)/3
            if min(v)**2 > f/2:
                assert kf < km
            if max(v)**2 < f/2:
                assert km < kf
    print("Pole derivatives and finite-mixing orderings: pass")


def invert(obs):
    # z and the lighter of the three heavy masses, in GeV.
    v = [e, mu, q(obs)]
    assert koide(v) < q(2)/3
    lo, hi = q(0), 1/v[-1]**2
    for _ in range(180):
        x = (lo+hi)/2
        if koide([m/(1-x*m*m) for m in v]) > q(2)/3:
            hi = x
        else:
            lo = x
    z = 1/mp.sqrt(x)
    heavy = [1/(m*x) for m in v]
    bare = [(h-m)/z for h, m in zip(heavy, v)]
    assert abs(koide([1/y for y in bare])-q(2)/3) < q("1e-49")
    assert all(abs(z*light_pole(y, 0)-m)<q("1e-45") for y, m in zip(bare, v))
    show("Input tau [MeV], mixing and lowest heavy mass [GeV]", v[-1], z/1000,
         heavy[-1]/1000)
    show("Squared light fraction m_tau^2/z^2", (v[-1]/z)**2)
    if obs == "1776.93":
        f = q(".1")
        show("K(upper), K(fermion), K(lower) at f=0.1",
             *(koide([light_pole(y, b) for y in bare]) for b in (f, 0, -f)))


if __name__ == "__main__":
    blocks()
    finite_mixing()
    for mass in ("1776.93", "1776.84", "1776.95"):
        invert(mass)
    assert koide([e, mu, q("1777.02")]) > q(2)/3
    show("Boundary tau [MeV]", tau)
