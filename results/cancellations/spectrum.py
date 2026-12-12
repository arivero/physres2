#!/usr/bin/env python3
"""Charged pole data, soft matrices and forced flavour weights. Energies in GeV."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import math
import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "charged.tsv"
NAMES = {11: "e", 13: "mu", 15: "tau", 211: "pi", 321: "K", 411: "D",
         431: "Ds", 521: "B", 541: "Bc"}
HEADER = "id name mass mass_plus mass_minus width width_plus width_minus".replace(" ", "\t")


def extract(table):
    """Select nine single-ID entries from the PDG MC mass-width table."""
    rows = {}
    for ln in table.read_text().splitlines():
        if ln.startswith("*") or not ln[:32].strip().isdigit():
            continue
        pid = int(ln[:32])
        if pid in NAMES:
            assert pid not in rows
            fields = ln[32:106].split()
            assert len(fields) == 6
            rows[pid] = "\t".join([str(pid), NAMES[pid], *fields])
    return ("\n".join([HEADER, *(rows[n] for n in NAMES)]) + "\n").encode()


def charged():
    table = np.genfromtxt(DATA, delimiter="\t", names=True, dtype=None, encoding="ascii")
    assert list(table["id"]) == list(NAMES)
    assert list(table["name"]) == list(NAMES.values())
    return table


def six(x, d):
    """Optimal non-universal diagonal correction with free off-diagonal block."""
    n = len(d)
    assert len(x) == 2*n
    order = np.argsort((x[:n] + x[n:][::-1]) / 2)
    lo, hi = x[:n][order], x[n:][::-1][order]
    shifts = (lo + hi) / 2 - d
    lower = ((hi+lo).max()/2 - (hi+lo).min()/2 - d[-1]+d[0])/2
    delta = (shifts.max()+shifts.min())/2
    assert np.isclose(np.max(np.abs(shifts-delta)), lower)
    g = np.diag(d + shifts)
    b = np.diag((hi-lo)/2)
    assert np.allclose(np.linalg.eigvalsh(np.block([[g, b], [b, g]])), x)
    return delta, lower, shifts


def four(x, d):
    """Return all allowed mu weights for D = diag(a,b) with free complex B."""
    delta = x.mean()-d.mean()
    a, b = d+delta
    gap = b-a
    # z-a,z-b factors in the characteristic polynomial
    r = ((x**2).sum()-2*(a*a+b*b))/2
    s = ((x**3).sum()-2*(a**3+b**3))/6
    l1 = (b*r-s)/gap
    l2 = r-l1
    k = np.prod(x-a)+l1*gap**2
    # The reflected Ds eigenvector in the K,D gap bounds its mu content.
    y = 2*b-x[3]
    assert x[1] < y < x[2] and 2*gap+x[1]+x[2]-2*y > 0
    p_min = (y-x[1])*(x[2]-y)/(2*gap*(2*gap+x[1]+x[2]-2*y))
    dp = np.array([np.prod(t-np.delete(x, i)) for i, t in enumerate(x)])
    offset = 2*(x-a)*((x-b)**2-l2)
    cmin = (p_min*dp[3]-offset[3])/gap
    cmax = 2*min(l1, l2)
    assert 0 < cmin < cmax
    # Given r_i=|B_ii|^2, take opposite real off-diagonal signs.
    # The required |B_12 B_21| = sqrt(K') - sqrt(r1 r2) lies in [0,C/2].
    # Lower bound by endpoints (K'-r1*r2 concave). Upper bound by comparing
    # a tangent to sqrt(K')-C/2 with a chord of the concave geometric mean.
    def det(c):
        return k-c*gap**2/2

    def diag(c):
        return (l1-c/2)*(l2-c/2)

    assert all(det(c) > diag(c) for c in (cmin, cmax))
    assert np.isclose(math.sqrt(det(cmin))-cmin/2, math.sqrt(diag(cmin)))
    tangent = -gap**2/(4*math.sqrt(det(cmin)))-1/2
    chord = -math.sqrt(diag(cmin))/(cmax-cmin)
    assert tangent < chord

    def realize(c):
        r1, r2 = np.maximum(0., [l1-c/2, l2-c/2])
        prod = math.sqrt(k-gap**2*c/2)-math.sqrt(r1*r2)
        assert 0 <= prod <= c/2+1e-10
        w = math.sqrt(c/2+math.sqrt(max(0., c*c/4-prod**2)))
        B = np.array([[math.sqrt(r1), w], [-prod/w, math.sqrt(r2)]])
        D = np.diag([a,b])
        H = np.block([[D,B],[B.T,D]])
        ew, U = np.linalg.eigh(H)
        p = (offset+gap*c)/dp
        assert np.allclose(ew, x, atol=1e-11, rtol=0.)
        assert np.allclose(p, np.sum(U[[0,2]]**2, axis=0), atol=1e-10, rtol=0.)
        assert np.isclose(p.sum(), 2.) and np.isclose(p@x, 2*a)
        return p, B
    return dict(delta=delta, a=a, b=b, l1=l1, l2=l2, k=k, cmin=cmin,
                cmax=cmax, p_min=p_min, realize=realize)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="verify against PDG mass_width_2026.txt")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.source:
        assert extract(args.source) == DATA.read_bytes()
    print("charged.tsv sha256", sha256(DATA.read_bytes()).hexdigest())
    t = charged()
    m = t["mass"]
    x, d = m[3:]**2, m[:3]**2
    print("all six: trace shift, supertrace", x.mean()-d.mean(), 2*x.sum()-4*d.sum())
    print("optimal central shift, radius, shifts", *six(x,d))
    f = four(x[:4],d[1:])
    for key in f:
        if key != "realize":
            print(key, f[key])
    for c in (f["cmin"],f["cmax"]):
        p,B = f["realize"](c)
        print("mu weights", p, "B", B, sep="\n")
    print("diagonal shifts for separated rows", x[:4].reshape(2,2).mean(axis=1)-d[1:])
    if args.check:
        from itertools import product
        for c in np.linspace(f["cmin"], f["cmax"], 101):
            f["realize"](c)
        corners = []
        for flags in product(("mass_minus","mass_plus"), repeat=6):
            w = np.array([t[i]["mass"]+t[i][flag] for i,flag in enumerate(flags,1)])
            z = four(w[2:]**2, w[:2]**2)
            corners.append(z["p_min"])
        print("Ds lower weight at 64 input corners", min(corners), max(corners))
        assert np.isclose(f["p_min"], 0.04774267575584, atol=1e-13)
        print("PASS")


if __name__ == "__main__":
    main()
