"""Width budgets for two massless goldstini, following test.md.

Python 3 standard library. Positive and negative helicities refer to the
negative muon in the pion rest frame. This tests central-value transfers,
not branching-fraction likelihoods or detector acceptance.
"""
import argparse
from itertools import combinations
from math import pi, sqrt

HBAR = 6.582119569e-25
# PDG 2026 summary tables. Use GeV and seconds.
MASSES = {"e": 0.00051099895069, "mu": 0.1056583755, "tau": 1.77693,
          "pi": 0.13957039, "K": 0.493677, "D": 1.86966,
          "Ds": 1.96835, "B": 5.27941, "Bc": 6.27447}
LIFETIME = {"pi": 2.6033e-8, "K": 1.2380e-8, "D": 1.033e-12,
            "Ds": 0.5012e-12, "B": 1.637e-12, "Bc": 0.510e-12,
            "tau": 290.3e-15}
# Each list is ordered e, mu, tau. A star in the printed table marks
# published 90% upper limits. Others are measured central values, except
# Bc where only the total width is used. K-tau is the crossed tau decay.
CHANNEL = {"K": [1.582e-5, .6356, .00697],
           "D": [9.7e-7, 4.02e-4, 9.9e-4],
           "Ds": [8.3e-5, 5.37e-3, .0539],
           "B": [9.8e-7, 8.6e-7, 1.12e-4],
           "Bc": [1., 1., 1.]}
LIMIT = {("D", "e"), ("Ds", "e"), ("B", "e"), ("B", "mu")}
LEPTONS = ("e", "mu", "tau")
PION_WIDTH = .9998770 * HBAR/LIFETIME["pi"]
PION_DELTA = MASSES["pi"]**2-MASSES["mu"]**2


def unit_width(H, l):
    a, b = MASSES[H], MASSES[l]
    hi, lo = max(a, b), min(a, b)
    return hi*(1-(lo/hi)**2)**2 / ((16 if a>b else 32)*pi)


def transfer(H, l, power=2):
    """Output branching fraction = A f_minus + B f_plus."""
    M, m = MASSES[H], MASSES[l]
    parent = H if M > m else l
    r = unit_width(H, l)/unit_width("pi", "mu") * PION_WIDTH*LIFETIME[parent]/HBAR
    return (r*((M*M-m*m)/PION_DELTA)**2, r*(m/MASSES["mu"])**(2*power))


def cases():
    for mu2 in CHANNEL:
        for tau in combinations([h for h in CHANNEL if h!=mu2], 2):
            yield {h: ("mu" if h==mu2 else "tau" if h in tau else "e")
                   for h in CHANNEL}


def label(case):
    return "/".join("+".join(h for h in CHANNEL if case[h]==l)
                    for l in ("mu", "tau", "e"))


def budgets(case, power, channel):
    # The pion itself has the additional budget f_minus+f_plus <= 1.
    rows = [(1., 1., "pi-mu")]
    for h, l in case.items():
        a, b = transfer(h, l, power)
        z = CHANNEL[h][LEPTONS.index(l)] if channel else 1.
        rows.append((a/z, b/z, h+"-"+l))
    return rows


def intercepts(case, power=2, channel=False):
    rows = budgets(case, power, channel)
    return tuple(min((1/r[i], r[2]) for r in rows) for i in range(2))


def scales(minus, plus):
    return (PION_DELTA**2*unit_width("pi", "mu")/(minus*PION_WIDTH))**.25, \
        sqrt(plus*PION_WIDTH/unit_width("pi", "mu"))


def sample(case, minus, plus, power=2):
    print("sample", label(case), "f-, f+, sqrt(F), g_mu", minus, plus, *scales(minus, plus))
    print("P(pi) = %.12g" % ((plus-minus)/(plus+minus)))
    for H, l in case.items():
        a, b = transfer(H, l, power)
        print("%s-%s true %.8g other %.8g total %.8g" %
              (H, l, a*minus, b*plus, a*minus+b*plus))
    return max(a*minus+b*plus for a, b, _ in budgets(case, power, True))


def printrow(case, power):
    print("%-15s" % label(case), end=" ")
    for use_channel in (False, True):
        for cap, pivot in intercepts(case, power, use_channel):
            print("%10.5g %-7s" % (cap, pivot), end=" ")
    print()


def print_inputs():
    print("Channel     true A        other B     constant B      budget")
    for h in CHANNEL:
        for i, l in enumerate(LEPTONS):
            a, b = transfer(h, l)
            print("%-8s %12.6g %12.6g %12.6g %11.6g%s" %
                  (h+"-"+l, a, b, transfer(h, l, 0)[1],
                   CHANNEL[h][i], "*" if (h,l) in LIMIT else ""))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="print all 30 cases for each power")
    args = parser.parse_args()
    print_inputs()
    all_cases = list(cases())
    assert len(set(map(label, all_cases))) == 30
    historical, = [c for c in all_cases if label(c)=="K/D+Ds/B+Bc"]
    ds = [c for c in all_cases if c["Ds"]=="mu"]
    assert len(ds)==6
    for power in (2, 0):
        print("power", power, "other mu/tau/e, lifetimes f-, f+, channels f-, f+")
        for c in (all_cases if args.all else [historical]+ds):
            printrow(c, power)
        for group, groupname in ((all_cases,"all"), (ds,"Ds")):
            for channel in (False, True):
                for i, name in enumerate(("f-", "f+")):
                    caps = [(intercepts(c, power, channel)[i], label(c)) for c in group]
                    best = max(cap for (cap, _), _ in caps)
                    winners = [lab for (cap, _), lab in caps if cap==best]
                    print(groupname, "channels" if channel else "total", name,
                          "%.10g" % best, "ties", len(winners), winners[0])
    print("Pion reference sqrt(F), g:", *scales(1,1))
    print("Single- and two-sector transfer to Ds:", transfer("Ds", "mu"))
    requested, = [c for c in ds if label(c)=="Ds/K+D/B+Bc"]
    usage = sample(requested, 1e-14, 1e-5)
    assert usage < 1
    print("Largest budget fraction", usage)


if __name__ == "__main__":
    main()
