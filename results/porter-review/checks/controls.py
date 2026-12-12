"""Independent finite tests for the two Porter threads. Standard library."""
from itertools import product
from math import pi, sqrt


def cycles():
    unit = tuple(range(6))
    triples = [tuple(range(i,i+3)) for i in range(4)]
    def generate(ts):
        generators = []
        for i,j,k in ts:
            p = list(unit)
            p[i], p[j], p[k] = j,k,i
            generators.append(p)
        seen = {unit}
        queue = [unit]
        while queue:
            row = queue.pop()
            for g in generators:
                nxt = tuple(row[i] for i in g)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return seen
    h = generate(triples)
    hp = generate(triples+[(0,2,4),(1,3,5)])
    assert h == hp and len(h) == 360
    assert sum(all((i-j)%2 == 0 for i,j in enumerate(row)) for row in h) == 18
    print("order 360, charge stabilizer 18")


def geometry():
    # Normalized algebraic checks, without pole-mass uncertainties.
    a = sqrt(3/2)
    roots = [1+a+a*a, 1-a+a*a, 1.]
    assert abs(sum(roots)-6) < 1e-14 and min(roots) >= .75
    assert 2*sqrt(.75)+sqrt(4.5)>3>2*sqrt(2.625)-sqrt(.75)
    for r in [(5+sqrt(21))/2,(5-sqrt(21))/2]:
        assert abs(1+r*r+r**4-4*(r+r*r+r**3))<1e-11
    # Eliminating all sign choices on one triple, including zero components.
    def f(x,y,z):
        return x*x+y*y+z*z-4*(x*y+y*z+z*x)
    for x,y,z in product(range(5), repeat=3):
        q = 1
        for u,v in product([-1,1],repeat=2):
            q *= f(x,u*y,v*z)
        i,j,k=x*x,y*y,z*z
        assert q == ((i+j+k)**2-16*(i*j+j*k+k*i))**2-1536*i*j*k*(i+j+k)
    print("trace obstruction, geometric ratios and 125 cube tests passed")
    print("qubit discrimination", (1+sqrt(2/3))/3)


def shapes():
    for x in ([1,4,4],[2,2,5]):
        print("moments",*[sum(v**k for v in x) for k in range(1,4)],
              "root Koide",sum(sqrt(v) for v in x)/sum(v**.25 for v in x)**2)
    print("1 TeV condensate insertion in eV", 1e9*(.272**3)/(4*1000**2))
    print("mass unit, pion coupling", 2*pi*.09/sqrt(3), .775*2*sqrt(6))
    # Fourth positive mass minimizing the four-entry ratio.
    x = [.511,105.658,1776.86]
    a,b = sum(x),sum(map(sqrt,x))
    target = a/b
    print("fourth mass minimizing K, MeV", target*target)
    def ratio(z):
        return (a+z*z)/(b+z)**2
    assert all(ratio(target) < ratio(w) for w in (0,target/2,target*2,1000))


if __name__ == "__main__":
    cycles()
    geometry()
    shapes()
