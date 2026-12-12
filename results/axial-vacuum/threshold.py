#!/usr/bin/env python3
"""Plot the refit at fixed physical input as the log matching scale varies."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from constraint import fit, FP, C0

c = np.linspace(7.7,14.4,240)
x = c*FP
data = [fit(scale=i).summary() for i in c]
F = np.array([s["F_ratio"] for s in data])
eta = np.array([2*s["mass8"]-s["eta"] for s in data])*1000
kaon = np.array([s["threshold"] for s in data])*1000
ink,sea,sand = "#17374D","#056977","#A64720"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,
                     "text.color":ink,"axes.labelcolor":ink,"axes.edgecolor":"#9db0b9",
                     "xtick.color":ink,"ytick.color":ink})
fig,(ax,bx) = plt.subplots(2,1,figsize=(8,5.25),sharex=True,
                           gridspec_kw={"height_ratios":[.85,1.15]})
for sub in [ax,bx]:
    sub.spines[["top","right"]].set_visible(False)
    sub.grid(axis="y",color="#dce4e7",linewidth=.7,zorder=0)
    sub.axvline(C0*FP,color=ink,linestyle=":",lw=1.5)
    sub.set_xlim(x.min(),x.max())
ax.set_title("Pion decay constant relative to its chiral limit",loc="left",
             size=12,weight="bold",pad=6)
ax.axhspan(1.055,1.069,color="#e1f1ec",zorder=0)
ax.text(.724,1.0647,"FLAG 2+1",color=sea,fontsize=10)
ax.plot(x,F,lw=2.2,color=sea)
ax.set_ylim(1.048,1.072)
ax.yaxis.set_major_formatter(FormatStrFormatter("%.3f"))
ax.set_ylabel(r"$F_\pi/F$")
bx.set_title("Fermion-pair threshold above the parent mass",loc="left",
             size=12,weight="bold",pad=6)
bx.axhline(0,color=ink,lw=1)
bx.plot(x,kaon,color=sea,lw=2.5,label="Kaon")
bx.plot(x,eta,color=sand,lw=2.5,ls="--",label="Neutral octet")
bx.axvspan(9.18436*FP,9.40668*FP,color="#f7dfb3",alpha=.7,zorder=-1)
bx.legend(frameon=False,loc="upper right",labelcolor=ink)
bx.text(C0*FP-.009,170,r"$4\pi F_\pi$",ha="right",color=ink)
bx.set_ylabel("Gap  (MeV)")
bx.set_xlabel(r"Matching scale $\kappa F_\pi$  (GeV)")
bx.set_xticks(np.arange(.75,1.31,.1))
fig.subplots_adjust(left=.128,right=.968,top=.915,bottom=.115,hspace=.42)
fig.savefig(Path(__file__).with_name("threshold.png"),dpi=220,bbox_inches="tight",
            pad_inches=.08,facecolor="white")
