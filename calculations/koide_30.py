#!/usr/bin/env python3
"""Rank particle triples once, at their best relative sign. Masses in MeV."""
from itertools import combinations, product
from math import sqrt, inf

# The March calculation used these 30 numerical entries. eta_b is deliberately
# left at its old Upsilon-like input only in the historical control.
MARCH = dict(e=.511, mu=105.66, tau=1776.86, u=2.16, d=4.67, s=93.4,
             c=1270., b=4180., t=172760., W=80369., Z=91188., H=125250.,
             fpi=92., vEW=246220., pi=139.57, K=493.68, eta=547.86,
             etap=957.78, D=1869.66, Ds=1968.35, etac=2983.70, B=5279.34,
             Bs=5366.88, Bc=6274.47, etab=9460.40, rho=775.26, omega=782.66,
             phi=1019.46, Jpsi=3096.90, Ups=9460.30)
REPAIRED = dict(MARCH, etab=9398.7)
# 2026 central values, retaining the two historical scale entries. This
# comparison mixes schemes exactly as the March diagnostic does.
UPDATED = dict(REPAIRED, e=.51099895069, mu=105.6583755, tau=1776.93, d=4.70,
               s=92.9, c=1272.9, b=4186., t=172600., W=80362.5, Z=91187.9,
               H=125130., pi=139.57039, K=493.677, eta=547.862,
               etac=2984.09, B=5279.41, Bs=5366.93, Ups=9460.40)
TESTS = [("e", "mu", "tau"), ("c", "b", "t"), ("s", "c", "b"), ("tau","vEW","Bc")]


def score(masses, names, signs):
    total = sum(masses[n] for n in names)
    den = sum(s*sqrt(masses[n]) for s,n in zip(signs,names))**2
    q = total/den if den else inf
    return abs(q/(2/3)-1),q,names,signs


def rank(masses):
    return sorted(min(score(masses, names, (1,a,b))
                      for a,b in product([1,-1],repeat=2))
                  for names in combinations(masses,3))


def label(row):
    return ",".join(("+" if s>0 else "-")+n for n,s in zip(row[2],row[3]))


def report(title, masses):
    rows = rank(masses)
    assert len(rows)==4060
    ranks = {row[2]:i for i,row in enumerate(rows,1)}
    positions = [ranks[t] for t in TESTS]
    counts = [sum(x[0]<tol for x in rows) for tol in [.001,.005,.01]]
    print(title,"ranks",positions,"counts",counts)
    for n in positions:
        x = rows[n-1]
        print(n,label(x),x[1],x[0])
    for n,x in enumerate(rows[:20],1):
        print(f"| {n} | {label(x)} | {x[1]:.8f} | {100*x[0]:.4f} |")
    return positions, counts


def old_index():
    # The old ranking skipped only (---) and sorted signed rows before
    # collapsing them. The plus-prefixed label breaks ties first.
    signed = [score(MARCH,names,signs) for names in combinations(MARCH,3)
              for signs in product([-1,1],repeat=3) if signs!=(-1,-1,-1)]
    signed.sort(key=lambda t:(t[0],t[1],label(t)))
    return [next(i for i,row in enumerate(signed,1) if label(row)==key)
            for key in ("+c,+b,+t","-s,+c,+b")]


if __name__=="__main__":
    assert old_index()==[113,324]
    print("Seven sign rows per triple",old_index())
    for name,pool in [("March",MARCH),("eta_b repaired",REPAIRED),("2026",UPDATED)]:
        positions,counts=report(name,pool)
        assert (positions,counts)=={
            "March":([1,77,213,2],[21,96,178]),
            "eta_b repaired":([1,80,214,4],[22,95,177]),
            "2026":([1,76,203,4],[21,94,178]),
        }[name]
    from meson_koide_scan import MESONS
    for mass in (MESONS["pi"],134.9768):
        pool=dict(MESONS,pi=mass)
        print("Pion",mass,[(label(r),100*r[0]) for r in rank(pool) if r[0]<.002])
