#!/usr/bin/env python3
"""Illustrate the exact and finite one-loop cancellations, in soft mass units."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from determinant import masses,cw,MIXED,THREE
from branch import roots

sea,ink,sand,grey="#056977","#17374d","#a64720","#657c91"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.2,
                     "text.color":ink,"axes.labelcolor":ink,"axes.edgecolor":"#9db0b9",
                     "xtick.color":ink,"ytick.color":ink})
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.35))
for ax in [a,b]:
    ax.spines[["top","right"]].set_visible(False)
    ax.grid(axis="y",color="#dce4e7",linewidth=.65,zorder=0)
a.set_title("One massive block",loc="left",weight="bold",pad=10)
b.set_title("Sum on three rays",loc="left",weight="bold",pad=10)
x=np.linspace(0,2.4,180)
def levels(p):
    return np.sqrt(np.array([masses(t*t,p,p,2-2*p) for t in x]))
Y=levels(.4)
a.plot(x,Y[:,1,0],color=sea,lw=2.4,label="Fermions and exact scalar pair")
a.plot(x,Y[:,1,1],color=sea,lw=2.4)
a.plot(x,Y[:,0,0],color=sand,lw=2,ls="--",label="Shifted scalar pair")
a.plot(x,Y[:,0,1],color=sand,lw=2,ls="--")
a.set_xlabel("Unbroken mass / M")
a.set_ylabel("Mass after breaking / M")
a.set_ylim(-.04,3.8)
a.set_xlim(0,2.4)
a.legend(frameon=False,loc="upper left",fontsize=9)
t=np.linspace(0,1.42,150)
b.axhline(0,color=ink,lw=1)
for shape,name,c,ls in [(THREE,"Three coincident",grey,":"),
                        ((1,1,1,1),"Four coincident",sand,"--"),
                        (MIXED,"Two pairs",sea,"-")]:
    xx=roots(np.array(shape))
    vals=[sum(cw(float(d*r*r)) for d in xx) for r in t]
    b.plot(t,vals,color=c,lw=2.3,ls=ls,label=name)
    j=int(np.argmin(vals))
    b.scatter(t[j],vals[j],c=c,s=26,zorder=5)
b.set_xlabel("Displacement radius / M")
b.set_ylabel(r"$16\pi^2 [V(r)-V(0)]/M^4$")
b.set_xlim(0,1.42)
b.set_ylim(-40,20)
b.legend(frameon=False,loc="upper left",fontsize=9)
fig.tight_layout(pad=1.1)
fig.savefig(Path(__file__).with_name("branches.png"),dpi=220,bbox_inches="tight",pad_inches=.05)
