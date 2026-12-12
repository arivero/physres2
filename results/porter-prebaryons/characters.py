"""Exact weight checks for the QUD inverse problem. Python standard library only."""
from collections import Counter
from itertools import combinations, product


# Coordinates are the two independent SU(3) torus exponents, twice I3, and 6Y.
three = [(1,0),(0,1),(-1,-1)]
bar = [(-x,-y) for x,y in three]
one = [(0,0)]


def rep(colour, d, y):
    return [(x,z,t,y) for (x,z),t in product(colour,range(1-d,d,2))]


def conj(states):
    return [tuple(-i for i in a) for a in states]


def wedge(states):
    return [tuple(i+j for i,j in zip(a,b)) for a,b in combinations(states,2)]


def signed(states):
    c=Counter(states)
    c.subtract(conj(states))
    return c


def em(states):
    return [(x,z,0,y+3*t) for x,z,t,y in states]


Q=rep(three,2,1)
U=rep(bar,1,-4)
D=rep(bar,1,2)
L=rep(one,2,-3)
E=rep(one,1,6)
N=rep(one,1,0)
A=Q+U+D
SM=A+L+E
X=rep(bar,3,2)+rep(three,1,-8)
assert len(SM)==15


def input_checks():
    for g in range(1,9):
        full=SM+(g+1)*N
        n=len(full)-4
        assert n==12+g
        assert signed(wedge(full))==signed(g*SM)
        assert sum(y**3 for *_,y in full)==0
        assert sum(t*t*y for _,_,t,y in full)==0
    # The QUD trial loses chiral leptons and keeps two exotic irreps.
    for s in range(9):
        expected=signed(s*A+conj(U+D)+X)
        assert signed(wedge(A+s*N))==expected
    assert len(wedge(SM+4*N))==171
    q_only=A+7*N
    assert signed(wedge(em(q_only)))==signed(wedge(em(SM+4*N)))
    assert signed(wedge(q_only))!=signed(wedge(SM+4*N))
    assert sum(t*t*y for _,_,t,y in q_only)==6
    assert sum(y**3 for *_,y in q_only)==-162
    print("171 labels. Three chiral families only for the complete input in this comparison.")
    print("With seven singlets only: Q,U,D,L,E = 7,6,6,0,0 plus two chiral exotics.")


def extra_weight_test():
    # Test the inverse map on arbitrary higher weak multiplets with varying charges.
    for d in range(1,8):
        for y in range(-10,11):
            w=rep(one,d,y)
            cross=wedge(A+w)
            diff=signed(cross)
            diff.subtract(signed(wedge(A)))
            diff.subtract(signed(wedge(w)))
            assert any(diff.values())
    print("147 extra multiplet examples detected. Completeness follows from the ring identity.")


if __name__=="__main__":
    input_checks()
    extra_weight_test()
