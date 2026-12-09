#!/usr/bin/env python3
"""Inverse down-sector predictions from the SMDR rows and the lattice ratio covariance.

The four inputs are (b,s,d,u)/c in the four-flavour pure-QCD convention of
Bazavov et al., arXiv:1802.04248, Appendix A, Table IV (rounded published data).
"""
import numpy as np

from inverse_koide_threshold import DOWN, MZ, inverse_koide, load_smdr

CENTRAL = np.array([4.578, 0.08487, 0.004291, 0.001955])
ERROR = np.array([0.008, 0.00018, 0.000039, 0.000037])
CORR = np.array([
    [1,          0.45502225, 0.04855992,  0.23627864],
    [0.45502225, 1,          0.43609054,  0.47252309],
    [0.04855992, 0.43609054, 1,          -0.32724921],
    [0.23627864, 0.47252309, -0.32724921, 1],
])


def required_light_ratio(heavy_ratio):
    """Solve K=2/3 on the ordered positive branch, given m_b/m_s."""
    t = 1 / np.sqrt(heavy_ratio)
    return (2*(1+t) + np.sqrt(3*(1+4*t+t*t)))**2


def lattice_outputs(inputs):
    b, s, d, u = inputs
    qd, qs, qb = np.array([d, s, b])**-0.5
    phase = np.arctan(np.sqrt(3)*(qs-qb)/(2*qd-qs-qb))
    predicted = required_light_ratio(b/s)
    return np.array([s/d, b/s, u/d, inverse_koide([d, s, b]),
                     phase, predicted, s/d-predicted])


def main():
    outputs = lattice_outputs(CENTRAL)
    # Differentiate these analytic functions without subtractive cancellation.
    jac = np.column_stack([lattice_outputs(CENTRAL + 1j*1e-20*row).imag/1e-20
                           for row in np.eye(len(CENTRAL))])
    cov = jac @ (CORR * np.outer(ERROR, ERROR)) @ jac.T
    sigma = np.sqrt(np.diag(cov))
    labels = ["s/d", "b/s", "u/d", "K_inv", "phase [rad]", "predicted s/d",
              "observed minus predicted s/d"]
    for label, x, e in zip(labels, outputs, sigma):
        print(f"{label:30s} {x:.7f} +/- {e:.7f}")
    print(f"correlation(s/d, b/s) = {cov[0,1]/(sigma[0]*sigma[1]):.6f}")
    rows, _ = load_smdr()
    for scale in [MZ, 2.8e5, 1.22e19]:
        _, strange, bottom = rows[scale][DOWN]
        print(f"Q = {scale:g} GeV: b/s = {bottom/strange:.6f}, "
              f"required s/d = {required_light_ratio(bottom/strange):.6f}")


if __name__ == "__main__":
    main()
