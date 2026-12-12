"""Exact charge and Narain checks. Python 3, standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def add(x,y,t=1):
    return tuple(a+t*b for a,b in zip(x,y,strict=True))


def unit(n,i):
    return tuple(int(k==i) for k in range(n))


def dplus(x):
    return sum(x)%2==0 and all(r%1==x[0]%1 for r in x) and (2*x[0])%1==0


def roots():
    for i,j in combinations(range(16),2):
        for s,t in product((1,-1),repeat=2):
            yield tuple(s*int(i==k)+t*int(j==k) for k in range(16))


a=add(unit(16,0),unit(16,8))
b=(1,)*8+(0,)*8
c=F(-1,16)
A=add(tuple(-k for k in a),b,c)
R2=-c-4*c*c


def lift(x):
    assert dplus(x)
    w=dot(b,x)
    n=-dot(add(a,b),x)
    return w,n,add(x,a,w)


def metric(p,q):
    return p[0]*q[1]+p[1]*q[0]+dot(p[2],q[2])


def narain(p):
    w,n,l=p
    assert w%1==n%1==0 and dplus(l[:8]) and dplus(l[8:])
    return n-dot(A,l)-w*(R2+dot(A,A)/F(2))


def check_lift():
    # A generating set of D16+ is the D16 simple roots and its spinor glue.
    gen=[add(unit(16,i),unit(16,i+1),-1) for i in range(15)]
    gen+=[add(unit(16,14),unit(16,15)),(F(1,2),)*16]
    u=(-2,2,tuple(-2*x for x in a))
    v=(2,-3,add(tuple(2*x for x in a),b,F(1,2)))
    assert metric(u,u)==metric(v,v)==0 and metric(u,v)==1
    assert narain(u)==-2*c and narain(v)==-F(1,2)-2*c
    assert narain(u)+narain(v)!=0
    for x in gen:
        p=lift(x)
        assert narain(p)==0 and metric(p,u)==metric(p,v)==0
        for y in gen:
            assert metric(p,lift(y))==dot(x,y)
    Q3=(2,)*6+(-1,)*9+(-3,)
    assert sum(Q3)==0 and dot(Q3,Q3)==42
    total=Counter()
    for x in roots():
        p=lift(x)
        assert metric(p,p)==2 and narain(p)==0
        assert metric(p,lift(Q3))==dot(x,Q3)
        total[(int(p[0])%2,bool(x[-1]))]+=1
    assert total==Counter({(0,False):196,(1,False):224,(0,True):28,(1,True):32})
    print("winding parity, extra index -> root counts:",dict(total))
    print("D16+ plus a hyperbolic plane, R^2 =",R2)


def exceptional():
    # A8 roots and the two 84s, in the sum-zero hyperplane of R^9.
    su9=[unit(9,i) for i in range(9)]
    adj=set(add(u,v,-1) for u in su9 for v in su9 if u!=v)
    triple=lambda slots:tuple(F(int(i in slots))-F(1,3) for i in range(9))
    for slots in combinations(range(9),3):
        q=triple(slots)
        adj.update([q,tuple(-z for z in q)])
    assert len(adj)==240 and all(dot(x,x)==2 and sum(x)==0 for x in adj)
    for t in (0,F(1,3)):
        q=tuple(x+t for x in (F(2,3),)*2+(F(-1,3),)*3+(0,)*3)+(-F(1,3)-8*t,)
        assert sum(q)==0 and all((3*y)%1==0 for y in q)
        W=[add(su9[i],su9[j],-1) for i in range(5) for j in range(5,8)]
        W.append(tuple(-x for x in triple((5,6,7))))
        assert set(W)<=adj
        assert all(add(x,y) not in adj and dot(x,y)>=0 for x,y in combinations(W,2))
        charges=[dot(q,x) for x in W]
        assert charges==[F(2,3)]*6+[F(-1,3)]*9+[-3*t]
        pair=Counter(a+b for a,b in combinations(charges,2))
        assert pair[F(4,3)]==15 and sum(pair.values())==120
        if t:
            assert pair[F(-4,3)]==9 and dot(q,q)==F(34,3)
        print("x =",-3*t,"pair dimensions by charge:",{str(k):v for k,v in pair.items()})
    assert F(2*24,2+5)+F(8,1+3)>8
    assert 248*247//2==248+30380
    assert 15*3+10*6+5*3==120


if __name__=="__main__":
    check_lift()
    exceptional()
