#!/usr/bin/env python3
"""Evaluate inverse-down Koide roots and finite SM/MSSM matching, using NumPy and SciPy.

Run python3 calculations/inverse_koide_threshold.py from the repository root.
The default SMDR rows can be regenerated with inverse_koide_smdr.c.
"""
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

TARGET = 2 / 3
LOOP = 16 * np.pi**2
MZ = 91.1876
MATCH = 3e3
END = 1e16
DOWN = slice(6, 9)


def inverse_koide(down):
    weights = np.asarray(down)**-0.5
    return np.sum(weights**2) / weights.sum()**2


def critical_eta(down):
    """eta_b at equality for eta_d = eta_s = 0, on the ordered branch."""
    x, z = np.sqrt(down[0] / down[1:])
    zstar = (1 - 4*x + x*x) / (2*(1+x) + np.sqrt(3*(1+4*x+x*x)))
    if not 0 < zstar <= x:
        raise ValueError("No crossing on this ordered branch")
    return (zstar / z)**2 - 1


def load_smdr():
    standard = {}
    diagnostics = {}
    for line in Path(__file__).with_name("inverse_koide_smdr.dat").read_text().splitlines():
        if line.startswith("#"):
            continue
        label, order, scale, *fields = line.split()
        state = np.array(fields, dtype=float)
        if label == "SM":
            standard[float(scale)] = state
        else:
            diagnostics[label] = (float(scale), inverse_koide(state[DOWN]))
    return standard, diagnostics


def integrate(rhs, initial, log_range):
    sol = solve_ivp(rhs, (0, log_range), initial, dense_output=True, method="DOP853",
                    atol=1e-13, rtol=2e-11)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.sol


def gemini_roots():
    """Reconstruct the draft's top-only evolution with its own inputs."""
    yd, ys, yb = (1.54e-5, 3.06e-4, 1.630e-2)
    x = np.sqrt(yd / ys)
    z = np.sqrt(yd / yb)
    k0 = inverse_koide([yd, ys, yb])

    def rhs(t, state):
        g1, g2, g3, yt, ratio = state
        beta_t = 4.5*yt*yt - 17/20*g1*g1 - 9/4*g2*g2 - 8*g3*g3
        return np.array([4.1*g1**3, -19/6*g2**3, -7*g3**3, yt*beta_t,
                         0.75*0.9983*yt**2*ratio]) / LOOP

    mz = 91.188
    end = np.log(END / mz)
    sol = integrate(rhs, [0.46123, 0.65096, 1.2123, 0.955, z], end)

    def koide(t):
        ratio = sol(t)[4]
        return (1 + x*x + ratio**2) / (1 + x + ratio)**2

    roots = [mz*np.exp(brentq(lambda t: koide(t) + offset - TARGET, 0, end))
             for offset in (0, 0.66750 - k0)]
    return k0, *roots


def mssm_beta(t, state):
    g1, g2, g3 = state[:3]
    u, d, e = state[3:6], state[6:9], state[9:12]
    gauge = np.array([33/5, 1, -3]) * state[:3]**3
    qu = 13/15*g1*g1 + 3*g2*g2 + 16/3*g3*g3
    qd = 7/15*g1*g1 + 3*g2*g2 + 16/3*g3*g3
    qe = 9/5*g1*g1 + 3*g2*g2
    trace_d = 3*(d@d) + e@e
    return np.r_[gauge, u*(3*(u@u) + 3*u*u + d*d - qu),
                 d*(trace_d + 3*d*d + u*u - qd), e*(trace_d + 3*e*e - qe)] / LOOP


def mssm_trajectory(sm, eta_b, tan_beta=10):
    # Effective net Yukawa matching. Gauge conversion for common-scale decoupling.
    state = sm.copy()
    state[0] *= np.sqrt(5/3)
    state[:3] *= 1 + np.array([0, 2, 3])*state[:3]**2 / (96*np.pi**2)
    cos_beta = 1/np.hypot(1, tan_beta)
    state[3:6] /= tan_beta*cos_beta
    state[6:] /= cos_beta
    state[8] /= 1 + eta_b
    end = np.log(END / MATCH)
    sol = integrate(mssm_beta, state, end)

    def k(t):
        return inverse_koide(sol(t)[DOWN])

    return k(0), k(end), k


def rounded_table():
    # Antusch, Hinze & Saad, Table 2 (v2), endpoints of the reported bracket.
    half_units = np.array([0.005e-5, 0.005e-4, 0.0005e-2])
    signed_offsets = half_units * np.array([-1, 1, 1])
    points = {}
    for q, down in [(1e4, [1.22e-5, 2.42e-4, 1.246e-2]),
                    (1e5, [1.12e-5, 2.22e-4, 1.130e-2])]:
        down = np.array(down)
        points[q] = inverse_koide(down)
        print(f"REAP {q:g} GeV K={points[q]:.9f}, rounding cell "
              f"[{inverse_koide(down-signed_offsets):.9f}, "
              f"{inverse_koide(down+signed_offsets):.9f}]")
    fraction = (TARGET - points[1e4]) / (points[1e5] - points[1e4])
    print(f"REAP two-row K interpolation in log Q: {1e4 * 10**fraction:.4f} GeV")


def pion_target(A=313.850, f_pion=130.56):
    """Positive-branch (ys/yd, yb/ys) from exact Koide, trace and f_pion/2."""
    product = (f_pion/(2*A))**1.5
    delta = np.arccos((1 + 2*product)/np.sqrt(2))/3
    d, b, s = 1 + np.sqrt(2)*np.cos(delta + 2*np.pi*np.arange(3)/3)
    return (d/s)**2, (s/b)**2


def joint_shape(sm):
    """The extra trace and pion normalization fix both independent ratios."""
    A = 313.850
    target_sd, target_bs = pion_target(A)
    print(f"Joint pion target: ys/yd={target_sd:.8f}, yb/ys={target_bs:.8f}")
    for q in [MZ, 1e3, MATCH, 2.8e5]:
        yd, ys, yb = sm[q][DOWN]
        t = np.sqrt(yb/ys)
        zb = 3/(3*(1+t) + np.sqrt(3*(t*t + 4*t + 1)))
        product = (3-(1+t)*zb)*t*zb**2
        eta_s = (ys/yd)/target_sd - 1
        eta_b = (yb/ys)/target_bs * (1+eta_s) - 1
        print(f"Q={q:g} ratio_bs={yb/ys:.7f} ratio_sd={ys/yd:.7f} "
              f"projected f_pi={2*A*product**(2/3):.6f} MeV, "
              f"joint threshold eta_s={eta_s:+.7f}, eta_b={eta_b:+.7f}")


def main():
    sm, diag = load_smdr()
    for q, state in sm.items():
        print(f"SMDR {q:11g} GeV  K={inverse_koide(state[DOWN]):.9f}  "
              f"eta_b at matching equality={critical_eta(state[DOWN]):+.7f}")
    for key in ["root_1", "root_5", "ys_lo", "ys_hi"]:
        q, k = diag[key]
        print(f"SMDR {key}: {q:.8g} GeV, K={k:.12f}")
        assert abs(k - TARGET) < 1e-12
    slope = (diag["slope_hi"][1] - diag["slope_lo"][1]) / 0.002
    sensitivity = np.log(diag["ys_hi"][0] / diag["ys_lo"][0]) / 0.0002
    print(f"SMDR dK/dlnQ={slope:.9g}, dlnQ*/dlnys_in={sensitivity:.5f}")
    k0, coherent, seeded = gemini_roots()
    print(f"Draft top-only model: K(MZ)={k0:.10f}, coherent root={coherent:.4f} GeV, "
          f"root with 0.66750 seed={seeded:.4f} GeV")
    rounded_table()
    joint_shape(sm)
    print("SMDR scale for the pion target yb/ys: %.7g GeV, actual K=%.9f" % diag["pion_ratio"])
    state = sm[MATCH]
    lower = critical_eta(state[DOWN])
    upper = brentq(lambda eta: mssm_trajectory(state, eta)[1] - TARGET, lower, 0.4)
    print(f"MSSM interval eta_b: ({lower:.9f}, {upper:.9f}]")
    end = np.log(END / MATCH)
    for eta in [0, lower, 0.05, 0.10, upper, 0.25]:
        kplus, kend, k = mssm_trajectory(state, eta)
        if eta == lower:
            crossing = "matching endpoint"
        elif eta == upper:
            crossing = f"{END:.3g} GeV"
        elif kplus < TARGET < kend:
            crossing = f"{MATCH*np.exp(brentq(lambda t: k(t)-TARGET, 0, end)):.7g} GeV"
        else:
            crossing = "none through 1e16 GeV"
        print(f"eta_b={eta:.8f} K+={kplus:.9f} K(end)={kend:.9f} root={crossing}")


if __name__ == "__main__":
    main()
