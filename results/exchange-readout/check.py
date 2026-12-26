"""Reproduce the two messenger tests and the heavy-doublet matching.

Run python3 -B check.py with NumPy, SciPy and SymPy. Inputs in the last
section are the rounded ratios in the linked high-scale comparison.
"""
from itertools import combinations_with_replacement
from math import sqrt, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import root
import sympy as sp


def grade(q):
    a, *rest = q
    return (a % 24, *rest)


def grades():
    # q24, exchange charge, tau, sigma (twice), R-link.
    fields = dict(R=(0, 0, 0, 0, 1), tau=(0, 0, 1, 0, 0),
                  Phi=(-4, 0, 1, 2, 1), T=(8, 0, 0, 0, 0), Tb=(-8, 0, 0, 0, 0),
                  U=(-6, 0, 0, 0, 0), Ub=(6, 0, 0, 0, 0))
    for j in (1, -1):
        charges = dict(X=(0, j, 0, 0, 0), P=(2, j, 0, 0, 0),
                       Z=(-2, -j, 1, 0, 0), J=(-2, j, 0, 2, 1),
                       sigma=(0, 2*j, 0, 2, 0), V=(1, j, 0, 1, 0),
                       K=(2, 3*j, 0, 2, 0), W=(0, -j, 0, 0, 1),
                       D=(1, j, 0, 1, 1))
        fields.update({key+('+' if j == 1 else '-'): x for key, x in charges.items()})

    def test(target, expected):
        target = grade(target)
        allowed = {k for k, v in fields.items() if grade(v) == target}
        for i, j in combinations_with_replacement(fields, 2):
            if grade(tuple(a+b for a, b in zip(fields[i], fields[j]))) == target:
                allowed.add('*'.join(sorted((i, j))))
        assert allowed == set(expected.split()), (target, allowed)

    # Before imposing the SO(3) representations and exchange parities.
    test((0, 0, 0, 0, 0), 'X+*X- T*Tb U*Ub')
    test((-8, 0, 0, 0, 0), 'Tb T*T')
    test((12, 0, 0, 0, 0), 'U*U Ub*Ub')
    test((0, 2, 0, 0, 0), 'X+*X+')
    # W+ W- has no A index and cannot contribute to the A five.
    test((0, 0, 0, 0, 2), 'R*R W+*W-')
    test((2, 0, 0, 0, 0), 'P+*X- P-*X+ T*U')
    test((4, 0, 0, 0, 0), 'P+*P-')
    test((0, 0, 0, 4, 0), 'sigma+*sigma-')
    test(fields['tau'], 'tau P+*Z+ P-*Z-')
    test((0, 2, 0, 2, 1), 'R*sigma+ J+*P+')
    test(fields['Phi'], 'Phi J+*Z+ J-*Z-')
    test(fields['K+'], 'K+ P+*sigma+')
    test(fields['W+'], 'W+ R*X-')
    test(fields['D+'], 'D+ R*V+')
    test((2, 2, 0, 2, 1), 'D+*V+ K+*W+')


def algebra():
    u, v, s = sp.symbols('u v s', positive=True)
    m = sp.Matrix([[u, 3, 5], [3, v, 4], [5, 4, 3*s-u-v]])
    assert sp.expand((m*(m-2*s*sp.eye(3))).trace()
                     - (m*m).trace()+sp.Rational(2, 3)*m.trace()**2) == 0
    a, b, c = sp.symbols('a b c', positive=True)
    p = sp.diag(a,b,c)
    e = sp.ones(3, 1)
    roots = sp.Matrix([a, b, c])
    w = sp.Matrix([[0,c,b], [c,0,a], [b,a,0]])
    assert w*roots == 2*p.adjugate()*e
    assert sp.expand(w**3-(a*a+b*b+c*c)*w-2*a*b*c*sp.eye(3)) == sp.zeros(3)

    # Resolvent derivative under t = s/(1-s).
    k, t = sp.symbols('k t', positive=True)
    d = 1+t+k*u*t/(1+t)-u/(1+t+u)
    f = 1/(1+t)-1/d
    A = 1+(1+k)*u*s*(1-s)
    B = k*u*u*s*(1-s)
    expected = (k*s*(1+u*(1-s))**2-(1-s))/(A+B*(1-s))**2
    transformed = sp.factor(f.subs(t, s/(1-s))/(1-s)**2)
    assert sp.factor(sp.diff(transformed, u)-expected) == 0
    # Leading and next coefficients of the single-mode log.
    assert sp.integrate(expected.subs(u, 0), (s,0,1)) == (k-1)/2
    second = sp.integrate(sp.diff(expected,u).subs({u:0,k:1}), (s,0,1))/2
    assert sp.simplify(second-sp.Rational(1,6)) == 0, second

    # Five-by-five charged block, two-ended fermion example.
    a1, a2, b1, b2, d, h, z = sp.symbols('a1 a2 b1 b2 d h z')
    m = sp.Matrix([[0,a1,a2,0,0],[0,d,0,h,0],[0,0,d,0,h],
                   [b1,0,0,z,0],[b2,0,0,0,z]])
    assert sp.expand(m.det()-d*z*h*(a1*b1+a2*b2)) == 0
    assert sp.diag(1,1,1,0,0)*m-m*sp.diag(0,1,1,0,0) == h*m.diff(h)
    r = sp.Matrix([a,b,1-a-b])
    r2 = r.dot(r)
    for i in range(3):
        x = r[i]
        prod = r[(i+1)%3]*r[(i+2)%3]
        coef = (1-x)**2/2 + 4*prod - (5-3*r2)*(1-x)/4
        assert sp.expand(4*coef-5*(1-r2)+(15+3*r2)*x-18*x*x) == 0


def shape(x):
    return (2*(1+sqrt(x))+sqrt(3*(1+4*sqrt(x)+x)))**-2


def quotient(y):
    return np.sum(y)/np.sum(np.sqrt(y))**2


def cofactor_map(phi):
    eps = np.zeros((3,3,3))
    for i, j, k in ((0,1,2), (1,2,0), (2,0,1)):
        eps[i,j,k], eps[i,k,j] = 1, -1
    return np.einsum('ijk,lmk,k->iljm', eps, eps, phi).reshape(9,9)


def spectral(x, b, alpha=.15, y=1.75, last=None, report=False):
    # M = mu = phi_1 = 1 in the transfer matrix. b and last stand
    # for the dimensionless mixing products, not bare couplings.
    if last is None:
        last = b
    phi = np.array([1., x, x*shape(x)])
    v = np.diag(phi).reshape(9)
    t = cofactor_map(phi)
    matrix = np.zeros((28,27))
    matrix[1:,:] = np.eye(27)
    matrix[0,:9] = alpha*v
    matrix[1:10,9:18] = b*t
    matrix[10:19,18:27] = last*t
    light = np.concatenate(([1.], -alpha*v, alpha*b*t@v, -alpha*b*last*t@t@v))
    light /= np.linalg.norm(light)
    assert np.linalg.norm(light @ matrix) < 1e-12
    couplings = (y*light[10:19]).reshape(3,3).diagonal()
    assert abs(quotient(couplings)-2/3) < 1e-13
    left, masses, _ = np.linalg.svd(matrix, full_matrices=False)
    residues = (y*left[10:19])**2
    logweights = (residues @ (np.log(masses**2)-1)).reshape(3,3)
    assert np.max(abs(logweights-logweights.T)) < 1e-10
    # Measure only off-diagonal channels 23,31,12 and a common mass trace.
    # Their row sums are independent of light masses and the first mixing.
    w = residues[[5,6,1],:]/y**2
    assert np.allclose(w.sum(axis=1), 1)
    inverse, direct = w @ (masses**-2), w @ (masses**2)
    slope = (direct[0]-direct[1])/(inverse[0]-inverse[1])
    assert abs(slope-(last/b)**2)<1e-8
    intercept = direct[0]-slope*inverse[0]
    mass2 = (intercept+sqrt(intercept**2+4*slope))/2
    assert abs(mass2-1)<1e-9
    modes = mass2*inverse-1
    assert np.max(abs(modes-(b*phi)**2))<1e-9
    injection = sum(masses**2)/mass2-27-4*(1+slope/mass2**2)*sum(modes)
    assert abs(injection-alpha**2*sum(phi**2)) < 1e-8
    if report:
        print("heavy channel means", direct, inverse, "trace", sum(masses**2))
        print("off-diagonal reconstruction", mass2, modes, injection)
        print("K from off-diagonal channels", quotient(modes**-.5))
        print("permuted off-diagonal log moments", logweights[[1,2,0],[2,0,1]]/y**2)
    correction = 3*logweights.sum(axis=0)/(32*pi**2)
    ratios = couplings[:-1]/couplings[1:] * (1+correction[:-1]-correction[1:])
    derivative = couplings/sum(couplings)-np.sqrt(couplings)/sum(np.sqrt(couplings))
    loop = derivative @ correction
    partial = derivative @ (correction-3*logweights.diagonal()/(32*pi**2))
    if last == 0:
        assert partial < 0
    elif last >= b:
        assert partial > 0
    return ratios, correction, couplings, masses, (2/3)*loop


def mode_log(u, k):
    # Direct spectral and Schur-complement calculations.
    m = np.eye(3)
    m[0,1], m[1,2] = sqrt(u), sqrt(k*u)
    left, masses, _ = np.linalg.svd(m)
    result = left[1]**2 @ np.log(masses**2)
    def integrand(t):
        return 1/(1+t)-1/(1+t+k*u*t/(1+t)-u/(1+t+u))
    assert abs(result-quad(integrand, 0, np.inf)[0]) < 1e-10
    return result


def test_fermions():
    phi = np.array([1., .4, .4*shape(.4)])
    d, z, g, h, w = 3., 1.8, .9, .8, .0003
    for i in range(3):
        j,k = (i+1)%3, (i+2)%3
        x,y = phi[j],phi[k]
        m = np.array([[0,-g*x,g*y,0,0],[0,d,0,w,0],[0,0,d,0,w],
                      [h*y,0,0,z,0],[-h*x,0,0,0,z]])
        a, s, vt = np.linalg.svd(m)
        ell, r = np.sum(a[3:,:]**2,axis=0), np.sum(vt[:,1:3]**2,axis=1)
        derivative = w*(a[1]*vt[:,3]+a[2]*vt[:,4])/s
        # Test in mass units, without magnifying SVD errors by 1/s_min.
        assert np.allclose(derivative*s, (1-ell-r)*s, rtol=0, atol=1e-13)
        S = x*x+y*y
        l, q, f = g*g*S/d**2, h*h*S/z**2, (2*x*y/S)**2
        left = (w/z)**2*l/(1+l)*(1-f+f/(1+q)**2)
        right = (w/d)**2*q/(1+q)*(1-f+f/(1+l)**2)
        mass = w*sqrt(f*l*q/((1+l)*(1+q)))
        assert np.allclose([ell[-1],r[-1],s[-1]], [left,right,mass], rtol=1e-6, atol=1e-18)


def examples():
    for k in (0,1,3):
        values = [mode_log(u,k) for u in (.01, .1, 1, 10)]
        assert np.all(np.diff(values)*(1 if k else -1)>0)
    print("Fixed x=.0054, injection=.15, second mixing=1 and y=1.75")
    for c in (0,1,3):
        print("last", c, "delta K", spectral(.0054, 1, last=c)[4])
    large = spectral(.2, 1, alpha=10, last=0)[4]
    print("Large first mixing counterexample", large)
    assert large > 0
    r, s = (2.6935+.0091)/(567.45-1.92), (567.45+1.92)/(9639-33)
    print("Two-ended, marginal box: r_max, s_max, lower z, lower |y|", r, s,
          shape(r), .009606*(1+sqrt(1-r*r))/r)
    assert shape(r)>s
    target = np.array([2.6935/567.45, 567.45/9639])
    fit = root(lambda u: spectral(*u)[0]-target, [.0054, 3.5])
    assert fit.success and np.max(abs(fit.fun)) < 1e-11
    ratios, correction, tree, masses, _ = spectral(*fit.x, report=True)
    print("Retrospective two-ratio fit (x, common mixing)", *fit.x)
    print("tree Yukawas", tree, "leg shifts", correction)
    print("ratio expansion", ratios, "mass interval", min(masses), max(masses))
    print("log-ratio expansion exponentiated", tree[:-1]/tree[1:]*np.exp(np.diff(-correction)))


if __name__ == '__main__':
    grades()
    algebra()
    test_fermions()
    examples()
