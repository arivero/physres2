"""Exact identities for K290 and numerical counterchecks for K291."""
from itertools import permutations
import numpy as np
import sympy as sp


def cone(a, b, c):
    return 3*(a*a+b*b+c*c)-2*(a+b+c)**2


def identities():
    a, b, c, d = sp.symbols("a b c d", real=True)
    s, t, p, q = a+c, b+d, a*c, b*d
    for i, j in [(b, d), (d, b)]:
        k = s**2-6*p-q + (t-4*s)*i
        assert sp.expand(k-cone(a, c, i)) == 0
        k = t**2-6*q-p + (s-4*t)*a
        assert sp.expand(k-cone(i, j, a)) == 0
    assert sp.expand(cone(a, b, c)-cone(b, c, d)-(a-d)*(a+d-4*b-4*c)) == 0
    r = (5+sp.sqrt(21))/2
    A, B, C = sp.symbols("A B C", real=True)
    y = [A*r**n+B*((5-sp.sqrt(21))/2)**n+C*(-1)**n for n in range(6)]
    for i in range(4):
        assert sp.expand(cone(*y[i:i+3]) - 7*(C**2-18*A*B)) == 0
    u, v = sum(y[::2]), sum(y[1::2])
    f = u**2+v**2-5*u*v-21*(u-v)*C+735*C**2
    assert sp.expand(f-672*(C**2-18*A*B)) == 0
    print("two-sector determinants, recurrence, four cones and trace polynomial verified")


def reconstruct(u, v):
    for c in np.roots([735, -21*(u-v), u*u+v*v-5*u*v]):
        if not np.isreal(c):
            continue
        z = np.zeros(6)
        z[2], z[3] = (u-3*c)/24, (v+3*c)/24
        z[1], z[4] = 5*z[2]-z[3], 5*z[3]-z[2]
        z[0], z[5] = 5*z[1]-z[2], 5*z[4]-z[3]
        y = z+c*(-1.)**np.arange(6)
        np.testing.assert_allclose([sum(y[::2]), sum(y[1::2])], [u, v])
        for i in range(4):
            assert abs(cone(*y[i:i+3])) < 1.e-10*(u*u+v*v)
        yield y


def main():
    identities()
    sols = list(reconstruct(1., 1.))
    assert len(sols) == 2
    for y in sols:
        print("at equal traces", y)
    # The central SMDR Yukawas are read from the pinned repository table.
    from pathlib import Path
    data = Path(__file__).resolve().parents[2]/"calculations"/"inverse_koide_smdr.dat"
    benchmark = []
    bound = (47+8*np.sqrt(30))/17
    for line in data.read_text().splitlines():
        if line.startswith("SM "):
            scale, *fields = np.array(line.split()[2:], dtype=float)
            up, down = np.sqrt(fields[3:6]), np.sqrt(fields[6:9])
            ratio = sum(up)/sum(down)
            best = (up[2]-up[0]-up[1])/sum(down)
            cost = np.log(up[2]/(up[0]+up[1]+bound*sum(down)))
            benchmark.append(best)
            print(f"{scale:g}", ratio, best, cost)
    print("upper permitted trace ratio", (47+8*np.sqrt(30))/17)
    assert len(benchmark) == 10 and min(benchmark) > (47+8*np.sqrt(30))/17
    # In each sector use generation labels u,c,t and d,s,b.
    # A perfect frame makes each adjacent up/down pair orthogonal.
    paths = [p for p in permutations(range(3))
             if all(p[i] != j for i, j in [(2,2),(1,2),(1,1),(0,1),(0,0)])]
    assert paths == [(2,0,1)]
    print("permutation", paths[0])
    print("frame norm", np.sqrt(1-.00365**2),
          "minimum uniform displacement", np.sin(np.arcsin(.999105)/2))


if __name__ == "__main__":
    main()
