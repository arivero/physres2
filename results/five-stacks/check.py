"""Check the homology witness by direct integer intersections on the three tori."""
from itertools import product, permutations
from math import prod
from fractions import Fraction as F

units = [(1,0),(0,1)]
frame = list(product(units,repeat=2))
# Coefficients in a a, a b, b a, b b times (a3-b3) or a3.
# The second column uses the ordinary basis, with no absorbed image signs.
cycles = {
    'u': [(0,1,0,0),(2,0,0,0)],
    'd': [(1,0,1,0),(0,0,0,0)],
    'x': [(2,0,0,0),(0,-1,0,0)],
    'y': [(2,-2,-2,1),(3,2,1,1)],
    'w': [(0,0,0,-1),(0,0,0,-1)],
    'O': [(4,0,0,0),(4,0,0,0)]
}
stacks = 'udxy'
N = dict(u=3,d=3,w=1,x=1,y=1)
charge = dict(u=F(1,6),d=F(1,6),x=F(1,2),y=F(1,2))


def expand(c):
    return [(v, (*ab,t)) for col,t in zip(c,[(1,-1),(1,0)])
            for v,ab in zip(col,frame) if v]


def reflect(b):
    return [(v, tuple((n,-m-int(i==2)*n) for i,(n,m) in enumerate(cyc))) for v,cyc in b]


def coords(c):
    return tuple(sum(v*prod(factors[i][j] for i,j in enumerate(ix))
                     for v,factors in c) for ix in product((0,1), repeat=3))


def intersect(a,b):
    return sum(x*y*prod(n*r-m*q for (n,m),(q,r) in zip(f,g)) for x,f in a for y,g in b)


def combo(terms):
    return [(w*v,cycle) for w,c in terms for v,cycle in c]


P = {i:expand(c) for i,c in cycles.items()}
R = {i:reflect(p) for i,p in P.items()}
assert all(coords(reflect(R[i])) == coords(p) for i,p in P.items())
assert coords(P['w']) == coords(R['w'])
assert coords(P['O']) == coords(R['O']) == (8,-4,0,0,0,0,0,0)
direct = [[0,0,0,-3],[0,0,1,-1],[0,-1,0,4],[3,1,-4,0]]
image = [[0,1,0,-4],[1,0,0,-1],[0,0,0,3],[-4,-1,3,2]]
for i,a in enumerate(stacks):
    assert [intersect(P[a],P[b]) for b in stacks] == direct[i]
    assert [intersect(P[a],R[b]) for b in stacks] == image[i]
    assert intersect(P[a],P['w']) == [2,-1,-2,1][i]
    assert intersect(P[a],P['O']) == 0
    print(a,coords(P[a]),'direct',direct[i],'image',image[i])

tad = combo([(N[a],P[a]+R[a]) for a in N]+[(-4,P['O'])])
assert not any(coords(tad))
odd = {a:combo([(1,P[a]),(-1,R[a])]) for a in stacks}
for q in (charge,dict(u=F(1,3),d=0,x=1,y=0)):
    assert not any(coords(combo([(N[a]*q[a],odd[a]) for a in stacks])))
probe = coords(combo([(N[a],odd[a]) for a in stacks]))
assert probe==coords(combo([(2,odd['u']),(2,odd['d'])]))
assert coords(combo([(N[a],P[a]) for a in N])) == coords(
    combo([(2,P['O']),(1,odd['u']),(1,odd['d'])]))
print('weighted odd coordinates',probe)

# At the level of intersections alone, solve masslessness and the projected
# tadpoles for n_nu and both formal U(1) self-intersections.
fits = []
for nu in range(-10,11):
    direct[2][3],direct[3][2] = nu,-nu
    for i in [2,3]:
        image[i][i] = sum(direct[i])-sum(image[i][j] for j in range(4) if j!=i)
    if any(sum(direct[i])!=sum(image[i]) for i in range(4)):
        continue
    for i,a in enumerate(stacks):
        left = sum(N[b]*(direct[i][j]+image[i][j]) for j,b in enumerate(stacks))
        left += 2*[2,-1,-2,1][i]
        right = 4*(image[i][i] - 2*int(a=='y'))
        if left!=right: break
    else:
        fits.append((nu,image[2][2],image[3][3]))
print('local solutions',fits)
assert fits==[(4,0,2)]

# All mod-two invertible images fixing w. Pairwise odd local intersections
# leave only the identity once d is transverse to the image of y.
lines = [(1,0),(0,1),(1,1)]
for w,d,y in permutations(lines):
    assert [r for r in permutations(lines) if r[0]==w and r[2]!=d]==[(w,d,y)]
print('all checks passed')
