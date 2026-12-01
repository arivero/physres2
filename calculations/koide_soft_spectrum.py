#!/usr/bin/env python3
"""Real soft spectrum and one-loop tan(beta)-enhanced Koide matching at 3 TeV."""
from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.optimize import brentq, least_squares

from inverse_koide_threshold import DOWN, LOOP, MATCH, load_smdr, pion_target


def loop_j(r):
    """M² I(M²,M²,r M²). Positive integral, J(1)=1/2, J'(1)=-1/6."""
    h = r - 1
    if abs(h) < 1e-4:
        return 0.5 - h/6 + h**2/12 - h**3/20
    return ((1+h)*np.log1p(h)-h) / h**2


def measured_top_row():
    """Top row rephased real-positive, using AHS Table 2 SM angles at 3 TeV."""
    a12, a23, a13 = 0.22705, 0.04307, 0.00380
    phase = np.exp(1j*1.139)
    s12, s23, s13 = np.sin([a12, a23, a13])
    c12, c23, c13 = np.cos([a12, a23, a13])
    return np.abs([s12*s23-c12*c23*s13*phase,
                   -c12*s23-s12*c23*s13*phase, c23*c13])


@dataclass
class Spectrum:
    masses: np.ndarray       # Singular values divided by cos(beta) y_b^+
    left: np.ndarray         # Physical left eigenbasis in tree-level down basis
    right: np.ndarray
    matching: np.ndarray     # I + tan(beta) E in left-handed convention
    gauge: np.ndarray        # Diagonal tan(beta)-enhanced gauge contribution
    top: float               # Coefficient of bare top projector
    bare_v: np.ndarray


def diagonalize(params, sm, tanb, electroweak):
    # All of Q,U,d_R,b_R,mu,M1,M2,M3 have the common mass M.
    # Only the s_R soft mass and At are adjusted to the two shape constraints.
    log_r, at_over_m, vd, vs = params
    v = np.array([vd, vs, np.sqrt(1-vd*vd-vs*vs)])
    gp, g, g3 = sm[:3]
    yt = sm[5]*np.hypot(1, tanb)/tanb
    j = np.array([0.5, loop_j(np.exp(log_r)), 0.5])
    gauge = 8/3*g3**2*j
    if electroweak:
        gauge -= gp**2*(4/9*j + 1/12) + 3/4*g**2
    gauge *= tanb / LOOP
    top = tanb/LOOP * yt**2*at_over_m/2
    matching = np.diag(1 + gauge) + top*np.outer(v, v)
    sd, bs = pion_target()
    mass_matrix = matching @ np.diag([1/(sd*bs), 1/bs, 1])
    left, values, right_h = np.linalg.svd(mass_matrix)
    # SVD sorts heaviest first. Fix the unconstrained simultaneous column signs.
    left, right = left[:, ::-1], right_h.T[:, ::-1]
    signs = np.sign(np.diag(left))
    return Spectrum(values[::-1], left*signs, right*signs, matching, gauge, top, v)


def fit(sm, tanb=10, electroweak=True):
    low = sm[DOWN]
    vlow = measured_top_row()

    def residual(params):
        model = diagonalize(params, sm, tanb, electroweak)
        return np.r_[np.diff(np.log(model.masses/low)),
                     (model.left.T@model.bare_v)[:2] / vlow[:2] - 1]

    lower = [np.log(0.1), -5, 0.001, 0.01]
    upper = [np.log(3), 5, 0.03, 0.09]
    ans = least_squares(residual, [np.log(0.75), -0.75, *vlow[:2]],
                        bounds=(lower, upper), gtol=1e-14, xtol=1e-14, ftol=1e-14)
    if not ans.success or np.max(np.abs(ans.fun)) > 1e-11:
        raise RuntimeError(f"Spectrum fit failed: {ans.message}, residuals {ans.fun}")
    # Profiled derivative of the two log mass ratios while keeping CKM fixed.
    jac = ans.jac
    profiled = jac[:2,:2] - jac[:2,2:] @ np.linalg.solve(jac[2:,2:], jac[2:,:2])
    return ans.x, diagonalize(ans.x, sm, tanb, electroweak), profiled


def report(sm, electroweak):
    tanb = 10
    params, model, jac = fit(sm, tanb, electroweak)
    r = np.exp(params[0])
    sd, bs = pion_target()
    shape = np.array([1/(sd*bs), 1/bs, 1])
    etas = model.masses/shape - 1
    low = sm[DOWN]
    fitted_upper = low / (1 + etas) * np.hypot(1, tanb)
    ident = np.eye(3)
    # Coupling i_L j_R is kappa_ij m_j/v, v=246 GeV.
    kappa = (tanb+1/tanb) * model.left.T @ np.linalg.solve(model.matching, model.left) - ident/tanb
    # In the down mass eigenbasis the right-handed soft matrix acquires insertions.
    m2 = model.right.T @ np.diag([1, r, 1]) @ model.right
    delta = m2/np.sqrt(np.outer(np.diag(m2), np.diag(m2))) - ident
    vlow = measured_top_row()
    print(f"EW gauginos={electroweak}  msR={MATCH*np.sqrt(r):.5f} GeV  "
          f"At={MATCH*params[1]:.5f} GeV, r={r:.8f}")
    print("gauge eta =", model.gauge, "top coefficient =", model.top)
    print("etas from singular values =", etas, "matched Yukawas =", fitted_upper)
    print("bare and physical |Vti| =", model.bare_v, model.left.T@model.bare_v)
    print("kappa diagonal =", np.diag(kappa), "off diagonal ds,db,sb =", kappa[np.triu_indices(3, 1)])
    print("induced RR delta(ds,db,sb) =", delta[np.triu_indices(3, 1)])
    alpha_s = sm[2]**2 / (4*np.pi)
    # Triangle bound on the Majorana-mass and momentum numerators, Gabbiani Eq. 4.
    c_rr = (alpha_s**2/(216*MATCH**2) * (24/20 + 66/30)
            * abs(m2[0,1])**2 / min(1, r)**2)
    print(f"|C1_RR(ds)| <= {c_rr:.6g} GeV^-2")
    print("reduced A width ratios s/d, b/d =", (kappa.diagonal()[1:] / kappa[0, 0])**2)
    # With all slepton masses equal to M, AS Eqs. (2.7),(2.8) give eta_mu.
    gp, g = sm[:2]
    eta_mu = tanb/LOOP*(gp**2-3*g**2)/4 if electroweak else 0
    kappa_mu = (tanb - eta_mu/tanb) / (1 + eta_mu)
    m_bs, m_A = 5.367, MATCH  # meson mass and independently chosen Higgs mass in GeV
    alpha_em, c10 = 1/132, -4.194
    amp = (np.pi / (alpha_em*abs(c10)) * (m_bs/m_A)**2
           * abs(kappa[1,2]*kappa_mu) / (vlow[1]*vlow[2]))
    print(f"kappa_mu={kappa_mu:.6g}, |A(Bs->mumu)_A/A_SM|={amp:.8g}")
    if electroweak:
        # Keep the known holomorphic top-higgsino term (SusyTC Eq. 7) separately.
        # At -> At+M/tanb holds the mass matching G fixed in the degenerate stop case.
        yt = sm[5]*np.hypot(1, tanb)/tanb
        hol = ident - yt**2/(2*LOOP)*np.outer(model.bare_v, model.bare_v)
        k_hol = ((tanb + 1/tanb)*model.left.T @ hol @ np.linalg.solve(model.matching, model.left)
                 - ident/tanb)
        sb_eff = abs(low[2]*k_hol[1,2] + low[1]*k_hol[2,1])/(low[2]+low[1])
        print(f"With holomorphic top term: At={MATCH*(params[1]+1/tanb):.5f} GeV, "
              f"kappa_sb={k_hol[1,2]:.7g}, |A_A/A_SM|={amp*sb_eff/abs(kappa[1,2]):.8g}")
        print("reduced s/d,b/d including holomorphic top term =",
              (k_hol.diagonal()[1:]/k_hol[0,0])**2)
    print("CKM-profiled Jacobian for (ln r, At/M):", jac)
    print("determinant =", np.linalg.det(jac))
    # Cross-check the Higgs-basis rotation independently of matrix inversion.
    cosb = 1/np.hypot(1, tanb)
    wrong = (model.matching - ident) @ np.diag(shape) / tanb
    pseudoscalar = model.left.T @ (tanb*np.diag(shape)-wrong) @ model.right
    np.testing.assert_allclose(pseudoscalar/model.masses, kappa, atol=1e-10)
    np.testing.assert_allclose(fitted_upper[1:]/fitted_upper[:-1], [sd, bs], rtol=2e-11)
    np.testing.assert_allclose(cosb*model.masses*fitted_upper[2], low, rtol=2e-11)


def diagonal_escape(sm, tanb=10):
    """Fit the same two shapes with A_t=0 and independently split s_R and b_R."""
    gp, g, g3 = sm[:3]
    coeff = tanb/LOOP*(8/3*g3**2 - 4/9*gp**2)
    common = -tanb/LOOP*(gp**2/12 + 3/4*g**2)
    eta_d = common + coeff/2
    low = sm[DOWN]
    sd, bs = pion_target()
    shape = np.array([1., sd, sd*bs])
    eta = (1 + eta_d)*(low/low[0])/shape - 1
    r = [brentq(lambda x: common + coeff*loop_j(x) - value, .01, 100.) for value in eta]
    kappa = (tanb - eta/tanb) / (1 + eta)
    print("At=0 diagonal escape, m(dR,sR,bR) in GeV =", MATCH*np.sqrt(r))
    print("reduced s/d,b/d couplings squared =", (kappa[1:]/kappa[0])**2)


def universal_test(sm):
    """Trace, determinant and second invariant of a rank-one deformation."""
    low = sm[DOWN]
    a = (low/low[2])**2
    sd, bs = pion_target()
    b = np.array([1/(sd*bs), 1/bs, 1])**2
    w = measured_top_row()**2
    weight = a@w
    ratio = np.prod(b/a)
    candidates = np.roots([ratio*weight, 0, -sum(b), sum(a)-weight])
    pairs = list(combinations(range(3), 2))
    for root in sorted(candidates):
        if not np.isreal(root) or root.real <= 0:
            continue
        c = root.real
        h = ratio*c**3 - 1
        deformed = sum(a[i]*a[j]*(1 + h*(w[i]+w[j])) for i,j in pairs)
        target = c**2*sum(b[i]*b[j] for i,j in pairs)
        print(f"Universal c={c:.12g}, h={h:.12g}, second-invariant ratio={deformed/target:.9f}")


if __name__ == "__main__":
    sm = load_smdr()[0][MATCH]
    universal_test(sm)
    diagonal_escape(sm)
    for ew in (False, True):
        report(sm, ew)
