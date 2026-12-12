"""Reproduce the local Koide review. Run python3 verify.py with SymPy and mpmath."""
from itertools import combinations
import sympy as sy
from mpmath import mp

mp.dps = 65
r = mp.mpf
one = r(1)
target = r(2)/3


def show(label, values, n=13):
    print(label, "  ".join(mp.nstr(v, n) for v in values))


def close(x, y, tol='1e-49'):
    assert abs(x-y) < r(tol)*max(abs(x), abs(y), 1), (x, y)


def bracket(f, a, b):
    a, b = r(a), r(b)
    fa, fb = f(a), f(b)
    assert fa*fb < 0, (a, fa, b, fb)
    for _ in range(182):
        c = (a+b)/2
        fc = f(c)
        if fc == 0:
            return c
        if fc*fa > 0:
            a = c
        else:
            b = c
    return (a+b)/2


def K(masses, signs=(1, 1, 1)):
    return sum(masses)/sum(t*mp.sqrt(m) for t, m in zip(signs, masses))**2


def y(x):
    return 2*(1+x)+mp.sqrt(3*(1+4*x+x*x))


def from_squared(d, signs=(1, 1, 1), inverse=False):
    return K([v**(-one/2 if inverse else one/2) for v in d], signs)


def exact(expr):
    assert sy.factor(expr) == 0, sy.factor(expr)


def nonet():
    s, w, z, lam, L, m, tau, beta, alpha, k, g, mu = sy.symbols(
        's w z lambda Lambda m tau beta alpha kappa gamma mu', real=True)
    s0 = -m/(2*lam)
    W0 = m*(3*s*s+w)/2+lam*(s**3+s*w)
    Wstar = W0.subs({s: s0, w: 3*s0**2})
    exact(W0-Wstar-lam*((s-s0)*(w-3*s0**2)+(s-s0)**3))
    # Cancel tau times the anti-Hermitian norm and test the holomorphic remainder.
    U = (tau+beta)*(3*s*s+w)+alpha*(s**3+s*w)
    exact(U.subs(beta, -tau-alpha*s0)-alpha*W0/lam)
    # Work in real invariants. F = A*q + C*1 + u*grad(z).
    A, C = m+2*lam*s, lam*(w-3*s*s)/3
    u = k*z+3*g*z*z+mu
    deriv = sy.diff(u, z)
    norm = 3*s*s+w
    e2 = 3*s*s-w/2
    T = e2/L
    D = (e2**2-6*s*L*z)/L**2
    R = sy.Symbol('R', positive=True)
    overlap = 3*A*z+C*T+u*D
    V = A*A*norm+3*C*C+u*u*D+6*A*C*s+6*A*u*z+2*C*u*T+U

    def on(expr):
        return expr.subs(w, 3*s*s)

    # At w=3s^2 the gradient basis is 1,q,grad(z).
    # grad(s)=1/3, grad(w)=2(q-s*1). Coefficients below are for grad(V)/2.
    def coeff(v):
        a = sy.diff(v, s)/6-s*sy.diff(v, w)
        return [on(j) for j in (a, sy.diff(v, w), sy.diff(v, z)/2)]

    def normal(v):
        return v*(2*lam*(z-s**3/L)+v*(9*s**3/2-L*z)/L**2)

    c1, cq, ca = coeff(V)
    exact(c1-normal(u))
    at_u0 = {mu: -k*z-3*g*z*z}
    exact(cq.subs(at_u0)-A*(m+4*lam*s)-tau-beta-alpha*s)
    exact(ca.subs(at_u0)-3*A*z*deriv)
    VI = V-overlap**2/(R+D)
    # Differentiate at fixed R. Its z dependence contributes separately.
    rho = on(overlap/(R+D))
    di, qi, ai = coeff(VI)
    exact(di-normal(u-rho))
    at_v0 = {mu: 3*A*z/R-k*z-3*g*z*z}
    exact(qi.subs(at_v0)-A*(m+4*lam*s)-tau-beta-alpha*s)
    exact(ai.subs(at_v0)-3*A*z*deriv)
    exact(sy.diff(VI, R).subs(w, 3*s*s)-rho**2)
    for v, expected in [(V, 0), (VI, -9*A*A/(R+on(D).subs(z, 0)))]:
        path = on(v).subs({k: 0, mu: 0})
        exact(sy.diff(path, z, 2).subs(z, 0)/2-expected)
    exact(sy.diff(on(V).subs({k: 0, mu: 0}), z, 3).subs(z, 0)/6-18*A*g)
    q = sy.Matrix(sy.symbols('q:3'))
    tr = sum(q)/3
    ww = q.dot(q)-3*tr**2
    zz = sy.prod(q)/L
    J = sy.Matrix([tr, ww, zz]).jacobian(q)
    exact(J.det()-2*sy.prod(q[j]-q[i] for i,j in combinations(range(3),2))/(3*L))
    exact(D.subs({s:tr, w:ww, z:zz})-J.row(2).dot(J.row(2)))
    W = W0+k*z**2/2+g*z**3+mu*z
    exact(sy.hessian(W, [s,w,z]).det()+lam**2*deriv)
    print("Nonet identities passed for both metrics, including the off-zero stationarity test.")


def mediator_identities():
    M, P, x, a, m, X, t, F = sy.symbols('M P x r m X t F', real=True)
    A = sy.Matrix([[0,x,0],[x,M,a*x],[0,a*x,P]])
    E = sy.diag(0,0,1)
    H = (A+X*E)[1:,1:]
    d = -x*x*H.inv()[0,0]
    exact(1/d+M/x**2-a*a/(P+X))
    exact(sy.diff(d, X)-a*a*d**2/(P+X)**2)
    x2 = m*(M+m)*(P+m)/(P+(1+a*a)*m)
    exact((A+m*sy.eye(3)).det().subs(x**2,x2))
    v = sy.Matrix([1,-m/x,a*m/(P+m)])
    for e in (A+m*sy.eye(3))*v:
        exact(sy.together(e).as_numer_denom()[0].subs(x**2,x2))
    denom = (P+m)**2*(1+m**2/x2)+a*a*m*m
    exact(denom-(P+m)**2*(1+m/(M+m))-a*a*m*m*(1+(P+m)/(M+m)))
    exact((A**-2)[2,2]-(1+a*a)/P**2)
    exact((A**2-F*E).det()-A.det()**2*(1-F*(1+a*a)/P**2))
    cm, cb = a*a*M/P-1, -1-2*M/P
    exact(sy.series(x2.subs(m, M*t*(1+cm*t))/M**2-t, t, 0, 3).removeO())
    exact(sy.series((P*P/denom).subs(m,M*t)-1-cb*t, t, 0, 2).removeO())
    exact(cm+a*a*cb/2+1+a*a/2)
    print("Mediator identities passed, including finite mixing, stability and the two slopes.")


def common_field():
    print("\nOne SUSY-breaking field with a local positive metric")
    X, Xb, L, Lb, R, Rb, f, c, k, q, scale, eta, Y, Yb = sy.symbols(
        'X Xbar L Lbar R Rbar f c kappa q Lambda_X eta Y Ybar',real=True)
    # One diagonal entry, real parameters. eta absorbs 1/M_K^2.
    fields, bar = [X,Y,L,R], [Xb,Yb,Lb,Rb]
    center = dict.fromkeys(fields+bar,0)
    center.update({Y:q,Yb:q})
    Kpot = X*Xb-(X*Xb)**2/(4*scale**2)+eta*X*Xb*(Y-Yb)**2/2 + Y*Yb+L*Lb+R*Rb
    G = sy.Matrix([sy.diff(Kpot,z) for z in fields]).jacobian(bar)
    assert G.subs(center)==sy.eye(4)
    mass = k*Y**2
    W = f*X+L*(mass+c*X*mass**2)*R
    assert [W.diff(z).subs(center) for z in fields] == [f,0,0,0]
    exact(W.diff(X,L,R).subs(center)-c*(k*q*q)**2)
    exact(W.diff(L,R).subs(center)-k*q*q)
    exact((1/G[0,0]).diff(X,Xb).subs(center)-1/scale**2)
    exact((1/G[0,0]).diff(Y,Yb).subs(center)-eta)
    exact((1/G[0,0]).diff(Y,Y).subs(center)+eta)
    for root in (0, r('.03'), one, 3):
        mass = root**2
        B = r('.015')*mass**2
        E = mp.eigsy(mp.matrix([[mass**2,B],[B,mass**2]]),eigvals_only=True)
        for i,t in enumerate([-1,1]):
            close(E[i], (1+t*r('.015'))*mass**2)
    print("Stationary auxiliary direction, X curvature, Hermitian selection and spectator splitting passed.")


def curvature_test():
    print("\nSigned curvature in normalized Koide amplitudes")
    x = sy.symbols('q:3')
    n = sy.symbols('n')
    # Factor n^2 * product(q)^(n-2) / sqrt(3) out of det[d,d',d''].
    C = sy.Matrix([[q*q,q*(x[(i+1)%3]-x[(i+2)%3]),
                    n-1+(2*n-1)*q-n*q*q] for i,q in enumerate(x)])
    form, rem, mapping = sy.symmetrize(C.det(), *x, formal=True)
    exact(rem)
    (e1,_),(e2,_),(e3,_) = mapping
    exact(form.subs({e1:3,e2:sy.Rational(3,2)}) + 9*(n-1+n*e3))
    assert sy.solve(3+4*e3,e3) == [-sy.Rational(3,4)]
    assert sy.solve(-5-4*e3,e3) == [-sy.Rational(5,4)]
    assert -sy.Rational(5,4)<-sy.Rational(1,2)-1/sy.sqrt(2)
    for det in [-r('.75'), -r('.9')]:
        angle=mp.acos((det+one/2)*mp.sqrt(2))/3
        q = [one+mp.sqrt(2)*mp.cos(angle+2*j*mp.pi/3) for j in range(3)]
        v = [(q[(j+1)%3]-q[(j+2)%3])/mp.sqrt(3) for j in range(3)]
        signs = [mp.sign(x) for x in q]
        close(mp.fprod(q),det)
        for n in (4,-4):
            d = mp.matrix([x**n for x in q])
            dp = mp.matrix([n*x**(n-1)*a for x,a in zip(q,v)])
            dpp = mp.matrix([n*x**(n-2)*((n-1)*a*a+x*(1-x)) for x,a in zip(q,v)])
            exact_formula = -3*mp.sqrt(3)*n**2*det**(n-2)*(n-1+n*det)
            close(mp.det(mp.matrix([[d[j],dp[j],dpp[j]] for j in range(3)])),exact_formula)
            direction = d+dp/20
            assert min(direction)>0
            error = lambda t: from_squared(d+t*direction,signs,n<0)-target
            close(error(0),0)
            close(mp.diff(error,0),0)
            close(mp.diff(error,0,2), r(2)/3/400*(n+(n-1)/det))
            if n==4 and det == -r('.75'):
                close(mp.diff(error,0,2),0)
                close(mp.diff(error,0,3), 8*mp.sqrt(7)/3/8000)
                close(-q[1]/q[2],r('.2571413630019969527399325703596431585'),'1e-35')
            else:
                assert abs(mp.diff(error,0,2))>r('1e-8')
            show("product, exponent, second and third derivatives", [det,n,mp.diff(error,0,2),mp.diff(error,0,3)],9)


def signed():
    print("\nSigned triplets with diagonal bilinears")
    H = lambda X: y(-X**r('.25'))**4
    curvature = lambda u: mp.diff(H, u**4, 2)
    ustar = bracket(curvature, '.256', '.258')
    show("Curvature changes sign at u =", [ustar, y(-ustar)])
    for e in map(r,['.01','.001','.00001']):
        h = e/80

        def triplets(c):
            d = lambda u: mp.matrix([u**4,1,y(-u)**4])
            a, b = (1+e)*d(c+h), (1-e)*d(c-h)
            return a,b,(a+b)/2

        def gap(c):
            d = triplets(c)[2]
            return d[2]-H(d[0])

        c = bracket(gap, '.256', '.258')
        a,b,d = triplets(c)
        assert all(a[i]>b[i]>0 for i in range(3))
        assert a[0]<b[1] and a[1]<b[2]
        for j in (a,b,d):
            close(from_squared(j,(-1,1,1)), target)
        show("e, c, relative splittings", [e,c]+[(a[i]-b[i])/(a[i]+b[i]) for i in range(3)],16)
        if e == r('.01'):
            show("K for the two scalars and the fermions", [from_squared(j,(-1,1,1)) for j in (a,b,d)])
            show("Endpoint residuals", [gap(r('.256')),gap(r('.258'))])


def inverse():
    print("\nInverse triplets with a real mixed bilinear")
    for e in map(r,['.05','.005','.0001']):
        d = lambda u: mp.matrix([y(u)**(-4),1,u**(-4)])
        a,b = (1+e)*d(r('.5')-e/10), (1-e)*d(r('.5')+e/10)
        Ap = mp.diag(a)

        def minus(angle):
            t,c = mp.sin(angle),mp.cos(angle)
            R = mp.matrix([[c,-t,0],[t,c,0],[0,0,1]])
            return R*mp.diag(b)*R.T

        def gap(angle):
            eig = mp.eigsy((Ap+minus(angle))/2,eigvals_only=True)
            return from_squared(eig,inverse=True)-target

        theta = bracket(gap, 0, '.01')
        Am = minus(theta)
        D,U = mp.eigsy((Ap+Am)/2)
        B = U.T*((Ap-Am)/2)*U
        scaled = mp.diag([1/mp.sqrt(x) for x in D])
        strength = max(abs(x) for x in mp.eigsy(scaled*B*scaled,eigvals_only=True))
        assert strength < 2*e and abs(B[0,1]) > 0
        assert min(mp.eigsy(B,eigvals_only=True)) > 0
        for sign, expected in [(1,a),(-1,b)]:
            actual = mp.eigsy(mp.diag(D)+sign*B,eigvals_only=True)
            for x1,x2 in zip(actual,expected):
                close(x1,x2)
        for j in (a,b,D):
            close(from_squared(j,inverse=True),target)
        show("e, theta, norm, B12 magnitude", [e,theta,strength,abs(B[0,1])],16)
        show("Spectral asymmetries", [(a[i]-b[i])/(a[i]+b[i]) for i in range(3)])
        if e == r('.005'):
            show("Endpoint residuals", [gap(0),gap(r('.01'))])
            show("Fermion squared masses", D)
            show("K inverse for scalars and fermions", [from_squared(j,inverse=True) for j in (a,b,D)])


def messenger():
    print("\nFull mediator matrices, M=1, r=1, x1/x2=0.07, x3=0.2")
    u = r('.07')
    xs = [r('.2')*j/y(u) for j in (u,1,y(u))]
    close(K([x*x for x in xs]),target)
    for P in [one,-2*one]:
        F = r('.001')*P**2
        rows=[]
        for x in xs:
            A = mp.matrix([[0,x,0],[x,1,x],[0,x,P]])
            E = mp.diag([0,0,1])
            m = -min(mp.eigsy(A,eigvals_only=True),key=abs)
            assert m>0
            sm,sp = [min(mp.eigsy(A*A+sg*F*E,eigvals_only=True)) for sg in (-1,1)]
            assert 0<sm<m**2<sp and sm+sp<2*m**2
            val = P**2/((P+m)**2*(1+(m/x)**2)+m*m)
            small = r('1e-17')
            smh,sph = [min(mp.eigsy(A*A+sg*small*E,eigvals_only=True)) for sg in (-1,1)]
            close((sph-smh)/(2*m**2*small)*P**2,val,'1e-28')
            rows.append([m,mp.sqrt(sp),mp.sqrt(sm),val,(sp-sm)/(sp+sm), (sp+sm)/(2*m**2)-1])
        cols = list(zip(*rows))
        print("P =", P)
        show("Fermion and (+, -) scalar K", [K(j) for j in cols[:3]])
        show("Derivative relative to decoupling",cols[3])
        show("Exact scalar asymmetry",cols[4])
        show("Relative mean trace shift",cols[5])


def examples():
    m = list(map(r,['.511','105.66','1777']))
    a = list(map(r,['0','139.5','1870']))
    partner = [mp.sqrt(2*x*x-b*b) for x,b in zip(m,a)]
    print("\nHistorical illustration only")
    show("Remaining masses",partner)
    show("K for fermions, input scalars, and inferred scalars", [K(t) for t in (m,a,partner)])
    show("Fractional offsets",[(x/y)**2-1 for x,y in zip(a,m)])
    # Transcribed central inputs, no new fit or independent PDG update.
    masses = sorted(map(r,('134.9768 139.57039 493.677 497.611 547.862 957.78 1864.84 1869.66 '
                         '1968.35 5279.41 5279.72 5366.93 6274.47 2984.09 9398.7').split()))
    signs = [(1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)]
    test = sorted((abs(K(t,s)/target-1),s,t) for t in combinations(masses,3) for s in signs)
    assert len(test)==1820
    assert [sum(j[0]<q for j in test) for q in map(r,['.001','.002'])] == [1,5]
    _, sig, ms = test[0]
    show("15-meson scan, best triplet and signed K", [*ms, K(ms,sig)])
    assert sig==(-1,1,1)
    ratio = (2+mp.sqrt(3))**2
    pairs = sorted((abs(b/a-ratio),a,b) for a,b in combinations(masses,2))
    assert len(pairs)==105
    for _,a,b in pairs[:3]:
        show("Pair, ratio, relative discrepancy in percent", [a,b,b/a,100*(b/a/ratio-1)])
    close(mp.diff(y,0),2+2*mp.sqrt(3))
    close(mp.diff(y,0,2),-3*mp.sqrt(3))


if __name__ == '__main__':
    nonet()
    mediator_identities()
    common_field()
    curvature_test()
    signed()
    inverse()
    messenger()
    examples()
    print("\nAll checks passed.")
