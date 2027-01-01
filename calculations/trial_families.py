"""Reproduce the fixed trials in physres2 issue 32, 1 January 2027."""
import csv
from itertools import combinations, permutations, product
from math import log, prod, sqrt
from pathlib import Path
import numpy as np

F_PI = 92.2
PAIRS = (("pi","mu"),("K","mu"),("D","tau"),("B","e"))
SEED = 20270101
SETS = 2_000_000


def pion_trials():
    with (Path(__file__).resolve().parents[1]/"results/cancellations/charged.tsv").open() as f:
        m = {r["name"]: float(r["mass"])*1000 for r in csv.DictReader(f, delimiter="\t")}
    ratio = lambda M,l: (m[M]**2-l**2)/F_PI**2
    tol = abs(ratio("pi",m["mu"])-1)
    print("ratios", [ratio(M,m[l]) for M,l in PAIRS], "tolerance",tol)
    lep = ("e","mu","tau")
    def success(draw):
        return min(abs(ratio(M,draw[l])-1) for M,l in PAIRS)<=tol
    perm = sum(success(dict(zip(lep,draw))) for draw in permutations(m[l] for l in lep))
    print("permutations",perm,"/6")
    # A lepton draw qualifies in the union of the intervals for its label.
    for ceiling,local in [(2000,False),(10000,False),(2000,True)]:
        prob={}
        for l in lep:
            low,high = (50,200) if local and l=="mu" else (.1,ceiling)
            intervals=[]
            for M,label in PAIRS:
                if label!=l:
                    continue
                a,b=[sqrt(max(0,m[M]**2-F_PI**2*(1+x))) for x in (tol,-tol)]
                if min(b,high)>max(a,low):
                    intervals.append((max(a,low),min(b,high)))
            covered=0
            end=low
            for a,b in sorted(intervals):
                if b>max(end,a):
                    covered+=log(b/max(end,a))
                end=max(end,b)
            prob[l]=covered/log(high/low)
        print("ceiling, local, label probabilities, family probability",
              ceiling,local,prob,1-prod(1-x for x in prob.values()))


def overlap():
    rng=np.random.Generator(np.random.PCG64(SEED))
    pairs=list(combinations(range(6),2))
    hits=np.zeros(3,dtype=np.int64)
    for start in range(0,SETS,20000):
        n=min(20000, SETS-start)
        # One six-mass set per row. Compare squared denominators without division.
        m=np.exp(rng.uniform(log(2),log(180000),(n,6))).T
        a=np.sqrt(m)
        counts=np.zeros((len(pairs),n),dtype=np.int8)
        fixed=np.ones(n,dtype=bool)
        for i,j,k in combinations(range(6),3):
            total=1.5*(m[i]+m[j]+m[k])
            good=np.zeros(n,dtype=bool)
            for sj,sk in product([1,-1],repeat=2):
                den=(a[i]+sj*a[j]+sk*a[k])**2
                hit=np.abs(total-den)<=.015*den
                good |= hit
                if ((i,j,k)==(2,3,4) and sj==sk==-1) or ((i,j,k)==(3,4,5) and sj==sk==1):
                    fixed &= hit
            for pair in ((i,j),(i,k),(j,k)):
                counts[pairs.index(pair)] += good
        shared=counts[pairs.index((3,4))]>=2
        any_two=counts.max(axis=0)>=2
        assert np.all(~fixed|shared) and np.all(~shared|any_two)
        hits+=np.count_nonzero([fixed,shared,any_two],axis=1)
    for label,num in zip(("signed scb/cbt","shared cb","any shared pair"),hits):
        p=num/SETS
        print(label,num,"/",SETS,"p",p,"SE",sqrt(p*(1-p)/SETS))


if __name__=="__main__":
    pion_trials()
    overlap()
