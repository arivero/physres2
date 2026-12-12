#!/usr/bin/env python3
"""Cumulative Euclidean response and finite remainder in the four-state model."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from response import pole_data,section,response,cap_vertex

x,d=pole_data(4)
rows=list(section(x,d))
least=min(rows,key=lambda a:response(x,d,a[1]))[1]
weak=min(rows,key=lambda a:a[0])[1]
_,other=cap_vertex(x,d)
inks=("#056977","#9f4b24","#4d5eab")
k=np.logspace(-1.3,1.9,240)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,
                     "text.color":"#17374D","axes.labelcolor":"#17374D",
                     "axes.edgecolor":"#9db0b9","xtick.color":"#17374D",
                     "ytick.color":"#17374D"})
fig,ax=plt.subplots(figsize=(8,4.2))
for colour,style,vec,label in zip(inks,["-","--","-."],[least,weak,other],
        ["Smallest finite term","Least off-diagonal coupling","Diagonal alternative"]):
    curve=np.array([response(x,d,vec,mu)*1.e6 for mu in k])
    ax.plot(k,curve,lw=2.4,color=colour,label=label,ls=style)
    ax.text(82,response(x,d,vec)*1.e6,f"{response(x,d,vec)*1.e6:.3f}",
            va="center",color=colour,fontsize=10,weight="bold")
ax.set_xscale("log")
ax.set_xlim(min(k),171.)
ax.set_ylim(-.009,.665)
ax.set_xticks([.1,.3,1,3,10,30,100])
ax.set_xticklabels(["0.1","0.3","1","3","10","30","100"])
ax.set_xlabel("Upper Euclidean momentum  (GeV)")
ax.set_ylabel(r"Integrated response  (MeV$^2$)")
ax.spines[["top","right"]].set_visible(False)
ax.grid(axis="y",c="#d4dfe2",linewidth=.65)
ax.legend(frameon=False,loc="upper left")
fig.tight_layout()
fig.savefig(Path(__file__).with_name("response.png"),dpi=220,bbox_inches="tight",pad_inches=.1)
