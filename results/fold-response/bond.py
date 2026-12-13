"""Stationary bond response using the signed Fock matrices of the gauge article."""
import importlib.util
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from check import new, seeds, minimax

path = Path(__file__).resolve().parents[1]/"gauge-string"/"check.py"
spec = importlib.util.spec_from_file_location("gauge",path)
gauge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gauge)

scale=2600.
empty,odd = [list(gauge.states(i)) for i in [0,1]]
full = [x ^ (3<<4 | 3<<10 | 3<<16) for x in empty]
blocks=[]
for basis in [empty,odd,full]:
    a,v=gauge.matrices(basis)
    n=np.array([((x>>4)&3).bit_count() for x in basis])
    blocks.append((a+.02*v,n,np.random.default_rng(42).standard_normal(len(basis))))

def response(w):
    result=[]
    for a,n,v in blocks:
        H=a+sparse.diags(np.choose(n,[w[0],0.,w[1]]))
        e,u=eigsh(H,k=1,which="SA",v0=v,tol=1e-12)
        assert np.linalg.norm(H@u-e*u)<1e-10
        result.append(e[0])
    return np.array(result)[[0,2]]-result[1]

assert np.max(abs(response([0,0])))<1e-12
f=seeds[1]
_,r=minimax(new,f)
for i in range(3):
    goal=np.array([float(x-r*f[i]) for x in new[2*i:2*i+2]])/scale
    w=goal.copy()
    for _ in range(12):
        assert np.max(abs(w))<=.2
        residual=goal-response(w)
        if np.max(abs(residual))<1e-12:
            break
        w+=residual
    assert np.max(abs(residual))<1e-12
    print(i+1,"target",goal*scale,"core coefficients",w*scale,"error MeV",np.max(abs(residual))*scale)
