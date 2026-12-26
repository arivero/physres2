"""Held-out projected-source contrast in momentum space, no walk inputs."""
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import expm_multiply

def fourth_time(L=48, h=32, A=.24466164):
    # Combine k and -k exactly in each direction. The omitted odd states
    # are orthogonal to the static D source and local pion orbital.
    i = np.arange(L//2+1)
    multiplicity=np.where((i==0)|(2*i==L),1.,2.)
    energy=4*np.sin(np.pi*i/L)**2
    en=sum(np.meshgrid(energy,energy,energy,indexing="ij")).ravel()
    f=np.sqrt(np.prod(np.meshgrid(multiplicity,multiplicity,multiplicity,indexing="ij"),axis=0).ravel()/L**3)
    mix=csr_matrix((f,(np.zeros(f.size,dtype=int),np.arange(f.size)+1)),shape=(f.size+1,f.size+1))
    H=diags(np.r_[A,en]).tocsr()+mix+mix.T
    D=np.zeros(f.size+1); D[0]=1.
    X=np.r_[A,f]
    # Directly apply the half-time transfer to both prepared superpositions.
    pair=expm_multiply(-2*h*H,np.column_stack([D-100*X,D+100*X]))
    minus,plus=np.sum(pair*pair,axis=0)
    print("C_minus, C_plus, contrast",minus,plus,(minus-plus)/(minus+plus))
    print("thermal addition per channel below",
          np.exp(-4*h/16)*(1+100*np.sqrt(2+A*A))**2*4e-9)

if __name__=="__main__":
    fourth_time()
