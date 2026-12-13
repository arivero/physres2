"""Gauss-reduced open bond and infinite relative-coordinate check. NumPy and SciPy."""
from itertools import combinations
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import eigsh
from scipy.linalg import solve_banded


def states(extra):
    # Three core orbitals, then three on A and three on B. Each has up/down.
    def choose(idx, count):
        return [sum(1 << i for i in c) for c in combinations(idx, count)]
    pairs = [i for i in range(0,18,2) if i%6!=4]
    third = [4,10,16]
    for u in choose(pairs,3):
        for d in choose([i+1 for i in pairs],3):
            for a in choose(third,1+extra):
                for b in choose([i+1 for i in third],1):
                    x = u+d+a+b
                    if sum(((x >> i)&3).bit_count() for i in [0,6,12])%2 == extra:
                        yield x


def op(src, dst, terms):
    """Signed one-based indices. A negative index annihilates."""
    index = {x:i for i,x in enumerate(dst)}
    rows,cols,data = [],[],[]
    for coeff, word in terms:
        for j,y in enumerate(src):
            x, v = y, coeff
            for z in reversed(word):
                mask = 1 << (abs(z)-1)
                if bool(x&mask) == (z>0):
                    break
                v *= (-1)**((x & (mask-1)).bit_count())
                x ^= mask
            else:
                assert x in index
                rows.append(index[x])
                cols.append(j)
                data.append(v)
    return sp.csr_matrix((data,(rows,cols)),shape=(len(dst),len(src)))


def matrices(basis):
    # Tree gauge. The electric string is nontrivial precisely at unequal core parities.
    def diag(x):
        n = [(x>>i)&1 for i in range(6)]
        p = [(n[i]+n[i+1])%2 for i in range(0,6,2)]
        return 7+(len(set(p))>1)+((n[0]-n[1])*(n[2]-n[3])+
                                  (n[0]+n[1]-1)*(n[2]+n[3]-1))/3
    a = op(basis,basis,[(2/3,[1,-2,4,-3]),(2/3,[1,2,-4,-3])]+
           [(-1,[i,-i-6]) for i in range(7,13)])
    v = op(basis,basis,[(1,[i,-i-6]) for i in range(1,7)])
    return a+a.T+sp.diags(list(map(diag,basis))),v+v.T


def bond():
    even, odd = list(states(0)), list(states(1))
    probe = op(even,odd,[(sign/2,[5,i,-j]) for i,j,sign in
                         [(1,3,1),(2,4,1),(3,1,-1),(4,2,-1)]])
    mat = [matrices(b) for b in [even,odd]]
    for lam in [0.,.001,.03,.10]:
        result = []
        for a,v in mat:
            H = a+lam*v
            e,b = eigsh(H,k=1,which="SA",tol=1e-12,
                        v0=np.random.default_rng(42).standard_normal(H.shape[0]))
            assert np.linalg.norm(H@b-e*b)<1e-10
            result.append((e[0],b[:,0]))
        (e,u),(f,w) = result
        r = (w@(probe@u))**2
        print("bond",lam,e,f,r)
        assert abs(e-f)<1e-10 and r>.95
        if lam==.001:
            assert abs(e/lam**2+7/6)<1e-5
            assert abs((1-r)/lam**2-17/36)<1e-5


def green(k, L, j, h=.05, t=.1):
    r = np.arange(-L,L+1)
    a = abs(t-h*np.exp(1j*k))
    band = np.zeros((3,len(r)))
    band[0,1:] = band[2,:-1] = -a
    band[1] = 1+j+2*h*np.cos(k)+abs(r)
    source = (r==1).astype(float)
    return source@solve_banded((1,1),band,source)


if __name__ == "__main__":
    bond()
    for k in [0,np.pi/2,np.pi]:
        values = [green(k,L,0)+2*green(k,L,1) for L in [12,24]]
        assert abs(values[0]-values[1])<1e-12
        print("dispersion",k,values[1])


def core_symmetry():
    states64 = list(range(64))
    def matrix(terms):
        return op(states64,states64,terms).toarray()
    create = [matrix([(1,[i+1])]) for i in range(6)]
    flip = np.eye(64)
    for i in [0,2,4]:
        flip = flip@(create[i]+create[i].T)
    flip = flip@np.diag([(-1)**((x&42).bit_count()) for x in states64])
    for i,c in enumerate(create):
        assert np.array_equal(flip@c@flip.T, c.T if i%2==0 else c)
    q = np.zeros(64,dtype=int)
    for i in range(6):
        q ^= ((np.arange(64)>>i)&1)*(1+i//2)
    assert np.array_equal(flip@np.diag(q)@flip.T,np.diag(q))
    diag = []
    for x in states64:
        a,b,c,d = [(x>>i)&1 for i in range(4)]
        diag.append(3+(a-b)*(c-d)+(a+b-1)*(c+d-1))
    v = matrix([(2,[1,-2,4,-3]),(2,[1,2,-4,-3])])
    core = np.diag(diag)+v+v.T
    assert np.array_equal(flip@core@flip.T,core)
    neutral = core[q==0][:,q==0]
    assert np.sum(abs(np.linalg.eigvalsh(neutral))<1e-10)==4
    T = matrix([(.5,[1,-3]),(.5,[2,-4]),(-.5,[3,-1]),(-.5,[4,-2])])
    assert np.isclose(np.linalg.norm(T,2),1)
    probe = create[4]@T
    assert np.allclose(probe@np.diag(q),np.diag(q)@probe)
    e = np.eye(64)[3]-np.eye(64)[12]
    o = np.eye(64)[9]-np.eye(64)[6]
    assert np.array_equal(T@e,-o)
    print("core Gauss law, partial conjugation, neutral multiplicity and signed probe passed")


if __name__ == "__main__":
    core_symmetry()
