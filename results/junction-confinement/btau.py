"""Scale and tan(beta) at which y_b = y_tau, one loop: Standard Model below M_S, two Higgs doublets with superpartners above."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
MZ=91.19; v=174.1; pi2=16*np.pi**2
def run(MS,tb,mu,mb=2.85,mtau=1.746,mt=168.,corr=0.):
    g=np.array([4*np.pi*x for x in (5/3/98.4,1/29.58,.118)]); y=np.array([mt,mb,mtau])/v      # at MZ: g1^2 (GUT), g2^2, g3^2 ; yt, yb, ytau
    def sm(t,z):
        g1,g2,g3,t_,b,l=z; T=3*t_**2+3*b**2+l**2
        return np.array([2*4.1*g1**2,-2*19/6*g2**2,-2*7*g3**2,t_*(T+1.5*(t_**2-b**2)-17/20*g1-9/4*g2-8*g3),b*(T+1.5*(b**2-t_**2)-g1/4-9/4*g2-8*g3),l*(T+1.5*l**2-9/4*(g1+g2))])/pi2
    def mssm(t,z):
        g1,g2,g3,t_,b,l=z
        return np.array([2*33/5*g1**2,2*g2**2,-6*g3**2,t_*(6*t_**2+b**2-13/15*g1-3*g2-16/3*g3),b*(6*b**2+t_**2+l**2-7/15*g1-3*g2-16/3*g3),l*(4*l**2+3*b**2-9/5*g1-3*g2)])/pi2
    z=solve_ivp(sm,(0,np.log(MS/MZ)),np.r_[g,y],rtol=1e-8).y[:,-1]; sb,cb=tb/np.hypot(1,tb),1/np.hypot(1,tb)
    z[3]/=sb; z[4]/=cb*(1+corr); z[5]/=cb
    ev=lambda t,z:20-max(abs(z[3:])); ev.terminal=True
    s=solve_ivp(mssm,(0,np.log(mu/MS)),z,rtol=1e-8,events=ev,dense_output=True); return s
for corr in (0.,-.1,.1):
    out=[]
    for tb in (5,20,40,50,55,60):
        s=run(3e3,tb,1e17,corr=corr); t=np.linspace(0,s.t[-1],4000); z=s.sol(t); r=z[4]/z[5]; i=np.where(r<1)[0]
        out.append("tb=%d: "%tb+("%.1e GeV (y_b=%.2f, y_t=%.2f)"%(3e3*np.exp(t[i[0]]),z[4][i[0]],z[3][i[0]]) if len(i) else "no crossing, end %.0e y_b/y_tau=%.2f"%(3e3*np.exp(t[-1]),r[-1])))
    print("threshold correction to m_b %+.0f%%:"%(100*corr),"; ".join(out))
