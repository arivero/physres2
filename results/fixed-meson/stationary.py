"""Plot the finite stationary branch using w1 as a continuation coordinate."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from finite_source import mp, q, p, shape, residual, point, spectrum, koide, critical


def branch(w, t):
    a, b, _ = shape
    eps0 = 2*a**q("1.5")*p*(1-w)*mp.sqrt(w)/(mp.sqrt(t*b)*(1+b))
    fun = lambda v, z, s: residual((w, v, z), t, s, shape)
    v, z, eps = mp.findroot(fun, (1, 1, eps0), tol=q("1e-49"))
    a = point((w, v, z), t, eps, shape)
    spec = spectrum(a)
    kf = koide(a["m"])
    kg = koide([abs(h) for h in a["G"]]) if eps else q(2)/3
    return [100*float(eps), float(w), float(min(spec["real"])),
            1000*float(kf-q(2)/3), 1000*float(kg-q(2)/3)]


def plot():
    t = q("1e-8")
    fold, eps_c, _ = critical(t)
    low = np.linspace(.19, float(fold[0]), 40, endpoint=False)
    high = np.linspace(float(fold[0]), 1.33, 161)[1:]
    points = np.array([branch(q(float(u)), t) for u in np.r_[low, high]])
    x, w, curvature, kf, kg = points.T
    assert np.all(curvature[:len(low)]<0) and np.all(curvature[len(low):]>0)
    ink, sea, rust = "#17374D", "#056977", "#A64720"
    plt.rcParams.update({"font.family":"Lato", "font.size":10.2,
                         "text.color":ink, "axes.labelcolor":ink, "axes.edgecolor":ink,
                         "xtick.color":ink, "ytick.color":ink})
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.18), layout="constrained")
    a, b = axes
    for ax in axes:
        ax.tick_params(length=2.8)
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_xlim(-1.45, 1.60)
        ax.axvline(100*float(eps_c), color="#C6A273", linestyle=":", lw=1.2)
        ax.axvline(0, color="#B5C9D2", lw=.85)
        ax.set_xlabel(r"Nominal splitting   $100\epsilon$")
        ax.set_xticks([-1, -.5, 0, .5, 1, 1.5])
    pos = curvature > 0
    a.plot(x[pos], w[pos], lw=2.4, color=sea)
    a.plot(x[~pos], w[~pos], lw=2, color=rust, linestyle="--")
    a.scatter([100*float(eps_c)], [float(fold[0])], c=ink, s=22, zorder=3)
    a.set_title("Light vacuum coordinate", loc="left", weight="bold", color=ink, pad=10)
    a.set_ylabel(r"$w_1=P h_1/d_1$ in strong-scale units")
    a.text(-1.29, .75, "Local minimum", color=sea)
    a.annotate("Neutral mode\nreaches zero", (100*float(eps_c), float(fold[0])),
               (.03, .44), ha="center", color=ink, fontsize=9.4,
               arrowprops=dict(arrowstyle="->", color=ink, lw=.8, shrinkB=4))
    a.text(.03, .18, "Saddle", color=rust, fontsize=9.4)
    a.set_ylim(.11,1.43)
    b.axhline(0, lw=.85, color="#B5C9D2")
    b.set_title("Koide on the stable branch", loc="left", weight="bold", color=ink, pad=10)
    b.set_ylabel(r"$1000\,(K-2/3)$")
    b.plot(x[pos], kf[pos], lw=2.4, color=sea)
    b.plot(x[pos], kg[pos], lw=2.4, color=rust)
    b.text(-.58, 4.12, "Fermion masses", color=sea)
    b.text(-1.25, -5.2, "Squared-mass gaps\nover twice the mass", color=rust)
    dest = Path(__file__).parent
    fig.savefig(dest/"stationary.png", dpi=245)
    print("Stationary points:",len(x),"critical epsilon",float(eps_c))


if __name__ == "__main__":
    plot()
