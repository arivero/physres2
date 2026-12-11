"""Reproduce the mild-breaking path, spectral radii and curvature tests.

Python 3 with mpmath. Add --plot to write motion.png using matplotlib.
Input masses in MeV. The largest fermion mass is completed from Koide.
"""
import sys
from mpmath import mp

mp.dps = 55
r, sqrt = mp.mpf, mp.sqrt
one = r(1)
e, mu, tau_obs = map(r, ['0.51099895069', '105.6583755', '1776.93'])
pi, K, D, Ds, B, Bc = map(r, ['139.57039','493.677','1869.66','1968.35','5279.41','6274.47'])
R = (2+sqrt(3))**2
tau = (2*(sqrt(e)+sqrt(mu))+sqrt(3*(e+mu+4*sqrt(e*mu))))**2
fermion = (e,mu,tau)
end = r('92.07')


def small(x):
    return 2*(1+x)-sqrt(3*(1+4*x+x*x))


def check(q):
    assert abs(sum(x*x for x in q)/sum(q)**2-r(2)/3)<r('1e-42')


def report(label, *args):
    print(label, *(mp.nstr(x,13) for x in args))


def bisect(func, lo, hi):
    lo, hi = r(lo), r(hi)
    left = func(lo)
    if abs(func(hi)) < r('1e-51'):
        return hi
    assert left*func(hi)<0
    for _ in range(165):
        c = (lo+hi)/2
        if func(c)*left>0:
            lo = c
        else:
            hi = c
    return (lo+hi)/2


def orbit(v):
    """Signed square roots of physical scalar masses, in family order."""
    v = r(v)
    assert 0<=v<=end
    if not v:
        return (tuple(map(sqrt,fermion)),)*2
    a,b,c = (m*m+v*v for m in fermion)
    l,w = (a/c)**r('.25'),(b/c)**r('.25')
    y = lambda x: (2*w**4-small(x)**4)**r('.25')
    x = bisect(lambda u: u**4+small(y(u))**4-2*l**4,l,2**r('.25')*l)
    s = c**r('.25')
    ans = ((s*x,s*small(x),s),(s*small(y(x)),s*y(x),s))
    for q in ans:
        check(q)
        assert all(abs(qi**2-mi)<131 for qi,mi in zip(q,fermion))
    for q1,q2,m in zip(*ans,fermion):
        assert abs((q1**4+q2**4)/2-m**2-v*v)<r('1e-39')
    return ans


def regimes():
    check(list(map(sqrt,fermion)))
    report("Fermion input",*fermion)
    h0,h1 = R**2,(4+sqrt(18))**4
    a,b,c = [m*m for m in fermion]
    report("Positive offset ceilings, ordered and swappable",
           sqrt((c-h0*b-(h1-h0)*a)/(h1-1)),sqrt((c-h0*(a+b))/(2*h0-1)))
    # Uniform bounds used by the implicit path proof.
    l = lambda v: ((a+v*v)/(c+v*v))**r('.25')
    w = lambda v: ((b+v*v)/(c+v*v))**r('.25')
    z = 2**r('.25')
    assert l(0)>r('.01695') and l(end)<r('.228')
    assert w(0)>r('.243') and w(end)<r('.281')
    assert small(z*l(end))>r('-.002') and small(z*w(end))>r('-.042')
    assert l(4)>r('.042') and small(z*w(4))>-l(0)
    # First zero at x2=0: y=2-sqrt(3), x=2^(1/4) l.
    q0 = 2-sqrt(3)
    v1 = bisect(lambda v: 2*w(v)**4-q0**4-small(z*l(v))**4,2,3)
    # Second zero at y1=0: x=2-sqrt(3), y=2^(1/4) w.
    v2 = bisect(lambda v: 2*l(v)**4-q0**4-small(z*w(v))**4,90,91)
    assert abs(orbit(v1)[1][0])<r('1e-42') and abs(orbit(v2)[0][1])<r('1e-42')
    report("Signed zero crossings",v1,v2)
    for v in [r('.1'),1,10,50,end]:
        p,q=orbit(v)
        report("At v",v)
        report("A",*(u*u for u in p))
        report("B",*(u*u for u in q))
        report("Splitting b_i in MeV^2",*((u**4-w**4)/2 for u,w in zip(p,q)))
    report("Max endpoint displacement",max(abs(u*u-m) for t in orbit(end) for u,m in zip(t,fermion)))


def bounds():
    for name,pairs,seed in [
            ("literal",[(B,Bc),(pi,K),(D,Ds)],[(e+Bc)/2,0,(e+Bc)/2/R]),
            ("reassigned",[(pi,K),(D,Ds),(B,Bc)],[0,(tau_obs+Bc)/2/R,(tau_obs+Bc)/2])]:
        check(list(map(sqrt,seed)))
        rad = max(abs(m-u) for m,m0,row in zip(seed,(e,mu,tau_obs),pairs) for u in [m0,*row])
        assert abs(rad-(Bc-(e if name=="literal" else tau_obs))/2)<r('1e-40')
        report(name+" common radius",rad)
    report("Trace surplus in GeV^2",(sum(m*m for m in (pi,K,D,Ds,B,Bc))-
                                  2*sum(m*m for m in (e,mu,tau_obs)))/10**6)
    report("Trial current fraction bounds at 300 MeV",(300/(B-e))**2,(300/(Bc-e))**2)
    rad=(K-mu)/2
    report("Two retained rows: positive and signed radii",(R*K-tau_obs)/(R+1),rad)
    mid=(K+mu)/2
    for m,h in [(mid,tau_obs),(pi,D),(K,Ds),(mu,tau)]:
        x=small(sqrt(h/m))
        check([x*sqrt(m),sqrt(m),sqrt(h)])
        report("Completion, signed root ratio, middle, high",m*x*x,x,m,h)
        assert abs(x)<r('.246') and abs(m-mid)<=rad+r('1e-40') and abs(h-tau_obs)<=rad
    assert K*r('.246')**2<30<rad


def curvature():
    for n in (4,-4):
        for det in [r('-.75'),r('-.9'),r('.001')]:
            theta=mp.acos((det+one/2)*sqrt(2))/3
            x=[1+sqrt(2)*mp.cos(theta+j*2*mp.pi/3) for j in range(3)]
            u=[(x[(j+1)%3]-x[(j+2)%3])/sqrt(3) for j in range(3)]
            def ratio(t):
                q=[a*(1+t*n*b/a)**(one/n) for a,b in zip(x,u)]
                return sum(a*a for a in q)/sum(q)**2
            assert abs(mp.diff(ratio,0))<r('1e-43')
            assert abs(mp.diff(ratio,0,2)-r(2)/3*(n+(n-1)/det))<r('1e-42')
            if n==4 and det==r('-.75'):
                assert abs(mp.diff(ratio,0,3)-8*sqrt(7)/3)<r('1e-40')
    print("Curvature checks passed")


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,
                         'axes.spines.left':False,'axes.spines.bottom':False,
                         'text.color':'#193950','axes.labelcolor':'#193950',
                         'xtick.color':'#375366','ytick.color':'#375366',
                         'xtick.major.size':0,'ytick.major.size':0})
    fig,ax=plt.subplots(1,2,figsize=(9,3.55),layout='constrained')
    xs=[end*(r(i)/180)**2 for i in range(181)]
    rows=[orbit(v) for v in xs]
    for j,title in enumerate(["First family","Second family"]):
        a=ax[j]
        a.set_title(title,loc="left",fontweight="bold")
        a.set_xlabel(r"Universal soft mass $v$ (MeV)")
        for k,col in enumerate(['#007672','#B75225']):
            a.plot(xs,[float(row[k][j]**2) for row in rows],label="Branch "+"AB"[k],lw=2.15,c=col)
        a.axhline(float(fermion[j]),color='#435076',ls='--',label="Fermion",lw=1.1)
        a.set_xlim(0,94)
        a.set_ylim(-6,205)
        a.grid(axis='y',color='#DDE4E7',lw=.6)
        a.set_xticks([0,20,40,60,80,92])
    ax[0].set_ylabel('Mass (MeV)')
    ax[0].legend(frameon=False,loc='upper left',fontsize=9)
    fig.savefig("motion.png",dpi=200,bbox_inches='tight',pad_inches=.05)


if __name__=="__main__":
    regimes()
    bounds()
    curvature()
    if "--plot" in sys.argv:
        plot()
