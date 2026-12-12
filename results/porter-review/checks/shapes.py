"""Shape comparisons for the forum review. No external data or packages."""
from math import acos, atan2, cos, exp, log, pi, sqrt
from statistics import mean

# Table 1, Andriolo et al. Illustrative comparison, mixed mass conventions.
Q = [2.3, 4.8, 95., 1275., 4180., 173210.]
L = [0.511, 106., 1777.]
# The historical direct and inverse examples in results/dual_koide.md
D = [4.67, 93.4, 4180.]
E = [0.511, 105.658, 1776.86]


def bisect(f, a, b):
    assert f(a)*f(b) <= 0
    for _ in range(90):
        m = (a+b)/2
        if f(m)*f(a) > 0:
            a = m
        else:
            b = m
    return (a+b)/2


def koide(m):
    return sum(m)/sum(map(sqrt, m))**2


def shape(m):
    a, b, c = sorted(map(sqrt, m))
    radius = sqrt((3*koide(m)-1)/2)
    angle = atan2(sqrt(3)*(b-a), 2*c-b-a)
    return koide(m), radius, angle


def triple(angle):
    return [(1+sqrt(2)*cos(angle+2*j*pi/3))**2 for j in range(3)]


def score(m, k):
    return len(m)*(1/k + mean(map(log, m)) -
                   sum(t**k*log(t) for t in m)/sum(t**k for t in m))


def fit(*samples):
    k = bisect(lambda k: sum(score(m, k) for m in samples), .01, 12)
    return k, [mean(t**k for t in m)**(1/k) for m in samples]


def profile(m, k):
    return len(m)*(log(k) - log(mean(t**k for t in m)) +
                   (k-1)*mean(map(log, m))-1)


def modular(t):
    return [t**3/sqrt(2), t, 1.]


if __name__ == "__main__":
    for m in (Q, L, triple(2/9), triple(2/3)):
        print("Weibull shape, scale", fit(m))
        assert abs(fit(m)[0]-fit([3*t for t in m])[0]) < 1e-12
    joint, scales = fit(Q, L)
    print("common shape with two scales", joint, scales)
    print("twice log likelihood difference",
          2*sum(profile(m, fit(m)[0]) - profile(m, joint) for m in (Q, L)))
    for m in (E, D, [1/t for t in D]):
        print("Koide, off-diagonal fraction, angle", shape(m))
    delta = acos(10/(9*sqrt(2)))/3
    print("delta for kappa=1/486", delta, "difference from 2/9", delta-2/9)
    for t in (0., delta, 2/9, pi/12, 2/3):
        x = [1+sqrt(2)*cos(t+2*j*pi/3) for j in range(3)]
        assert abs(x[0]*x[1]*x[2]/27 - (sqrt(2)*cos(3*t)-1)/54) < 1e-14
    r = E[1]/E[2]
    print("modular at the pole mu/tau ratio", koide(modular(r)),
          "electron in MeV", modular(r)[0]*E[2])
    s = bisect(lambda t: koide(modular(t))-2/3, 0, 1)
    print("modular Koide intersection", s, "epsilon", sqrt(s/2),
          "electron and muon in MeV at fixed tau", [t*E[2] for t in modular(s)[:2]])
    print("Feruglio Eq. 62", sqrt((3*sum(t*t for t in E)/sum(E)**2-1)/2),
          "target", 11/12)
