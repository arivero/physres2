"""Exact charge, anomaly and determinant checks for the Porter–Masiero–Veneziano comparison.

Use doubled hypercharge Y, Q = T3 + Y/2, and left-handed chiral fields.
Only SymPy and the standard library are needed.
"""
from collections import Counter
import sympy as sp

Q = sp.Rational


def anomalies(multiplets):
    """Tr Y, Tr Y^3, twice the SU(2)^2 Y anomaly and doublet parity."""
    return (sum(dim*y*n for (dim,y),n in multiplets.items()),
            sum(dim*y**3*n for (dim,y),n in multiplets.items()),
            sum(y*n for (dim,y),n in multiplets.items() if dim == 2),
            sum(n for (dim,y),n in multiplets.items() if dim == 2) % 2)


def data(p, plus, minus):
    n = 2*p+plus+minus
    y = Q(minus-plus,n)
    # A column of the first type produces a lepton doublet.
    rows = [(2,y)]*p+[(1,y+1)]*plus+[(1,y-1)]*minus
    cols = [-1-y]*(p+plus) + [1-y]*(p+minus)
    assert sum(i*j for i,j in rows)==sum(cols)==0
    before=Counter(n*(rows+[(1,r) for r in cols]))
    after=Counter((d,r+c) for d,r in rows for c in cols)
    assert sum(d*v for (d,_),v in after.items())==n*n
    g=p*(plus-minus)
    assert after[2,-1]-after[2,1]==after[1,2]-after[1,-2]==g
    assert anomalies(before)==anomalies(after)==(0,6*g,-g,g%2)
    if g==3:
        quarks=Counter({(2,Q(1,3)):9,(1,Q(-4,3)):9,(1,Q(2,3)):9})
        assert anomalies(before+quarks)==anomalies(after+quarks)==(0,0,0,0)
    return n,y,g,after


def charges():
    assert data(1,1,0)[:3]==(3,-Q(1,3),1)
    n,y,g,m=data(1,3,0)
    assert (n,y,g)==(5,-Q(3,5),3)
    assert m==Counter({(2,-1):4,(2,1):1,(1,0):12,(1,2):3})
    n,y,g,m=data(1,5,2)
    assert (n,y,g)==(9,-Q(1,3),3)
    assert m==Counter({(2,-1):6,(2,1):3,(1,0):36,(1,2):15,(1,-2):12})
    assert data(2,1,0)[:3]==(5,-Q(1,5),2)
    # All positive factorizations p*(s-t)=3, without a search cutoff.
    fixed=[]
    for p,k in [(1,3),(3,1)]:
        n=3*k
        t=Q(n-2*p-k,2)
        if t>=0 and t.is_integer:
            s=k+t
            assert data(p,int(s),int(t))[:3]==(n,-Q(1,3),3)
            fixed.append((n,p,int(s),int(t)))
    assert fixed==[(9,1,5,2)]
    print("Source 3, minimal 5, fixed-charge 9. Both three-family examples cancel all displayed anomalies.")


def determinant():
    # Keep a generic, non-diagonal family matrix for the cofactor test.
    P=sp.Matrix(3,3,sp.symbols('p0:9'))
    D=P.det()
    A=P.adjugate()
    L=sp.Matrix(2,3,sp.symbols('l0:6'))
    N=sp.Matrix(sp.symbols('n0:3'))
    E=sp.Matrix(sp.symbols('e0:3'))
    d=sp.Matrix(sp.symbols('d0:2'))
    u=sp.Matrix(sp.symbols('u0:2'))
    t=sp.symbols('t')
    m=P.row_join(t*N).row_join(t*E).col_join((t*L).row_join(t*d).row_join(t*u))
    # Leibniz expansion keeps the grading visible and avoids determinant divisions.
    det=m.det(method="domain-ge").expand()
    cross=lambda a,b:a[0]*b[1]-a[1]*b[0]
    assert det.coeff(t,0)==det.coeff(t,1)==0
    assert (det.coeff(t,2)-D*cross(d,u)).expand()==0
    assert (det.coeff(t,3)+cross(L*A*N,u)+cross(d,L*A*E)).expand()==0
    assert (D*det.coeff(t,4)-cross(L*A*N,L*A*E)).expand()==0
    assert (A*P-D*sp.eye(3)).applyfunc(sp.expand)==sp.zeros(3)
    assert (A.det()-D**2).expand()==0
    assert sp.diag(2,5,0).adjugate().rank()==1
    assert sp.diag(2,0,0).adjugate().rank()==0
    print("Generic 5 by 5 expansion, the quartic cancellation, det(adj P), rank limits: exact.")


def baryons():
    a,c,b,z=sp.symbols("a c b z", nonzero=True)
    # z = det(M)/Lambda^(n-2) - Lambda^2 = b*btilde. Test the stationary branch.
    W = a*b+c*z/b
    stat = sp.sqrt(c*z/a)
    for sign in (-1,1):
        h=sign*stat
        assert sp.simplify(sp.diff(W,b).subs(b,h))==0
        assert sp.simplify(W.subs(b,h)-2*a*h)==0
        assert sp.simplify(sp.diff(2*a*h,z)-c/h)==0
    print("Both nonzero baryon branches checked.")


if __name__=="__main__":
    charges()
    determinant()
    baryons()
