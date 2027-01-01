"""Canonical CW plus a trial metric wall, fixed-slice illustration only.

Use the same -2 per Weyl as pseudomodulus_cw.py. Historical figures with
these filenames have other generators as well. This one writes only to tmp/.
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def fermion_masses(t):
    """Fermion masses in units of m. Returns (m_plus, m_minus)."""
    sq = np.sqrt(t**2 + 1.0)
    return (sq + t, sq - t)

def boson_masses_sq(t, y):
    """
    Boson mass-squared eigenvalues in units of m^2.
    Returns sorted array of 4 values from phi/phi_tilde sector.
    """
    # Re-sector: trace = 4t^2+2+2y, det = 1+2y
    tr_R = 4*t**2 + 2 + 2*y
    det_R = 1.0 + 2*y
    disc_R = tr_R**2 - 4*det_R
    sqrt_R = np.sqrt(max(disc_R, 0))
    eig_R = [(tr_R + sqrt_R)/2.0, (tr_R - sqrt_R)/2.0]

    # Im-sector: trace = 4t^2+2-2y, det = 1-2y
    tr_I = 4*t**2 + 2 - 2*y
    det_I = 1.0 - 2*y
    disc_I = tr_I**2 - 4*det_I
    sqrt_I = np.sqrt(max(disc_I, 0))
    eig_I = [(tr_I + sqrt_I)/2.0, (tr_I - sqrt_I)/2.0]

    return np.sort(eig_R + eig_I)

def cw_potential_dimless(t, y):
    """
    CW potential in units of m^4/(64 pi^2).
    V_CW = sum_bosons m_b^4 (ln m_b^2 - 3/2) - 2*sum_fermions m_f^4 (ln m_f^2 - 3/2)
    Renormalization scale mu_R = m.
    """
    bsq = boson_masses_sq(t, y)
    mf_p, mf_m = fermion_masses(t)

    V = 0.0
    for msq in bsq:
        if abs(msq) > 1e-30:
            V += msq**2 * (np.log(abs(msq)) - 1.5)

    for mf in [mf_p, mf_m]:
        if mf > 1e-15:
            mfsq = mf**2
            V -= 2*mfsq**2 * (np.log(mfsq) - 1.5)

    return V


# ============================================================================


def main():
    pole = np.sqrt(3.)
    t = np.linspace(0, .985*pole, 601)
    out = Path(__file__).resolve().parents[1] / "tmp" / "figures" / Path(__file__).stem
    out.mkdir(parents=True,exist_ok=True)
    for name,yvals in [("physics",[.05,.1,.25,.49]),("comparison",[.1])]:
        fig,axes=plt.subplots(1,2,figsize=(9,3.8),layout="constrained")
        for y in yvals:
            base = cw_potential_dimless(0., y)
            loop = np.array([cw_potential_dimless(x,y)-base for x in t])/(64*np.pi**2)
            wall = y*y*t*t/(3-t*t)
            assert np.min(np.diff(loop))>0
            axes[0].plot(t,loop/y**2,label=f"y={y}")
            axes[1].plot(t,(wall+loop)/y**2,label=f"y={y}")
            print(f"y={y}, minimum at t=0, CW rise at sqrt(3) in m^4/(64 pi^2):",
                  cw_potential_dimless(pole,y)-base)
        axes[0].set_title("Canonical one-loop rise")
        axes[1].set_title("With additive metric wall, g=1")
        axes[1].set_yscale("symlog",linthresh=.01)
        for ax in axes:
            ax.set_xlabel("t = gv / m")
            ax.set_ylabel(r"$[V(t)-V(0)]/f^2$")
            ax.legend()
            ax.axvline(pole,lw=1,color=".6",ls=":")
        fig.savefig(out / f"kahler_pole_potential_{name}.png",dpi=150)
        plt.close(fig)


if __name__ == "__main__":
    main()
