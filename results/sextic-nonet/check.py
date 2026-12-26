"""SymPy checks of the orbit Hessian, shell response and inverse mass quotient."""
import sympy as sp

s,u,v,a,b,h = sp.symbols("s u v a b h", positive=True)
x,q = sp.symbols("x q", positive=True)
V = a*u**3/3-6*a*s*u*v+b*v**2
xi = 18*a/b
branch = {u:xi*s**2,v:xi**2*s**3/6}
for z in [u,v]:
    assert not sp.simplify(sp.diff(V,z).subs(branch))
assert sp.simplify(sp.hessian(V,(u,v)).det().subs(branch)) == 36*a**2*s**2
assert not sp.simplify(V.subs(branch)+a*xi**3*s**6/6)
# Completions of squares give global localization.
fixed = a/3*(u-xi*s**2)**2*(u+xi*s**2/2)+b*(v-3*a*s*u/b)**2
assert not sp.expand(fixed-V-a*xi**3*s**6/6)
disc = sp.factor(sp.discriminant(x**3-x**2+q*x-q**2/6,x))
print("discriminant",disc)
assert sp.simplify(disc.subs(q,2*(sp.sqrt(2)-1)/3)) == 0
assert disc.subs(q,sp.Rational(1,5))>0

# Restriction of the first-order defect to the whole positive branch.
mons = [s**i*u**j*v**k for i in range(7) for j in range(4) for k in range(3)
        if i+2*j+3*k <= 6]
response = [sp.Poly(s*sp.diff(m,u).subs(v,u**2/(6*s)),u,s) for m in mons]
powers = sorted(set(term for polynomial in response for term in polynomial.monoms()))
R = sp.Matrix([[p.coeff_monomial(t) for p in response] for t in powers])
print("invariants including constant, response rank, kernel",len(mons), R.rank(), len(R.nullspace()))
assert (len(mons),R.rank()) == (23,10)
assert sp.diff((s*s-2*u)**3,u) == -6*(s*s-2*u)**2

# Compute the flat Laplacian on a Hermitian matrix at diagonal Z. Each
# off-diagonal real coordinate has norm one, hence entries 1/sqrt(2).
z = sp.symbols('z1:4', positive=True)
S = sum(z)
U = (S**2-sum(t*t for t in z))/2
D = sp.prod(z)
diag = V.subs({s:S,u:U,v:D})
lap = sum(sp.diff(diag,t,2) for t in z)
for t in z:  # t is the eigenvalue complementary to the varying pair
    shifted = V.subs({s:S,u:U-h*h/2,v:D-h*h*t/2})
    lap += 2*sp.diff(shifted,h,2).subs(h,0)
formula = a*(4*s*s*u-10*u**2)+(b-6*a)*(2*u*u-8*s*v)
assert sp.expand(lap-formula.subs({s:S,u:U,v:D})) == 0
assert sp.simplify(sp.diff(formula,u).subs(branch)-a*s*s*(76-44*xi)) == 0
print("shell derivative",sp.factor(sp.diff(formula,u).subs(branch)))

# Normalize sum z_i to one. h represents c*s^4/(F^2*Lambda^2).
p2,p3 = 1-2*q,1-3*q+q*q/2
K = (24/q**2+h*p2)/(6/q+h*p3/2)**2
shift = sp.factor(sp.diff(K,h).subs(h,0))
assert not sp.simplify(shift-q**2*(13-4*q-4/q)/36)
print("normalization derivative",shift)
assert sp.simplify(1-2*S*D/U**2-sum(t**-2 for t in z)/sum(t**-1 for t in z)**2) == 0
print("all algebraic checks passed")
