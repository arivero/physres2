"""Exact tests on the distinct-root baryonic chart. Python 3 and SymPy."""
import sympy as sp

q = sp.Matrix(sp.symbols("q0:3", real=True))
m, lam, scale, kappa, gamma, mu, tau = sp.symbols("m lambda Lambda kappa gamma mu tau", real=True)
s = sum(q)/3
w = sum((x-s)**2 for x in q)
z = sp.prod(q)/scale
coordinates = sp.Matrix([s, w, z])
J = coordinates.jacobian(q)
W = m*(3*s*s+w)/2+lam*(s**3+s*w)+kappa*z**2/2+gamma*z**3+mu*(z-scale**2)
F = sp.Matrix([sp.diff(W, x) for x in q])
H = F.jacobian(q)
identity = sp.eye(3)


def zero(expr):
    if isinstance(expr, sp.MatrixBase):
        assert expr.applyfunc(sp.simplify) == sp.zeros(*expr.shape)
    else:
        assert sp.simplify(expr) == 0


def seed(t):
    return sp.Matrix([0, (3-sp.sqrt(3))*t/2, (3+sp.sqrt(3))*t/2])


def check():
    t = sp.symbols("t", positive=True)
    seed_values = dict(zip(q, seed(t)))
    zero(coordinates.subs(seed_values)-sp.Matrix([t, 3*t**2, 0]))
    zero(J.det()**2 - sp.Rational(4, 9)*sp.prod((q[i]-q[j])**2
                                                 for i in range(3) for j in range(i))/scale**2)
    zero(F-((m+2*lam*s)*q+lam*(w-3*s*s)*sp.ones(3, 1)/3
            +(kappa*z+3*gamma*z**2+mu)*J[2, :].T))
    a = m+2*lam*t
    b = m+4*lam*t
    branch = {**seed_values, mu: 0}
    zero(F.subs(branch) - a*seed(t))
    zero(H.subs(branch)*seed(t) - b*seed(t))
    zero((H*F+tau*q).subs(branch)-(a*b+tau)*seed(t))
    # Compare V along the fixed s,w cone at the cubic seed.
    v = sp.symbols("v", real=True)
    dz = J[2, :].T
    zero(dz.dot(q)-3*z)
    zero((v*q+3*gamma*z**2*dz).dot(v*q+3*gamma*z**2*dz)
         - v*v*q.dot(q) - 18*v*gamma*z**3 - 9*gamma**2*z**4*dz.dot(dz))
    # At a real diagonal point the real and imaginary Hessian blocks of V/2
    # differ by the sign of the holomorphic third-derivative correction.
    parameters = {**branch, t: sp.Rational(99, 100), lam: 1, m: -2,
                  scale: 1, gamma: 0, kappa: 1, tau: sp.Rational(49, 1250)}
    def at(expr):
        return expr.subs(branch).subs(parameters).applyfunc(sp.simplify)
    zero(at(H*F+tau*q))
    common = at(H.T*H+tau*identity)
    correction = sum((at(F)[i]*at(sp.hessian(F[i], q)) for i in range(3)), sp.zeros(3))
    for sign in [1, -1]:
        block = common+sign*correction
        minors = [sp.simplify(block[:i, :i].det()) for i in range(1, 4)]
        assert all(x.is_positive for x in minors)
        print("Re" if sign == 1 else "Im", "positive minors", [float(x) for x in minors])
    # At mu=0 an exact kernel, at small mu a simple root moves linearly in z.
    r = sp.symbols("r")
    cubic = r**3-3*t*r**2+sp.Rational(3, 2)*t*t*r-scale*z
    zero(scale / sp.diff(cubic, r).subs(r, 0)-2*scale/(3*t**2))
    print("Stationary scale", parameters[t], "soft mass squared", parameters[tau])
    print("All symbolic checks passed")


if __name__ == "__main__":
    check()
