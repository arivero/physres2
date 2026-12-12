"""Electric weights of both half-spinors, in units of e/6. Python 3."""
from collections import Counter
from itertools import combinations
from math import comb


def weight_counts(x):
    # The input singlet has electric charge x in positron units.
    charges=(4,)*6+(-2,)*9+(6*x,)
    shift=-sum(charges)//2
    table=Counter({(0,shift):1})
    for q in charges:
        table.update({(k+1,Q+q):m for (k,Q),m in table.items()})
    for parity in [0,1]:
        assert sum(m for (k,Q),m in table.items() if k%2==parity)==2**15
    for (k,Q),m in table.items():
        assert table[16-k,-Q]==m
    # Invariant lines under SU(3)_c and SU(5)_f, with spectator occupation 0 or 1.
    inv={(k+j,shift+k*sum(charges[:15])//15+j*6*x) for k in (0,15) for j in (0,1)}
    assert all(table[key]>0 for key in inv)
    if x==0:
        assert all(Q%2==1 for k,Q in table)
        assert not any(Q==0 for k,Q in inv)
    else:
        expected = [0,16] if x==-1 else [1,15]
        assert sorted(k for k,Q in inv if Q==0)==expected
    if x==-1:
        wedge=Counter(a+b for a,b in combinations(charges,2))
        assert wedge==Counter({Q:m for (k,Q),m in table.items() if k==2})
        assert sum(wedge.values())==comb(16,2)==120
        # The +4/3 sector also has a colour sextet from the antisymmetric
        # up flavour. Remove its six weights before counting antitriplets.
        assert wedge[8]==3*3+6 and wedge[-8]==3*3
        assert wedge[-2]>=6
        print("degree two charge /6 and dimensions",sorted(wedge.items()))
    print("x",x,"invariant (degree, charge /6)",sorted(inv))


if __name__=="__main__":
    for charge in (-1,0,1):
        weight_counts(charge)
    # From triplet junctions only, two ups at x=2, three downs at x=1.
    for x, expected in ((0,0),(1,3),(2,2)):
        assert sum(q+6*sign*x==-8 for q in (4,4,-2,-2,-2)
                   for sign in (-1,1))==expected
    print("Both half-spinors and the charged junctions passed")
