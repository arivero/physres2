"""Astra 6.3. Recoil in the fixed-content electric string Hamiltonian.
Run with OPENBLAS_NUM_THREADS=1 python3 recoil.py [--refine].
"""
from argparse import ArgumentParser
import numpy as np
from scipy.special import airy, ai_zeros
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal

sigma = 3/8
c0 = -airy(0)[1]/airy(0)[0]
z0 = -ai_zeros(1)[1][0]


def kinetic(n, h, k):
    return diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)],
                 [-1, 0, 1], format='csr')*(k/h**2)


def solve(a, b, step, box, fraction, levels=3):
    """Endpoint masses a,b in adjoint mass units. Inversion is simultaneous."""
    h = 1/step
    dr = 4*h
    nr, nx = round(box/dr), round(box/h)
    r = np.arange(1-nr, nr)*dr
    x = np.arange(1-nx, nx)*h
    k, t = 1/a+1/b, 1+1/(a+b)
    gamma = b/(a+b)
    left = -gamma*r[:,None]
    right = (1-gamma)*r[:,None]
    outside = np.maximum(0., np.maximum(np.minimum(left,right)-x,
                                       x-np.maximum(left,right)))
    hits = sum((np.abs(x-end)<h/2).astype(float) for end in (left,right))
    assert np.all(hits.sum(axis=1)==2)
    v = sigma*np.abs(r)[:,None]+outside-fraction*c0*hits/h
    mat = kronsum(kinetic(len(x),h,t),kinetic(len(r),dr,k),format='csc')
    mat += diags(v.ravel(),format='csc')
    rng = np.random.default_rng(42)
    # Restrict to simultaneous inversion-even orbitals, including for unequal ends.
    n = mat.shape[0]
    from scipy.sparse import coo_matrix
    i = np.arange(n)
    j = np.minimum(i,n-1-i)
    proj = coo_matrix((np.where(i==n//2,1.,2**-.5),(i,j)),shape=(n,n//2+1)).tocsc()
    block = (proj.T@mat@proj).tocsc()
    e, u = eigsh(block, k=levels, sigma=-.5, which='LM', tol=1e-11,
                 v0=rng.normal(size=block.shape[0]))
    order = np.argsort(e)
    e, u = e[order], proj@u[:,order]
    assert np.max(np.linalg.norm(mat@u-u*e,axis=0)) < 2e-7
    eb, v0 = eigh_tridiagonal(2*k/dr**2+sigma*abs(r), np.full(len(r)-1,-k/dr**2),
                              select='i',select_range=(0,0))
    phi = airy(outside)[0]/airy(0)[0]
    phi /= np.linalg.norm(phi,axis=1)[:,None]
    trial = (v0*phi).ravel()
    weight = abs(u.T@trial)**2
    assert weight.sum() <= 1+1e-10
    upper = trial@(mat@trial)
    assert e[0] <= upper+1e-9
    base = z0*(k*sigma**2)**(1/3)
    lower = z0*((k+4*t)*sigma**2)**(1/3)
    return np.array([eb[0], e[0], e[0]-eb[0], weight[0], upper-eb[0],
                     base, lower-base])


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--refine',action='store_true')
    args = parser.parse_args()
    print('a b g/g0 inverse_step box E_even E_odd difference weight trial_gap exact_even bare_floor')
    grids = [(10,12),(20,12)] + ([(30,12),(20,16)] if args.refine else [])
    for a,b in [(2,2),(2,6),(6,6)]:
        for f in (0.,1.):
            for h,L in grids:
                ans = solve(a,b,h,L,f)
                print(a,b,f,h,L,*['%.9f'%v for v in ans],flush=True)
