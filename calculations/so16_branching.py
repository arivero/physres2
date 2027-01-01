"""Finite D8 representations in the SU(5) x SU(3) embedding of issue 35.

Use exact integers throughout. No string projection is inferred here.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, prod


def dimension(labels):
    # Orthogonal coordinates of 2 lambda in the fundamental-weight basis.
    a, b = labels[-2:]
    v = [2*sum(labels[i:6])+a+b for i in range(6)] + [a+b, b-a]
    rho = list(range(14, -1, -2))
    def numerator(x):
        return prod(p*p-q*q for p,q in combinations(x, 2))
    d, remainder = divmod(numerator([x+y for x,y in zip(v,rho)]), numerator(rho))
    assert not remainder
    return d


def small_reps(cap=800):
    # Every Weyl dimension factor is monotone in the Dynkin labels.
    stack = [((0,)*8, 0)]
    while stack:
        labels, start = stack.pop()
        d = dimension(labels)
        if d <= cap:
            yield d, labels
            for i in range(start, 8):
                stack.append((labels[:i]+(labels[i]+1,)+labels[i+1:], i))


def shifts(target):
    # Highest-weight extraction with the alternating Weyl denominator.
    # Reverse the basis order so the Weyl vector is decreasing.
    rho = tuple(range(len(target)-1, -1, -1))
    for image in permutations(rho):
        inversions = sum(a < b for a,b in combinations(image, 2))
        w = [t+r-s for t,r,s in zip(target, rho, image)]
        yield tuple(x-w[-1] for x in w[:-1]), (-1)**inversions


def restrict(weights):
    # Project to SU(5), SU(3) weights by removing constant vectors.
    charge = (3,)*5 + (-5,)*3
    char = Counter()
    for w in weights:
        h = tuple(x-w[4] for x in w[:4])+tuple(x-w[7] for x in w[5:7])
        char[h, sum(q*n for q,n in zip(charge,w))] += 1
    return char


def multiplicities(char, colour=True):
    # The anti-fundamental of SU(3) has representative (1,1,0).
    signs = {a+b: s*t for a,s in shifts((2,0,0,0,0))
             for b,t in shifts((1,1,0) if colour else (0,0,0))}
    out = Counter()
    for (weight,q), n in char.items():
        out[q] += signs.get(weight,0)*n
    assert min(out.values(), default=0) >= 0
    return dict(sorted((q,n) for q,n in out.items() if n))


def tensors(k, symmetric=False):
    v = [tuple(sign*int(i==j) for i in range(8)) for j in range(8) for sign in (-1,1)]
    choose = combinations_with_replacement if symmetric else combinations
    return restrict(tuple(map(sum,zip(*factors))) for factors in choose(v,k))


def main():
    reps = sorted(small_reps())
    print("D8 irreps up to 800", [d for d,_ in reps])
    assert [d for d,_ in reps] == [1,16,120,128,128,135,560,800]
    for k in range(1,9):
        ext = tensors(k)
        assert sum(ext.values()) == comb(16,k)
        flavour = multiplicities(ext, False)
        joint = multiplicities(ext)
        print("Exterior degree", k, "(15,1)", flavour, "(15,3bar)", joint)
        if k<6:
            assert not joint
        if k==5:
            assert flavour == {-9:1}
        if k==6:
            assert joint == {-4:1}
    for k in (2,3):
        traceless = tensors(k,True)-tensors(k-2,True) if k==3 else tensors(2,True)-restrict([(0,)*8])
        assert sum(traceless.values()) == (135 if k==2 else 800)
        assert multiplicities(traceless)==({11:1} if k==3 else {})
        print("Symmetric traceless degree", k, "(15,3bar)", multiplicities(traceless))


if __name__ == "__main__":
    main()
