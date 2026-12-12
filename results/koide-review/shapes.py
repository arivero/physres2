"""Rebuild the plot in the review using NumPy and Matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator
plt.rcParams.update({'font.size':10,'font.family':'Lato','pdf.fonttype':42,
                     'axes.spines.right':False,'axes.spines.top':False,
                     'axes.spines.left':False,'axes.spines.bottom':False,
                     'text.color':'#203f53','axes.labelcolor':'#203f53',
                     'xtick.color':'#375366','ytick.color':'#375366',
                     'xtick.major.size':0,'ytick.major.size':0})
fig,axs=plt.subplots(1,2,figsize=(8.65,2.95),layout='constrained')
u0=.25714136300199695274
X0=u0**4
X=np.linspace(.0031,.00503,700)
for ax,s,name,col in zip(axs,[1,-1],['Positive roots','Negative light root'],['#046C78','#AE4D21']):
    y=lambda u:2*(1+s*u)+np.sqrt(3*(1+4*s*u+u*u))
    yp=2*s+np.sqrt(3)*(2*s+u0)/np.sqrt(1+4*s*u0+u0**2)
    diff=y(X**.25)**4-y(u0)**4-(X-X0)*(y(u0)/u0)**3*yp
    ax.set_title(name,loc='left',fontweight='bold',pad=8)
    ax.axhline(0,color='#748998',lw=1.0,zorder=1)
    ax.axvline(1000*X0,color='#738895',lw=1,ls='--')
    ax.fill_between(1000*X,diff,0,color=col,alpha=.095)
    ax.plot(1000*X,diff,color=col,lw=2.2)
    ax.scatter([1000*X0],[0],s=28,c=col,zorder=5)
    ax.set_xlabel(r'$1000\,X$')
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5,min_n_ticks=4))
    ax.set_xlim(3.08,5.08)
    ax.set_xticks([3.2,3.6,4,4.4,4.8])
    ax.grid(axis='y',color='#DDE4E7',lw=.6)
axs[0].set_ylabel('Height above the tangent')
fig.savefig('curvature.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('curvature.png',dpi=180,bbox_inches='tight',pad_inches=.05)
