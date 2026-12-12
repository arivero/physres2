#!/usr/bin/env python3
"""A chiral composite spectrum. Hypercharge and baryon number in sixths.
The 32 rows are complex hypercolour flavours, not a real SO(32) vector.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as frac
from itertools import combinations_with_replacement, product
from pathlib import Path


@dataclass(frozen=True, order=True)
class Rep:
    c: int
    w: int
    y: int
    b: int
    l: int

    def conj(self):
        return Rep(-self.c if abs(self.c) in (3,6) else self.c,self.w,
                   -self.y,-self.b,-self.l)

    @property
    def dim(self):
        return abs(self.c)*self.w

    def colour(self):
        return self.w*frac({1:0,3:1,6:5,8:6}[abs(self.c)],2)

    def weak(self):
        return abs(self.c)*frac(self.w*(self.w**2-1),12)


# U = two up singlet endpoints. A = one anticolour doublet.
V = {"u":Rep(3,1,4,-1,0),"c":Rep(3,1,4,-1,0),
     **{i:Rep(3,1,-2,-1,0) for i in "dsb"},
     "A":Rep(-3,2,-1,1,1),
     **{i:Rep(-3,1,2,1,-1) for i in "DSB"},
     "E":Rep(1,1,-6,3,0),"J":Rep(1,1,-12,-3,3)}
LIGHT = {"Q":Rep(3,2,1,2,0),"Uc":Rep(-3,1,-4,-2,0),
         "Dc":Rep(-3,1,2,-2,0),"L":Rep(1,2,-3,0,1),
         "Ec":Rep(1,1,6,0,-1),"Nc":Rep(1,1,0,0,-1),
         "X":Rep(-3,1,8,-2,0),"T":Rep(3,1,-8,2,0)}
EXAMPLE = {"Q":["AD","AS","AB"],"Uc":["ss","sb","bb"],
           "Dc":["cd","cs","cb"],"L":["Ad","As","Ab"],
           "Ec":["cD","cS","cB"],"Nc":["dD","sS","bB"],
           "X":["uu","uc","cc"],"T":["dE","sE","bE"]}


def colour(a,b):
    if a==1 or b==1:
        return [(a*b,1)]
    if a==-b:
        return [(1,0),(8,0)]
    assert a==b and abs(a)==3
    return [(2*a,1),(-a,-1)]


def weak(a,b):
    return [(a*b,1)] if 1 in (a,b) else [(3,1),(1,-1)]


def decompose():
    content = defaultdict(list)
    for i,j in combinations_with_replacement(V,2):
        a,b = V[i],V[j]
        for (c,sc),(w,sw) in product(colour(a.c,b.c),weak(a.w,b.w)):
            if i==j and sc*sw!=-1:
                continue
            content[Rep(c,w,a.y+b.y,a.b+b.b,a.l+b.l)].append(i+j)
    return content


def size(reps):
    return sum(k.dim*n for k,n in reps.items())


def indices(reps):
    return (sum(k.colour()*n for k,n in reps.items()),
            sum(k.weak()*n for k,n in reps.items()),
            sum(frac(k.dim*k.y**2,36)*n for k,n in reps.items()))


def anomalies(reps):
    """Y and B-L including mixed Cartan, gravitational and Witten tests."""
    out = Counter()
    for r,n in reps.items():
        d = r.dim
        y,z = r.y,r.b-6*r.l
        out["c3"] += n*r.w*{1:0,3:1,-3:-1,6:7,-6:-7,8:0}[r.c]
        out["wZ2"] += n*2*r.weak()
        for code,x in [("y",y),("b-l",z)]:
            out[code] += n*d*x
            out[code+" c2"] += n*x*r.colour()
            out[code+" w2"] += n*x*r.weak()
        for i in range(4):
            out["cubic "+str(i)] += n*d*y**i*z**(3-i)
    out["wZ2"] %= 2
    return {k:x for k,x in out.items() if x}


def augment(reps):
    """Gap self-conjugates and conjugate pairs with invariant bilinears first."""
    flips = Counter()
    for r,n in reps.items():
        conj = r.conj()
        # A doublet has antisymmetric invariant form. It needs even multiplicity.
        if r==conj:
            if r.w==2 and n%2:
                flips[conj] += 1
        elif n>reps[conj]:
            flips[conj] += n-reps[conj]
    return flips


def reduce_flips(extra,sym):
    sector = Counter()
    for r,n in extra.items():
        b,l = {"B,L":(r.b,r.l),"B-L":(r.b-6*r.l,0),"B":(r.b,0),
               "gauge":(0,0)}[sym]
        sector[Rep(r.c,r.w,r.y,b,l)] += n
    return augment(sector)


def endpoint_counts():
    # Assume all AR and AD doublets and all UU and DE exotic directions
    # are kept. No left weak triplet or additional quark direction.
    for A,R,D,U in product(range(1,5),repeat=4):
        if A*R==A*D==U*(U+1)//2==D==3 and D*(D+1)//2>=3 and U*D>=3 and U*R>=3:
            yield A,R,D,U


def tsv(content,light,full,small):
    out = ["colour\tweak\t6Y\t6B\tL\tpairs\tretained\tfull_flips_conjugate\tminimal_flips_conjugate"]
    for r,pairs in sorted(content.items()):
        out.append("\t".join(map(str,[r.c,r.w,r.y,r.b,r.l,",".join(pairs),light[r],
                                     full[r.conj()],small[r.conj()]])))
    return "\n".join(out)+"\n"


def three_families():
    # Counts of Uc,Dc,Ec,Nc, fixing three Q and L doublets.
    # Solve colour, SU(3)^2 Y, mixed gravitational Y and B-L at once.
    candidates = []
    for U,D,E,N in product(range(7),range(7),range(7),range(10)):
        if 6-U-D or 6-4*U+2*D:
            continue
        if 18-12*U+6*D-18+6*E:
            continue
        if 6-U-D-6+E+N:
            continue
        candidates.append((U,D,E,N))
    return candidates


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--table",action="store_true")
    a = parser.parse_args()
    content = decompose()
    before = Counter(V.values())
    mes = Counter({r:len(ids) for r,ids in content.items()})
    light = Counter({r:3 for r in LIGHT.values()})
    extra = mes-light
    flips = Counter({r.conj():n for r,n in extra.items()})
    small = augment(extra)
    UV = Counter({r:n*28 for r,n in before.items()})
    for key,reps in [("flavours",before),("mesons",mes),("light",light),
                     ("full flips",flips),("minimal flips",small),
                     ("electric plus full",UV+flips),("electric plus minimal",UV+small)]:
        print(key,"dimension",size(reps),"indices",*indices(reps),
              "b3",9-indices(reps)[0])
    for key,r in LIGHT.items():
        print(key,mes[r],content[r])
    print("allowed counts",three_families(),"endpoint counts",list(endpoint_counts()))
    for sym in ["B,L","B-L","B","gauge"]:
        reduced = reduce_flips(extra,sym)
        print(sym,size(reduced),indices(reduced)[0],9-indices(UV)[0]-indices(reduced)[0])
    string = tsv(content,light,flips,small)
    file = Path(__file__).with_name("spectrum.tsv")
    if a.table:
        file.write_text(string)
    if a.check:
        assert file.read_text()==string
        assert (size(before),size(mes),size(light),size(flips))==(32,496,66,430)
        assert all(sum(getattr(r,k)*r.dim for r in V.values())==0 for k in ("y","b","l"))
        assert list(endpoint_counts())==[(1,3,3,2)]
        assert [size(reduce_flips(extra,s)) for s in ("B,L","B-L","B","gauge")]==[418,418,210,192]
        assert three_families()==[(3,3,3,3)]
        assert not anomalies(light)
        assert anomalies(UV)==anomalies(mes)
        assert not anomalies(UV+flips) and not anomalies(UV+small)
        assert all(n<=mes[r] for r,n in light.items())
        assert all(sorted(pair) in list(map(sorted,content[LIGHT[rep]]))
                   for rep in LIGHT for pair in EXAMPLE[rep])
        assert all((extra+small)[r]==(extra+small)[r.conj()] for r in extra+small)
        assert indices(mes)==tuple(30*i for i in indices(before))
        assert indices(light)[0]==9 and indices(flips)[0]==141
        assert max(i*(3-i) for i in range(3))==2
        print("PASS")


if __name__=="__main__":
    main()
