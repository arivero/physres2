#!/usr/bin/env python3
"""Independent referee check of 'A mobile gauge singlet with a cubic fermion pole' (issue 12).

Written by Claude Opus 5.5 (16-17 December 2026) from the definitions in paper.md only.
It shares no code with check.py or ring.py.  Unreviewed model check.

What it builds
--------------
The one-core sector of the ring of L cells with G = Z2 x Z2, in the electric basis.
Link characters are 2-bit codes (chi1=1, chi2=2, chi3=3, product = XOR).
Fermion modes (Jordan-Wigner order): core c_{i sigma} first (index 2i+sigma),
then for each cell x, species i, spin sigma the bonding b=(A+B)/sqrt2 and the
antibonding a=(A-B)/sqrt2 orbitals.  Bath states are kept as occupation bit strings
and truncated to at most NMAX excitations above the filled bonding sea (a compression
P H P; the single-spin particle-hole maps preserve the excitation number, so they
remain exact symmetries of the truncated operator).

Part A  (point 1)  full gauge-invariant truncated space with all core positions:
         the Hamiltonian is built literally from A,B (paper eqs. of sections 1-2);
         the single-spin particle-hole unitaries U_up, U_dn are built as Majorana
         products; checks U H = H U, U T = T U (T = cell translation with fermionic
         sign), U maps gauge-invariant basis states to gauge-invariant states.
Part B  core algebra: H_c spectrum, |e>,|o>, T|e> = -|o>, the cubic contraction of sec. 6,
         SO(3) generators under the single-spin particle-hole map.
Part C  (points 2,3)  momentum fibres in the core frame, built by BFS from the bare
         states, diagonalized at finite lambda on rings L = 4..10 with NMAX = 1, 2:
         degeneracy of the four sectors, gap and isolation bounds, Z = |<psi_a|X|psi_e>|^2,
         <N_exc> = dE/dd (Hellmann-Feynman, also finite difference), lambda^2 and
         lambda^4 coefficients; infinite-line G_j, B_j.

Run:  OPENBLAS_NUM_THREADS=1 python3 review_check_opus55.py   (NumPy, SciPy; about 5 min)
"""
import itertools
import math
import sys
import time

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

S2 = 1 / math.sqrt(2)
PAR = dict(m0=2.0, d=1.0, g=1.0, J=1.0, t=0.1, h=0.05)


def popc(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- fermion ops on bit strings
def op_apply(mask, m, dag):
    """apply c_m^dag (dag=True) or c_m; return (sign, newmask) or None"""
    occ = (mask >> m) & 1
    if dag == occ:
        return None
    s = -1 if popc(mask & ((1 << m) - 1)) & 1 else 1
    return s, mask ^ (1 << m)


def word_apply(mask, word):
    """word = list of (mode, dag) applied right-to-left (last element acts first)"""
    sign = 1
    for m, dag in reversed(word):
        r = op_apply(mask, m, dag)
        if r is None:
            return None
        s, mask = r
        sign *= s
    return sign, mask


def cidx(i, s):
    return 2 * i + s


def bidx(x, i, s):
    return 6 + 12 * x + 4 * i + 2 * s


def aidx(x, i, s):
    return bidx(x, i, s) + 1


CODE = [1, 2, 3]  # species i -> character code


# ---------------------------------------------------------------- core (6 modes) matrices
def core_mats():
    dim = 64
    C = []
    for m in range(6):
        M = np.zeros((dim, dim))
        for mask in range(dim):
            r = op_apply(mask, m, False)
            if r:
                M[r[1], mask] = r[0]
        C.append(M)
    Cd = [M.T.copy() for M in C]
    return C, Cd


C, CD = core_mats()
I64 = np.eye(64)


def n_(m):
    return CD[m] @ C[m]


def spin_ops(i):
    u, d_ = cidx(i, 0), cidx(i, 1)
    Sp = CD[u] @ C[d_]
    Sm = Sp.T
    Sz = 0.5 * (n_(u) - n_(d_))
    Ep = CD[u] @ CD[d_]
    Em = Ep.T
    Ez = 0.5 * (n_(u) + n_(d_) - I64)
    return Sp, Sm, Sz, Ep, Em, Ez


def dot(o1, o2):
    Sp1, Sm1, Sz1 = o1
    Sp2, Sm2, Sz2 = o2
    return Sz1 @ Sz2 + 0.5 * (Sp1 @ Sm2 + Sm1 @ Sp2)


SP = [spin_ops(i) for i in range(3)]
HC = PAR["J"] * (I64 + 4 / 3 * (dot(SP[0][:3], SP[1][:3]) + dot(SP[0][3:], SP[1][3:])))
VAC = np.zeros(64)
VAC[0] = 1
D1 = CD[cidx(0, 0)] @ CD[cidx(0, 1)] @ VAC
D2 = CD[cidx(1, 0)] @ CD[cidx(1, 1)] @ VAC
E_ST = (D1 - D2) / math.sqrt(2)
O_ST = (CD[cidx(0, 0)] @ CD[cidx(1, 1)] - CD[cidx(0, 1)] @ CD[cidx(1, 0)]) @ VAC / math.sqrt(2)
TPROBE = 0.5 * sum(CD[cidx(0, s)] @ C[cidx(1, s)] - CD[cidx(1, s)] @ C[cidx(0, s)] for s in (0, 1))
BARE = {
    "e3empty": E_ST,
    "e3full": CD[cidx(2, 0)] @ CD[cidx(2, 1)] @ E_ST,
    "o3up": CD[cidx(2, 0)] @ O_ST,
    "o3dn": CD[cidx(2, 1)] @ O_ST,
}


def core_charge(cm):
    q = 0
    for i in range(3):
        for s in (0, 1):
            if (cm >> cidx(i, s)) & 1:
                q ^= CODE[i]
    return q


def partB():
    print("== Part B: core algebra ==")
    ev = np.linalg.eigvalsh(HC)
    vals, cnt = np.unique(np.round(ev, 10), return_counts=True)
    print("  H_c spectrum (value:multiplicity):", dict(zip(vals.tolist(), cnt.tolist())))
    print("  H_c|e> = %.2e, H_c|o> = %.2e" % (np.linalg.norm(HC @ E_ST), np.linalg.norm(HC @ O_ST)))
    print("  || T|e> + |o> || = %.2e ; ||T|| = %.6f" % (np.linalg.norm(TPROBE @ E_ST + O_ST), np.linalg.norm(TPROBE, 2)))
    for a in (0, 1):
        X = CD[cidx(2, a)] @ TPROBE
        print("  X_%d: <o3%d|X|e3empty> = %+.6f, ||X|| = %.6f, X^dag|o3> - (+-)|e> residual %.1e" % (
            a, a, BARE["o3up" if a == 0 else "o3dn"] @ X @ BARE["e3empty"], np.linalg.norm(X, 2),
            min(np.linalg.norm(X.T @ BARE["o3up" if a == 0 else "o3dn"] - sg * BARE["e3empty"]) for sg in (1, -1))))
        for i in range(3):
            K = -0.5 * sum(C[cidx(i, s)] @ X @ CD[cidx(i, s)] + CD[cidx(i, s)] @ X @ C[cidx(i, s)] for s in (0, 1))
            print("    species %d: || -1/2 sum_s (c X c^+ + c^+ X c) - X/2 || = %.1e" % (i + 1, np.linalg.norm(K - 0.5 * X)))
    # SO(3) generators L_a = -i eps_abc sum_s c_b^+ c_c  under up-spin particle-hole (core only)
    G = I64.copy()
    for i in range(3):
        m = cidx(i, 0)
        G = G @ (C[m] + CD[m])
    Pdn = np.diag([(-1) ** sum((cm >> cidx(i, 1)) & 1 for i in range(3)) for cm in range(64)])
    Uc = Pdn @ G
    worst = 0
    for a in range(3):
        b, c = (a + 1) % 3, (a + 2) % 3
        L = -1j * sum(CD[cidx(b, s)] @ C[cidx(c, s)] - CD[cidx(c, s)] @ C[cidx(b, s)] for s in (0, 1))
        worst = max(worst, np.linalg.norm(Uc @ L @ Uc.conj().T - L))
    print("  SO(3) generators invariant under up-spin particle-hole on the core: max dev %.1e" % worst)
    Hpart = Uc @ HC @ Uc.conj().T
    print("  H_c invariant under up-spin particle-hole on the core: dev %.1e" % np.linalg.norm(Hpart - HC))


# ---------------------------------------------------------------- many-body model
class Ring:
    def __init__(self, L, nmax, lam, par=PAR):
        self.L, self.nmax, self.lam = L, nmax, lam
        self.p = dict(par)
        self.nmode = 6 + 12 * L
        self.sea = 0
        for x in range(L):
            for i in range(3):
                for s in (0, 1):
                    self.sea |= 1 << bidx(x, i, s)
        self.bathmask = ((1 << self.nmode) - 1) ^ 63

    # ----- helpers
    def nexc(self, mask):
        return popc((mask ^ self.sea) & self.bathmask)

    def link(self, links, x):
        return (links >> (2 * x)) & 3

    def toggle(self, links, x, q):
        return links ^ (q << (2 * x))

    def charges(self, xc, mask):
        q = [0] * self.L
        for x in range(self.L):
            for i in range(3):
                for s in (0, 1):
                    for m in (bidx(x, i, s), aidx(x, i, s)):
                        if (mask >> m) & 1:
                            q[x] ^= CODE[i]
        q[xc] ^= core_charge(mask & 63)
        return q

    def gauss_ok(self, st):
        xc, mask, links = st
        q = self.charges(xc, mask)
        return all(self.link(links, (y - 1) % self.L) ^ self.link(links, y) == q[y] for y in range(self.L))

    def translate(self, st):
        xc, mask, links = st
        L = self.L
        core = mask & 63
        cells = [(mask >> (6 + 12 * x)) & 0xFFF for x in range(L)]
        new = core
        for x in range(L):
            new |= cells[x] << (6 + 12 * ((x + 1) % L))
        nl = popc(cells[L - 1])
        nr = sum(popc(cells[x]) for x in range(L - 1))
        sign = -1 if (nl * nr) & 1 else 1
        nlinks = 0
        for x in range(L):
            nlinks |= self.link(links, x) << (2 * ((x + 1) % L))
        return sign, ((xc + 1) % L, new, nlinks)

    # ----- Hamiltonian, literal from A,B (slow; for Part A)
    def H_literal(self, st):
        p, L = self.p, self.L
        xc, mask, links = st
        out = []
        # diagonal: m0 + g * (# nontrivial links) + 6 L d
        ne = sum(1 for x in range(L) if self.link(links, x))
        out.append((p["m0"] + p["g"] * ne + 6 * L * p["d"], st))
        # H_c on core bits
        cm = mask & 63
        col = HC[:, cm]
        for cm2 in np.nonzero(np.abs(col) > 1e-14)[0]:
            out.append((col[cm2], (xc, (mask & ~63) | int(cm2), links)))
        Acomb = lambda x, i, s: [(S2, bidx(x, i, s)), (S2, aidx(x, i, s))]
        Bcomb = lambda x, i, s: [(S2, bidx(x, i, s)), (-S2, aidx(x, i, s))]

        def bil(coef, left, right, dagl, dagr, nl):
            for cl, ml in left:
                for cr, mr in right:
                    r = word_apply(mask, [(ml, dagl), (mr, dagr)])
                    if r:
                        out.append((coef * cl * cr * r[0], (xc, r[1], nl)))

        for x in range(L):
            for i in range(3):
                for s in (0, 1):
                    A, B = Acomb(x, i, s), Bcomb(x, i, s)
                    # intracell -d (A^+ B + B^+ A)
                    bil(-p["d"], A, B, True, False, links)
                    bil(-p["d"], B, A, True, False, links)
                    # intercell -t (A_x^+ Z_x B_{x+1} + B_x^+ Z_x A_{x+1} + h.c.)
                    y = (x + 1) % L
                    A1, B1 = Acomb(y, i, s), Bcomb(y, i, s)
                    nl = self.toggle(links, x, CODE[i])
                    bil(-p["t"], A, B1, True, False, nl)
                    bil(-p["t"], B, A1, True, False, nl)
                    bil(-p["t"], B1, A, True, False, nl)
                    bil(-p["t"], A1, B, True, False, nl)
        # core hopping -h (|x+1><x| W_x + h.c.)
        q = core_charge(cm)
        out.append((-p["h"], ((xc + 1) % L, mask, self.toggle(links, xc, q))))
        xm = (xc - 1) % L
        out.append((-p["h"], (xm, mask, self.toggle(links, xm, q))))
        # V at the core position
        y = (xc + 1) % L
        for i in range(3):
            for s in (0, 1):
                nl = self.toggle(links, xc, CODE[i])
                for ca, ma in [(S2, bidx(y, i, s)), (S2, aidx(y, i, s))]:
                    for word in ([(cidx(i, s), True), (ma, False)], [(ma, True), (cidx(i, s), False)]):
                        r = word_apply(mask, word)
                        if r:
                            out.append((self.lam * ca * r[0], (xc, r[1], nl)))
        return [(c, s2) for c, s2 in out if self.nexc(s2[1]) <= self.nmax]

    # ----- Hamiltonian, fast b/a form (b/a reduction derived by hand, verified against H_literal)
    def H_fast(self, st, d=None):
        p, L = self.p, self.L
        d = p["d"] if d is None else d
        xc, mask, links = st
        out = []
        ne = sum(1 for x in range(L) if self.link(links, x))
        ex = (mask ^ self.sea) & self.bathmask
        out.append((p["m0"] + p["g"] * ne + d * popc(ex), st))
        cm = mask & 63
        col = HC[:, cm]
        for cm2 in np.nonzero(np.abs(col) > 1e-14)[0]:
            out.append((col[cm2], (xc, (mask & ~63) | int(cm2), links)))
        # intercell: -t Z_x (b_x^+ b_{x+1} - a_x^+ a_{x+1}) + h.c.; only excitations move
        m = ex
        while m:
            lo = m & -m
            k = lo.bit_length() - 1
            m ^= lo
            rel = k - 6
            x, r = divmod(rel, 12)
            i, r2 = divmod(r, 4)
            s, ab = divmod(r2, 2)
            for dx in (1, -1):
                y = (x + dx) % L
                lk = x if dx == 1 else y
                nl = self.toggle(links, lk, CODE[i])
                kk = bidx(y, i, s) + ab
                if ab == 1:  # particle in a at x -> a at y : term +t a_y^+ a_x
                    r_ = word_apply(mask, [(kk, True), (k, False)])
                    if r_:
                        out.append((p["t"] * r_[0], (xc, r_[1], nl)))
                else:  # hole in b at x: term -t b_x^+ b_y
                    r_ = word_apply(mask, [(k, True), (kk, False)])
                    if r_:
                        out.append((-p["t"] * r_[0], (xc, r_[1], nl)))
        q = core_charge(cm)
        out.append((-p["h"], ((xc + 1) % L, mask, self.toggle(links, xc, q))))
        xm = (xc - 1) % L
        out.append((-p["h"], (xm, mask, self.toggle(links, xm, q))))
        y = (xc + 1) % L
        for i in range(3):
            for s in (0, 1):
                nl = self.toggle(links, xc, CODE[i])
                for ma in (bidx(y, i, s), aidx(y, i, s)):
                    for word in ([(cidx(i, s), True), (ma, False)], [(ma, True), (cidx(i, s), False)]):
                        r_ = word_apply(mask, word)
                        if r_:
                            out.append((self.lam * S2 * r_[0], (xc, r_[1], nl)))
        return [(c, s2) for c, s2 in out if self.nexc(s2[1]) <= self.nmax]

    # ----- single-spin particle-hole: c -> c^+, B -> B^+, A -> -A^+ for spin s
    def ph(self, st, s):
        xc, mask, links = st
        L = self.L
        amp = 1.0 + 0j
        # pair factors U_pair = (A + A^+) i (B - B^+) on (b,a) of spin s, cell x, species i (even, local)
        for x in range(L):
            for i in range(3):
                b, a = bidx(x, i, s), aidx(x, i, s)
                loc = ((mask >> b) & 1) | (((mask >> a) & 1) << 1)
                ph_, newloc = PAIR[loc]
                amp *= ph_
                mask = (mask & ~((1 << b) | (1 << a))) | ((newloc & 1) << b) | (((newloc >> 1) & 1) << a)
        # core Majoranas Gamma_{c3 s} Gamma_{c2 s} Gamma_{c1 s} (rightmost acts first)
        for i in range(3):
            m = cidx(i, s)
            r = op_apply(mask, m, not ((mask >> m) & 1))
            amp *= r[0]
            mask = r[1]
        # P' = (-1)^(N_bath + N_core of the other spin)
        nother = popc(mask & self.bathmask) + sum((mask >> cidx(i, 1 - s)) & 1 for i in range(3))
        if nother & 1:
            amp = -amp
        return amp, (xc, mask, links)


def pair_table():
    # 2-mode Fock (b first, a second), A=(b+a)/sqrt2, B=(b-a)/sqrt2; U = (A+A^+) i (B-B^+)
    cb = np.zeros((4, 4))
    ca = np.zeros((4, 4))
    for loc in range(4):
        r = op_apply(loc, 0, False)
        if r:
            cb[r[1], loc] = r[0]
        r = op_apply(loc, 1, False)
        if r:
            ca[r[1], loc] = r[0]
    A = (cb + ca) * S2
    B = (cb - ca) * S2
    U = (A + A.T) @ (1j * (B - B.T))
    # verify the automorphism on the pair
    assert np.allclose(U @ A @ U.conj().T, -A.T) and np.allclose(U @ B @ U.conj().T, B.T)
    tab = {}
    for loc in range(4):
        col = U[:, loc]
        nz = np.nonzero(np.abs(col) > 1e-12)[0]
        assert len(nz) == 1
        tab[loc] = (col[nz[0]], int(nz[0]))
    return tab


PAIR = pair_table()


def enumerate_full(R):
    """all gauge-invariant truncated states, every core position and every flux solution"""
    L = R.L
    exc_modes = [bidx(x, i, s) + ab for x in range(L) for i in range(3) for s in (0, 1) for ab in (0, 1)]
    states = []
    for n in range(R.nmax + 1):
        for comb in itertools.combinations(exc_modes, n):
            bm = R.sea
            for m in comb:
                bm ^= 1 << m
            for cm in range(64):
                mask = bm | cm
                for xc in range(L):
                    q = R.charges(xc, mask)
                    tot = 0
                    for v in q:
                        tot ^= v
                    if tot:
                        continue
                    for f in range(4):
                        e = [0] * L
                        e[L - 1] = f
                        for y in range(L - 1):
                            e[y] = q[y] ^ e[y - 1]
                        assert e[L - 2] ^ e[L - 1] == q[L - 1]
                        links = 0
                        for y in range(L):
                            links |= e[y] << (2 * y)
                        states.append((xc, mask, links))
    return states


def build(states, fn):
    idx = {s: k for k, s in enumerate(states)}
    rows, cols, vals = [], [], []
    for k, s in enumerate(states):
        for c, s2 in fn(s):
            if s2 not in idx:
                raise RuntimeError("left the basis: %r" % (s2,))
            rows.append(idx[s2])
            cols.append(k)
            vals.append(c)
    n = len(states)
    return sp.csr_matrix((vals, (rows, cols)), shape=(n, n), dtype=complex), idx


def partA(L, nmax, lam):
    t0 = time.time()
    R = Ring(L, nmax, lam)
    states = enumerate_full(R)
    assert all(R.gauss_ok(s) for s in states)
    Hl, idx = build(states, R.H_literal)
    Hf, _ = build(states, R.H_fast)
    T, _ = build(states, lambda s: [R.translate(s)])
    out = ["L=%d NMAX=%d lambda=%g dim=%d" % (L, nmax, lam, len(states))]
    out.append("|H_literal - H_fast| = %.1e, |H - H^+| = %.1e" % (abs(Hl - Hf).max(), abs(Hl - Hl.getH()).max()))
    TL = sp.identity(len(states), format="csr")
    for _ in range(L):
        TL = T @ TL
    out.append("|T H - H T| = %.1e, |T^L - 1| = %.1e" % (abs(T @ Hl - Hl @ T).max(), abs(TL - sp.identity(len(states))).max()))
    for s, nm in ((0, "up"), (1, "dn")):
        U, _ = build(states, lambda st, s=s: [R.ph(st, s)])
        uu = abs(U @ U.getH() - sp.identity(len(states))).max()
        out.append("U_%s: unitary dev %.1e, |U H - H U| = %.1e, |U T - T U| = %.1e" % (
            nm, uu, abs(U @ Hl - Hl @ U).max(), abs(U @ T - T @ U).max()))
    out.append("(%.0f s)" % (time.time() - t0))
    print("  " + "; ".join(out))


# ---------------------------------------------------------------- momentum fibres (core frame)
class Fibre:
    def __init__(self, R, core_vec):
        self.R = R
        L = R.L
        seeds = [(0, R.sea | int(cm), 0) for cm in np.nonzero(np.abs(core_vec) > 1e-14)[0]]
        idx = {}
        states = []
        for s in seeds:
            idx[s] = len(states)
            states.append(s)
        entries = []  # (row, col, coef, shift m)
        k = 0
        while k < len(states):
            s = states[k]
            for c, s2 in R.H_fast(s):
                m = s2[0]
                sign = 1
                st = s2
                for _ in range((L - m) % L):
                    sg, st = R.translate(st)
                    sign *= sg
                assert st[0] == 0
                if st not in idx:
                    idx[st] = len(states)
                    states.append(st)
                entries.append((idx[st], k, c * sign, m))
            k += 1
        self.states, self.idx = states, idx
        n = len(states)
        self.n = n
        self.parts = {}
        for m in set(e[3] for e in entries):
            sel = [e for e in entries if e[3] == m]
            self.parts[m] = sp.csr_matrix(([e[2] for e in sel], ([e[0] for e in sel], [e[1] for e in sel])), shape=(n, n))
        self.nexc = np.array([R.nexc(s[1]) for s in states], dtype=float)
        self.bare = np.zeros(n, dtype=complex)
        for s in seeds:
            self.bare[idx[s]] = core_vec[s[1] & 63]
        assert all(R.gauss_ok(s) for s in states[:2000])
        # (N_up, N_dn) offsets from the sea
        s0 = states[0][1]
        self.nup = sum((s0 >> m) & 1 for m in range(0, R.nmode) if (m < 6 and m % 2 == 0) or (m >= 6 and ((m - 6) % 4) < 2)) - 3 * L
        self.ndn = popc(s0) - 6 * L - self.nup

    def H(self, k, dshift=0.0):
        L = self.R.L
        M = sp.csr_matrix((self.n, self.n), dtype=complex)
        for m, P in self.parts.items():
            M = M + P * np.exp(-1j * k * m)
        if dshift:
            M = M + sp.diags(dshift * self.nexc)
        return M


def lowest(M, nev=1):
    n = M.shape[0]
    if n <= 3000:
        w, v = np.linalg.eigh(M.toarray())
        return w[:nev], v[:, :nev]
    w, v = spla.eigsh(M, k=nev, which="SA", tol=1e-14, ncv=max(20, 2 * nev + 10))
    o = np.argsort(w)
    return w[o], v[:, o]


def xmap(Fe, Fa, alpha):
    """matrix of X_alpha^+ = c_{3 alpha}^+ T from the e-fibre basis to the alpha-fibre basis"""
    X = CD[cidx(2, alpha)] @ TPROBE
    rows, cols, vals = [], [], []
    for k, s in enumerate(Fe.states):
        cm = s[1] & 63
        col = X[:, cm]
        for cm2 in np.nonzero(np.abs(col) > 1e-14)[0]:
            s2 = (0, (s[1] & ~63) | int(cm2), s[2])
            j = Fa.idx.get(s2)
            if j is not None:
                rows.append(j)
                cols.append(k)
                vals.append(col[cm2])
    return sp.csr_matrix((vals, (rows, cols)), shape=(Fa.n, Fe.n))


def infinite_line(k, j, d=1.0, g=1.0, t=0.1, h=0.05, R=80):
    a = abs(t - h * np.exp(1j * k))
    r = np.arange(-R, R + 1)
    D = d + j + 2 * h * math.cos(k) + g * np.abs(r)
    M = np.diag(D) - a * (np.eye(len(r), k=1) + np.eye(len(r), k=-1))
    e1 = np.zeros(len(r))
    e1[R + 1] = 1
    x = np.linalg.solve(M, e1)
    return x[R + 1], x @ x


def partC(L, nmax, lams, ks, want_bounds=False):
    t0 = time.time()
    res = {}
    for lam in lams:
        R = Ring(L, nmax, lam)
        F = {nm: Fibre(R, v) for nm, v in BARE.items()}
        Xm = xmap(F["e3empty"], F["o3up"], 0)
        for k in ks:
            E0 = PAR["m0"] - 2 * PAR["h"] * math.cos(k)
            Es = {}
            vecs = {}
            for nm, Fb in F.items():
                w, v = lowest(Fb.H(k), 2 if want_bounds else 1)
                Es[nm] = w
                vecs[nm] = v[:, 0]
            spread = max(Es[n][0] for n in Es) - min(Es[n][0] for n in Es)
            pe, pa = vecs["e3empty"], vecs["o3up"]
            Z = abs(pa.conj() @ (Xm @ pe)) ** 2
            Nexc = float(np.real(pe.conj() @ (F["e3empty"].nexc * pe)))
            # finite-difference check of Hellmann-Feynman dE/dd
            hstep = 1e-4
            wp = lowest(F["e3empty"].H(k, hstep))[0][0]
            wm = lowest(F["e3empty"].H(k, -hstep))[0][0]
            dEdd = (wp - wm) / (2 * hstep)
            bare_w = abs(F["e3empty"].bare.conj() @ pe) ** 2
            row = dict(E=Es["e3empty"][0], E0=E0, spread=spread, Z=Z, N=Nexc, dEdd=dEdd, bare=bare_w,
                       dims={n: F[n].n for n in F}, sectors={n: (F[n].nup, F[n].ndn) for n in F})
            if want_bounds:
                # sec. 9: O = (n3up - 1/2)(n3dn - 1/2); Hellmann-Feynman derivative of even minus odd energy
                def Oexp(nm, v):
                    st = F[nm].states
                    o = np.array([(((s_[1] >> 4) & 1) - 0.5) * (((s_[1] >> 5) & 1) - 0.5) for s_ in st])
                    return float(np.real(v.conj() @ (o * v)))
                row["dU"] = Oexp("e3empty", vecs["e3empty"]) - Oexp("o3up", vecs["o3up"])
                row["gap"] = Es["e3empty"][1] - Es["e3empty"][0]
                row["outside"] = math.sqrt(max(0.0, 1 - bare_w))
            res[(lam, k)] = row
    print("  [L=%d NMAX=%d done in %.0f s]" % (L, nmax, time.time() - t0))
    return res


def main():
    quick = "--quick" in sys.argv
    partB()
    print("== Part A: particle-hole maps on the full truncated gauge-invariant space ==")
    partA(3, 1, 0.02)
    partA(4, 1, 0.3)
    if not quick:
        partA(3, 2, 0.02)
    ks = [0.0, math.pi / 2, math.pi]
    print("== Infinite line (relative coordinate, |r| <= 80) ==")
    for k in ks:
        G0, B0 = infinite_line(k, 0)
        GJ, BJ = infinite_line(k, 1)
        print("  k=%.4f  G0+2GJ = %.9f   B0+2BJ = %.9f" % (k, G0 + 2 * GJ, B0 + 2 * BJ))
    print("  stationary bond (t=h=0, r=1): G0+2GJ = 1/2+2/3 = 7/6, B0+2BJ = 1/4+2/9 = 17/36 = %.8f" % (17 / 36))
    print("== Part C: momentum fibres, exact diagonalization of the truncated ring ==")
    configs = [(4, 1), (6, 1), (8, 1), (10, 1), (4, 2), (6, 2)] if not quick else [(4, 1), (4, 2)]
    lams = [0.005, 0.01]
    allres = {}
    for L, nmax in configs:
        kk = [k for k in ks if abs(round(k * L / (2 * math.pi)) - k * L / (2 * math.pi)) < 1e-9]
        r = partC(L, nmax, lams, kk)
        allres[(L, nmax)] = r
        for k in kk:
            a, b = r[(lams[0], k)], r[(lams[1], k)]
            ext = lambda f: (4 * f(a) / lams[0] ** 2 - f(b) / lams[1] ** 2) / 3
            c4 = lambda f: (f(b) / lams[1] ** 2 - f(a) / lams[0] ** 2) / (lams[1] ** 2 - lams[0] ** 2)
            fE = lambda q: q["E0"] - q["E"]
            fZ = lambda q: 1 - q["Z"]
            fN = lambda q: q["N"]
            print("  L=%2d NMAX=%d k=%.4f dims=%s sectors=%s" % (L, nmax, k, list(a["dims"].values()), list(a["sectors"].values())))
            print("     4-sector spread %.1e/%.1e | |dE/dd - <N>| %.1e" % (a["spread"], b["spread"], abs(b["dEdd"] - b["N"])))
            print("     lambda^2 coeffs: energy lowering %.9f  lost weight 1-Z %.9f  dE/dd %.9f" % (ext(fE), ext(fZ), ext(fN)))
            print("     lambda^4 coeffs (%s): 1-Z %.4f  dE/dd %.4f  energy %.4f" % ("exact for NMAX>=2" if nmax >= 2 else "truncated, not physical", c4(fZ), c4(fN), c4(fE)))
    print("== Bounds at lambda = 0.02 on two volumes (NMAX=2) ==" if not quick else "== Bounds (quick) ==")
    for L in ((4, 6) if not quick else (4,)):
        kk = [0.0, math.pi]
        r = partC(L, 2, [0.02], kk, want_bounds=True)
        for k in kk:
            q = r[(0.02, k)]
            print("  L=%d k=%.4f: dE/dU of even minus odd at U=0 (sec. 9): %.6f (claim >= 1/2 - 1/25 = 0.46)" % (L, k, q["dU"]))
            print("  L=%d k=%.4f: gap to next level in sector %.6f (bound 0.36); ||(1-P)psi|| %.3e (bound 0.2);"
                  " Z %.9f (bound 529/625 = %.4f); bare weight %.9f (bound 0.96)" % (
                      L, k, q["gap"], q["outside"], q["Z"], 529 / 625, q["bare"]))


if __name__ == "__main__":
    main()
