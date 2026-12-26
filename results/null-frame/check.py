"""Reconstruct a family from spectra, then check its independently gauged current."""
import numpy as np
import sympy as sp

def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-10, atol=1e-10)


def algebra():
    # Allow arbitrary phases using formal conjugate symbols.
    a, c, d, e, u, v, b = sp.symbols("a c d e u v b")
    az, cz, dz, ez, uz, vz = sp.symbols("az cz dz ez uz vz")
    M = sp.Matrix([[0, a*b, 0], [0, d, u], [c*b, v, e]])
    conj = {a: az, c: cz, d: dz, e: ez, u: uz, v: vz}
    Mc = M.xreplace(conj)
    A, C, D, E, U, V = [x*y for x, y in conj.items()]
    N2 = D + A*b**2
    J0 = (d*e-u*v)*(dz*ez-uz*vz)
    J = J0 + (A*(E+U)+C*(D+U))*b**2 + A*C*b**4
    Q = M*Mc.T
    assert sp.expand(M.det()-a*c*u*b**2) == 0
    assert sp.expand(Q.trace()-N2-E-U-V-C*b**2) == 0
    assert sp.expand((Q.trace()**2-(Q*Q).trace())/2-J) == 0
    # This row annihilates the neutral massive column before electroweak mixing.
    row = sp.Matrix([[d, -a*b, 0]])
    assert sp.expand((row*Q*row.xreplace(conj).T)[0]-U*A*b**2) == 0

    eps, X, F2, f2, lX, lU = sp.symbols("eps X F2 f2 lX lU")
    scalar = 3*lX*(X-F2)**2+3*eps*f2*X-9*eps**2*X**2/(4*lU)
    xstar = (F2-eps*f2/(2*lX))/(1-3*eps**2/(4*lU*lX))
    assert sp.cancel(sp.diff(scalar, X).subs(X, xstar)) == 0
    shift = -eps*xstar/(2*lU*f2)
    example = {eps: -sp.Rational(1, 100), F2: 1, f2: 1, lX: 1, lU: 1}
    assert shift.subs(example)+sp.Rational(2, 3) == sp.Rational(80597, 119991)
    print("complex characteristic polynomial, weak current, frame deformation passed")


def frame(r, b, rng):
    # Work in arbitrary orthogonal frame and an arbitrary family basis.
    I = np.eye(3)
    T = [1j*r*I/np.sqrt(3), np.diag([1, -1, 0])/np.sqrt(2),
         np.diag([1, 1, -2])/np.sqrt(6)]
    for i, j in [(0, 1), (0, 2), (1, 2)]:
        Z = np.outer(I[i], I[j])
        T.extend([(Z+Z.T)/np.sqrt(2), 1j*(Z-Z.T)/np.sqrt(2)])
    R, _ = np.linalg.qr(rng.normal(size=(9, 9)))
    W, _ = np.linalg.qr(rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)))
    B = W @ np.diag(b) @ W.conj().T
    links = np.einsum("ab,bij->aij", R, T)
    cols = links.reshape(9, 9).T
    h = I.flatten()/np.sqrt(3)
    close(cols @ cols.conj().T, np.eye(9)+(r**2-1)*np.outer(h, h))
    for link in links:
        anti = link-link.conj().T
        close(anti-np.trace(anti)*I/3, 0)
        close(np.trace(link).real, 0)
    Y = np.einsum("aij,ji->a", links, B)
    close(Y @ Y, 0)
    close(Y.conj() @ Y, 2*r**2*sum(b)**2/3)
    close(B @ np.linalg.inv(B), I)


def spectrum(b, a, c, d, e, u, v):
    M = np.array([[0, a*b, 0], [0, d, u], [c*b, v, e]], complex)
    L, m, _ = np.linalg.svd(M)
    neutral = np.array([a*b, d])
    n = np.linalg.norm(neutral)
    # Weak current from the massless neutral to all three charged eigenstates.
    neutral_light = np.array([d.conjugate(), -(a*b).conjugate()])/n
    close(neutral_light.conj() @ neutral, 0)
    weights = abs(neutral_light.conj() @ L[:2, :])**2
    close(weights.sum(), 1)
    return n, m[::-1], weights @ m**2


def invariants(s):
    n, m, _ = s
    x = m**2
    return np.prod(m), n**2, sum(x)-n**2, x @ np.roll(x, 1)


def predict(first, second, k=2/3, n3=None):
    """Use only the first two mass spectra, optionally the third neutral mass."""
    p, n, g, j = invariants(first)
    q, N, G, J = invariants(second)
    alpha, beta = (N-n)/(q-p), (G-g)/(q-p)
    D, g0 = n-alpha*p, g-beta*p
    j1 = (J-j)/(q-p)-alpha*beta*(p+q)
    j0 = j-j1*p-alpha*beta*p*p
    if n3 is None:
        x, y = np.sqrt([p, q])
        # Solve the quadratic for the largest square root.
        z = (k*(x+y)+np.sqrt(k*(x+y)**2-(1-k)*(x*x+y*y)))/(1-k)
        p3 = z*z
    else:
        p3 = (n3*n3-D)/alpha
    n2 = D+alpha*p3
    T = n2+g0+beta*p3
    j3 = j0+j1*p3+alpha*beta*p3*p3
    roots = np.roots([1, -T, j3, -p3*p3])
    assert np.all(np.isreal(roots)) and min(roots.real) > 0
    return np.sqrt(n2), np.sqrt(np.sort(roots.real)), p3/(beta*n2)


def compare(actual, expected):
    for x, y in zip(actual, expected):
        close(x, y)


def trial(k, pars, rng, show=False):
    x, y = 1., 4.
    z = (k*(x+y)+np.sqrt(k*(x+y)**2-(1-k)*(x*x+y*y)))/(1-k)
    b = np.array([x, y, z])
    frame(np.sqrt(3*k-1), b, rng)
    s = [spectrum(t, *pars) for t in b]
    p = np.array([invariants(t)[0] for t in s])
    close(sum(p)/sum(np.sqrt(p))**2, k)
    compare(s[2], predict(*s[:2], k=k))
    compare(s[2], predict(*s[:2], n3=s[2][0]))
    if show:
        m = np.array([t[1][0] for t in s])
        print("neutral, charged, charged-current second moment")
        for t in s:
            print(" ".join(f"{val:.9f}" for val in [t[0], *t[1], t[2]]))
        print(f"K_light={sum(m)/sum(np.sqrt(m))**2:.10f}, K_products={k:.10f}")
    if k != 2/3:
        # A forced 2/3 extrapolation misses even the neutral mass.
        assert abs(s[2][0]-predict(*s[:2])[0]) > 1e-5


if __name__ == "__main__":
    algebra()
    rng = np.random.default_rng(20261226)
    trial(2/3, (.6, .8, 9., 12., 3., 1.+2j), rng, True)
    for k in (2/3, 80597/119991):
        for _ in range(24):
            moduli = np.array([.6, .8, 9, 12, 3, 2])*rng.uniform(.8, 1.2, 6)
            trial(k, moduli*np.exp(2j*np.pi*rng.random(6)), rng)
    print("48 further complex examples, aligned and perturbed, passed")
