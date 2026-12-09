"""Tree-level pion-to-Ds transfer for a distinct, massless Goldstino.

Masses in GeV, lifetimes in seconds. PDG 2026 listing (S008, S034, S004)
and the charged-pseudoscalar leptonic-decay review, Table 71.4 and pion inputs.
"""
from math import asin, pi, sqrt

HBAR = 6.582119569e-25
MUON = 0.1056583755
PION = 0.13957039
DS = 1.96835
PION_MU_WIDTH = 0.9998770 * HBAR / 26.033e-9
DS_WIDTH = HBAR / 0.5012e-12


def width_times_f_squared(mass):
    """F has mass dimension two; unit overlap and a stable muon in the final state."""
    return mass**5 * (1-(MUON/mass)**2)**4 / (16*pi)


if __name__ == "__main__":
    pion_factor = width_times_f_squared(PION)
    saturation = (pion_factor / PION_MU_WIDTH)**0.25
    g = sqrt(16*pi*PION_MU_WIDTH/PION) / (1-(MUON/PION)**2)
    transfer = (width_times_f_squared(DS)/pion_factor) * PION_MU_WIDTH / DS_WIDTH
    print(f"Pion calibration sqrt(F) = {saturation:.4f} GeV; |g| = {g:.7g}")
    print(f"Ds fractional total width per pion muonic fraction = {transfer:.5f}")
    print(f"Maximum pion fraction at equal overlap = {1/transfer:.7f}")
    print(f"Maximum overlap ratio at pion saturation = {1/sqrt(transfer):.6f}")
    b = g*saturation**2
    theta = 0.5*asin(2*b/(DS**2-PION**2))
    print(f"Soft-entry illustration B = {b:.8f} GeV^2; theta = {theta:.6f} rad")
