"""Exact finite parts of the K3 pair-multiplicity argument. Python 3.10+."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def norm(x):
    return dot(x, x)


def dplus(x):
    return sum(x) % 2 == 0 and all((v-x[0]) % 1 == 0 for v in x) and (2*x[0]) % 1 == 0


def check_trace():
    # The Riemann-Roch character identities are quadratic. Test each
    # coefficient by polarization on axes and sums of distinct axes.
    for u in product((F(0), F(1)), repeat=5):
        a,b = u[:2],u[2:]
        def sym(x):
            return sum((x[i]+x[j])**2 for i in range(len(x)) for j in range(i,len(x)))
        def mean(x):
            return sum(x)/len(x)
        def spread(x):
            return sum((v-mean(x))**2 for v in x)
        lhs=sym(a)/6+sym(b)/12-sum((x+y)**2 for x in a for y in b)/6
        rhs=(mean(a)-mean(b))**2+spread(a)/6+spread(b)/12
        assert lhs == rhs
    print("Quadratic trace identities agree on all 32 polarization inputs.")


def determinant(g):
    n=len(g)
    total=0
    for p in permutations(range(n)):
        v=1
        for i,j in enumerate(p):
            v*=g[i][j]*(-1)**sum(k>j for k in p[:i])
        total+=v
    return total


def psd(g):
    for k in range(1,len(g)+1):
        for sites in combinations(range(len(g)),k):
            if determinant(tuple(tuple(g[i][j] for j in sites) for i in sites)) < 0:
                return False
    return True


def h1(d):
    # d is the positive squared norm of an honest slope-zero integral class.
    assert d % 2 == 0 and (d == 0 or d >= 4)
    return 0 if d == 0 else d//2-2


@lru_cache(None)
def possibilities(x,y):
    # x=|2a|^2, y=|2b|^2. The classes a+b and a-b are honest.
    options=[]
    limit=isqrt(x*y)
    for g in range(-limit,limit+1):
        plus,minus=x+y+2*g,x+y-2*g
        if plus%8 or minus%8 or 8 in (plus,minus):
            continue
        options.append((g,h1(plus//4),h1(minus//4)))
    return options


def split_lines():
    # Mixed parallel line arranged as U=(a,b), D=(-a,c,d).
    # Bianchi: 3(2|2a|²+|2b|²+|2c|²+|2d|²) <= 4*48.
    norms=[0]+list(range(4,65,2))
    candidates=0
    for a,b in product(norms, repeat=2):
        if 2*a+b>64:
            continue
        for ab,plus_ab,minus_ab in possibilities(a,b):
            uu=h1(a)+h1(b)+plus_ab
            if uu==0 or uu%3:
                continue
            for c,d in product(norms, repeat=2):
                if d<c or 2*a+b+c+d>64:
                    continue
                for ac,plus_ac,minus_ac in possibilities(a,c):
                    for ad,plus_ad,minus_ad in possibilities(a,d):
                        for cd,plus_cd,_ in possibilities(c,d):
                            dd=h1(a)+h1(c)+h1(d)+minus_ac+minus_ad+plus_cd
                            if dd!=2*uu:
                                continue
                            for bc,plus_bc,_ in possibilities(b,c):
                                for bd,plus_bd,_ in possibilities(b,d):
                                    ud=minus_ab+plus_ac+plus_ad+plus_bc+plus_bd
                                    if ud!=dd:
                                        continue
                                    g=((a,ab,ac,ad),(ab,b,bc,bd),
                                       (ac,bc,c,cd),(ad,bd,cd,d))
                                    candidates+=1
                                    assert not psd(g), (uu//3,g)
    assert candidates==24
    print("Matched split lines:",candidates,"candidate Gram matrices, none positive semidefinite.")


def rank_two_check():
    # U=X+X, D=X*+Z, irreducible rank-two Z, p=2x, d=c1(X tensor Z).
    for m in (1,2):
        p2=2*m+4
        candidates=[]
        for d2 in range(0,12*m+11,2):
            pd=F(15*m+20,4)+F(d2,8)
            if pd.denominator!=1:
                continue
            candidates.append((d2,int(pd)))
            assert pd**2>p2*d2
        print("Matched line plus rank two, m =",m,"excluded (d^2, p.d):",candidates)


def central():
    # Bianchi and cocharacter condition. The bound n=|2a|²>=6 forces |t|<=4.
    options=[(m,t,F(-3,t)) for m in range(1,5) for t in range(-4,5)
             if t%4==1 and (m+2)*(15+t*t)==96]
    assert options==[(2,-3,1),(4,1,-3)]
    for m,t,y in options:
        h=(F(1,2),)*15+(F(t,2),)
        q=(2,)*6+(-1,)*9+(y,)
        d=2*(m+2)
        assert dplus(h) and dplus(q) and dot(q,h)==0
        colour=(1,1,-2)*5+(0,)
        assert dplus(tuple(F(z+w,3) for z,w in zip(colour,q))) == (y==-3)
        if y==1:
            T=(F(1,2),)*15+(F(5,2),)
            assert dplus(T) and dot(T,h)==0
            assert q[6]+q[15]==0
            assert T[6]+T[15]==3 and T[6]-T[15]==-2
            assert (q[6]+q[15])-(q[6]-q[15])==2
            assert q[-1]==F(2,5)*T[-1] and sum(q[:15])==F(2,5)*sum(T[:15])
        assert norm(h)*d==48
        assert 6*2+9*(-1)+t*y==0
        # Coefficients in a Kummer exceptional basis E_i with E_i²=-2.
        ell=((F(1,2),)*8+(F(-1,2),)*8 if t==-3 else (1,)*3+(-1,)*3+(0,)*10)
        assert 2*norm(ell)==d and sum(ell)==0
        assert all((a-ell[0])%1==0 for a in ell)
        # 480 roots. A pair of opposite charged roots counts once.
        vectors=16
        hypers=19
        per_charge={}
        for i,j in combinations(range(16),2):
            for sign in (-1,1):
                c=h[i]+sign*h[j]
                assert c%1==0
                if c==0:
                    vectors+=2
                else:
                    n=h1(int(c*c*d))
                    hypers+=n
                    charge=abs(q[i]+sign*q[j])
                    per_charge[charge]=per_charge.get(charge,0)+n
        vectors-=1  # one Abelian vector combines with a neutral hyper
        assert hypers-vectors==244
        assert (hypers,vectors)==((469,225) if t==-3 else (499,255))
        e2_g32=F(45,2*norm(q))
        print("m =",m,"t =",t,"x =",y/3,"(H,V) =",(hypers,vectors),
              "e^2/g3^2 =",e2_g32,"root hypers by |3Q|:",sorted(per_charge.items()))
    # Six-dimensional gauge anomaly traces. For SU(N) use the fundamental
    # as reference, so A,B,C for wedge two are N-2,N-8,3.
    for n,k,f in ((15,2,16),(16,4,0)):
        assert k*(n-8)+f==2*n
        assert k*3-6==(0 if n==15 else 6)
    assert 2*(15-4)-14*2+2*3==0
    t2=2*105+14*15*4+2*15*9
    t4=2*105+14*15*16+2*15*81
    assert (t2,t4,2*13+14*4+2*9)==(1320,6000,100)


if __name__=="__main__":
    check_trace()
    split_lines()
    rank_two_check()
    central()
