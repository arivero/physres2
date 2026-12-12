"""Independent character, charge and gauge checks for the Porter two-colour test.

Only the Python standard library is needed. A quark charge is in units of e/3.
The diagonal weights use independent U(3) and U(5) fugacities before restriction.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb


def plus(a, b):
    return tuple(i+j for i,j in zip(a,b))


def conjugate(w):
    return tuple(-i for i in w)


def pair(w, symmetric):
    iterator = combinations_with_replacement if symmetric else combinations
    return Counter(plus(a,b) for a,b in iterator(w,2))


def outer(w, z):
    return Counter(plus(a,b) for a,b in product(w,z))


def charges(v):
    c = Counter()
    for x,n in v.items():
        c[sum(i*j for i,j in zip(x[3:], (2,2,-1,-1,-1)))] += n
    return c


def dimension(c):
    return sum(c.values())


def verify_character():
    basis = [tuple(int(i == j) for i in range(8)) for j in range(8)]
    C, f = basis[:3], basis[3:]
    U = [plus(a,b) for a,b in product(C,f)]
    Ub = list(map(conjugate,U))
    tr = Counter({(0,)*8:1})
    c8 = outer(C, list(map(conjugate,C)))-tr
    f24 = outer(f, list(map(conjugate,f)))-tr
    target = Counter(plus(a,b) for a,b in
                     product(pair(C,False).elements(),pair(f,True).elements()))
    other = Counter(plus(a,b) for a,b in
                    product(pair(C,True).elements(),pair(f,False).elements()))
    assert target+other == pair(U,False)
    assert (dimension(target),dimension(other))==(45,60)
    old = pair(f,False)
    assert charges(old) == {4:1,1:6,-2:3}
    assert charges(target) == {4:9,1:18,-2:18}
    assert charges(other) == {4:6,1:36,-2:18}
    assert charges(f24)=={3:6,-3:6,0:12}
    neutral = c8+f24+outer(c8.elements(),f24.elements())
    assert neutral == outer(U,Ub)-tr and dimension(neutral) == 224
    for extra in (0,1):
        half=U+[(0,)*8]*extra
        weights=half+list(map(conjugate,half))
        gold=pair(weights,False)-tr
        assert dimension(gold)==comb(30+2*extra,2)-1 == (434,495)[extra]
        assert gold==neutral+target+other+pair(Ub,False)+(
            Counter(U+Ub+U+Ub)+tr if extra else Counter())
    assert dimension(pair(f+list(map(conjugate,f)),False)-tr)==44
    assert dimension(pair(f+list(map(conjugate,f)),True)-tr)==54
    print("44 and 54 checked. Colour branch 224 + 2(45+60) = 434; extra 61 -> 495.")
    print("Charge 4/3 in the antitriplet:", charges(target)[4]//3, "flavour states.")


def b_sp(r, nf, chi_dirac):
    return F(11*(r+1),3)-F(4,3)*(F(nf,2)+chi_dirac*(r-1))


def b_colour(r, flavours, links):
    return 11-F(2,3)*2*r*flavours-F(links,2)


def beta_tests():
    assert 11-F(2,3)*5*4 < 0 and b_sp(1,15,0)<0
    assert b_sp(6,16,1)==F(25,3)
    assert [b_colour(6,1,d) for d in (1,2)] == [F(5,2),F(2)]
    assert [r for r in range(2,20) if b_sp(r,16,1)>0 and b_colour(r,1,2)>0] == [3,4,5,6,7]
    for r in (3,4,5,6,7):
        assert b_colour(r,5,0)<0
        # The symplectic index of the traceless antisymmetric from its
        # quadratic Casimir r, dimension (r-1)(2r+1), group dimension r(2r+1).
        assert F(r*(r-1)*(2*r+1), r*(2*r+1))==r-1
    print("Five sites with one Dirac antisymmetric: ranks 3 to 7 pass the one-loop gauge test.")


def casimir(p,q):
    return F(p*p+q*q+p*q+3*(p+q),3)


def response():
    assert [3*casimir(*r) for r in [(0,1),(2,0),(1,1)]] == [4,10,9]
    # Compare traceless and colour-octet quark-antiquark states off diagonal.
    q=[2,2,-1,-1,-1]
    assert Counter(a+b for a,b in combinations_with_replacement(q,2)) == {4:3,1:6,-2:6}
    assert Counter(a-b for a,b in product(q,q)) == {0:13,3:6,-3:6}
    quark, chi = F(1,3), -1
    assert (2*quark+chi, quark-quark+chi) == (-F(1,3),-1)
    assert (2*quark-chi, quark-quark-chi) == (F(5,3),1)
    print("Colour slopes 4 : 10 : 9. Electric and B-L labels checked.")


if __name__=="__main__":
    verify_character()
    beta_tests()
    response()
