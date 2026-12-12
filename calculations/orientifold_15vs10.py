#!/usr/bin/env python3
"""D9 projection and the proposed two-endpoint interpretation, T6/Z3 with Ω.
Replaces the 16-entry trace-one ansatz. See results/string-endpoints.
No discrete B-field rank reduction. Frequencies are integers modulo 3.
"""
import argparse
from collections import Counter
from itertools import product,combinations,combinations_with_replacement
from math import comb
from pathlib import Path
import numpy as np

BLOCKS = tuple(product(range(3),repeat=2))


def cp(n):
    """Standard commuting order-three Wilson solution, n=0,...,4."""
    return {(a,w):n if w else (8 if not a else 12)-2*n for a,w in BLOCKS}


def tadpoles(C):
    def trace(i):
        D = [sum(v for (a,w),v in C.items() if (a+i*w)%3==k) for k in range(3)]
        assert D[1]==D[2]
        return D[0]-D[1]
    return [trace(i) for i in range(3)]


def sector_count(C):
    """Each root occurs in the exterior square of the *whole* 32."""
    labels = [p for p,v in C.items() for _ in range(v)]
    return Counter(((i+j)%3,(l+m)%3)
                   for (i,l),(j,m) in combinations(labels,2))


def assignments():
    """Distribute 5 primitive triplets, their images and two neutral entries.
    Each triplet is a scalar block for a commuting automorphism of colour.
    A nonzero Wilson pair must have all three twist multiplicities equal.
    """
    targets = {tuple(cp(n).values()):n for n in range(5)}
    table = Counter()
    best = {}
    witness = {}
    for pts in product(BLOCKS,repeat=5):
        d=[0]*9
        for a,w in pts:
            d[3*a+w]+=3
            d[3*((-a)%3)+(-w)%3]+=3
        # The two extra singlets are a real plane (or two trivial directions).
        for a,w in ((0,0),(1,0),(0,1),(1,1),(2,1)):
            e=d.copy()
            e[3*a+w]+=1
            e[3*((-a)%3)+(-w)%3]+=1
            case=targets.get(tuple(e))
            if case is None:
                continue
            table[case]+=1
            scores=[0,0]
            double=0
            for (p,s),(q,t) in product(pts[:2],pts[2:]):
                valid=[(p+h*q)%3!=0 and (s+h*t)%3==0 for h in (-1,1)]
                for k,v in enumerate(valid):
                    scores[k]+=int(v)
                double+=int(all(valid))
            for key,v in zip(["meson","mixed diquark","combined","both"],scores+[sum(scores),double]):
                if v>best.get((case,key),-1):
                    best[case,key]=v
                    witness[case,key]=pts
    return table,best,witness


# Branch under the trial diagonal SU(3), weak SU(2) and 6Y. A,B,C belong
# to the 12. D,d,0,1 belong to the SO(8) vector. Lower-case d denotes D*.
V12={"A":(3,2,1),"B":(-3,1,-4),"C":(-3,1,2)}
V8={"D":(3,1,-2),"d":(-3,1,2),"0":(1,1,0),"1":(1,1,0)}


def cc(c):
    return -c if abs(c) in (3,6) else c


def tensors(r,s,exterior=False):
    a,b,u=r
    c,d,v=s
    if 1 in (a,c):
        colours=[(a*c,1)]
    elif a==-c:
        colours=[(1,0),(8,0)]
    else:
        assert a==c
        colours=[(2*a,1),(-a,-1)]
    weak=[(b*d,1)] if 1 in (b,d) else [(3,1),(1,-1)]
    return [(x,y,u+v) for (x,i),(y,j) in product(colours,weak)
            if not exterior or i*j==-1]


def branching():
    rows={}
    for i,j in combinations_with_replacement(V12,2):
        rows["chi_"+i+j]=tensors(V12[i],V12[j],i==j)
    for i,(c,w,y) in V12.items():
        for j,g in V8.items():
            rows["psi_"+i+j]=tensors((cc(c),w,-y),g)
    return rows


def dimensions(values):
    return sum(abs(c)*w for c,w,y in values)


def report_spectrum(table=False,check=False):
    rows=branching()
    chars=Counter(representation for values in rows.values() for representation in values)
    print("multiplets before breaking")
    text="source\tcolour\tweak\t6Y\tdimension\n"
    for label,values in rows.items():
        for c,w,y in values:
            text+=f"{label}\t{c}\t{w}\t{y}\t{abs(c)*w}\n"
    path=Path(__file__).resolve().parents[1]/"results/string-endpoints/spectrum.tsv"
    if table:
        path.write_text(text)
    if check:
        assert path.read_text()==text
    reps={"Q":(3,2,1),"Uc":(-3,1,-4),"Dc":(-3,1,2),"L":(1,2,-3),
          "Ec":(1,1,6),"Nc":(1,1,0)}
    for label,key in reps.items():
        c,w,y=key
        print(label,"copies / conjugates",chars[key],chars[cc(c),w,-y])
    if check:
        assert dimensions([r for v in rows.values() for r in v])==162
        assert [(chars[c,w,y],chars[cc(c),w,-y]) for c,w,y in reps.values()]==[
            (1,2),(1,3),(1,3),(2,1),(1,0),(1,1)]
        assert chars[(-6,2,1)]==1 and chars[(6,2,-1)]==0
        # Cubic and mixed anomalies of the semisimple subgroup and 6Y.
        cc3={3:1,-3:-1,6:7,-6:-7,1:0,8:0}
        tc={1:0,3:1,6:5,8:6}
        assert sum(cc3[c]*w*n for (c,w,y),n in chars.items())==0
        assert sum(y*tc[abs(c)]*w*n for (c,w,y),n in chars.items())==0
        assert sum(y*abs(c)*w*(w*w-1)*n for (c,w,y),n in chars.items())==0
        for i in (1,3):
            assert sum(y**i*abs(c)*w*n for (c,w,y),n in chars.items())==0
        assert sum(n*abs(c) for (c,w,y),n in chars.items() if w==2)%2==0


def junction(allow_neutral):
    """Net colour excesses +1 and -1 mod 3 and vanishing electric charge."""
    for k in range(2,9,2):
        states=[]
        for a,b,n in product(range(k+1),repeat=3):
            if a+b+n!=k or (n and not allow_neutral):
                continue
            for u,d in product(range(-a,a+1,2),range(-b,b+1,2)):
                if 2*u==d and (u-1)%3==0 and (d+1)%3==0:
                    states.append((u,d,n))
        if states:
            return k,states


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--table",action="store_true")
    args=parser.parse_args()
    for n in range(5):
        c=cp(n)
        N=sector_count(c)
        gauge,matter=N[0,0],N[2,0]
        print(n,tadpoles(c),"gauge, chiral per complex plane",gauge,matter)
        if args.check:
            assert sum(c.values())==32 and tadpoles(c)==[-4]*3
            assert sum(N.values())==comb(32,2)
            assert gauge==(12-2*n)**2+comb(8-2*n,2)+3*n*n
            assert matter==comb(12-2*n,2)+(12-2*n)*(8-2*n)+3*n*n
    table,best,ex=assignments()
    print("embeddings",table)
    for k in sorted(best):
        print(k,best[k],"example",ex[k])
    report_spectrum(args.table,args.check)
    print("neutral colour link with and without neutral directions",junction(True),junction(False))
    if args.check:
        assert table=={0:80,3:1920}
        assert best[0,"combined"]==9 and best[0,"both"]==3
        assert best[3,"combined"]==3 and best[3,"both"]==0
        assert junction(True)[0]==4 and junction(False)[0]==6
        print("PASS")


if __name__=="__main__":
    main()
