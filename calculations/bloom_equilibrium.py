"""Amplitude-phase and radial tests at the original March reference inputs."""
from mpmath import mp
from fractions import Fraction


def logtrace(t, y):
    """Trace of squared eigenvalues times log minus 3/2 for one scalar block."""
    a = 1+4*t*t+2*y
    gap = mp.sqrt((a-1)**2+16*t*t)
    return sum(x*x*(mp.log(x)-mp.mpf("1.5")) for x in
               [(a+1+gap)/2, (a+1-gap)/2])


def cw(t, y, weight=2):
    return logtrace(t, y)+logtrace(t, -y)-weight*logtrace(t, 0)


def radial():
    x, y = mp.sqrt(3), mp.mpf("0.1")
    for weight in (1, 2):
        v = lambda t: cw(t, y, weight)
        print("Weyl weight",weight,"rise, slope, curvature",
              *[mp.nstr(z, 12) for z in (v(x)-v(0),mp.diff(v,x),mp.diff(v,x,2))])
    h = lambda t: 2*t*(1+t*t/3)**2
    assert mp.almosteq(mp.diff(h,x),24)
    slope = mp.diff(v,x)/(64*mp.pi**2)
    curv = mp.diff(v,x,2)/(64*mp.pi**2)
    crit = slope/(2*y*mp.diff(h,x))
    print("first-order threshold c3*(Lambda/m)^3",mp.nstr(crit,12))
    print("leading Hessian radial, transverse, m^4 units",
          mp.nstr(curv-2*y*crit*mp.diff(h,x,2),12),
          mp.nstr(slope/x+2*y*crit*mp.diff(h,x,2),12))
    assert slope>0 and curv-2*y*crit*mp.diff(h,x,2)<0
    assert mp.almosteq(cw(x,0), 0) and mp.diff(v,0,2)>0


def harmonics(degree):
    # z=exp(i*3*delta), f=-1/2+(sqrt(2)/4)(z+z^-1).
    # All powers have the exact form rational * sqrt(2)^(parity).
    coeff = {0: Fraction(1)}
    for _ in range(degree):
        new = {}
        for j,c in coeff.items():
            for j2,t in [(j,-c/2),(j-1,c*(1+j%2)/4),(j+1,c*(1+j%2)/4)]:
                new[j2] = new.get(j2,0)+t
        coeff=new
    assert all(coeff[j]==coeff[-j] for j in coeff)
    return [coeff[i]*(1 if i==0 else 2) for i in range(degree+1)]


def phase():
    s,c,b = map(mp.mpf, ("93.4","1270","4180"))
    roots = [-mp.sqrt(s),mp.sqrt(c),mp.sqrt(b)]
    d=mp.atan2(mp.sqrt(3)*(roots[2]-roots[1]), 2*roots[0]-roots[1]-roots[2])
    f=lambda t: -mp.mpf(".5")+mp.cos(3*t)/mp.sqrt(2)
    total=lambda t: 1-2*mp.sqrt(2)*mp.cos(t)
    w=lambda t:(total(t)-3)**2
    v=lambda t:total(t)**2
    g=lambda t:f(t)**6
    show=lambda *z:print(*(mp.nstr(x,12) for x in z))
    print("Fourier angle (degrees), S, f, f^6")
    show(mp.degrees(d),total(d),f(d),g(d))
    assert 157.2106 < mp.degrees(d) < 157.2107
    for k in (6,12):
        co=harmonics(k)
        assert mp.almosteq(sum(mp.mpf(x.numerator)/x.denominator*mp.sqrt(2)**(i%2)
                            *mp.cos(3*i*d) for i,x in enumerate(co)),f(d)**k)
        print("cos9/cos3 in f^",k,co[3]/co[1],float(co[3]/co[1]))
    for u in (v,w):
        beta=-mp.diff(u,d)/(9*mp.sin(9*d))
        print("Single cosine beta, curvature for", "S^2" if u is v else "(S-3)^2")
        show(beta,mp.diff(u,d,2)+81*beta*mp.cos(9*d))
    for p in (1,2,3,6):
        power=lambda t:f(t)**(2*p)
        ratio=mp.diff(power,d)/mp.diff(w,d)
        second=-mp.diff(power,d,2)+ratio*mp.diff(w,d,2)
        assert ratio>0 and second<0
        print("Historical p, fitted r, curvature")
        show(p,ratio,second)
    gp,wp=mp.diff(g,d),mp.diff(w,d)
    tilt=mp.diff(w,d,2)-wp*mp.diff(g,d,2)/gp
    critical=-2*gp*gp/tilt
    print("r limit, derivative du/dr")
    show(critical,wp/(2*gp))
    assert mp.mpf("1.10439") < critical < mp.mpf("1.10441")
    for r in (mp.mpf(".1"),mp.mpf("1"),mp.mpf("2")):
        u=g(d)+r*wp/(2*gp)
        full=lambda t:r*w(t)+(u-g(t))**2
        print("Full potential r, u, slope, curvature")
        show(r,u,mp.diff(full,d),mp.diff(full,d,2))
        assert abs(mp.diff(full,d))<mp.mpf("1e-40")
        assert mp.sign(mp.diff(full,d,2))==mp.sign(critical-r)


def plot():
    """Compare the two older choices with the positive full-square potential."""
    from pathlib import Path
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    path = Path(__file__).resolve().parents[1] / "tmp" / "figures" / Path(__file__).stem
    path.mkdir(parents=True, exist_ok=True)
    s,c,b = -np.sqrt(93.4),np.sqrt(1270.),np.sqrt(4180.)
    target = np.arctan2(np.sqrt(3)*(b-c),2*s-c-b)
    degrees = np.linspace(135,180,901)
    d = np.radians(degrees)
    fig,axes = plt.subplots(1,3,figsize=(12,4),layout="constrained")
    total = lambda x: 1-2*np.sqrt(2)*np.cos(x)
    g = lambda x: (-.5+np.cos(3*x)/np.sqrt(2))**6
    pen = lambda x:(total(x)-3)**2
    for ax,fn,title,sub,col in zip(axes,[
        lambda x:total(x)**2-2.07020058202*np.cos(9*x),
        lambda x:2.26314085068*pen(x)-g(x),
        lambda x:.1*pen(x)+(.215813962265-g(x))**2],
        ["Isolated harmonic","Linear interference","Complete square"],
        [r"$S^2-2.0702\cos(9\delta)$",r"$2.2631(S-3)^2-G$",r"$0.1(S-3)^2+(0.21581-G)^2$"],
        ["#37658f","#a54b37","#08755e"]):
        ax.plot(degrees,fn(d)-fn(target),color=col,lw=2.3)
        ax.axhline(0,color=".6",lw=.7)
        ax.axvline(np.degrees(target),color=".5",ls="--",lw=.8)
        ax.plot(np.degrees(target),0,"o",color=col)
        ax.set_title(title+"\n"+sub,fontsize=11)
        ax.set_xlabel(r"$\delta$ (degrees)")
        ax.set_xlim(135,180)
        ax.spines[["right","top"]].set_visible(False)
    axes[0].set_ylabel(r"$V(\delta)-V(\delta_*)$ in each model")
    # Magnify the stationary region so its sign is visible.
    axes[-1].set_xlim(148,162)
    axes[-1].set_ylim(-.009,.12)
    fig.suptitle(r"Stationary at $157.2106^\circ$ by choice of coefficient",fontsize=14)
    fig.savefig(path / "bloom_equilibrium.png",dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    with mp.workdps(55):
        phase()
        radial()
    import sys
    if "--plot" in sys.argv:
        plot()
