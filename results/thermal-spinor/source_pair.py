"""Matrix elements using the already defined closed walks and two source vectors."""
from math import comb
from pion_moments import UNIT, N, K_moments, R, decimals, taylor, remainder

def moment(L,A,t,r):
    # Use K=6-H_A, hence H_A^r=(6-K)^r. All powers below are diagonal at D.
    lo,hi=K_moments(L,A)
    count=N-r
    def enclosure(lower):
        return [sum(comb(r,d)*6**(r-d)*(-1)**d*
                    (lo if lower==(d%2==0) else hi)[j+d]
                    for d in range(r+1)) for j in range(count+1)]
    # count! times series, denominator and tail using same truncation.
    a,b=[R(taylor(t, [*enclosure(k), *([0]*r)]),UNIT) for k in (True,False)]
    den=taylor(6*t,[1]*(N+1))
    # Bound omitted terms starting at count+1 in N! units
    rem=R((7*t)**(count+1)*(count+2),count+2-7*t)*13**r
    for j in range(count+2,N+1):rem*=j
    if r==0:rem/=count+1
    # r=1 counts exactly N!/(count+1)! = 1, r=2 counts N
    vals=[x/y for x in (a-rem,b+rem) for y in (den,den+remainder(6*t))]
    return min(vals),max(vals)

if __name__=='__main__':
    for A in [R('.23466164'),R('.24466164')]:
        for h in (24,32):
            print('A',float(A),'h',h)
            for k in range(3):
                for L in (0,48):
                    v=[moment(L,A,t,k) for t in (h,2*h,3*h)]
                    print('r=',k,'L=',L,' '.join('['+decimals(a,11)+','+decimals(b,11,True)+']' for a,b in v),flush=True)
