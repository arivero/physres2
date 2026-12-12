"""Finite soft source on the fixed-meson branch. Units: Lambda = 1.

Use mpmath (and SymPy for the independent Hessian check). The small parameter
t is the heaviest unbroken charged mass. epsilon denotes the target common
fraction. Every stationary solution is computed from all three neutral
eigenvalues with the up meson and its singlet retained.
"""
from mpmath import mp

mp.dps = 60
q = mp.mpf
p, k = q("0.1"), q("0.5")
e, mu = q("0.51099895069"), q("105.6583755")
tau = (2*(mp.sqrt(e)+mp.sqrt(mu))+mp.sqrt(3*(e+mu+4*mp.sqrt(e*mu))))**2
shape = [e/tau, mu/tau, q(1)]
indices = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]


def koide(v):
    return sum(v)/sum(mp.sqrt(x) for x in v)**2


def show(label, *args):
    print(label, *(mp.nstr(x, 12) for x in args))


def point(w, t, eps, xi):
    """Solve the P and A equations exactly on the branch near p."""
    d = [p*t*x for x in xi]
    r = (p+mp.sqrt(p*p+4*sum(m*m*h*(1-h) for m, h in zip(d, w))/k**2))/2
    m = [a*b/r for a, b in zip(d, w)]
    V = mp.sqrt(mp.fprod(m))
    y = [V/x for x in m]
    f = [a*(1-b) for a, b in zip(d, w)]
    return dict(d=d, r=r, m=m, y=y, f=f, S=V/k, u=eps/p)


def residual(w, t, eps, xi):
    a = point(w, t, eps, xi)
    d, r, y, f, u = (a[x] for x in ("d", "r", "y", "f", "u"))
    # dV/dy_i=0. Divide by the natural source scale for conditioning.
    return [(u*d[i]**2-r*(f[j]*y[l]+f[l]*y[j]))/d[i]**2
            for i, j, l in indices]


def stationary(t, eps, xi=shape, guess=(1, 1, 1)):
    w = list(mp.findroot(lambda *v: residual(v, t, eps, xi), guess,
                         tol=q("1e-49"), maxsteps=80))
    assert min(w)>0
    return w, point(w, t, eps, xi)


def critical(t, xi=shape):
    a, b, _ = xi
    limiting = 4*a**q("1.5")/(3*mp.sqrt(3*b)*(1+b))
    def system(i, j, l, scaled):
        v = (i, j, l)
        state = point(v, t, 0, xi)
        r, d = state["r"], state["d"]
        total = sum(x/y for x, y in zip(xi, v))/2
        jac = mp.zeros(3)
        eq = []
        for n, o, h in indices:
            W = v[n]
            K = scaled*limiting*mp.sqrt(p*mp.fprod(xi)*v[o]*v[h]/r)/xi[n]**2
            L = total-xi[n]/W
            eq.append((1-W)*mp.sqrt(W)-K*L)
            for m, z in enumerate(v):
                dr = d[m]**2*(1-2*z)/(k*k*(2*r-p))
                direct = (1-3*W)/(2*mp.sqrt(W)) if m == n else 0
                logK = (0 if m == n else 1/(2*z))-dr/(2*r)
                dL = (1 if m == n else -1)*xi[m]/(2*z*z)
                jac[n, m] = direct - K*(L*logK+dL)
        return eq+[mp.det(jac)]
    sol = mp.findroot(system, (q(1)/3, 1, 1, 1), tol=q("1e-47"), maxsteps=45)
    w = list(sol)[:3]
    eps = sol[3]*limiting*p/mp.sqrt(t)
    return w, eps, sol[3]


def spectrum(a):
    d, r, y, f, m, u = (a[z] for z in ("d", "r", "y", "f", "m", "u"))
    # Fermion Hessian and holomorphic scalar block in (y_i, P, A).
    H, B = mp.zeros(5), mp.zeros(5)
    H[3, 4] = H[4, 3] = k
    b = []
    for i, j, l in indices:
        H[j, l] = H[l, j] = -r*y[i]
        H[i, 3] = H[3, i] = -m[i]
        B[j, l] = B[l, j] = -r*f[i]
        b.append(f[j]*y[l]+f[l]*y[j])
        B[i, 3] = B[3, i] = -b[i]
        assert abs(b[i]-u*d[i]**2/r) < q("1e-44")
        assert abs(f[i]-(d[i]-r*y[j]*y[l])) < q("1e-48")
    assert abs(k**2*(r-p)-sum(a*c for a, c in zip(f, m))) < q("1e-48")
    s = {}
    s["real"] = list(mp.eigsy(H*H+B, eigvals_only=True))
    s["imag"] = list(mp.eigsy(H*H-B, eigvals_only=True))
    # A vectorlike pair contributes four real scalar modes.
    for name, masses, shifts in [("charged", m, b),
                                  ("baryon", y+[r], f+[0]),
                                  ("neutral", [r*x for x in y], [r*x for x in f])]:
        s[name] = [mass**2+sign*shift for mass, shift in zip(masses, shifts)
                   for sign in (-1, 1)]*2
    assert sum(map(len, s.values())) == 50
    G = [z/x for z, x in zip(b, m)]
    for i, j, l in indices:
        assert abs(2*f[i]/y[i]-(G[j]+G[l]-G[i])) < q("1e-46")
    a.update(b=b, G=G, gaps_B=[z/x for z, x in zip(f, y)])
    return s


def full_check(a, s):
    """Independently differentiate W in the original 25 complex fields."""
    import sympy as sp
    N = sp.Matrix(4, 4, sp.symbols("n:16"))
    L = sp.Matrix(1, 4, sp.symbols("l:4"))
    R = sp.Matrix(sp.symbols("c:4"))
    A = sp.Symbol("A")
    d = sp.symbols("d:3")
    vars_ = list(N)+list(L)+list(R)+[A]
    W = ((L*N*R)[0] - N.det() + (N[3, 3]-sp.Rational(1, 10))*A/2
         + sum(d[i]*N[i, i] for i in range(3)))
    v = [0]*25
    for i, z in enumerate(a["y"]+[a["r"]]):
        v[5*i] = z
    v[-1] = a["S"]
    subst = {symbol: sp.Rational(mp.nstr(value, 59)) for symbol, value
             in zip(vars_+list(d), v+a["d"])}
    def numeric(expr):
        return q(str(sp.N(expr, 58)))
    F = sp.Matrix([W.diff(z) for z in vars_])
    WV = F.subs(subst)
    J = F.jacobian(vars_).subs(subst)
    soft = sum(d[i]**2*N[i, i] for i in range(3))
    grad = J*WV
    assert max(abs(numeric(grad[i])+a["u"]*numeric(soft.diff(z).subs(subst)))
               for i, z in enumerate(vars_)) < q("1e-44")
    K = sp.hessian((WV.T*F)[0], vars_).subs(subst)
    values = []
    for block in (J*J+K, J*J-K):
        M = mp.matrix([[numeric(z) for z in row] for row in block.tolist()])
        values.extend(mp.eigsy(M, eigvals_only=True))
    compact = sorted([x for block in s.values() for x in block])
    assert len(values) == len(compact) == 50
    diff = max(abs(x-y)/x for x, y in zip(compact, sorted(values)))
    assert diff < q("1e-26")
    show("All 50 real modes, largest relative difference", diff)


def branch(t, eps, independent=False):
    w, a = stationary(t, eps)
    spec = spectrum(a)
    assert min(min(v) for v in spec.values()) > 0
    assert abs(koide([mp.sqrt(abs(x)) for x in a["b"]])-q(2)/3)<q("1e-39")
    show("epsilon and three w", eps, *w)
    show("fractional splits", *(abs(x/y**2) for x, y in zip(a["b"], a["m"])))
    show("K(fermion), K(G), K(upper), K(lower)",
         koide(a["m"]), koide([abs(z) for z in a["G"]]),
         *(koide([mp.sqrt(m*m+sgn*abs(b)) for m, b in zip(a["m"], a["b"])])
           for sgn in (1, -1)))
    show("lightest baryon gap / largest charged gap", abs(a["gaps_B"][2]/a["G"][2]))
    if independent:
        full_check(a, spec)


def run():
    assert abs(koide(shape)-q(2)/3)<q("1e-55")
    t = q("1e-8")
    show("Lepton proportions", *shape)
    show("Asymptotic baryon gap / charged gap", (1-shape[0]-shape[1])/2)
    for eps in ("0.01", "-0.01", "0.014"):
        branch(t, q(eps), independent=eps == "0.01")
    w, eps, ratio = critical(t)
    show("Fold epsilon, w, ratio to asymptotic formula", eps, *w, ratio)
    critical_spec = spectrum(point(w, t, eps, shape))
    show("Minimum real, imaginary, charged, baryon and neutral masses squared",
         *(min(v) for v in critical_spec.values()))
    assert abs(critical_spec["real"][0]) < q("1e-44")
    assert min(critical_spec["real"][1:])>0
    assert min(min(v) for name, v in critical_spec.items() if name!="real")>0
    # Compare both sides of the stationary fold in w, at the same source.
    for guess in ("0.15", "0.55"):
        w, a = stationary(t, eps*q(".99"), guess=(q(guess), 1, 1))
        spec = spectrum(a)
        show("w1 and smallest real eigenvalue at 99% of critical", w[0], spec["real"][0])
        assert (w[0]<q(1)/3) == (spec["real"][0]<0)
    # Approach the positive Koide seed with a vanishing first mass.
    for a in map(q, ("1e-4", "1e-5", "1e-6")):
        b = (2*(1+mp.sqrt(a))-mp.sqrt(3*(1+a+4*mp.sqrt(a))))**2
        w, eps, rel = critical(400*a**3, [a, b, q(1)])
        show("Small mass, fold ratio and w1", a, rel, w[0])
        show("Next scaled terms", (rel-1)*(1+b)/a, (w[0]-q(1)/3)*(1+b)/a)
        assert abs((rel-1)*(1+b)/a-3)<1000*a
        assert abs((w[0]-q(1)/3)*(1+b)/a+q(4)/3)<1000*a


if __name__ == "__main__":
    run()
