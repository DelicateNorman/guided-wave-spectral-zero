"""Illustrate the normalized response kernel."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.edgecolor':'#53677E','text.color':'#16304A','axes.labelcolor':'#16304A',
                     'xtick.color':'#53677E','ytick.color':'#53677E'})
def L(z,v):
    u=2*np.cosh(z-v)
    return (16*np.sqrt(np.pi)/3)*(u*(u*u-4))**1.5*np.exp(-u)*(1/np.cosh(z)+1/np.cosh(v))
fig,(left,right)=plt.subplots(1,2,figsize=(8.45,3.25),gridspec_kw={'width_ratios':[1.13,1]},layout='constrained')
t=np.linspace(-2.5,2.5,501)
cmap=LinearSegmentedColormap.from_list('signal',['#F3F8F5','#89C8AF','#077B75','#153451'])
im=left.imshow(L(t[:,None],t[None,:]),origin='lower',extent=(-2.5,2.5,-2.5,2.5),cmap=cmap)
left.set(xlabel="Rapidity  z",ylabel="Rapidity  z′",xticks=range(-2,3),yticks=range(-2,3))
left.set_title("A    Pair response  L",loc='left',fontsize=11,weight='bold',pad=10)
cb=fig.colorbar(im,ax=left,shrink=.93,aspect=24)
cb.outline.set_visible(False)
d=np.linspace(0,3,601)
right.plot(d,L(d/2,-d/2),color='#00685E',lw=2.4,label='Opposite rapidities')
right.plot(d,L(d,0),color='#BE4C26',ls='--',lw=2.1,label='One wave at rest')
right.set(xlabel="Rapidity difference",xlim=(0,3),ylim=(0,120))
right.set_title("B    Two frequency pairs",loc='left',fontsize=11,weight='bold',pad=10)
right.grid(axis='y',alpha=.18)
right.legend(loc='upper left',frameon=False,fontsize=8.8)
fig.savefig("response.png",dpi=220,facecolor='white')
