"""Plot the necessary conditions. Invoke with python3 charm.py --plot."""
from pathlib import Path


def draw(c, s, a, b, pairs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.colors import ListedColormap

    ink, sea, clay = "#17374D", "#056977", "#944022"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "text.color": ink, "axes.labelcolor": ink,
                         "axes.edgecolor": "#a7bdc1", "xtick.color": ink,
                         "ytick.color": ink})
    fig, ax = plt.subplots(figsize=(7.85, 4.1))
    u, v = np.meshgrid(*(np.linspace(0., 1., 601) for _ in range(2)))
    d, ds = c*u, s*v
    p, q = (b-s*ds)/c, (b-c*d)/s

    def norm(x, y):
        return x*x+y*y+(a-x-y)**2

    defect = b - np.maximum.reduce([norm(d, ds), norm(p, ds), norm(d, q)])
    zone = np.where(c*d+s*ds > b, 2, np.where(defect > 0, 1, 0))
    colour = ListedColormap(["#e0f2ed", "#fae7da", "#e5eaef"])
    ax.pcolormesh(u, v, zone, cmap=colour, shading="nearest", rasterized=True)
    ax.contour(u, v, np.where(c*d+s*ds > b, np.nan, defect), [0], colors=[clay], linewidths=1.5)
    ax.contour(u, v, c*d+s*ds, [b], colors=[ink], linewidths=1.3)
    ax.plot([0, .35638168, .35638168], [.35638168, .35638168, 0],
            ls="--", color=ink, linewidth=1)
    ax.plot(.35638168, .35638168, "o", markersize=5, color=clay)
    ax.annotate("0.3564", (.35638168, .35638168), (.385, .305), fontsize=10, color=clay)
    ax.text(.038, .74, "No exclusion\nfrom these\nmoments", color=sea, weight="bold")
    ax.text(.58, .415, "Needs mixing\nor curvature", color=clay, weight="bold")
    ax.text(.825, .923, "Linear sums\nalready fail", va="top", ha="center", weight="bold", color=ink)
    ax.plot(*pairs, "o-", color=ink, lw=1.3, markersize=5)
    ax.annotate("Valence-only slopes", (.596, .582), (.515, .707),
                arrowprops=dict(arrowstyle="-", color=ink), ha="center", fontsize=10)
    ax.set(xlim=(0., 1.), ylim=(0., 1.), xlabel=r"Lower bound on $\partial\log M_D\,/\,\partial\log v$",
           ylabel=r"Lower bound on $\partial\log M_{D_s}\,/\,\partial\log v$")
    fig.tight_layout()
    fig.savefig(Path(__file__).with_name("charm.png"), dpi=215, bbox_inches="tight", pad_inches=.08)
