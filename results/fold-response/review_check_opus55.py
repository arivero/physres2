#!/usr/bin/env python3
"""Independent referee check of 'How many breaking operators does the Koide fold need?' (issue 13).

Written by Claude Opus 5.5 (17 December 2026) from the definitions in paper.md. It shares no code
with check.py, bond.py or paths.py; it reads only the mass table ../cancellations/charged.tsv.
Unreviewed model check.

Part 1  (question 1)  the response bounds of sections 5 and 9 tested on the moving core model,
        rebuilt in ../gauge-string/review_check_opus55.py (truncated ring, momentum fibre k=0,
        lambda=0.02), with W = w0 P0 + w2 P2 on core orbital 3: Q-weight, error e(w), derivative.
Part 2  (question 2)  sections 2, 3, 6, 10, 11 recomputed: centroid fit, radii, spread statistic
        with and without the error box, the 520 MeV interval, all one-plus-two groupings with
        sign changes and branch swaps, the strength ratio.
Part 3  (question 3)  section 12: the positivity test, its dependence on the odd calibration,
        and the threshold scale at which the order constraint disappears.
Part 4  constants imported into sections 13-14 (epsilon_i, norm bounds, 5 eps/3, x=0 offsets).

Run:  OPENBLAS_NUM_THREADS=1 python3 review_check_opus55.py   (NumPy, SciPy; about 2 min)
"""
import csv
import itertools
import math
import sys
from fractions import Fraction as Fr
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ------------------------------------------------------------------ inputs
F0 = (121.95, 1698.0, 3640.0)
FR = (92.274758, 1359.56428, 4197.57589)
OLD = (139.57061, 493.677, 1869.59, 1968.28, 5279.32, 6274.9)
with open(HERE.parent / "cancellations" / "charged.tsv") as f:
    rows = {r["name"]: r for r in csv.DictReader(f, delimiter="\t")}
NAMES = ("pi", "K", "D", "Ds", "B", "Bc")
NEW = tuple(1000 * float(rows[n]["mass"]) for n in NAMES)
ERR = tuple(1000 * max(abs(float(rows[n]["mass_plus"])), abs(float(rows[n]["mass_minus"]))) for n in NAMES)
S, T, LAM = 2600.0, 0.2, 0.02
DELTA0 = 0.8
D = DELTA0 - 6 * LAM  # 0.68


def lh(m):
    return [(m[2 * i], m[2 * i + 1]) for i in range(3)]


def koide(a, b, c, signs=(-1, 1, 1)):
    s = signs[0] * math.sqrt(a) + signs[1] * math.sqrt(b) + signs[2] * math.sqrt(c)
    return (a + b + c) / s ** 2


# ------------------------------------------------------------------ Part 1: model test
def part1():
    sys.path.insert(0, str(HERE.parent / "gauge-string"))
    import review_check_opus55 as g  # the independent model of issue 12 (same author, same review)
    import scipy.sparse as sp
    print("== Part 1: response bounds on the moving model (k=0, lambda=0.02) ==")
    lam = LAM

    def p_sec5(t):
        return 3 * lam ** 2 / (D - 2 * t) ** 2

    def P_sec9(t):
        return lam ** 2 * (2 / 9 + 1 / (2 - t) ** 2) * (1 + 0.42 / (D - 2 * t)) ** 2

    for L, nmax in ((4, 2), (6, 1)):
        R = g.Ring(L, nmax, lam)
        Fb = {nm: g.Fibre(R, g.BARE[nm]) for nm in ("e3empty", "e3full", "o3up")}
        n3 = {nm: np.array([((s[1] >> 4) & 1) + ((s[1] >> 5) & 1) for s in Fb[nm].states]) for nm in Fb}
        H0 = {nm: Fb[nm].H(0.0) for nm in Fb}

        def solve(w, nev=1):
            out = {}
            for nm in Fb:
                diag = np.where(n3[nm] == 0, w[0], np.where(n3[nm] == 2, w[1], 0.0))
                M = H0[nm] + sp.diags(diag)
                ev, vec = g.lowest(M, nev)
                bare = Fb[nm].bare
                qw = 1 - abs(bare.conj() @ vec[:, 0]) ** 2
                out[nm] = (ev, qw)
            return out

        base = solve((0.0, 0.0))
        worst = dict(qp=0, qP=0, e=0, de=0, gap=9)
        grid = np.linspace(-T, T, 5)
        hstep = 1e-4
        for w0, w2 in itertools.product(grid, grid):
            w = np.array([w0, w2])
            nw = max(abs(w0), abs(w2))
            r = solve(w, 2)
            Eo = r["o3up"][0][0]
            Phi = np.array([r["e3empty"][0][0] - Eo, r["e3full"][0][0] - Eo]) - np.array(
                [base["e3empty"][0][0] - base["o3up"][0][0], base["e3full"][0][0] - base["o3up"][0][0]])
            e = Phi - w
            if nw > 0:
                worst["e"] = max(worst["e"], np.abs(e).max() / nw)
            for nm in r:
                worst["qp"] = max(worst["qp"], r[nm][1] / p_sec5(nw))
                worst["qP"] = max(worst["qP"], r[nm][1] / P_sec9(nw))
                worst["gap"] = min(worst["gap"], (r[nm][0][1] - r[nm][0][0]) - (D - 2 * nw))
            # Jacobian of e by central differences; induced max-norm = max row sum
            J = np.zeros((2, 2))
            for c in range(2):
                dw = np.zeros(2)
                dw[c] = hstep
                rp, rm = solve(w + dw), solve(w - dw)
                php = np.array([rp["e3empty"][0][0] - rp["o3up"][0][0], rp["e3full"][0][0] - rp["o3up"][0][0]])
                phm = np.array([rm["e3empty"][0][0] - rm["o3up"][0][0], rm["e3full"][0][0] - rm["o3up"][0][0]])
                J[:, c] = (php - phm) / (2 * hstep) - dw / hstep
            worst["de"] = max(worst["de"], np.abs(J).sum(axis=1).max() / (3 * P_sec9(nw)))
        print("  L=%d NMAX=%d: max ||Q psi||^2 / p(w) = %.3f ; / P(t) = %.3f ; max ||e(w)||/||w|| = %.5f (beta %.6f, sec.9 eps(T) %.4f);"
              " max ||e'|| / 3P(t) = %.3f ; min (sector gap - (D - 2||w||)) = %.3f" % (
                  L, nmax, worst["qp"], worst["qP"], worst["e"], 9 * lam ** 2 / (D * (D - 2 * T)), 3 * P_sec9(T),
                  worst["de"], worst["gap"]))


# ------------------------------------------------------------------ Part 2
def centroid_fit(m, F):
    l = [m[2 * i] ** 2 for i in range(3)]
    h = [m[2 * i + 1] ** 2 for i in range(3)]
    L_, M_, H_ = [(a + b) / 2 for a, b in zip(l, h)]
    x, y, z = [v * v for v in F]
    a = (H_ - L_) / (z - x)
    b = L_ - a * x
    return math.sqrt(a * y + b), math.sqrt(M_)


def matrix_repair(m, F):
    l = [m[2 * i] ** 2 for i in range(3)]
    h = [m[2 * i + 1] ** 2 for i in range(3)]
    L_, M_, H_ = [(a + b) / 2 for a, b in zip(l, h)]
    x, y, z = [v * v for v in F]
    c1 = (M_ + H_ - 2 * L_) / (y + z - 2 * x)
    c2 = (2 * H_ - M_ - L_) / (2 * z - x - y)
    a = min(c1, c2)
    b = (L_ + M_ + H_ - a * (x + y + z)) / 3
    u, v = l[1] - l[0], h[1] - h[0]
    cos2 = (4 * a * a * (y - x) ** 2 - u * u - v * v) / (2 * u * v)
    return a, math.sqrt(b), math.degrees(math.acos(cos2) / 2), (c2 <= c1)


def disp(m, F, r):
    return max(max(abs(m[2 * i] - r * F[i]), abs(m[2 * i + 1] - r * F[i])) for i in range(3))


def radius_opt(m, F):
    rho = max((m[2 * i + 1] * F[j] - m[2 * j] * F[i]) / (F[i] + F[j]) for i in range(3) for j in range(3))
    # independent: golden-section on the convex function r -> max displacement
    lo, hi = 0.5, 3.0
    for _ in range(200):
        a, b = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
        if disp(m, F, a) < disp(m, F, b):
            hi = b
        else:
            lo = a
    return rho, (lo + hi) / 2, disp(m, F, (lo + hi) / 2)


def pstar_interval(l, h, dl, dh, F, ra, rb):
    """exact range of u/(u+|c-rF|) over l in [l-dl,l+dl], h in [h-dh,h+dh], r in [ra,rb]"""
    # u = (h-l)/2, c = (h+l)/2 ; p increases with u and decreases with |c - rF|
    # minimum: smallest u? no: p = u/(u+d); for fixed (l,h) monotone in d; (l,h) enter through u and c.
    # Evaluate on the corners of (l,h) and the r-interval, plus interior zero of c - rF if it lies inside.
    vals = []
    for L_ in (l - dl, l + dl):
        for H_ in (h - dh, h + dh):
            u = (H_ - L_) / 2
            c = (H_ + L_) / 2
            ds = [abs(c - ra * F), abs(c - rb * F)]
            dmin = 0.0 if (c - ra * F) * (c - rb * F) <= 0 else min(ds)
            vals.append((u / (u + max(ds)), u / (u + dmin)))
    # p is monotone in each of l and h for fixed r (check numerically below); take hull
    return min(v[0] for v in vals), max(v[1] for v in vals)


def spread_bound(m, e, F, R=1000.0, N=20000):
    lp = lh(m)
    le = lh(e)
    left = max(0.0, max((lp[i][1] + le[i][1] - R) / F[i] for i in range(3)))
    right = min((lp[i][0] - le[i][0] + R) / F[i] for i in range(3))
    best = 9.0
    rs = np.linspace(left, right, N + 1)
    for a, b in zip(rs[:-1], rs[1:]):
        iv = [pstar_interval(lp[i][0], lp[i][1], le[i][0], le[i][1], F[i], a, b) for i in range(3)]
        best = min(best, max(x[0] for x in iv) - min(x[1] for x in iv))
    return left, right, best


def part2():
    print("== Part 2: arithmetic of sections 2, 3, 5-7, 9-11 ==")
    for nm, F in (("zero", F0), ("rotated", FR)):
        p17, d17 = centroid_fit(OLD, F)
        pn, dn = centroid_fit(NEW, F)
        print("  sec2 %-7s: prediction %.2f (2017) %.2f (updated); data %.2f / %.2f; miss %.2f / %.2f" % (
            nm, p17, pn, d17, dn, d17 - p17, dn - pn))
    misses = []
    for sg in itertools.product((-1, 1), repeat=6):
        m = tuple(v + s * e for v, s, e in zip(NEW, sg, ERR))
        p, d = centroid_fit(m, FR)
        misses.append(d - p)
    print("  sec2 rotated miss over the 64 error corners: %.2f to %.2f" % (min(misses), max(misses)))
    a, sb, ang, second = matrix_repair(NEW, FR)
    print("  sec2 matrix repair (updated, rotated): a = %.6f, sqrt b = %.2f, angle = %.3f deg, second bound attained: %s" % (
        a, sb, ang, second))
    a, sb, ang, second = matrix_repair(OLD, FR)
    print("        same with 2017 values: angle = %.3f deg" % ang)
    for nm, F in (("zero", F0), ("rotated", FR)):
        rho, ropt, dopt = radius_opt(NEW, F)
        print("  sec3 %-7s: radius at r=1 %.2f ; sharp radius formula %.2f ; direct minimization %.2f at r = %.6f" % (
            nm, disp(NEW, F, 1.0), rho, dopt, ropt))
    rho, ropt, _ = radius_opt(NEW, FR)
    print("  sec3 shifts at r=%.6f:" % ropt, ["%+.3f/%+.3f" % (l - ropt * f, h - ropt * f) for (l, h), f in zip(lh(NEW), FR)],
          " seed row 2: %.3f" % (ropt * FR[1]))
    # section 5-7 constants (exact rationals)
    lam, d0, t = Fr(2, 100), Fr(8, 10), Fr(2, 10)
    Dq = d0 - 6 * lam
    p = 3 * lam ** 2 / (Dq - 2 * t) ** 2
    beta = 9 * lam ** 2 / (Dq * (Dq - 2 * t))
    print("  sec5 p(T) = %.6f ; 3p = %.5f ; beta = %.6f ; sec6 2beta/(1-beta) = %.6f" % (p, 3 * p, beta, 2 * beta / (1 - beta)))
    print("  sec7 range T(1-beta)S = %.2f MeV ; cubic weight (1-2p)^2 = %.5f" % (float(t * (1 - beta)) * S, float((1 - 2 * p) ** 2)))
    # p* gradient bound: max one-norm of gradient times ||z|| over random points
    rng = np.random.default_rng(1)
    worst = 0
    for _ in range(20000):
        z = rng.normal(size=2)
        n = np.abs(z).max()
        eps = 1e-7
        f = lambda v: abs(v[1] - v[0]) / (2 * np.abs(v).max())
        gr = [(f(z + eps * np.eye(2)[c]) - f(z - eps * np.eye(2)[c])) / (2 * eps) for c in range(2)]
        worst = max(worst, (abs(gr[0]) + abs(gr[1])) * n)
    print("  sec6 sup ||grad p*||_1 * ||z||_inf over 20000 random points = %.4f (claim <= 1)" % worst)
    for nm, F in (("zero", F0), ("rotated", FR)):
        for tab, m, e in (("2017", OLD, (0,) * 6), ("updated", NEW, (0,) * 6), ("updated+box", NEW, ERR)):
            left, right, best = spread_bound(m, e, F, N=4000 if tab != "updated+box" else 20000)
            print("  sec6 %-7s %-11s: scales [%.5f, %.5f] at radius <= 1000; minimum spread %.5f" % (nm, tab, left, right, best))
    # ---------------- section 9
    Pt = lambda t: 0.02 ** 2 * (2 / 9 + 1 / (2 - t) ** 2) * (1 + 0.42 / (D - 2 * t)) ** 2
    print("  sec9 3P(t): t=0.20 %.5f, t=0.15 %.5f, t=0.05 %.5f" % (3 * Pt(0.2), 3 * Pt(0.15), 3 * Pt(0.05)))
    # ---------------- section 10: interval I from the bottom row at budget 520 with the box
    lB, hB = NEW[4], NEW[5]
    eB, eBc = ERR[4], ERR[5]
    rI = ((hB - eBc - 520) / FR[2], (lB + eB + 520) / FR[2])   # widest (outermost) possibility
    rIc = ((hB - 520) / FR[2], (lB + 520) / FR[2])
    print("  sec10 budget interval: central [%.5f, %.5f], widened by box [%.5f, %.5f] (paper I = [1.3708, 1.3817])" % (rIc + rI))
    # statistics on I with the box
    for i, nm in enumerate(("light", "charm", "bottom")):
        lo, hi = pstar_interval(NEW[2 * i], NEW[2 * i + 1], ERR[2 * i], ERR[2 * i + 1], FR[i], rI[0], rI[1])
        print("        p*_%s on I: [%.4f, %.4f]" % (nm, lo, hi))
    # q ratios and groupings, including branch swap and sign
    eps = {0: 3 * Pt(0.15), 1: 3 * Pt(0.05), 2: 3 * Pt(0.2)}

    def q_range(i, r, swap=False):
        vals = []
        for L_ in (NEW[2 * i] - ERR[2 * i], NEW[2 * i] + ERR[2 * i]):
            for H_ in (NEW[2 * i + 1] - ERR[2 * i + 1], NEW[2 * i + 1] + ERR[2 * i + 1]):
                y0, y2 = L_ - r * FR[i], H_ - r * FR[i]
                if swap:
                    y0, y2 = y2, y0
                if abs(y2) >= abs(y0):
                    q = y0 / y2
                    err = (1 + abs(q)) * eps[i]
                else:  # dominant coordinate first: compare reciprocal ratios
                    q = y0 / y2
                    err = abs(q) * (1 + 1 / abs(q)) * eps[i] * abs(q)  # |q| large: |g-q| <= (1+|q|)|q| eps (loose)
                vals.append((q - err, q + err))
        return min(v[0] for v in vals), max(v[1] for v in vals)

    def angle_range(i, r, swap=False):
        """direction angle of (y0, y2) mod pi over the box, widened by the response error asin(sqrt2 eps)"""
        angs = []
        for L_ in (NEW[2 * i] - ERR[2 * i], NEW[2 * i] + ERR[2 * i]):
            for H_ in (NEW[2 * i + 1] - ERR[2 * i + 1], NEW[2 * i + 1] + ERR[2 * i + 1]):
                y0, y2 = L_ - r * FR[i], H_ - r * FR[i]
                if swap:
                    y0, y2 = y2, y0
                angs.append(math.atan2(y2, y0) % math.pi)
        c0 = angs[0]  # unwrap around the first corner (directions are defined mod pi)
        angs = [c0 + ((a - c0 + math.pi / 2) % math.pi) - math.pi / 2 for a in angs]
        w = math.asin(math.sqrt(2) * eps[i])
        return min(angs) - w, max(angs) + w

    def overlap_modpi(a, b):
        for sh in (-math.pi, 0.0, math.pi):
            if a[0] <= b[1] + sh and b[0] + sh <= a[1]:
                return True
        return False

    rs = np.linspace(rI[0], rI[1], 4001)
    names = ("L", "C", "H")
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        res = {}
        for swap_j in (False, True):
            ok = [r for r in rs if overlap_modpi(angle_range(i, r), angle_range(j, r, swap_j))]
            res["swap" if swap_j else "same"] = ("r in [%.5f, %.5f]" % (min(ok), max(ok))) if ok else "never"
        print("  sec10 grouping %s+%s collinear (any signs) somewhere on I? same branch order: %s ; one row swapped: %s" % (
            names[i], names[j], res["same"], res["swap"]))

    def q_range(i, r):
        vals = []
        for L_ in (NEW[2 * i] - ERR[2 * i], NEW[2 * i] + ERR[2 * i]):
            for H_ in (NEW[2 * i + 1] - ERR[2 * i + 1], NEW[2 * i + 1] + ERR[2 * i + 1]):
                q = (L_ - r * FR[i]) / (H_ - r * FR[i])
                vals.append((q - (1 + abs(q)) * eps[i], q + (1 + abs(q)) * eps[i]))
        return min(v[0] for v in vals), max(v[1] for v in vals)

    for r in (1.3720, 1.3731):
        # q without the response error, box only
        bare = []
        for i in (0, 1):
            vs = [(L_ - r * FR[i]) / (H_ - r * FR[i]) for L_ in (NEW[2 * i] - ERR[2 * i], NEW[2 * i] + ERR[2 * i])
                  for H_ in (NEW[2 * i + 1] - ERR[2 * i + 1], NEW[2 * i + 1] + ERR[2 * i + 1])]
            bare.append((min(vs), max(vs)))
        print("  sec10 r=%.4f: q_C - q_L in [%.5f, %.5f] (box only); combined response error %.5f" % (
            r, bare[1][0] - bare[0][1], bare[1][1] - bare[0][0],
            (1 + max(abs(bare[0][0]), abs(bare[0][1]))) * eps[0] + (1 + max(abs(bare[1][0]), abs(bare[1][1]))) * eps[1]))
    # central crossing r and comparison with the bond value
    f = lambda r: (NEW[2] - r * FR[1]) / (NEW[3] - r * FR[1]) - (NEW[0] - r * FR[0]) / (NEW[1] - r * FR[0])
    a_, b_ = 1.3720, 1.3731
    for _ in range(100):
        mid = (a_ + b_) / 2
        if f(a_) * f(mid) <= 0:
            b_ = mid
        else:
            a_ = mid
    rc = (a_ + b_) / 2
    print("  sec10 bare-response crossing q_L = q_C at r = %.8f (bond: 1.37254239); radius there %.3f" % (rc, disp(NEW, FR, rc)))
    # section 11
    J_ = (1.3720, 1.3731)
    gLp, gCp = [], []
    for r in np.linspace(*rI, 201):
        for i, store in ((0, gLp), (1, gCp)):
            y0, y2 = NEW[2 * i] - r * FR[i], NEW[2 * i + 1] - r * FR[i]
            e_ = eps[i]
            U2lo, U2hi = (y2 - ERR[2 * i + 1]) / (1 + e_), (y2 + ERR[2 * i + 1]) / (1 - e_)
            qlo, qhi = q_range(i, r)
            for U2 in (U2lo, U2hi):
                for gq in (qlo, qhi):
                    xi = (1 + abs(gq)) * e_ / (1 - e_)
                    for sxi in (-1, 1):
                        store.append(FR[i] / U2 * (1 - gq + sxi * xi))
    print("  sec11 -g_L' in [%.4f, %.4f] (claim (0, 0.27)); -g_C' >= %.3f (claim > 11)" % (min(gLp), max(gLp), min(gCp)))
    hd = [NEW[5] + s * ERR[5] - r * FR[2] for r in J_ for s in (-1, 1)]
    print("  sec11 h_H - r F_H on J: [%.2f, %.2f] (claim 510 to 516)" % (min(hd), max(hd)))
    uL = [(NEW[1] - NEW[0] + s * (ERR[0] + ERR[1])) / 2 for s in (-1, 1)]
    uC = [(NEW[3] - NEW[2] + s * (ERR[2] + ERR[3])) / 2 for s in (-1, 1)]
    lo = uC[0] / (1 + eps[1]) / (uL[1] / (1 - eps[0]))
    hi = uC[1] / (1 - eps[1]) / (uL[0] / (1 + eps[0]))
    print("  sec11 |t_C/t_L| in [%.5f, %.5f] (claim 0.2770 to 0.2804); central splitting ratio %.5f; 1/sqrt(F) rule %.5f" % (
        lo, hi, (NEW[3] - NEW[2]) / (NEW[1] - NEW[0]), math.sqrt(FR[0] / FR[1])))
    print("        exponent k with (F_L/F_C)^k = central ratio: %.4f" % (
        math.log((NEW[3] - NEW[2]) / (NEW[1] - NEW[0])) / math.log(FR[0] / FR[1])))
    return rI, eps


# ------------------------------------------------------------------ Part 3
def part3(rI, eps):
    print("== Part 3: section 12 positivity and the odd calibration ==")
    bound = 2 * 0.004 * S * T
    print("  sec12 error bound 2(0.004)ST = %.3f MeV ; with exact 3P(T)=%.6f: %.3f MeV" % (bound, eps[2], 2 * eps[2] * S * T))
    uL = [(NEW[1] - NEW[0] + s * (ERR[0] + ERR[1])) / 2 for s in (-1, 1)]
    cL = [(NEW[1] + NEW[0] + s * (ERR[0] + ERR[1])) / 2 for s in (-1, 1)]
    rFL = [r * FR[0] for r in rI]
    Mminus_hi = max(rFL) - min(uL) + bound
    print("  sec12 lower light pole at (alpha,gamma)=(0,1): <= %.2f MeV on I (claim below -45)" % Mminus_hi)
    al = []
    for r in np.linspace(*rI, 101):
        for u in uL:
            for c in cL:
                for sb in (-bound, bound):
                    al.append((u - r * FR[0] + sb) / (c - r * FR[0]))
    print("  sec12 zero crossing at gamma=1: alpha in [%.4f, %.4f] (claim 0.239 to 0.289)" % (min(al), max(al)))
    # common-shift-first margins and Koide at the (1,0) corner
    path_min = min(min(r * FR[0] for r in rI), NEW[0] - ERR[0]) - bound
    print("  sec12 common shift first: smallest scalar along the path >= %.1f MeV (claim margin > 120)" % path_min)
    cs = [(NEW[2 * i] + NEW[2 * i + 1]) / 2 for i in range(3)]
    for sg in itertools.product((-1, 1), repeat=3):
        if sg[2] < 0:
            continue
        print("        Koide at the centroid corner, signs %s: %.4f" % (sg, koide(*cs, signs=sg)), end="")
        # range with the response bound
        vals = [koide(cs[0] + a, cs[1] + b, cs[2] + c, signs=sg) for a in (-bound, bound) for b in (-bound, bound) for c in (-bound, bound)]
        print("  (with +-%.2f MeV: %.4f to %.4f)" % (bound, min(vals), max(vals)))
    rstar = (max(uL) + bound) / FR[0]
    print("  sec12 the full-splitting-first light pole stays positive iff r F_L > u_L (+bound): r > %.4f (central %.4f)" % (
        rstar, (NEW[1] - NEW[0]) / 2 / FR[0]))
    print("        radius needed for such r: %.1f MeV at r = %.4f (bottom row alone %.1f)" % (
        disp(NEW, FR, (NEW[1] - NEW[0]) / 2 / FR[0]), (NEW[1] - NEW[0]) / 2 / FR[0],
        max(abs(NEW[4] - (NEW[1] - NEW[0]) / 2 / FR[0] * FR[2]), abs(NEW[5] - (NEW[1] - NEW[0]) / 2 / FR[0] * FR[2]))))
    # simultaneous switching alpha=gamma=s
    worst = min(FR[0] * r + s * ((NEW[0]) - FR[0] * r) for r in rI for s in np.linspace(0, 1, 101)) - bound
    print("  sec12 simultaneous switching alpha=gamma: smallest light pole >= %.1f MeV" % worst)


# ------------------------------------------------------------------ Part 4
def part4(eps):
    print("== Part 4: constants imported into sections 13-14 ==")
    J_ = (1.3720, 1.3731)
    for i, nm, claim in ((0, "U_L", 369), (1, "U_C", 105)):
        y2 = max(NEW[2 * i + 1] + ERR[2 * i + 1] - r * FR[i] for r in J_)
        print("  ||%s|| <= ||y||/(1-eps) = %.2f MeV (claim < %d); eps = %.5f" % (nm, y2 / (1 - eps[i]), claim, eps[i]))
    UL, UC = 369, 105
    dL, dC = 5 * eps[0] * UL / 3, 5 * eps[1] * UC / 3
    pion = min(NEW[0] - ERR[0] - r * FR[0] for r in J_) - dL
    kaon = min(NEW[1] - ERR[1] - r * FR[0] for r in J_) - dL
    ch = [NEW[2 + k] + s * ERR[2 + k] - r * FR[1] for k in (0, 1) for s in (-1, 1) for r in J_]
    print("  derivative windows: pion > %.2f (claim 11), kaon > %.2f (claim 364), charm in [%.2f, %.2f] (claim 2 to 104)" % (
        pion, kaon, min(ch) - dC, max(ch) + dC))
    print("  x=0 offsets eps||U||/3: light %.3f MeV, charm %.3f MeV" % (eps[0] * UL / 3, eps[1] * UC / 3))
    print("  even-state derivative error 2P = 2eps/3 and inversion error eps give 5eps/3: %.5f / %.5f" % (
        5 * eps[0] / 3, 5 * eps[1] / 3))


if __name__ == "__main__":
    if "--no-model" not in sys.argv:
        part1()
    rI, eps = part2()
    part3(rI, eps)
    part4(eps)
