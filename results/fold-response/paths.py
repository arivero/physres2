"""Draw the stage-two zero crossings by diagonalizing the stationary bond."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from bond import common, residual

r=common()
ink,teal,orange="#16384c","#007775","#b14622"
fig,axes=plt.subplots(1,2,figsize=(8,3.55),layout="constrained")
for ax,i,end,title in zip(axes,[1,0],[.013,1.],["Kaon branch","Pion branch"]):
    x=np.linspace(0,end,27)
    for j,c,ls,label in [(0,teal,"-","D"),(1,orange,"--",r"$D_s$")]:
        def R(t):
            return residual(i,j,0,r,t)
        z=brentq(R,0,end)
        y=[R(t) for t in x]
        ax.plot(x,y,color=c,lw=2,ls=ls,label=label)
        ax.scatter([z],[0],color=c,s=26,zorder=4,edgecolor="white",linewidth=.6)
        ax.annotate(f"{z:.5f}" if i else f"{z:.4f}",(z,0),
                    xytext=((-4,10) if not j else (4,-18)),
                    ha='right' if not j else 'left',textcoords="offset points",
                    color=c,fontsize=9)
    ax.axhline(0,color=ink,lw=.8,zorder=0)
    ax.set(title=title,xlabel="Fraction of second perturbation",xlim=(0,end))
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(labelsize=8,colors=ink)
    ax.legend(loc="upper left",frameon=False,fontsize=9,ncol=2)
    ax.set_xticks(np.arange(0,.013,.003) if i else np.linspace(0,1,5))
    ax.margins(y=.1)
    if i:
        ax.set_ylim(-85,54)
    else:
        ax.set_ylim(-90,230)
    ax.set_ylabel("Signed residual R (MeV)")
fig.savefig("paths.png",dpi=200)
