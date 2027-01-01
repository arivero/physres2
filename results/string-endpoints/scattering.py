"""Reproduce the neutral-current calculation, string-endpoints §§13–16.

Run with Python 3, NumPy and SymPy. No outputs on disk. The oscillator
label acts on the spin field, not on the Chan–Paton matrix.
"""
import csv
from itertools import permutations, product
from pathlib import Path
import sys
import numpy as np
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "calculations"))
from orientifold_15vs10 import branching


def pair(i, j):
    # 0..14 for Au, Ad, B, C, D. Conjugate partners differ by 16.
    a = np.zeros((32, 32), dtype=np.int64)
    a[i, j ^ 16], a[j, i ^ 16] = 1, -1
    return a


def comm(x, y):
    return x @ y - y @ x


def colour_states():
    with (HERE / "spectrum.tsv").open() as f:
        rows = [(s, int(c), int(w), int(y), int(d))
                for s,c,w,y,d in list(csv.reader(f, delimiter="\t"))[1:]]
    assert rows == [(s,c,w,y,abs(c)*w) for s,values in branching().items()
                    for c,w,y in values]
    assert sum(t[-1] for t in rows) == 162
    for target in [('psi_AD',1,2,-3), ('chi_AB',1,2,-3),
                   ('psi_Bd',1,1,6), ('psi_Ad',3,2,1),
                   ('psi_BD',-3,1,2), ('psi_CD',-3,1,-4)]:
        assert (*target,abs(target[1])*target[2]) in rows
    # Return integer matrices with norms squared 3 for leptons and 2 for quarks.
    def singlet(a,b):
        return sum(pair(a+i,b+i) for i in range(3))

    def triplet(a,b):
        return [pair(a+i,b+j)-pair(a+j,b+i) for i,j in [(0,1),(1,2),(2,0)]]
    ell, chi, right = singlet(16,12), singlet(3,6), singlet(6,12)
    quarks = triplet(16,28)+triplet(19,28)
    states = dict(psi=[ell],chi=[chi],R=[right],Q=quarks,
                  D=triplet(6,28),U=triplet(9,28))
    grade = np.array([1]*12+[0]*4+[2]*12+[0]*4)
    for name, space in states.items():
        charge = 1 if name in ('R','D','U') else 2
        for x in space:
            i,j = np.nonzero(x)
            assert all((grade[i]-grade[j]) % 3 == charge)
            assert (x*x).sum() == (6 if len(space)==1 else 4)
    return states


def disk(states):
    orders = [(0,*p) for p in permutations((1,2,3))]

    def traces(x,y):
        labels = (x,y,x.T,y.T)
        return {''.join(str(i+1) for i in order): int(np.trace(x @
                labels[order[1]] @ labels[order[2]] @ labels[order[3]]))
                for order in orders}

    for sector in (('psi','chi','R'), ('Q','U','D')):
        group = sum((states[name] for name in sector), [])
        for x,y in product(group, repeat=2):
            assert not (x@y).any()
            tr = traces(x,y)
            assert {k for k,v in tr.items() if v} <= {'1324','1423'}
            t = np.trace(comm(x,x.T)@comm(y,y.T))
            assert t == tr['1324'] + tr['1423'] == (comm(x,y.T)**2).sum()
    assert not comm(states['psi'][0],states['chi'][0].T).any()
    x,y = states['psi'][0],states['Q'][3]
    assert {k:v for k,v in traces(x,y).items() if v} == {'1243':2,'1342':2}
    assert (comm(x,y)**2).sum() == 4  # divide by 2*3*2 for unit brackets
    assert np.trace(comm(x,x.T)@comm(y,y.T)) == -4
    for x in (states['psi'][0],states['chi'][0]):
        assert (comm(x,states['R'][0].T)**2).sum() == 6  # 6/(2*3*3)
    print("Chan–Paton products and residues on the projected states passed")


def helicities():
    # Twice the internal weights. Check all nine oscillator pairs.
    spin = 2*np.eye(3, dtype=int)-1
    assert np.all((spin @ [1,1,-2]) % 6 == 2)
    t,w = sp.symbols("t w", nonzero=True)
    s,u = w-t,-w
    spinors = ((1,0),(0,1),(1,t),(1,w))

    def angle(i,j):
        a,b = spinors[i-1]
        c,d = spinors[j-1]
        return a*d-b*c

    def amplitude(order, labels, negative):
        # Component of the four-point parent superamplitude. The external
        # Grassmann order contributes one overall sign for fixed labels.
        num = 1
        for index in range(4):
            legs = [j for j,k in enumerate(labels,1) if
                    (j in negative) != (k==index)]
            num *= angle(*legs)
        denom = sp.prod(angle(a,b) for a,b in zip(order,order[1:]+order[:1]))
        return num / (denom * angle(*negative)**2)

    for i,j in product(range(3),repeat=2):
        assert np.all(spin[i]-spin[j]==0) == (i==j)
        if i!=j:
            k = 3-i-j
            assert np.array_equal(spin[i]+spin[j], -2*np.eye(3,dtype=int)[k])
        for order,minus,expected in [
                ((1,3,2,4),(1,2),1/t + int(i==j)/u),
                ((1,3,2,4),(1,4),1/t + int(i!=j)/u),
                ((1,2,4,3),(1,2),1/t + int(i!=j)/s)]:
            amp = amplitude(order,(i,j,i,j),minus)
            assert sp.factor((amp/expected)**2)==1
    print("LL, LR and mixed helicity pole tests passed for all three copies")


def currents(states):
    def coeff(space):
        norm2 = int(np.sum(space[0]**2))//2
        h = sum(comm(x,x.T) for x in space)
        assert np.array_equal(h,np.diag(h.diagonal()))
        diag = h.diagonal()
        assert np.array_equal(diag[:16],-diag[16:])
        assert diag[15]==0
        blocks = diag[:15].reshape(5,3)
        assert np.all(blocks==blocks[:,0:1])
        return sp.Matrix(blocks.sum(axis=1))/(len(space)*norm2)

    rows = {k:coeff(v) for k,v in states.items()}
    r = sp.Symbol("r", real=True)
    L = (1-r)*rows['psi']+r*rows['chi']
    R,Q,D,U = [rows[k] for k in ('R','Q','D','U')]
    return sp.Matrix.hstack(R,Q,L,D,U),r


def orbit():
    """Compute the tangent map after the block and complex-structure vevs."""
    # U(6)_A x U(3)_B x U(3)_C x U(3)_D. The last neutral leg is fixed.
    sizes = [6,3,3,3]
    generators = []
    for site,n in enumerate(sizes):
        for i in range(n):
            for j in range(i,n):
                for phase in ((1j,) if j==i else (1,1j)):
                    g = [np.zeros((m,m),complex) for m in sizes]
                    g[site][i,j] = phase
                    g[site][j,i] = -np.conj(phase)
                    generators.append(g)
    t = np.zeros((6,6,3,3))
    f = np.eye(3)
    v = np.zeros((3,3,3))
    for i,j in product(range(3),repeat=2):
        t[i,j+3,i,j] = 1
        t[i+3,j,i,j] = -1
    for i in range(3):
        v[i,(i+1)%3,(i+2)%3] = 1
        v[i,(i+2)%3,(i+1)%3] = -1

    def change(field,*actions):
        return sum(np.moveaxis(np.tensordot(op,field,axes=(1,i)),0,i)
                   for i,op in enumerate(actions))
    cols = []
    for A,B,C,D in generators:
        cols.append(np.concatenate([change(t,A,A,B,C).ravel(),
                                    change(f,C,D).ravel(),
                                    change(v,B,C,D.conj()).ravel()]))
    full = np.stack(cols,axis=1)
    rank = np.linalg.matrix_rank(np.vstack((full.real,full.imag)))
    assert len(cols)==63 and rank==51
    print("Tensor stabilizer dimension",len(cols)-rank)


def neutral(H,r):
    a,e,y = map(sp.Matrix, ([1,1,1,1,0],[1,-1,0,0,0],[1,1,-4,2,-2]))
    P = sp.eye(5)-sum((v*v.T/v.dot(v) for v in (a,e,y)), sp.zeros(5))
    G = (H.T*P*H/3).applyfunc(sp.factor)
    assert G[:2,:2]==sp.Matrix([[19,-27],[-27,63]])/156
    assert G[:2,:2].det()==sp.Rational(1,52)
    diff = G[2,2]+G[0,0]-2*G[0,2]
    assert sp.factor(diff-sp.Rational(7,12)*(r-sp.Rational(2,7))**2-1/sp.Integer(273))==0
    assert sp.factor(G[0,0]*G[2,2]-G[0,2]**2)==(2*r-1)**2/468
    R,Q,L,D,U = [H[:,j] for j in range(5)]
    assert (P*(L-(2-3*r)*R-(1-2*r)/3*Q)).expand()==sp.zeros(5,1)
    assert (L-R/2-(1-2*r)*(R/2+Q-D)+e/2).expand()==sp.zeros(5,1)
    # Exact canonical mass inverse on the three heavy directions.
    k = sp.Matrix.hstack(a,sp.Matrix([0,0,0,1,1]),sp.Matrix([0,0,1,1,-1]))
    coords = sp.Matrix.hstack(k,e,y).inv()*H
    n = coords[:3,:]
    inv = sp.symbols("d0:3", positive=True)
    C = n.T*sp.diag(*inv)*n
    assert sp.factor(C[:2,:2].det()-(9*inv[1]*inv[2]+4*inv[0]*inv[1]+inv[0]*inv[2])/169)==0
    assert (sp.Matrix([[sp.Rational(13,2),-sp.Rational(13,3),sp.Rational(13,2)],
               [sp.Rational(13,2),sp.Rational(13,5),-sp.Rational(13,10)],
               [-13,-sp.Rational(13,2),-sp.Rational(13,2)]])*
              sp.Matrix([C[0,j] for j in (0,1,3)])).expand()==sp.Matrix(inv)
    for j in (0,2):
        assert sp.expand(C[2,j]-C[0,j]/2-(1-2*r)*(C[0,j]/2+C[1,j]-C[3,j]))==0
    # Direct diagonalization including centre mixing, g=1. Each mean
    # weight has length 1/sqrt(3) in the orthonormal generator basis.
    x = np.asarray(k,dtype=float)/np.sqrt(3)
    h = np.asarray(H.subs(r,sp.Rational(3,5)),dtype=float)/np.sqrt(3)
    masses = np.array([17.,2.,5.])
    mass2 = (x*masses)@x.T
    numeric = h.T@np.linalg.pinv(mass2)@h
    predicted = C.subs(dict(zip(inv,1/masses))).subs(r,sp.Rational(3,5))
    np.testing.assert_allclose(numeric,np.asarray(predicted,dtype=float),atol=1.e-14)
    print("Projected Gram and inverse matching passed. 13 n for R,Q,L,D,U")
    print(13*n)


if __name__=="__main__":
    wave = colour_states()
    disk(wave)
    helicities()
    orbit()
    neutral(*currents(wave))
