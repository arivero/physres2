"""Independent one-excitation electric basis on a ring, and cubic probe contraction."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.linalg import solve_banded
from check import op


def ring(L,k,j,h=.05,t=.1):
    # x is the core, y the excitation. Mask holds the nontrivial electric links.
    # A single character is transported. The other electric sector stays trivial.
    basis = {}
    for x in range(L):
        for d in range(L):
            y = (x+d)%L
            path = sum(1 << ((x+i)%L) for i in range(d))
            for mask in (path,path^((1<<L)-1)):
                basis[x,y,mask] = len(basis)
    size = len(basis)
    mat = sparse.lil_matrix((size,size))
    source = np.zeros(size,complex)
    for (x,y,mask),i in basis.items():
        mat[i,i] = 1+j+2*h*np.cos(k)+mask.bit_count()
        if y==(x+1)%L and mask==1<<x:
            source[i] = np.exp(1j*k*x)/np.sqrt(L)
        for z in range(L):
            divergence = ((mask>>z)^(mask>>((z-1)%L)))&1
            assert divergence == ((x==z)^(y==z))
        for sign in (-1,1):
            a,b = (x+sign)%L,(y+sign)%L
            u,v = (x,y) if sign==1 else (a,b)
            mat[i,basis[a,y,mask^(1<<u)]] -= h
            mat[i,basis[x,b,mask^(1<<v)]] += t
    mat = mat.tocsr()
    assert (mat-mat.T).nnz==0
    z = spsolve(mat,source)
    return np.array([np.vdot(source,z).real,np.vdot(z,z).real])


def line(k,j,h=.05,t=.1):
    r = np.arange(-24,25)
    a = abs(t-h*np.exp(1j*k))
    band = np.zeros((3,len(r)))
    band[0,1:] = band[2,:-1] = -a
    band[1] = 1+j+2*h*np.cos(k)+abs(r)
    source = (r==1).astype(float)
    z = solve_banded((1,1),band,source)
    return np.array([source@z,z@z])


def contraction():
    basis = list(range(64))
    create = [op(basis,basis,[(1,[i+1])]).toarray() for i in range(6)]
    t = create[0]@create[2].T+create[1]@create[3].T
    for spin in (4,5):
        probe = create[spin]@(t-t.T)/2
        for species in range(3):
            terms = create[2*species:2*species+2]
            dressed = -sum(c@probe@c.T+c.T@probe@c for c in terms)/2
            assert np.array_equal(dressed,probe/2)


if __name__=="__main__":
    contraction()
    for k in (0,np.pi/2,np.pi):
        exact = line(k,0)+2*line(k,1)
        for L in (4,8,12,16):
            val = ring(L,k,0)+2*ring(L,k,1)
            print(k,L,*val,np.max(abs(val-exact)))
        assert np.allclose(val,exact,rtol=0,atol=2e-13)
        print("line",*exact)
